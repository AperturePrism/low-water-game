#!/usr/bin/env node
/**
 * ink2renpy.mjs —— 《低水位》受限 ink 子集 → Ren'Py 脚本转换器（V-01 方案）
 *
 * 用法（命令行）：
 *   node ink2renpy.mjs <input.ink> <output.rpy> --key <scene_key> [--meta <meta.json>]
 *
 * 设计原则：
 *   - 单一事实来源是 01_narrative/ink/*.ink；生成的 .rpy 是派生物，文件头带源文件 SHA-256，勿手改。
 *   - 只支持《低水位》写作规范约定的受限子集（见 00_docs/engine-spec.md 第 4 节）：
 *       // 注释、VAR、-> 入口、=== knot ===、文本行、~ 赋值、-> 跳转（knot / END）、
 *       * [选项文字] + 缩进子块、* { 条件 } [选项文字] 条件选项、选项文字内联条件 { 条件: A|B }、
 *       gather（单行 -）、{ 条件: ... } 块 + 可选 - else: + }、{ 条件: 单行文本 }、
 *       # 标签（# cw:XX / # cw-skip / # cw-summary / # cw-end）
 *   - 不支持的高级语法一律抛 E_UNSUPPORTED，绝不静默吞掉。
 *
 * 变量命名：ink 变量 `foo` → Ren'Py 变量 `inkv_foo`（default 定义在 ink_vars.rpy，由 ink_build.mjs 汇总）。
 * 标签命名：knot `scene_start` → `label ink_<key>_scene_start:`；END → `label ink_<key>_end: return`。
 * CW 可跳过段落：
 *   # cw:NN
 *   # cw-skip
 *     ……原文（仅“播放”路径可见）……
 *   # cw-summary
 *     ……摘要（“跳过并显示摘要”路径可见）……
 *   # cw-end
 *     ……汇合后文本（两条路径完全相同的状态继续）……
 *   生成：
 *     call cw_segment_begin("NN")   # 读取 _cw_decision（由场景前的 cw_scene_gate 设置）
 *     if _cw_decision == "skip_summary": jump …_sum
 *     if _cw_decision == "skip_no_summary": jump …_end
 *     <原文>
 *     jump …_end
 *   label …_sum:
 *     <摘要>
 *   label …_end:
 *     <汇合后文本>
 */

import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const IDENT_KEEP = new Set(['True', 'False', 'and', 'or', 'not']);

class Ink2RenpyError extends Error {
  constructor(line, msg) {
    super(`[ink2renpy] line ${line}: ${msg}`);
    this.line = line;
  }
}

function preprocess(src) {
  const raw = src.replace(/\r\n?/g, '\n').split('\n');
  const toks = [];
  raw.forEach((line, idx) => {
    let s = line.replace(/\t/g, '    ');
    const c = s.indexOf('//');
    if (c !== -1) s = s.slice(0, c);
    if (!s.trim()) return;
    const indent = s.match(/^ */)[0].length;
    toks.push({ indent, text: s.trim(), line: idx + 1 });
  });
  return toks;
}

function parsePyLiteral(raw, line) {
  const v = raw.trim();
  if (/^-?\d+(\.\d+)?$/.test(v)) return v;
  if (v === 'true') return 'True';
  if (v === 'false') return 'False';
  if (/^".*"$/.test(v)) return v;
  throw new Ink2RenpyError(line, `E_UNSUPPORTED: VAR 只支持数字 / true / false / 字符串，遇到 ${v}`);
}

export function trExpr(expr) {
  // 字符串字面量内部不替换标识符（D-062：w1_pick = "A" / main_line == "A" 等字符串值）
  const parts = expr.split(/("(?:[^"\\]|\\.)*")/g);
  return parts.map((part) => {
    if (part.startsWith('"') && part.endsWith('"')) return part;
    let out = part.replace(/\btrue\b/g, 'True').replace(/\bfalse\b/g, 'False');
    return out.replace(/\b([A-Za-z_][A-Za-z0-9_]*)\b/g, (m) => (IDENT_KEEP.has(m) ? m : 'inkv_' + m));
  }).join('');
}

