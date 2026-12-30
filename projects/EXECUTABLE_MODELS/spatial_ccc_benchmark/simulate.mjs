// Run compiled rdc modules headless. Usage: node simulate.mjs JOBS.json
// Reads {rdc, jobs: [{dir, width, height, seed, times, initial}]}; `initial` is one
// state per site, row by row. Prints one JSON line per job: the sites at each time.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const { rdc, jobs } = JSON.parse(fs.readFileSync(process.argv[2]));
const { instantiate, decode, encode } = await import(
  pathToFileURL(path.join(rdc, 'runtime/rd_runtime.mjs')).href);

for (const job of jobs) {
  const meta = JSON.parse(fs.readFileSync(path.join(job.dir, 'model.json')));
  const sim = await instantiate(fs.readFileSync(path.join(job.dir, 'model.wasm')), meta);
  sim.configure(job.width, job.height);
  sim.seed(job.seed);
  const grid = sim.grid(), names = new Map(), codes = new Map();
  job.initial.forEach((text, i) => {
    if (!codes.has(text)) codes.set(text, encode(meta.cell_type, text));
    grid[i] = codes.get(text);
  });
  const name = code => {
    if (!names.has(code)) names.set(code, decode(meta.cell_type, code).replaceAll(' ', ''));
    return names.get(code);
  };
  console.log(JSON.stringify(job.times.map(t => {
    sim.runUntil(t);
    return Array.from(sim.grid(), name);
  })));
}
