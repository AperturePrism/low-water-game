#!/usr/bin/env node
/**
 * test_finale_variants.mjs —— 4-08《水位》结局收束变体走查（D-074）
 *
 * 对 01_narrative/ink/act4/4-08-waterline.json 逐项检查：
 *   9 个收束变体（E-0 三尾 A/B/C + E-A1/A2/B1/B2/C1/C2）× 4 种 note_self × 2 个微选项 = 72 条路径
 *   · 路径数恒为 2，且不改写任何叙事轴 / ending_id / ending_tail / note_self
 *   · 每个变体只出现自己的专属回响，不泄漏其它变体回句
 *   · 无 Good/Bad/True、分数、完成度、百分比、评分、治愈、痊愈、诊断、药名 等禁用词
 *   · 片尾字幕、最终落点句、叙事顾问审读状态（未启动，内部预留）必现
 *
 * 用法：node 04_engine/tools/test_finale_variants.mjs
 * 依赖：inkjs（默认 ~/Applications/inkjs，可用 INKJS_DIR 覆盖）
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath, pathToFileURL } from 'node:url';

const TOOLS_DIR = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(TOOLS_DIR, '../..');
const INKJS_DIR = process.env.INKJS_DIR || path.join(os.homedir(), 'Applications/inkjs');
const { Story } = await import(pathToFileURL(path.join(INKJS_DIR, 'node_modules/inkjs/dist/ink-full.mjs')).href);

const storyJson = JSON.parse(fs.readFileSync(path.join(ROOT, '01_narrative/ink/act4/4-08-waterline.json'), 'utf8'));
const WATCHED = ['maintenance','exposure_A','exposure_B','exposure_C','accuracy_A','accuracy_B','accuracy_C','weight_A','weight_B','weight_C','place','flag_a1_hesitated','flag_faked_ticks','flag_sank','flag_cwc02_played','flag_c3_took','flag_a3_open','flag_b2_pact','main_line','w1_pick','e0_tail','flag_e0_happened','ending_id','ending_tail','note_self'];
const NOTE_SELF = ['还撑得住', '不太行', '一般', ''];
const BASE = {
  maintenance: 2, exposure_A: 0, exposure_B: 0, exposure_C: 0, accuracy_A: 0, accuracy_B: 0, accuracy_C: 0,
  weight_A: 0, weight_B: 0, weight_C: 0, place: 0,
  flag_a1_hesitated: false, flag_faked_ticks: false, flag_sank: false, flag_cwc02_played: false,
  flag_c3_took: false, flag_a3_open: false, flag_b2_pact: false,
  main_line: 'A', w1_pick: '', e0_tail: '', flag_e0_happened: false, ending_id: '', ending_tail: '', note_self: '还撑得住',
};
const VARIANTS = [
  ['E-0/A', { ending_id: 'E-0', ending_tail: 'A', e0_tail: 'A', flag_e0_happened: true }, '今天想不想吃点热的'],
  ['E-0/B', { ending_id: 'E-0', ending_tail: 'B', e0_tail: 'B', flag_e0_happened: true }, '有一回你忘了，第二天才补上'],
  ['E-0/C', { ending_id: 'E-0', ending_tail: 'C', e0_tail: 'C', flag_e0_happened: true }, '林秀兰回得很短'],
  ['E-A1', { ending_id: 'E-A1', ending_tail: '' }, '表没有再贴回去'],
  ['E-A2', { ending_id: 'E-A2', ending_tail: '' }, '先把今天这一格打上'],
  ['E-B1', { ending_id: 'E-B1', ending_tail: '' }, '谁也没有多问今天做了什么'],
  ['E-B2', { ending_id: 'E-B2', ending_tail: '' }, '窗帘还是拉着'],
  ['E-C1', { ending_id: 'E-C1', ending_tail: '' }, '扣子分完了，又倒出来一筐'],
  ['E-C2', { ending_id: 'E-C2', ending_tail: '' }, '林秀兰坐在小板凳上挑扣子'],
];
const UNIQUE = VARIANTS.map(v => v[2]);
const FORBIDDEN = ['Good', 'Bad', 'True', '分数', '完成度', '%', '评分', '治愈', '痊愈', '诊断', '药名'];
const REQUIRED = ['《低水位》 原型试读版 · 完', '水位没有变。你也可以站在这里。', '叙事顾问审读：未启动（V-04，内部预留）'];
const fails = [];
const ok = (c, m) => { if (!c) fails.push(m); };
let totalPaths = 0;

for (const [name, over, marker] of VARIANTS) {
  for (const note_self of NOTE_SELF) {
    const init = { ...BASE, ...over, note_self };
    const mk = () => {
      const s = new Story(storyJson);
      for (const k of WATCHED) if (s.variablesState[k] !== undefined && k in init) s.variablesState[k] = init[k];
      return s;
    };
    const paths = [];
    const visit = (stateJson, chosen, text) => {
      const s = mk();
      if (stateJson) s.state.LoadJson(stateJson);
      let chunk = '';
      while (s.canContinue) chunk += s.Continue();
      const all = text + chunk;
      const cs = s.currentChoices;
      if (!cs.length) {
        paths.push({ chosen, text: all, vars: Object.fromEntries(WATCHED.map(k => [k, s.variablesState[k]])) });
        return;
      }
      cs.forEach((c, i) => {
        const s2 = mk();
        s2.state.LoadJson(s.state.ToJson());
        s2.ChooseChoiceIndex(i);
        visit(s2.state.ToJson(), chosen.concat([c.text.trim()]), all);
      });
    };
    visit(null, [], '');
    ok(paths.length === 2, `4-08 ${name}/${note_self} paths=${paths.length}`);
    totalPaths += paths.length;
    for (const p of paths) {
      for (const k of WATCHED) ok(p.vars[k] === init[k], `4-08 ${name}/${note_self} ${k} changed: ${p.vars[k]} != ${init[k]}`);
      ok(p.text.includes(marker), `4-08 ${name}/${note_self} missing marker ${marker}`);
      for (const u of UNIQUE) if (u !== marker) ok(!p.text.includes(u), `4-08 ${name}/${note_self} leaked other variant marker ${u}`);
      for (const bad of FORBIDDEN) ok(!p.text.includes(bad), `4-08 ${name}/${note_self} forbidden term ${bad}`);
      for (const req of REQUIRED) ok(p.text.includes(req), `4-08 ${name}/${note_self} missing required ${req}`);
    }
  }
}

if (fails.length) {
  console.error('FAIL');
  console.error(fails.slice(0, 40).join('\n'));
  process.exit(1);
}
console.log(`4-08 ALL PASS (${VARIANTS.length} variants x ${NOTE_SELF.length} note_self x 2 paths = ${totalPaths} paths)`);
