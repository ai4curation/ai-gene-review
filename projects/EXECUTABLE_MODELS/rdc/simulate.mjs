// Run compiled rdc modules headless. Usage: node simulate.mjs JOBS.json
// Reads {rdc, jobs: [...]}; prints one JSON result per job, in order.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const { rdc, jobs } = JSON.parse(fs.readFileSync(process.argv[2]));
const { instantiate, decode, encode } = await import(
  pathToFileURL(path.join(rdc, 'runtime/rd_runtime.mjs')).href);

async function load({ dir, width, height, seed }) {
  const meta = JSON.parse(fs.readFileSync(path.join(dir, 'model.json')));
  const sim = await instantiate(fs.readFileSync(path.join(dir, 'model.wasm')), meta);
  sim.configure(width, height);
  sim.seed(seed);
  const names = new Map();
  const name = code => {
    if (!names.has(code)) names.set(code, decode(meta.cell_type, code));
    return names.get(code);
  };
  return { sim, name, code: text => encode(meta.cell_type, text) };
}

// Small deterministic generator for initial conditions (the simulation uses rdc's own).
function random(seed) {
  let s = seed >>> 0;
  return () => ((s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 2 ** 32);
}

// Independent cells, each a copy of one Boolean network: which states occur after burn-in?
async function network(job) {
  const { sim, name, code } = await load(job);
  const grid = sim.grid(), rnd = random(job.seed);
  for (let i = 0; i < grid.length; i++) {
    grid[i] = code(`s(${job.initial.map(v => v ?? (rnd() < 0.5 ? 0 : 1)).join(',')})`);
  }
  const states = {};
  for (let k = 0; k < job.samples; k++) {
    sim.runUntil(job.burnin + k * job.interval);
    for (const g of sim.grid()) states[name(g)] = (states[name(g)] ?? 0) + 1;
  }
  return { states };
}

// A field of amoebae, stimulated with cAMP along x = 0; watch the far column band.
// The lattice wraps, so the two fronts meet in the middle, which is the far side.
async function field(job) {
  const { sim, name, code } = await load(job);
  const { width: W, height: H } = job, rnd = random(job.seed);
  const grid = sim.grid();
  for (let i = 0; i < grid.length; i++) {
    grid[i] = code(rnd() < job.density ? 'c(0,rest)' : 'c(0,none)');
  }
  const parsed = new Map();
  const parse = c => {
    if (!parsed.has(c)) parsed.set(c, name(c).match(/^c\((\d+),\s*(.*)\)$/).slice(1));
    return parsed.get(c);
  };
  const stimuli = [...job.stimuli], snaps = [], series = [];
  for (let t = 0; t <= job.until; t += job.interval) {
    sim.runUntil(t);
    const g = sim.grid();
    if (stimuli.length && t >= stimuli[0]) {
      stimuli.shift();
      for (let y = 0; y < H; y++) for (let x = 0; x < 3; x++) {
        const cell = parse(g[y * W + x])[1];
        g[y * W + x] = code(`c(7,${cell})`);
        sim.touch(y * W + x);  // the event-driven kernels keep totals per site
      }
    }
    let on = 0, cells = 0, camp = 0, sites = 0;
    for (let y = 0; y < H; y++) for (let x = W / 2 - 4; x < W / 2 + 4; x++) {
      const [n, cell] = parse(g[y * W + x]);
      sites++; camp += +n;
      if (cell !== 'none') { cells++; if (cell === 'on') on++; }
    }
    series.push([t, on / Math.max(1, cells), camp / sites]);
    if ((job.snapshots ?? []).includes(t)) snaps.push({ t, cells: Array.from(g, name) });
  }
  return { series, snapshots: snaps };
}

const kinds = { network, field };
for (const job of jobs) console.log(JSON.stringify(await kinds[job.kind](job)));
