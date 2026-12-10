#!/usr/bin/env node
/**
 * Reproduce the structural dependency audit for ComplexBench data_final.json.
 *
 * Usage:
 *   node analysis/complexbench_dep_audit.mjs data/data_final.json
 *   node analysis/complexbench_dep_audit.mjs data/data_final.json --expected-blob-sha fc1ffa9a4affcfa67603a003c75ba77e2ac6a404
 *
 * No third-party dependencies are required (Node.js 18+).
 */
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";

const args = process.argv.slice(2);
const inputPath = args[0];
if (!inputPath || inputPath.startsWith("--")) {
  console.error("Usage: node analysis/complexbench_dep_audit.mjs <data_final.json> [--expected-blob-sha <sha>]");
  process.exit(2);
}
let expectedBlobSha = null;
for (let i = 1; i < args.length; i++) {
  if (args[i] === "--expected-blob-sha") {
    expectedBlobSha = args[i + 1] ?? null;
    i++;
  }
}

const raw = readFileSync(inputPath);
const gitBlobPayload = Buffer.concat([Buffer.from(`blob ${raw.length}\0`), raw]);
const gitBlobSha = createHash("sha1").update(gitBlobPayload).digest("hex");
const sha256 = createHash("sha256").update(raw).digest("hex");
if (expectedBlobSha && gitBlobSha !== expectedBlobSha) {
  console.error(`Git blob SHA mismatch: expected ${expectedBlobSha}, got ${gitBlobSha}`);
  process.exit(1);
}

const data = JSON.parse(raw.toString("utf8"));
if (!Array.isArray(data)) throw new Error("Expected top-level JSON array");

let scoringQuestions = 0;
let depRefs = 0;
let questionsWithDeps = 0;
let ruleNull = 0;
let ruleMissing = 0;
let selfLoops = 0;
let invalidRefs = 0;
let duplicateDepRefs = 0;
let transitiveMissingEdges = 0;
let extraDeclaredEdges = 0;
const selfLoopRecords = [];
const invalidRefRecords = [];
const closureAnomalies = [];
const categoryCounts = {};
const taskIds = new Set();
const duplicateTaskIds = [];

for (const task of data) {
  const taskId = task.main_id;
  if (taskIds.has(taskId)) duplicateTaskIds.push(taskId);
  taskIds.add(taskId);
  categoryCounts[task.category] = (categoryCounts[task.category] ?? 0) + 1;

  const qs = task.scoring_questions;
  if (!Array.isArray(qs)) throw new Error(`Task ${taskId} has no scoring_questions array`);
  scoringQuestions += qs.length;
  const deps = qs.map((q) => Array.isArray(q.dep) ? q.dep : []);

  for (let i = 0; i < qs.length; i++) {
    if (qs[i].rule === null) ruleNull++;
    if (!Object.hasOwn(qs[i], "rule")) ruleMissing++;
    if (deps[i].length > 0) questionsWithDeps++;
    depRefs += deps[i].length;

    const seenDirect = new Set();
    for (const d of deps[i]) {
      if (seenDirect.has(d)) duplicateDepRefs++;
      seenDirect.add(d);
      if (!Number.isInteger(d) || d < 0 || d >= qs.length) {
        invalidRefs++;
        invalidRefRecords.push({ task: taskId, point: i, dep: d });
      }
      if (d === i) {
        selfLoops++;
        selfLoopRecords.push({ task: taskId, point: i });
      }
    }
  }

  // Dep(q) is expected to list all prerequisite ancestors. Ignore self-loop
  // edges for closure traversal, but report them separately as data anomalies.
  for (let i = 0; i < qs.length; i++) {
    const ancestors = new Set();
    const stack = deps[i].filter((d) =>
      d !== i && Number.isInteger(d) && d >= 0 && d < qs.length
    );
    while (stack.length) {
      const d = stack.pop();
      if (ancestors.has(d)) continue;
      ancestors.add(d);
      for (const ancestor of deps[d]) {
        if (
          ancestor !== d &&
          Number.isInteger(ancestor) &&
          ancestor >= 0 &&
          ancestor < qs.length &&
          !ancestors.has(ancestor)
        ) stack.push(ancestor);
      }
    }

    const declared = new Set(deps[i].filter((d) => d !== i));
    const missing = [...ancestors].filter((d) => !declared.has(d));
    const extra = [...declared].filter((d) => !ancestors.has(d));
    if (missing.length || extra.length) {
      transitiveMissingEdges += missing.length;
      extraDeclaredEdges += extra.length;
      closureAnomalies.push({
        task: taskId,
        point: i,
        declared: [...declared].sort((a, b) => a - b),
        ancestors: [...ancestors].sort((a, b) => a - b),
        missing,
        extra
      });
    }
  }
}

const report = {
  source: {
    file: inputPath,
    gitBlobSha,
    sha256,
    expectedBlobShaMatched: expectedBlobSha ? gitBlobSha === expectedBlobSha : null
  },
  totals: {
    tasks: data.length,
    scoringQuestions,
    depRefs,
    questionsWithDeps,
    ruleNull,
    ruleMissing,
    meanQuestionsPerTask: scoringQuestions / data.length,
    invalidRefs,
    duplicateTaskIds: duplicateTaskIds.length,
    duplicateDepRefs,
    selfLoops,
    transitiveMissingEdges,
    extraDeclaredEdges,
    closureAnomalyNodes: closureAnomalies.length
  },
  categoryCounts,
  selfLoopRecords,
  invalidRefRecords,
  duplicateTaskIds,
  closureAnomalies
};

process.stdout.write(JSON.stringify(report, null, 2) + "\n");
