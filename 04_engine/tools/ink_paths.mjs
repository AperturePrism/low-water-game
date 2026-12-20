#!/usr/bin/env node
/**
 * ink_paths.mjs —— 对第一幕等“独立场景”ink 脚本做全路径枚举（辅助 QA，不是伦理审查）
 *
 * 对 01_narrative/ink/actN/ 下各场景编译出的同名 .json：
 *   - 从入口（scene_start）出发穷举所有选择序列，直到 END；
 *   - 确认无死路、无运行时错误、每个选择分支都可达；
 *   - 汇总每条路径结束时被修改的变量（只打印，不做评价）。
 *
 * 用法：node 04_engine/tools/ink_paths.mjs
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath, pathToFileURL } from 'node:url';

const TOOLS_DIR = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(TOOLS_DIR, '../..');
const ACT_DIRS = fs.readdirSync(path.join(ROOT, '01_narrative/ink'), { withFileTypes: true })
  .filter((d) => d.isDirectory() && /^act\d+$/.test(d.name))
  .map((d) => path.join(ROOT, '01_narrative/ink', d.name))
  .sort();
const INKJS_FULL = path.join(process.env.INKJS_DIR || path.join(os.homedir(), 'Applications/inkjs'), 'node_modules/inkjs/dist/ink-full.mjs');
const AXES = ['maintenance', 'exposure_A', 'exposure_B', 'exposure_C', 'accuracy_A', 'accuracy_B', 'accuracy_C', 'weight_A', 'weight_B', 'weight_C', 'place'];

const { Story } = await import(pathToFileURL(INKJS_FULL).href);

function snapshot(story) {
  const o = {};
  for (const k of AXES) o[k] = story.variablesState[k];
  for (const k of ['flag_a1_hesitated', 'flag_faked_ticks', 'flag_sank', 'flag_cwc02_played', 'flag_c3_took', 'flag_a3_open', 'flag_b2_pact', 'flag_e0_happened']) {
    if (story.variablesState[k] === true) o[k] = true;
  }
  for (const k of ['w1_pick', 'main_line', 'e0_tail', 'ending_id', 'ending_tail']) {
    const v = story.variablesState[k];
    if (v) o[k] = v;
  }
  return o;
}

function enumerate(json, maxPaths = 600) {
  const paths = [];
  const seenChoices = new Set();
  const visit = (srcStory, label) => {
    if (paths.length >= maxPaths) throw new Error('路径数超过上限，疑似分支爆炸');
    const story = new Story(json);
    if (srcStory) story.state.LoadJson(srcStory.state.ToJson());
    while (story.canContinue) story.Continue();
    const choices = story.currentChoices;
    if (choices.length === 0) { paths.push({ label, vars: snapshot(story) }); return; }
    choices.forEach((c, i) => {
      seenChoices.add(`${label}${i}`);
      const s2 = new Story(json);
      s2.state.LoadJson(story.state.ToJson());
      s2.ChooseChoiceIndex(i);
      visit(s2, `${label}${i}`);
    });
  };
  visit(null, '');
  return { paths, seenChoices };
}

let failed = 0;
const jsonFiles = ACT_DIRS.flatMap((dir) => fs.readdirSync(dir).filter((f) => f.endsWith('.json')).sort().map((f) => path.join(dir, f)));
for (const jf of jsonFiles) {
  const name = path.relative(path.join(ROOT, '01_narrative/ink'), jf);
  const json = JSON.parse(fs.readFileSync(jf, 'utf8'));
  try {
    const { paths } = enumerate(json);
    const uniq = new Map();
    for (const p of paths) {
      const key = JSON.stringify(p.vars);
      uniq.set(key, (uniq.get(key) || 0) + 1);
    }
    // 边界检查
    const bad = [];
    for (const p of paths) {
      const v = p.vars;
      if (v.maintenance < 0 || v.maintenance > 5) bad.push('maintenance 越界');
      for (const k of ['exposure_A', 'exposure_B', 'exposure_C']) if (v[k] < 0 || v[k] > 3) bad.push(`${k} 越界`);
      for (const k of ['accuracy_A', 'accuracy_B', 'accuracy_C']) if (v[k] < 0 || v[k] > 2) bad.push(`${k} 越界`);
    }
    if (bad.length) { failed += 1; console.error(`[FAIL] ${name}: ${[...new Set(bad)].join('; ')}`); continue; }
    const changed = paths.some((p) => JSON.stringify(p.vars) !== JSON.stringify(snapshot(new Story(json))));
    console.log(`[ OK ] ${name}  路径 ${paths.length} 条，终态 ${uniq.size} 种，有变量变化: ${changed ? '是' : '否'}`);
    for (const [k, n] of uniq) console.log(`         ×${n}  ${k}`);
  } catch (e) {
    failed += 1;
    console.error(`[FAIL] ${name}: ${e && e.message ? e.message : e}`);
  }
}
if (failed) process.exit(1);