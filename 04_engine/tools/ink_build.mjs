#!/usr/bin/env node
/**
 * ink_build.mjs —— 《低水位》叙事构建流水线（Phase 7）
 *
 * 一条命令完成：
 *   1) 用 inkjs 编译 01_narrative/ink/**.ink → 同名 .json（校验 ink 语法）
 *   2) 用 ink2renpy.mjs 把受限 ink 子集转换为 Ren'Py 脚本 → 04_engine/renpy/low-water/game/ink_generated/
 *   3) 汇总变量默认值 → ink_generated/ink_vars.rpy
 *   4) 写 ink_generated/sources.json（源文件 sha256 + 产物 sha256，可复现比对）
 *
 * 用法：
 *   node 04_engine/tools/ink_build.mjs
 * 依赖：
 *   inkjs —— 默认在 ~/Applications/inkjs/node_modules/inkjs（可用环境变量 INKJS_DIR 覆盖）
 */

import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import crypto from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { convertInk, parseInk } from './ink2renpy.mjs';

const TOOLS_DIR = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(TOOLS_DIR, '../..');
const OUT_DIR = path.join(ROOT, '04_engine/renpy/low-water/game/ink_generated');
const INKJS_DIR = process.env.INKJS_DIR || path.join(os.homedir(), 'Applications/inkjs');
const INKJS_FULL = path.join(INKJS_DIR, 'node_modules/inkjs/dist/ink-full.mjs');

/** 叙事场景注册表：新增场景时在此登记（ink 路径相对仓库根，key 用作 Ren'Py 标签前缀） */
const SCENES = [
  { ink: '01_narrative/ink/sample-scene.ink', key: 'sample_scene' },
  { ink: '01_narrative/ink/prototype/cw02-stub.ink', key: 'cw02_stub' },
  // 前引（D-110）：0-00《四样东西》——零变量，只换句子
  { ink: '01_narrative/ink/prologue/0-00-prologue.ink', key: 'p_00' },
  // 第一幕（Phase 7.2）
  { ink: '01_narrative/ink/act1/1-01-water-gauge.ink', key: 'a1_01' },
  { ink: '01_narrative/ink/act1/1-02-call-number.ink', key: 'a1_02' },
  { ink: '01_narrative/ink/act1/1-04-alley-mouth.ink', key: 'a1_04' },
  { ink: '01_narrative/ink/act1/1-05-next-wednesday.ink', key: 'a1_05' },
  { ink: '01_narrative/ink/act1/1-06-sunday-dinner.ink', key: 'a1_06' },
  { ink: '01_narrative/ink/act1/1-07-exposed-mudflat.ink', key: 'a1_07' },
  { ink: '01_narrative/ink/act1/1-08-first-notch.ink', key: 'a1_08' },
  // 第二幕（Phase 7.2）
  { ink: '01_narrative/ink/act2/2-01-the-table.ink', key: 'a2_01' },
  { ink: '01_narrative/ink/act2/2-02-hem.ink', key: 'a2_02' },
  { ink: '01_narrative/ink/act2/2-03-plum-rain.ink', key: 'a2_03' },
  { ink: '01_narrative/ink/act2/2-04-nickname.ink', key: 'a2_04' },
  { ink: '01_narrative/ink/act2/2-05-family-feast.ink', key: 'a2_05' },
  { ink: '01_narrative/ink/act2/2-06-chalk-line.ink', key: 'a2_06' },
  { ink: '01_narrative/ink/act2/2-07-two-seventeen.ink', key: 'a2_07' },
  { ink: '01_narrative/ink/act2/2-08-early-tick.ink', key: 'a2_08' },
  { ink: '01_narrative/ink/act2/2-09-cicada.ink', key: 'a2_09' },
  // 第三幕（Phase 7.2）
  { ink: '01_narrative/ink/act3/3-01-flood.ink', key: 'a3_01' },
  { ink: '01_narrative/ink/act3/3-02-busy.ink', key: 'a3_02' },
  { ink: '01_narrative/ink/act3/3-03-four-days.ink', key: 'a3_03' },
  { ink: '01_narrative/ink/act3/3-04-closed-door.ink', key: 'a3_04' },
  { ink: '01_narrative/ink/act3/3-05-patrol.ink', key: 'a3_05' },
  { ink: '01_narrative/ink/act3/3-06-receded.ink', key: 'a3_06' },
  { ink: '01_narrative/ink/act3/3-07-blank-table.ink', key: 'a3_07' },
  { ink: '01_narrative/ink/act3/3-08-person-on-dike.ink', key: 'a3_08' },
  { ink: '01_narrative/ink/act3/3-09-lowest-notch.ink', key: 'a3_09' },
  // 第四幕（Phase 7.2）
  { ink: '01_narrative/ink/act4/4-01-wooden-sign.ink', key: 'a4_01' },
  { ink: '01_narrative/ink/act4/4-02-ten-before.ink', key: 'a4_02' },
  { ink: '01_narrative/ink/act4/4-03-sheet.ink', key: 'a4_03' },
  { ink: '01_narrative/ink/act4/4-04-workbench.ink', key: 'a4_04' },
  { ink: '01_narrative/ink/act4/4-05-the-catch.ink', key: 'a4_05' },
  { ink: '01_narrative/ink/act4/4-06-mudline.ink', key: 'a4_06' },
  { ink: '01_narrative/ink/act4/4-07-later.ink', key: 'a4_07' },
  { ink: '01_narrative/ink/act4/4-08-waterline.ink', key: 'a4_08' },
];