function escText(s) {
  return s
    .replace(/\\/g, '\\\\')
    .replace(/"/g, '\\"')
    .replace(/\[/g, '[[')
    .replace(/\{/g, '{{');
}

const RE_KNOT = /^===\s*([A-Za-z_][\w]*)\s*===?$/;
const RE_DIVERT = /^->\s*([A-Za-z_][\w.]*)$/;

function parseBlock(lines, i, indent, knotName) {
  const stmts = [];
  while (i < lines.length) {
    const t = lines[i];
    if (t.indent < indent) break;
    if (t.indent > indent) throw new Ink2RenpyError(t.line, `unexpected indentation in knot ${knotName}`);
    const s = t.text;
    if (s === '}') break;
    if (/^-\s*else\s*:?\s*$/.test(s)) break;

    // ---- 标签 ----
    if (s.startsWith('#')) {
      const tags = [];
      const firstLine = t.line;
      while (i < lines.length && lines[i].indent === indent && lines[i].text.startsWith('#')) {
        tags.push(lines[i].text.slice(1).trim());
        i += 1;
      }
      if (tags.includes('cw-skip')) {
        const catTag = tags.find((x) => /^cw:\d+$/.test(x));
        if (!catTag) throw new Ink2RenpyError(firstLine, '# cw-skip 需要同一标签组中出现 # cw:NN');
        const cat = catTag.slice(3);
        // 原文段：直到 # cw-summary
        const orig = [];
        let found = false;
        while (i < lines.length) {
          const tt = lines[i];
          if (tt.indent === indent && tt.text.startsWith('#')) {
            const sub = [];
            while (i < lines.length && lines[i].indent === indent && lines[i].text.startsWith('#')) {
              sub.push(lines[i].text.slice(1).trim());
              i += 1;
            }
            if (sub.includes('cw-summary')) {
              found = true;
              break;
            }
            throw new Ink2RenpyError(tt.line, `cw 原文段内只允许出现 # cw-summary，遇到: ${sub.join(', ')}`);
          }
          orig.push(tt);
          i += 1;
        }
        if (!found) throw new Ink2RenpyError(firstLine, '# cw-skip 段落缺少 # cw-summary');
        // 摘要段：直到 # cw-end
        const summ = [];
        found = false;
        while (i < lines.length) {
          const tt = lines[i];
          if (tt.indent === indent && tt.text.startsWith('#')) {
            const sub = [];
            while (i < lines.length && lines[i].indent === indent && lines[i].text.startsWith('#')) {
              sub.push(lines[i].text.slice(1).trim());
              i += 1;
            }
            if (sub.includes('cw-end')) {
              found = true;
              break;
            }
            throw new Ink2RenpyError(tt.line, `cw 摘要段内只允许出现 # cw-end，遇到: ${sub.join(', ')}`);
          }
          summ.push(tt);
          i += 1;
        }
        if (!found) throw new Ink2RenpyError(firstLine, '# cw-skip 段落缺少 # cw-end');
        const [origStmts, n1] = parseBlock(orig, 0, orig.length ? orig[0].indent : indent, knotName);
        if (n1 < orig.length) throw new Ink2RenpyError(orig[n1].line, 'E_UNSUPPORTED: cw 原文段解析未完成');
        const [summStmts, n2] = parseBlock(summ, 0, summ.length ? summ[0].indent : indent, knotName);
        if (n2 < summ.length) throw new Ink2RenpyError(summ[n2].line, 'E_UNSUPPORTED: cw 摘要段解析未完成');
        for (const st of origStmts) {
          if (st.type === 'logic') {
            throw new Ink2RenpyError(firstLine, 'E_RULE: 可跳过段落的原文里不得修改变量（跳过必须零变量差异）');
          }
        }
        stmts.push({ type: 'cwseg', cat, orig: origStmts, summary: summStmts, line: firstLine });
        continue;
      }
      stmts.push({ type: 'tags', tags, line: firstLine });
      continue;
    }

    // ---- 选项（可带条件：* { 条件 } [选项文字]）----
    if (s.startsWith('*')) {
      let m = /^\*\s*(?:\{\s*(.+?)\s*\}\s*)?\[(.*)\]\s*$/.exec(s);
      let text;
      let cond = null;
      if (m) {
        cond = m[1] ? m[1].trim() : null;
        text = m[2];
      } else {
        m = /^\*\s+(.+)$/.exec(s);
        if (!m) throw new Ink2RenpyError(t.line, `E_UNSUPPORTED: 无法识别的选项写法: ${s}（请用 * [选项文字]）`);
        text = m[1];
      }
      i += 1;
      if (i >= lines.length || lines[i].indent <= indent) {
        throw new Ink2RenpyError(t.line, '选项缺少缩进子块（选项体）');
      }
      const [body, ni] = parseBlock(lines, i, lines[i].indent, knotName);
      i = ni;
      stmts.push({ type: 'choice', text, cond, body, line: t.line });
      continue;
    }

    // ---- 条件块 / 内联条件 ----
    if (s.startsWith('{')) {
      let m = /^\{\s*(.+?)\s*:\s*$/.exec(s);
      if (m) {
        const cond = m[1];
        i += 1;
        if (i >= lines.length || lines[i].indent <= indent) {
          throw new Ink2RenpyError(t.line, '条件块缺少缩进子块');
        }
        const [thenStmts, ni] = parseBlock(lines, i, lines[i].indent, knotName);
        i = ni;
        let elseStmts = null;
        if (i < lines.length && lines[i].indent === indent && /^-\s*else\s*:?\s*$/.test(lines[i].text)) {
          const elseLine = lines[i].line;
          i += 1;
          if (i >= lines.length || lines[i].indent <= indent) {
            throw new Ink2RenpyError(elseLine, 'else 块缺少缩进子块');
          }
          const [es, nei] = parseBlock(lines, i, lines[i].indent, knotName);
          elseStmts = es;
          i = nei;
        }
        if (i >= lines.length || lines[i].indent !== indent || lines[i].text !== '}') {
          throw new Ink2RenpyError(t.line, '条件块缺少收尾的 }');
        }
        i += 1;
        stmts.push({ type: 'if', cond, then: thenStmts, else: elseStmts, line: t.line });
        continue;
      }
      m = /^\{\s*(.+?)\s*:\s*(.+?)\s*\}$/.exec(s);
      if (m) {
        if (m[2].includes('|')) {
          throw new Ink2RenpyError(t.line, 'E_UNSUPPORTED: 条件分支选择 {a|b} 不在受支持子集内');
        }
        stmts.push({
          type: 'if',
          cond: m[1],
          then: [{ type: 'text', text: m[2], line: t.line }],
          else: null,
          line: t.line,
        });
        i += 1;
        continue;
      }
      throw new Ink2RenpyError(t.line, `E_UNSUPPORTED: 无法识别的花括号语法: ${s}`);
    }

    // ---- 逻辑行 ----
    if (s.startsWith('~')) {
      stmts.push({ type: 'logic', expr: s.slice(1).trim(), line: t.line });
      i += 1;
      continue;
    }

    // ---- gather（单行 -）：无操作，仅用于选项块后汇合 ----
    if (/^-\s*$/.test(s)) {
      stmts.push({ type: 'gather', line: t.line });
      i += 1;
      continue;
    }

    // ---- 跳转 ----
    if (s.startsWith('->')) {
      const m = RE_DIVERT.exec(s);
      if (!m) throw new Ink2RenpyError(t.line, `E_UNSUPPORTED: 跳转写法: ${s}`);
      stmts.push({ type: 'divert', target: m[1], line: t.line });
      i += 1;
      continue;
    }

    // ---- gather 不支持 ----
    if (/^-\s+/.test(s)) {
      throw new Ink2RenpyError(t.line, 'E_UNSUPPORTED: gather（- 行）不在受支持子集内，请改用显式 knot');
    }

    // ---- 文本 ----
    stmts.push({ type: 'text', text: s, line: t.line });
    i += 1;
  }
  return [stmts, i];
}

export function parseInk(src) {
  const toks = preprocess(src);
  let i = 0;
  const vars = [];
  const knots = [];
  let entry = null;
  while (i < toks.length) {
    const t = toks[i];
    if (t.indent !== 0) throw new Ink2RenpyError(t.line, '顶层语句不应缩进');
    let m;
    if ((m = /^VAR\s+([A-Za-z_]\w*)\s*=\s*(.+)$/.exec(t.text))) {
      vars.push({ name: m[1], value: parsePyLiteral(m[2], t.line), line: t.line });
      i += 1;
      continue;
    }
    if ((m = /^->\s*([A-Za-z_][\w.]*)$/.exec(t.text))) {
      if (entry) throw new Ink2RenpyError(t.line, '重复的入口 ->');
      entry = m[1];
      i += 1;
      continue;
    }
    if ((m = RE_KNOT.exec(t.text))) {
      const name = m[1];
      const headerLine = t.line;
      i += 1;
      const body = [];
      while (i < toks.length) {
        if (toks[i].indent === 0 && RE_KNOT.test(toks[i].text)) break;
        if (toks[i].indent === 0 && toks[i].text.startsWith('VAR ')) {
          throw new Ink2RenpyError(toks[i].line, 'VAR 只能出现在文件顶层（knot 之前）');
        }
        body.push(toks[i]);
        i += 1;
      }
      const [stmts, next] = parseBlock(body, 0, body.length ? body[0].indent : 0, name);
      if (next < body.length) throw new Ink2RenpyError(body[next].line, `knot ${name} 中有未解析内容`);
      knots.push({ name, stmts, line: headerLine });
      continue;
    }
    throw new Ink2RenpyError(t.line, `E_UNSUPPORTED: 顶层语句: ${t.text}`);
  }
  if (!entry) throw new Ink2RenpyError(0, '缺少入口行（-> knot）');
  if (!knots.some((k) => k.name === entry)) throw new Ink2RenpyError(0, `入口 knot 不存在: ${entry}`);
  return { vars, knots, entry };
}

function isChoiceLike(st) {
  if (st.type === 'choice') return true;
  return (
    st.type === 'if' &&
    !st.else &&
    st.then.length > 0 &&
    st.then.every((x) => x.type === 'choice') &&
    true
  );
}

function collectMenuItems(run) {
  const items = [];
  for (const st of run) {
    if (st.type === 'choice') {
      items.push({ text: st.text, body: st.body, cond: st.cond || null, line: st.line });
    } else {
      // if 包裹的一组条件选项
      for (const c of st.then) {
        items.push({ text: c.text, body: c.body, cond: st.cond, line: c.line });
      }
    }
  }
  return items;
}

function genBlock(stmts, level, ctx, out) {
  const pad = '    '.repeat(level);
  let idx = 0;
  while (idx < stmts.length) {
    const st = stmts[idx];
    if (st.type === 'text') {
      out.push(`${pad}"${escText(st.text)}"`);
      idx += 1;
      continue;
    }
    if (st.type === 'tags') {
      out.push(`${pad}# tags: ${st.tags.join(' ')}`);
      idx += 1;
      continue;
    }
    if (st.type === 'gather') {
      // ink gather：选项块后汇合，无运行时效果（Ren'Py menu 结束后自然继续）
      idx += 1;
      continue;
    }
    if (st.type === 'logic') {
      const eq = st.expr.indexOf('=');
      if (eq === -1) throw new Ink2RenpyError(st.line, `E_UNSUPPORTED: 逻辑行需为赋值: ${st.expr}`);
      const lhs = trExpr(st.expr.slice(0, eq).trim());
      const rhs = trExpr(st.expr.slice(eq + 1).trim());
      out.push(`${pad}$ ${lhs} = ${rhs}`);
      idx += 1;
      continue;
    }
    if (st.type === 'divert') {
      const target = st.target === 'END' ? `ink_${ctx.key}_end` : `ink_${ctx.key}_${st.target.replace(/\./g, '_')}`;
      out.push(`${pad}jump ${target}`);
      idx += 1;
      continue;
    }
    if (isChoiceLike(st)) {
      // 收集连续的“选项样”语句为一个 menu（纯选项，或 if 包裹的条件选项组）
      const run = [];
      while (idx < stmts.length && isChoiceLike(stmts[idx])) {
        run.push(stmts[idx]);
        idx += 1;
      }
      const items = collectMenuItems(run);
      out.push(`${pad}menu:`);
      for (const it of items) {
        const condPart = it.cond ? ` if ${trExpr(it.cond)}` : '';
        // 选项文字内联条件：{ 条件: A|B } → 生成两条互斥的条件选项，共用同一选项体
        const ic = /^\{\s*(.+?)\s*:\s*([^{}|]*?)\s*\|\s*([^{}]*?)\s*\}$/.exec(it.text.trim());
        if (ic) {
          const c = trExpr(ic[1]);
          const base = it.cond ? `(${trExpr(it.cond)}) and ` : '';
          const neg = it.cond ? `(${trExpr(it.cond)}) and not ` : 'not ';
          const variants = [
            [ic[2], `${base}(${c})`],
            [ic[3], `${neg}(${c})`],
          ];
          for (const [label, condition] of variants) {
            out.push(`${pad}    "${escText(label)}" if ${condition}:`);
            if (it.body.length === 0) out.push(`${pad}        pass`);
            else genBlock(it.body, level + 2, ctx, out);
          }
          continue;
        }
        out.push(`${pad}    "${escText(it.text)}"${condPart}:`);
        if (it.body.length === 0) out.push(`${pad}        pass`);
        else genBlock(it.body, level + 2, ctx, out);
      }
      continue;
    }
    if (st.type === 'if') {
      out.push(`${pad}if ${trExpr(st.cond)}:`);
      if (st.then.length === 0) out.push(`${pad}    pass`);
      else genBlock(st.then, level + 1, ctx, out);
      if (st.else) {
        out.push(`${pad}else:`);
        if (st.else.length === 0) out.push(`${pad}    pass`);
        else genBlock(st.else, level + 1, ctx, out);
      }
      idx += 1;
      continue;
    }
    if (st.type === 'cwseg') {
      if (level !== 1) {
        throw new Ink2RenpyError(st.line, 'E_UNSUPPORTED: # cw-skip 段落只能位于 knot 顶层（不在选项体或条件块内）');
      }
      ctx.segCounter += 1;
      const base = `ink_${ctx.key}_${ctx.knot}_cw${ctx.segCounter}`;
      out.push(`${pad}call cw_segment_begin("${st.cat}") from _lw_cw_${ctx.key}_${ctx.knot}_${ctx.segCounter}`);
      out.push(`${pad}if _cw_decision == "skip_summary":`);
      out.push(`${pad}    jump ${base}_sum`);
      out.push(`${pad}if _cw_decision == "skip_no_summary":`);
      out.push(`${pad}    jump ${base}_end`);
      genBlock(st.orig, 1, ctx, out);
      out.push(`${pad}jump ${base}_end`);
      out.push(`label ${base}_sum:`);
      if (st.summary.length === 0) out.push(`${pad}pass`);
      else genBlock(st.summary, 1, ctx, out);
      out.push(`label ${base}_end:`);
      ctx.cwSegments.push({ knot: ctx.knot, cat: st.cat, label: base });
      idx += 1;
      continue;
    }
    throw new Ink2RenpyError(st.line, `E_UNSUPPORTED: 语句类型 ${st.type}`);
  }
}

/**
 * 将一份 ink 源码转换为 Ren'Py 代码。
 * @returns {{code: string, vars: Array<{name:string,value:string}>, meta: object}}
 */
export function convertInk(src, { key, sourceRel, sourceSha }) {
  const ast = parseInk(src);
  const out = [];
  out.push(`# GENERATED FROM ${sourceRel} sha256=${sourceSha} — 勿手改本文件；改 ink 后运行 04_engine/tools/ink_build.mjs 重新生成`);
  out.push('');

  const sceneCw = [];
  const first = ast.knots.find((k) => k.name === ast.entry);
  if (first) {
    for (const st of first.stmts) {
      if (st.type !== 'tags') break;
      for (const tg of st.tags) {
        if (/^cw:\d+$/.test(tg)) sceneCw.push(tg.slice(3));
      }
    }
  }

  const ctx = { key, knot: '', segCounter: 0, cwSegments: [] };
  for (const k of ast.knots) {
    ctx.knot = k.name;
    out.push(`label ink_${key}_${k.name}:`);
    genBlock(k.stmts, 1, ctx, out);
    out.push('');
  }
  out.push(`label ink_${key}_end:`);
  out.push('    return');
  out.push('');
  out.push(`label ink_${key}_entry:`);
  out.push(`    jump ink_${key}_${ast.entry}`);
  out.push('');

  // 校验：所有 divert 目标存在
  const knotNames = new Set(ast.knots.map((k) => k.name));
  const check = (stmts) => {
    for (const st of stmts) {
      if (st.type === 'divert') {
        if (st.target !== 'END' && !knotNames.has(st.target)) {
          throw new Ink2RenpyError(st.line, `跳转目标不存在: ${st.target}`);
        }
      } else if (st.type === 'if') {
        check(st.then);
        if (st.else) check(st.else);
      } else if (st.type === 'choice') {
        check(st.body);
      } else if (st.type === 'cwseg') {
        check(st.orig);
        check(st.summary);
      }
    }
  };
  for (const k of ast.knots) check(k.stmts);

  return {
    code: out.join('\n'),
    vars: ast.vars,
    meta: {
      key,
      source: sourceRel,
      sha256: sourceSha,
      entry: ast.entry,
      knots: ast.knots.map((k) => k.name),
      scene_cw: sceneCw,
      cw_segments: ctx.cwSegments,
      has_cw02: ctx.cwSegments.some((s) => s.cat === '02'),
    },
  };
}

// ---------------- CLI ----------------
function main() {
  const args = process.argv.slice(2);
  if (args.length < 2) {
    console.error('用法: node ink2renpy.mjs <input.ink> <output.rpy> --key <scene_key> [--meta <meta.json>]');
    process.exit(2);
  }
  const [inPath, outPath] = args;
  let key = path.basename(inPath).replace(/\.ink$/i, '').replace(/[^A-Za-z0-9]+/g, '_');
  let metaOut = null;
  for (let i = 2; i < args.length; i += 1) {
    if (args[i] === '--key') key = args[++i];
    else if (args[i] === '--meta') metaOut = args[++i];
  }
  const abs = path.resolve(inPath);
  const src = fs.readFileSync(abs, 'utf8');
  const sha = crypto.createHash('sha256').update(src, 'utf8').digest('hex');
  const sourceRel = path.relative(path.resolve(path.dirname(abs), '../../..'), abs);
  const res = convertInk(src, { key, sourceRel, sourceSha: sha });
  fs.mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
  fs.writeFileSync(outPath, res.code, 'utf8');
  if (metaOut) fs.writeFileSync(metaOut, JSON.stringify(res.meta, null, 2) + '\n', 'utf8');
  console.log(`[ink2renpy] ${path.basename(abs)} -> ${outPath} (${res.code.length} chars, knots=${res.meta.knots.length}, cw_segments=${res.meta.cw_segments.length})`);
}

const isMain = process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));
if (isMain) {
  try {
    main();
  } catch (e) {
    console.error(e instanceof Ink2RenpyError ? e.message : (e && e.stack) || String(e));
    process.exit(1);
  }
}