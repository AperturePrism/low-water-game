// 枚举 ink 编译产物（sample-scene.json）的全部叶子路径与终态变量，输出 JSON 到 stdout。
// 用法：node 04_engine/tools/routes_enumerate.mjs <story.json>
// inkjs 位置：默认 ~/Applications/inkjs/node_modules/inkjs/dist/ink-full.mjs，可用环境变量 INKJS_FULL 覆盖。
import fs from 'node:fs';
import { pathToFileURL } from 'node:url';

const inkFull = process.env.INKJS_FULL || `${process.env.HOME}/Applications/inkjs/node_modules/inkjs/dist/ink-full.mjs`;
const { Story } = await import(pathToFileURL(inkFull).href);

const json = fs.readFileSync(process.argv[2], 'utf8');
const base = new Story(json);
const out = [];

function readVars(story) {
  return {
    maintenance: Number(story.variablesState['maintenance']),
    exposure_sister: Number(story.variablesState['exposure_sister']),
    accuracy_sister: Number(story.variablesState['accuracy_sister']),
  };
}

function walk(story, path, choiceCounts) {
  while (story.canContinue) story.Continue();
  const choices = story.currentChoices;
  if (choices.length === 0) {
    out.push({ path, choiceCounts, vars: readVars(story) });
    return;
  }
  for (const c of choices) {
    const s = new Story(json);
    s.state.LoadJson(story.state.toJson());
    s.ChooseChoiceIndex(c.index);
    walk(s, [...path, c.text.trim()], [...choiceCounts, choices.length]);
  }
}

walk(base, [], []);
console.log(JSON.stringify({ pathCount: out.length, paths: out }, null, 2));