/** 把 INCLUDE 指令按相对路径内联为纯文本（INCLUDE ../globals.ink）。仅用于转换器输入；inkjs 编译仍读原文件。 */
function inlineIncludes(inkAbs, seen = new Set()) {
  const abs = path.resolve(inkAbs);
  if (seen.has(abs)) return '';
  seen.add(abs);
  const src = fs.readFileSync(abs, 'utf8');
  return src.replace(/^[ \t]*INCLUDE[ \t]+(.+?)[ \t]*$/gm, (_, rel) => {
    const inc = path.resolve(path.dirname(abs), rel.trim());
    if (!fs.existsSync(inc)) throw new Error(`INCLUDE 文件不存在: ${rel}（来自 ${abs}）`);
    return inlineIncludes(inc, seen);
  });
}

function sha256(buf) {
  return crypto.createHash('sha256').update(buf).digest('hex');
}

async function loadCompiler() {
  if (!fs.existsSync(INKJS_FULL)) {
    throw new Error(`找不到 inkjs（${INKJS_FULL}）。请确认 ~/Applications/inkjs 已安装，或设置环境变量 INKJS_DIR。`);
  }
  const mod = await import(pathToFileURL(INKJS_FULL).href);
  return mod.Compiler;
}

function compileInk(Compiler, inkAbs) {
  const text = fs.readFileSync(inkAbs, 'utf8');
  let hadError = false;
  const errors = [];
  const compiler = new Compiler(text, {
    sourceFilename: inkAbs,
    errorHandler: (msg, type) => {
      if (type === 2) {
        hadError = true;
        errors.push(msg);
      } else {
        console.warn(`[ink WARN] ${path.basename(inkAbs)}: ${msg}`);
      }
    },
    fileHandler: {
      ResolveInkFilename: (filename) => path.resolve(path.dirname(inkAbs), filename),
      LoadInkFileContents: (fullFilename) => fs.readFileSync(fullFilename, 'utf8'),
    },
  });
  const story = compiler.Compile();
  if (!story || hadError) {
    throw new Error(`ink 编译失败 ${path.basename(inkAbs)}:\n${errors.join('\n')}`);
  }
  return story.ToJson();
}

