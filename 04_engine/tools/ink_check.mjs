#!/usr/bin/env node
/**
 * ink_check.mjs —— 《低水位》正式叙事脚本（非引擎接入场景）编译校验
 *
 * 与 ink_build.mjs 的分工：
 *   - ink_build.mjs：只处理已登记进原型引擎的场景（sample-scene / cw02-stub），并转成 Ren'Py。
 *   - ink_check.mjs：把 01_narrative/ink/ 下其余正式脚本（act1/ 及后续各幕）逐文件用 inkjs
 *     编译成同名 .json（语法 + 变量声明校验），并输出统计（汉字数、knot 数、选择数、粘滞标签）。
 *
 * 用法：
 *   node 04_engine/tools/ink_check.mjs            # 编译并写 .json
 *   node 04_engine/tools/ink_check.mjs --dry      # 只校验不写文件
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import crypto from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';

const TOOLS_DIR = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(TOOLS_DIR, '../..');
const INK_DIR = path.join(ROOT, '01_narrative/ink');
const INKJS_DIR = process.env.INKJS_DIR || path.join(os.homedir(), 'Applications/inkjs');
const INKJS_FULL = path.join(INKJS_DIR, 'node_modules/inkjs/dist/ink-full.mjs');
// 已由 ink_build.mjs 管理（会转 Ren'Py）的文件，这里跳过，避免双份产物口径不一致
const SKIP = new Set(['sample-scene.ink']);
const DRY = process.argv.includes('--dry');

function walk(dir, out = []) {
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, ent.name);
    if (ent.isDirectory()) walk(p, out);
    else if (ent.name.endsWith('.ink')) out.push(p);
  }
  return out;
}

const sha256 = (buf) => crypto.createHash('sha256').update(buf).digest('hex');

function countCjk(text) {
  // 去掉注释行与纯逻辑行，只统计“会显示给玩家”的汉字/标点正文近似值
  const body = text
    .split('\n')
    .filter((l) => !l.trim().startsWith('//'))
    .join('\n');
  const m = body.match(/[\u4e00-\u9fff]/g);
  return m ? m.length : 0;
}

async function main() {
  if (!fs.existsSync(INKJS_FULL)) throw new Error(`找不到 inkjs（${INKJS_FULL}）`);
  const mod = await import(pathToFileURL(INKJS_FULL).href);
  const Compiler = mod.Compiler;

  const files = walk(INK_DIR)
    .filter((p) => !SKIP.has(path.basename(p)))
    .sort();

  let failed = 0;
  const rows = [];
  for (const abs of files) {
    const rel = path.relative(ROOT, abs);
    const src = fs.readFileSync(abs, 'utf8');
    const isGlobals = path.basename(abs) === 'globals.ink';
    const errors = [];
    const compiler = new Compiler(src, {
      sourceFilename: abs,
      errorHandler: (msg, type) => { if (type === 2) errors.push(msg); },
      fileHandler: {
        ResolveInkFilename: (filename) => path.resolve(path.dirname(abs), filename),
        LoadInkFileContents: (fullFilename) => fs.readFileSync(fullFilename, 'utf8'),
      },
    });
    let story;
    try { story = compiler.Compile(); } catch (e) { errors.push(String(e && e.message ? e.message : e)); }
    if (!story || errors.length) {
      failed += 1;
      console.error(`[FAIL] ${rel}\n  ${errors.join('\n  ')}`);
      continue;
    }
    const json = story.ToJson();
    if (!DRY && !isGlobals) fs.writeFileSync(abs.replace(/\.ink$/i, '.json'), json, 'utf8');

    const cjk = countCjk(src);
    const knots = (src.match(/^=== .+ ===$/gm) || []).length;
    const choices = (src.match(/^\s*\* \[/gm) || []).length;
    const sticky = (src.match(/^\s*\+ \[/gm) || []).length;
    const cws = [...new Set((src.match(/cw:\d\d/g) || []))].join(',');
    rows.push({ rel, cjk, knots, choices, sticky, cws, bytes: Buffer.byteLength(src), sha: sha256(src).slice(0, 12) });
    console.log(`[ OK ] ${rel}  汉字 ${cjk}  knots ${knots}  choices ${choices}${sticky ? `  sticky ${sticky}` : ''}  ${cws || '—'}`);
  }

  const total = rows.reduce((a, r) => a + r.cjk, 0);
  console.log(`\n合计：${rows.length} 个文件编译通过，${failed} 个失败；正文汉字 ${total}${DRY ? '（--dry，未写 .json）' : ''}`);
  if (failed) process.exit(1);
}

main().catch((e) => { console.error(e); process.exit(1); });