async function main() {
  const Compiler = await loadCompiler();
  fs.mkdirSync(OUT_DIR, { recursive: true });

  const varDefs = new Map();
  const sources = [];

  for (const sc of SCENES) {
    const inkAbs = path.join(ROOT, sc.ink);
    if (!fs.existsSync(inkAbs)) throw new Error(`场景 ink 不存在: ${sc.ink}`);
    const src = fs.readFileSync(inkAbs, 'utf8');
    const srcSha = sha256(src);

    // 1) ink 编译校验 + 输出 JSON（与 .ink 同目录）
    const json = compileInk(Compiler, inkAbs);
    const jsonAbs = inkAbs.replace(/\.ink$/i, '.json');
    fs.writeFileSync(jsonAbs, json, 'utf8');

    // 2) ink → Ren'Py（先把 INCLUDE 内联为纯文本）
    const merged = inlineIncludes(inkAbs);
    const res = convertInk(merged, { key: sc.key, sourceRel: sc.ink, sourceSha: srcSha });
    const rpyAbs = path.join(OUT_DIR, `${sc.key}.rpy`);
    fs.writeFileSync(rpyAbs, res.code, 'utf8');
    fs.writeFileSync(path.join(OUT_DIR, `${sc.key}.meta.json`), JSON.stringify(res.meta, null, 2) + '\n', 'utf8');

    // 3) 变量汇总（同名必须同值）
    for (const v of res.vars) {
      if (varDefs.has(v.name) && varDefs.get(v.name) !== v.value) {
        throw new Error(`变量 ${v.name} 在不同 ink 文件中默认值冲突: ${varDefs.get(v.name)} vs ${v.value}`);
      }
      varDefs.set(v.name, v.value);
    }

    // 额外静态校验：AST 中出现的所有 ink 变量都应已声明
    const declared = new Set(res.vars.map((v) => v.name));
    const ast = parseInk(merged);
    const used = new Set();
    const scan = (stmts) => {
      for (const st of stmts) {
        const stripStr = (e) => e.replace(/"(?:[^"\\]|\\.)*"/g, '""');
        if (st.type === 'logic') {
          for (const m of stripStr(st.expr).matchAll(/\b([A-Za-z_]\w*)\b/g)) used.add(m[1]);
        } else if (st.type === 'if') {
          for (const m of stripStr(st.cond).matchAll(/\b([A-Za-z_]\w*)\b/g)) used.add(m[1]);
          scan(st.then);
          if (st.else) scan(st.else);
        } else if (st.type === 'choice') scan(st.body);
        else if (st.type === 'cwseg') {
          scan(st.orig);
          scan(st.summary);
        }
      }
    };
    for (const k of ast.knots) scan(k.stmts);
    const kw = new Set(['true', 'false', 'and', 'or', 'not']);
    const undeclared = [...used].filter((n) => !kw.has(n) && !declared.has(n));
    if (undeclared.length) {
      throw new Error(`${sc.ink} 使用了未声明的变量: ${undeclared.join(', ')}`);
    }

    sources.push({
      key: sc.key,
      ink: sc.ink,
      ink_sha256: srcSha,
      json: path.relative(ROOT, jsonAbs),
      json_sha256: sha256(json),
      rpy: path.relative(ROOT, rpyAbs),
      rpy_sha256: sha256(res.code),
      knots: res.meta.knots,
      scene_cw: res.meta.scene_cw,
      cw_segments: res.meta.cw_segments,
    });
    console.log(`[ink_build] ${sc.key}: ${sc.ink} -> ${path.relative(ROOT, rpyAbs)} (knots=${res.meta.knots.length}, cw=${res.meta.scene_cw.join('/') || '-'}, cw_segments=${res.meta.cw_segments.length})`);
  }

  // 4) ink_vars.rpy
  const varLines = ['# GENERATED BY 04_engine/tools/ink_build.mjs — 勿手改；变量默认值汇总自 01_narrative/ink/**.ink', ''];
  for (const [name, value] of varDefs) {
    varLines.push(`default inkv_${name} = ${value}`);
  }
  varLines.push('');
  const varFile = path.join(OUT_DIR, 'ink_vars.rpy');
  fs.writeFileSync(varFile, varLines.join('\n'), 'utf8');
  fs.writeFileSync(path.join(OUT_DIR, 'sources.json'), JSON.stringify({ generator: '04_engine/tools/ink_build.mjs', scenes: sources }, null, 2) + '\n', 'utf8');
  console.log(`[ink_build] 变量 ${varDefs.size} 个 -> ${path.relative(ROOT, varFile)}`);
  console.log('[ink_build] OK');
}

main().catch((e) => {
  console.error(e && e.message ? e.message : e);
  process.exit(1);
});