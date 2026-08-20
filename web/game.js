"use strict";

/* ===================== Settings ===================== */

const TILE_SIZE = 24;
const GRID_WIDTH = 28;
const GRID_HEIGHT = 31;
const HUD_HEIGHT = TILE_SIZE * 2;
const CANVAS_WIDTH = GRID_WIDTH * TILE_SIZE;
const CANVAS_HEIGHT = GRID_HEIGHT * TILE_SIZE + HUD_HEIGHT;

const BASE_PACMAN_SPEED = 8.0;
const BASE_GHOST_SPEED = 7.5;
const STARTING_LIVES = 3;
const MAX_LEVEL = 5;
const SCATTER_DURATION = 7.0;
const CHASE_DURATION = 20.0;
const FRIGHTENED_DURATION = 6.0;

const PELLET_SCORE = 10;
const POWER_PELLET_SCORE = 50;
const GHOST_SCORES = [200, 400, 800, 1600];
const FRUIT_SCORES = { 1: 100, 2: 300, 3: 500, 4: 700, 5: 1000, 6: 1000, 7: 2000 };
const EXTRA_LIFE_SCORE = 10000;

const SUPABASE_URL = "https://bkytwvvhbqogepcyztbq.supabase.co";
const SUPABASE_ANON_KEY = "sb_publishable_vSlv2LJ5U1ZDRpQmchoZ3w_HUBb1w-V";
const SCORES_ENDPOINT = `${SUPABASE_URL}/rest/v1/scores`;

/* ===================== Directions ===================== */

const UP = [0, -1];
const DOWN = [0, 1];
const LEFT = [-1, 0];
const RIGHT = [1, 0];
const STOPPED = [0, 0];
const ALL_DIRS = [UP, DOWN, LEFT, RIGHT];

function sameDir(a, b) { return a[0] === b[0] && a[1] === b[1]; }
function opposite(d) {
  if (sameDir(d, UP)) return DOWN;
  if (sameDir(d, DOWN)) return UP;
  if (sameDir(d, LEFT)) return RIGHT;
  if (sameDir(d, RIGHT)) return LEFT;
  return STOPPED;
}
function key(col, row) { return `${col},${row}`; }

/* ===================== Maze layouts ===================== */

const CLASSIC_LAYOUT = [
  "############################",
  "#o........................o#",
  "#.##.##.##.##..##.##.##.##.#",
  "#..........................#",
  "#.##.##.##.##..##.##.##.##.#",
  "#..........................#",
  "#.##.##.##.##..##.##.##.##.#",
  "#..........................#",
  "#.##.##.##.##..##.##.##.##.#",
  "#..........................#",
  "#.##.##.##.##..##.##.##.##.#",
  "#..........................#",
  "#.##.##.##.##..##.##.##.##.#",
  "#..........##--##..........#",
  "T..........#HHHH#..........T",
  "#..........#1H2H#..........#",
  "#.##.##.##.#3H4H#.##.##.##.#",
  "#..........######..........#",
  "#.##.##.##.##..##.##.##.##.#",
  "#..........................#",
  "#.##.##.##.##P.##.##.##.##.#",
  "#..........................#",
  "#.##.##.##.##..##.##.##.##.#",
  "#..........................#",
  "#.##.##.##.##..##.##.##.##.#",
  "#..........................#",
  "#.##.##.##.##..##.##.##.##.#",
  "#o........................o#",
  "############################",
];

const BEACH_LAYOUT = [
  "############################",
  "#o........................o#",
  "#.###.###.###..###.###.###.#",
  "#..........................#",
  "#.###.###.###..###.###.###.#",
  "#..........................#",
  "#.###.###.###..###.###.###.#",
  "#..........................#",
  "#.###.###.###..###.###.###.#",
  "#..........................#",
  "#.###.###.###..###.###.###.#",
  "#..........................#",
  "#.###.###.###--###.###.###.#",
  "T.........#HHHHHH#.........T",
  "#.###.###.#1HHHH2#.###.###.#",
  "#.........#3HHHH4#.........#",
  "#.###.###.########.###.###.#",
  "#..........................#",
  "#.###.###.###..###.###.###.#",
  "#............P.............#",
  "#.###.###.###..###.###.###.#",
  "#..........................#",
  "#.###.###.###..###.###.###.#",
  "#..........................#",
  "#.###.###.###..###.###.###.#",
  "#..........................#",
  "#.###.###.###..###.###.###.#",
  "#o........................o#",
  "############################",
];

const HALLOWEEN_LAYOUT = [
  "############################",
  "#o........................o#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#..........................#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#..........................#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#..........................#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#...#..................#...#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#..........................#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#..........##--##..........#",
  "T..........#HHHH#..........T",
  "#..........#1HH2#..........#",
  "##.#.#.#.#.#3HH4#.#.#.#.#.##",
  "#..........######..........#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#..........................#",
  "##.#.#.#.#.#.P..#.#.#.#.#.##",
  "#..........................#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#..........................#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#..........................#",
  "##.#.#.#.#.#....#.#.#.#.#.##",
  "#o........................o#",
  "############################",
];

const CHRISTMAS_LAYOUT = [
  "############################",
  "#o........................o#",
  "##.##.##.##.#..#.##.##.##.##",
  "#..........................#",
  "##.##.##.##.#..#.##.##.##.##",
  "#..........................#",
  "##.##.##.##.#..#.##.##.##.##",
  "#..........................#",
  "##.##.##.##.#..#.##.##.##.##",
  "#..........................#",
  "##.##.##.##.#..#.##.##.##.##",
  "#...........#--#...........#",
  "T.........#.#HH#.#.........T",
  "#...........#HH#...........#",
  "##.##.##.##.#12#.##.##.##.##",
  "#...........#34#...........#",
  "##.##.##.##.#HH#.##.##.##.##",
  "#...........####...........#",
  "##.##.##.##.#..#.##.##.##.##",
  "#..........................#",
  "##.##.##.##.#P.#.##.##.##.##",
  "#..........................#",
  "##.##.##.##.#..#.##.##.##.##",
  "#..........................#",
  "##.##.##.##.#..#.##.##.##.##",
  "#..........................#",
  "##.##.##.##.#..#.##.##.##.##",
  "#o........................o#",
  "############################",
];

/* ===================== Themes ===================== */

const THEMES = {
  classic: {
    key: "classic", displayName: "Clásico", layout: CLASSIC_LAYOUT,
    palette: {
      background: "#000000", wall: "#2121de", door: "#ff69b4", house: "#282828",
      pellet: "#ffb8ae", power: "#ffb8ae", pacman: "#ffdc00", frightened: "#2121ff",
      fruit: "#ff5050", hud: "#ffffff",
    },
  },
  beach: {
    key: "beach", displayName: "Playa", layout: BEACH_LAYOUT,
    palette: {
      background: "#0a283c", wall: "#f0d278", door: "#ff8c78", house: "#c8aa64",
      pellet: "#ffffff", power: "#fff5c8", pacman: "#ffd200", frightened: "#3c8cdc",
      fruit: "#ff8c3c", hud: "#ffffff",
    },
  },
  halloween: {
    key: "halloween", displayName: "Halloween", layout: HALLOWEEN_LAYOUT,
    palette: {
      background: "#0a050f", wall: "#8c3cc8", door: "#ff8200", house: "#1e1423",
      pellet: "#ff8c00", power: "#ffaa28", pacman: "#ff9600", frightened: "#5a288c",
      fruit: "#963214", hud: "#ff9600",
    },
  },
  christmas: {
    key: "christmas", displayName: "Navidad", layout: CHRISTMAS_LAYOUT,
    palette: {
      background: "#05140f", wall: "#1e823c", door: "#dc1428", house: "#e6e6f0",
      pellet: "#ffffff", power: "#dc1428", pacman: "#ffd200", frightened: "#50a0dc",
      fruit: "#dc1428", hud: "#ffffff",
    },
  },
};

/* ===================== Maze parsing ===================== */

const WALKABLE = new Set(["empty", "pellet", "power", "tunnel", "door", "house"]);

function buildMaze(layout) {
  const height = layout.length;
  const width = layout[0].length;
  const tiles = [];
  const pellets = new Set();
  const powerPellets = new Set();
  const tunnels = new Map();
  const ghostSpawns = {};
  let pacmanSpawn = null;
  let doorPos = null;
  const tunnelRows = {};

  for (let row = 0; row < height; row++) {
    const line = layout[row];
    const rowTiles = [];
    for (let col = 0; col < width; col++) {
      const ch = line[col];
      let tile = "wall";
      if (ch === "#") tile = "wall";
      else if (ch === ".") { tile = "pellet"; pellets.add(key(col, row)); }
      else if (ch === "o") { tile = "power"; powerPellets.add(key(col, row)); }
      else if (ch === "T") { tile = "tunnel"; (tunnelRows[row] ||= []).push(col); }
      else if (ch === "-") { tile = "door"; doorPos = [col, row]; }
      else if (ch === "H") { tile = "house"; }
      else if (ch === "P") { tile = "empty"; pacmanSpawn = [col, row]; }
      else if (ch === "1" || ch === "2" || ch === "3" || ch === "4") {
        tile = "house"; ghostSpawns[ch] = [col, row];
      } else tile = "empty";
      rowTiles.push(tile);
    }
    tiles.push(rowTiles);
  }

  for (const rowStr of Object.keys(tunnelRows)) {
    const row = Number(rowStr);
    const cols = tunnelRows[rowStr].sort((a, b) => a - b);
    if (cols.length === 2) {
      tunnels.set(key(cols[0], row), [cols[1], row]);
      tunnels.set(key(cols[1], row), [cols[0], row]);
    }
  }

  return { height, width, tiles, pellets, powerPellets, tunnels, ghostSpawns, pacmanSpawn, doorPos, layout };
}

function tileAt(maze, col, row) {
  if (row < 0 || row >= maze.height || col < 0 || col >= maze.width) return "wall";
  return maze.tiles[row][col];
}
function isWalkable(maze, col, row, allowHouse = true) {
  const t = tileAt(maze, col, row);
  if (t === "house" && !allowHouse) return false;
  return WALKABLE.has(t);
}
function resetPellets(maze) {
  maze.pellets = new Set();
  maze.powerPellets = new Set();
  for (let row = 0; row < maze.height; row++) {
    const line = maze.layout[row];
    for (let col = 0; col < maze.width; col++) {
      const ch = line[col];
      if (ch === ".") maze.pellets.add(key(col, row));
      else if (ch === "o") maze.powerPellets.add(key(col, row));
    }
  }
}
function eatPellet(maze, col, row) {
  const k = key(col, row);
  if (maze.pellets.has(k)) { maze.pellets.delete(k); return "pellet"; }
  if (maze.powerPellets.has(k)) { maze.powerPellets.delete(k); return "power_pellet"; }
  return null;
}
function remainingPellets(maze) { return maze.pellets.size + maze.powerPellets.size; }

/* ===================== Pathfinding ===================== */

function chooseDirection(col, row, validDirs, targetCol, targetRow) {
  let best = null, bestDist = Infinity;
  for (const d of validDirs) {
    const nc = col + d[0], nr = row + d[1];
    const dist = (nc - targetCol) ** 2 + (nr - targetRow) ** 2;
    if (dist < bestDist) { bestDist = dist; best = d; }
  }
  return best;
}

/* ===================== Entities ===================== */

class Entity {
  constructor(maze, spawn, speed) {
    this.maze = maze;
    this.col = spawn[0];
    this.row = spawn[1];
    this.progress = 0;
    this.dir = STOPPED;
    this.nextDir = STOPPED;
    this.speed = speed;
  }

  canMove(dir, allowHouse = true) {
    if (sameDir(dir, STOPPED)) return false;
    return isWalkable(this.maze, this.col + dir[0], this.row + dir[1], allowHouse);
  }

  arriveAtNextTile(allowHouse) {
    this.col += this.dir[0];
    this.row += this.dir[1];
    const k = key(this.col, this.row);
    if (this.maze.tunnels.has(k)) {
      const [tc, tr] = this.maze.tunnels.get(k);
      this.col = tc; this.row = tr;
    }
    if (!sameDir(this.nextDir, STOPPED) && this.canMove(this.nextDir, allowHouse)) {
      this.dir = this.nextDir;
    } else if (!this.canMove(this.dir, allowHouse)) {
      this.dir = STOPPED;
    }
  }

  updateMovement(dt, allowHouse = true) {
    if (sameDir(this.dir, STOPPED)) {
      if (!sameDir(this.nextDir, STOPPED) && this.canMove(this.nextDir, allowHouse)) {
        this.dir = this.nextDir;
      } else {
        return;
      }
    }
    this.progress += this.speed * dt;
    while (this.progress >= 1) {
      const overflow = this.progress - 1;
      this.arriveAtNextTile(allowHouse);
      if (sameDir(this.dir, STOPPED)) { this.progress = 0; break; }
      this.progress = overflow;
    }
  }

  pixelPos(tileSize, yOffset = 0) {
    const x = (this.col + this.dir[0] * this.progress) * tileSize + tileSize / 2;
    const y = (this.row + this.dir[1] * this.progress) * tileSize + tileSize / 2 + yOffset;
    return [x, y];
  }
}

class PacMan extends Entity {
  constructor(maze, spawn, speed) {
    super(maze, spawn, speed);
    this.facing = RIGHT;
    this.mouthOpen = true;
    this.mouthTimer = 0;
  }
  handleInput(pressed) {
    if (pressed.has("ArrowUp") || pressed.has("w") || pressed.has("W")) this.nextDir = UP;
    else if (pressed.has("ArrowDown") || pressed.has("s") || pressed.has("S")) this.nextDir = DOWN;
    else if (pressed.has("ArrowLeft") || pressed.has("a") || pressed.has("A")) this.nextDir = LEFT;
    else if (pressed.has("ArrowRight") || pressed.has("d") || pressed.has("D")) this.nextDir = RIGHT;
  }
  update(dt) {
    this.updateMovement(dt, false);
    if (!sameDir(this.dir, STOPPED)) this.facing = this.dir;
    this.mouthTimer += dt;
    if (this.mouthTimer >= 0.1) { this.mouthTimer = 0; this.mouthOpen = !this.mouthOpen; }
  }
  reset(spawn) {
    this.col = spawn[0]; this.row = spawn[1]; this.progress = 0;
    this.dir = STOPPED; this.nextDir = STOPPED; this.facing = RIGHT;
  }
}

class Ghost extends Entity {
  constructor(maze, spawn, speed, scatterTarget, houseTarget, name, color) {
    super(maze, spawn, speed);
    this.mode = "scatter";
    this.baseSpeed = speed;
    this.scatterTarget = scatterTarget;
    this.houseTarget = houseTarget;
    this.name = name;
    this.color = color;
    this.dir = UP;
  }
  setMode(mode) {
    if ((mode === "scatter" || mode === "chase") && (this.mode === "scatter" || this.mode === "chase")) {
      this.dir = opposite(this.dir);
    }
    this.mode = mode;
    if (mode === "frightened") this.speed = this.baseSpeed * 0.5;
    else if (mode === "eaten") this.speed = this.baseSpeed * 2.0;
    else this.speed = this.baseSpeed;
  }
  validDirections() {
    const options = [];
    const rev = opposite(this.dir);
    for (const d of ALL_DIRS) {
      if (sameDir(d, rev)) continue;
      if (this.canMove(d, true)) options.push(d);
    }
    if (options.length === 0 && this.canMove(rev, true)) options.push(rev);
    return options;
  }
  getChaseTarget(_pacman, _blinky) { return [this.col, this.row]; }
  decideNextDirection(pacman, blinky) {
    const valid = this.validDirections();
    if (valid.length === 0) return;
    if (this.mode === "frightened") {
      this.nextDir = valid[Math.floor(Math.random() * valid.length)];
      return;
    }
    let target;
    if (this.mode === "scatter") target = this.scatterTarget;
    else if (this.mode === "eaten") target = this.houseTarget;
    else target = this.getChaseTarget(pacman, blinky);
    this.nextDir = chooseDirection(this.col, this.row, valid, target[0], target[1]);
  }
  update(dt, pacman, blinky) {
    this.decideNextDirection(pacman, blinky);
    this.updateMovement(dt, true);
    if (this.mode === "eaten" && this.col === this.houseTarget[0] && this.row === this.houseTarget[1]) {
      this.setMode("scatter");
    }
  }
}

class Blinky extends Ghost {
  getChaseTarget(pacman) { return [pacman.col, pacman.row]; }
}
class Pinky extends Ghost {
  getChaseTarget(pacman) {
    return [pacman.col + pacman.facing[0] * 4, pacman.row + pacman.facing[1] * 4];
  }
}
class Inky extends Ghost {
  getChaseTarget(pacman, blinky) {
    const pivotCol = pacman.col + pacman.facing[0] * 2;
    const pivotRow = pacman.row + pacman.facing[1] * 2;
    if (!blinky) return [pivotCol, pivotRow];
    const vCol = pivotCol - blinky.col;
    const vRow = pivotRow - blinky.row;
    return [blinky.col + vCol * 2, blinky.row + vRow * 2];
  }
}
class Clyde extends Ghost {
  getChaseTarget(pacman) {
    const distSq = (this.col - pacman.col) ** 2 + (this.row - pacman.row) ** 2;
    if (distSq > 64) return [pacman.col, pacman.row];
    return this.scatterTarget;
  }
}

/* ===================== Level curve ===================== */

function pacmanSpeedForLevel(level) {
  return Math.min(BASE_PACMAN_SPEED + (level - 1) * 0.4, BASE_PACMAN_SPEED * 1.5);
}
function ghostSpeedForLevel(level) {
  return Math.min(BASE_GHOST_SPEED + (level - 1) * 0.35, BASE_GHOST_SPEED * 1.45);
}
function frightenedDurationForLevel(level) {
  return Math.max(FRIGHTENED_DURATION - (level - 1) * 0.8, 1.5);
}
function fruitScoreForLevel(level) {
  return FRUIT_SCORES[level] ?? FRUIT_SCORES[7];
}

/* ===================== Leaderboard (Supabase) ===================== */

async function submitScore(name, score, themeKey, level) {
  try {
    const res = await fetch(SCORES_ENDPOINT, {
      method: "POST",
      headers: {
        apikey: SUPABASE_ANON_KEY,
        Authorization: `Bearer ${SUPABASE_ANON_KEY}`,
        "Content-Type": "application/json",
        Prefer: "return=minimal",
      },
      body: JSON.stringify({
        player_name: (name || "Jugador").trim().slice(0, 20) || "Jugador",
        score: Math.round(score),
        theme: themeKey,
        level: Math.round(level),
      }),
    });
    return res.ok;
  } catch (e) {
    return false;
  }
}

async function fetchTopScores(limit = 10) {
  try {
    const url = `${SCORES_ENDPOINT}?select=player_name,score,theme,level,created_at&order=score.desc&limit=${limit}`;
    const res = await fetch(url, {
      headers: { apikey: SUPABASE_ANON_KEY, Authorization: `Bearer ${SUPABASE_ANON_KEY}` },
    });
    if (!res.ok) return null;
    const data = await res.json();
    return data.map((row) => ({ name: row.player_name, score: row.score, theme: row.theme, level: row.level }));
  } catch (e) {
    return null;
  }
}

function loadLastUsername() {
  try { return localStorage.getItem("pacman_last_username") || ""; } catch (e) { return ""; }
}
function saveLastUsername(name) {
  try { localStorage.setItem("pacman_last_username", name); } catch (e) { /* ignore */ }
}

/* ===================== Audio (Web Audio synthesized SFX) ===================== */

const SoundManager = (() => {
  let ctx = null;
  function ensureCtx() {
    if (!ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC) ctx = new AC();
    }
    return ctx;
  }
  function tone(freq, duration, delay = 0, volume = 0.15, type = "sine") {
    const c = ensureCtx();
    if (!c) return;
    const osc = c.createOscillator();
    const gain = c.createGain();
    osc.type = type;
    osc.frequency.value = freq;
    const start = c.currentTime + delay;
    gain.gain.setValueAtTime(0.0001, start);
    gain.gain.exponentialRampToValueAtTime(volume, start + 0.01);
    gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);
    osc.connect(gain).connect(c.destination);
    osc.start(start);
    osc.stop(start + duration + 0.02);
  }
  function sweep(f0, f1, duration, delay = 0, volume = 0.15) {
    const c = ensureCtx();
    if (!c) return;
    const osc = c.createOscillator();
    const gain = c.createGain();
    osc.type = "sine";
    const start = c.currentTime + delay;
    osc.frequency.setValueAtTime(f0, start);
    osc.frequency.linearRampToValueAtTime(f1, start + duration);
    gain.gain.setValueAtTime(0.0001, start);
    gain.gain.exponentialRampToValueAtTime(volume, start + 0.01);
    gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);
    osc.connect(gain).connect(c.destination);
    osc.start(start);
    osc.stop(start + duration + 0.02);
  }
  return {
    unlock() { ensureCtx(); if (ctx && ctx.state === "suspended") ctx.resume(); },
    pellet() { tone(880, 0.05, 0, 0.12); },
    powerPellet() { tone(440, 0.08, 0, 0.15); tone(660, 0.08, 0.08, 0.15); },
    ghostEaten() { sweep(300, 1200, 0.25, 0, 0.15); },
    death() { sweep(700, 100, 0.7, 0, 0.18); },
    extraLife() {
      [523, 659, 784, 1046].forEach((f, i) => tone(f, 0.12, i * 0.12, 0.15));
    },
  };
})();

/* ===================== Rendering helpers ===================== */

function drawMaze(ctx, maze, palette) {
  for (let row = 0; row < maze.height; row++) {
    for (let col = 0; col < maze.width; col++) {
      const t = maze.tiles[row][col];
      const x = col * TILE_SIZE, y = row * TILE_SIZE + HUD_HEIGHT;
      if (t === "wall") { ctx.fillStyle = palette.wall; ctx.fillRect(x, y, TILE_SIZE, TILE_SIZE); }
      else if (t === "door") { ctx.fillStyle = palette.door; ctx.fillRect(x, y, TILE_SIZE, TILE_SIZE); }
      else if (t === "house") { ctx.fillStyle = palette.house; ctx.fillRect(x, y, TILE_SIZE, TILE_SIZE); }
    }
  }
  ctx.fillStyle = palette.pellet;
  for (const k of maze.pellets) {
    const [col, row] = k.split(",").map(Number);
    const cx = col * TILE_SIZE + TILE_SIZE / 2, cy = row * TILE_SIZE + TILE_SIZE / 2 + HUD_HEIGHT;
    ctx.beginPath(); ctx.arc(cx, cy, 2, 0, Math.PI * 2); ctx.fill();
  }
  ctx.fillStyle = palette.power;
  for (const k of maze.powerPellets) {
    const [col, row] = k.split(",").map(Number);
    const cx = col * TILE_SIZE + TILE_SIZE / 2, cy = row * TILE_SIZE + TILE_SIZE / 2 + HUD_HEIGHT;
    ctx.beginPath(); ctx.arc(cx, cy, 6, 0, Math.PI * 2); ctx.fill();
  }
}

function drawPacman(ctx, pacman, palette) {
  const [x, y] = pacman.pixelPos(TILE_SIZE, HUD_HEIGHT);
  const radius = TILE_SIZE * 0.45;
  ctx.fillStyle = palette.pacman;
  ctx.beginPath(); ctx.arc(x, y, radius, 0, Math.PI * 2); ctx.fill();

  if (!pacman.mouthOpen) return;
  const facingAngles = new Map([
    [key(1, 0), 0], [key(0, 1), 90], [key(-1, 0), 180], [key(0, -1), 270],
  ]);
  const baseAngle = facingAngles.get(key(pacman.facing[0], pacman.facing[1])) ?? 0;
  const half = 28;
  ctx.fillStyle = palette.background;
  ctx.beginPath();
  ctx.moveTo(x, y);
  for (let a = -half; a <= half; a += 10) {
    const rad = ((baseAngle + a) * Math.PI) / 180;
    ctx.lineTo(x + radius * Math.cos(rad), y + radius * Math.sin(rad));
  }
  ctx.closePath();
  ctx.fill();
}

function drawGhosts(ctx, ghosts, palette, frightenedTimer) {
  const radius = TILE_SIZE * 0.45;
  for (const g of ghosts) {
    const [x, y] = g.pixelPos(TILE_SIZE, HUD_HEIGHT);
    let color = g.color;
    if (g.mode === "frightened") {
      const endingSoon = frightenedTimer <= 2.0;
      const blinking = endingSoon && Math.floor(frightenedTimer * 5) % 2 === 0;
      color = blinking ? "#ffffff" : palette.frightened;
    }
    ctx.fillStyle = color;
    ctx.beginPath(); ctx.arc(x, y, radius, 0, Math.PI * 2); ctx.fill();
  }
}

function drawFruit(ctx, fruit, palette) {
  if (!fruit) return;
  const x = fruit.col * TILE_SIZE + TILE_SIZE / 2, y = fruit.row * TILE_SIZE + TILE_SIZE / 2 + HUD_HEIGHT;
  ctx.fillStyle = palette.fruit;
  ctx.beginPath(); ctx.arc(x, y, TILE_SIZE * 0.4, 0, Math.PI * 2); ctx.fill();
}

function drawHud(ctx, score, lives, level, color) {
  ctx.fillStyle = color;
  ctx.font = "bold 18px Arial";
  ctx.textBaseline = "middle";
  ctx.textAlign = "left";
  ctx.fillText(`Puntaje: ${score}`, 10, HUD_HEIGHT / 2);
  ctx.textAlign = "center";
  ctx.fillText(`Nivel: ${level}`, CANVAS_WIDTH / 2, HUD_HEIGHT / 2);
  ctx.textAlign = "right";
  ctx.fillText(`Vidas: ${lives}`, CANVAS_WIDTH - 10, HUD_HEIGHT / 2);
}

function drawOverlayText(ctx, text) {
  ctx.font = "bold 30px Arial";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  const w = ctx.measureText(text).width + 50;
  const cx = CANVAS_WIDTH / 2, cy = CANVAS_HEIGHT / 2;
  ctx.fillStyle = "rgba(0,0,0,0.7)";
  ctx.fillRect(cx - w / 2, cy - 34, w, 68);
  ctx.fillStyle = "#ffffff";
  ctx.fillText(text, cx, cy);
}

/* ===================== Game controller ===================== */

class GameSession {
  constructor() {
    this.theme = null;
    this.maze = null;
    this.pacman = null;
    this.ghosts = [];
    this.blinky = null;
    this.score = 0;
    this.lives = STARTING_LIVES;
    this.level = 1;
    this.modeTimer = 0;
    this.scattering = true;
    this.frightenedTimer = 0;
    this.ghostEatChain = 0;
    this.fruit = null;
    this.fruitSpawnedThisLevel = false;
    this.initialPelletCount = 1;
    this.paused = false;
    this.levelMessageTimer = 0;
    this.onGameOver = null;
    this.onVictory = null;
  }

  start(themeKey) {
    this.theme = THEMES[themeKey] || THEMES.classic;
    this.maze = buildMaze(this.theme.layout);
    this.score = 0;
    this.lives = STARTING_LIVES;
    this.level = 1;
    this.startLevel();
  }

  startLevel() {
    resetPellets(this.maze);
    this.initialPelletCount = Math.max(remainingPellets(this.maze), 1);
    this.modeTimer = 0;
    this.scattering = true;
    this.frightenedTimer = 0;
    this.ghostEatChain = 0;
    this.fruit = null;
    this.fruitSpawnedThisLevel = false;
    this.paused = false;
    this.levelMessageTimer = 1.5;
    this.spawnPacman();
    this.spawnGhosts();
  }

  spawnPacman() {
    this.pacman = new PacMan(this.maze, this.maze.pacmanSpawn, pacmanSpeedForLevel(this.level));
  }

  spawnGhosts() {
    const houseTarget = this.maze.doorPos || this.maze.ghostSpawns["1"];
    const w = this.maze.width, h = this.maze.height;
    const corners = {
      topLeft: [1, 1], topRight: [w - 2, 1], bottomLeft: [1, h - 2], bottomRight: [w - 2, h - 2],
    };
    const speed = ghostSpeedForLevel(this.level);
    this.blinky = new Blinky(this.maze, this.maze.ghostSpawns["1"], speed, corners.topRight, houseTarget, "blinky", "#ff0000");
    const pinky = new Pinky(this.maze, this.maze.ghostSpawns["2"], speed, corners.topLeft, houseTarget, "pinky", "#ffb8ff");
    const inky = new Inky(this.maze, this.maze.ghostSpawns["3"], speed, corners.bottomRight, houseTarget, "inky", "#00ffff");
    const clyde = new Clyde(this.maze, this.maze.ghostSpawns["4"], speed, corners.bottomLeft, houseTarget, "clyde", "#ffb852");
    this.ghosts = [this.blinky, pinky, inky, clyde];
  }

  togglePause() { this.paused = !this.paused; }

  update(dt, pressedKeys) {
    if (this.paused) return;
    if (this.levelMessageTimer > 0) { this.levelMessageTimer -= dt; return; }

    this.pacman.handleInput(pressedKeys);
    this.pacman.update(dt);

    this.updateModeTimer(dt);
    for (const ghost of this.ghosts) ghost.update(dt, this.pacman, this.blinky);

    this.handlePellets();
    this.handleFruit(dt);
    this.handleGhostCollisions();

    if (remainingPellets(this.maze) === 0) this.advanceLevel();
  }

  updateModeTimer(dt) {
    if (this.frightenedTimer > 0) {
      this.frightenedTimer -= dt;
      if (this.frightenedTimer <= 0) {
        for (const g of this.ghosts) if (g.mode === "frightened") g.setMode(this.scattering ? "scatter" : "chase");
      }
      return;
    }
    this.modeTimer += dt;
    const duration = this.scattering ? SCATTER_DURATION : CHASE_DURATION;
    if (this.modeTimer >= duration) {
      this.modeTimer = 0;
      this.scattering = !this.scattering;
      const newMode = this.scattering ? "scatter" : "chase";
      for (const g of this.ghosts) if (g.mode === "scatter" || g.mode === "chase") g.setMode(newMode);
    }
  }

  addScore(amount) {
    const had = Math.floor(this.score / EXTRA_LIFE_SCORE);
    this.score += amount;
    const has = Math.floor(this.score / EXTRA_LIFE_SCORE);
    if (has > had) { this.lives += 1; SoundManager.extraLife(); }
  }

  handlePellets() {
    const result = eatPellet(this.maze, this.pacman.col, this.pacman.row);
    if (result === "pellet") { this.addScore(PELLET_SCORE); SoundManager.pellet(); }
    else if (result === "power_pellet") {
      this.addScore(POWER_PELLET_SCORE);
      SoundManager.powerPellet();
      this.frightenedTimer = frightenedDurationForLevel(this.level);
      this.ghostEatChain = 0;
      for (const g of this.ghosts) if (g.mode !== "eaten") g.setMode("frightened");
    }
    const eatenRatio = 1 - remainingPellets(this.maze) / this.initialPelletCount;
    if (!this.fruitSpawnedThisLevel && eatenRatio >= 0.5) {
      this.fruitSpawnedThisLevel = true;
      const tile = this.maze.doorPos || this.maze.pacmanSpawn;
      this.fruit = { col: tile[0], row: tile[1], score: fruitScoreForLevel(this.level), lifetime: 10 };
    }
  }

  handleFruit(dt) {
    if (!this.fruit) return;
    this.fruit.lifetime -= dt;
    if (this.fruit.lifetime <= 0) { this.fruit = null; return; }
    if (this.pacman.col === this.fruit.col && this.pacman.row === this.fruit.row) {
      this.addScore(this.fruit.score);
      this.fruit = null;
    }
  }

  handleGhostCollisions() {
    for (const ghost of this.ghosts) {
      if (ghost.col !== this.pacman.col || ghost.row !== this.pacman.row) continue;
      if (ghost.mode === "frightened") {
        this.addScore(GHOST_SCORES[Math.min(this.ghostEatChain, GHOST_SCORES.length - 1)]);
        this.ghostEatChain += 1;
        ghost.setMode("eaten");
        SoundManager.ghostEaten();
      } else if (ghost.mode === "eaten") {
        continue;
      } else {
        this.pacmanDie();
        return;
      }
    }
  }

  pacmanDie() {
    SoundManager.death();
    this.lives -= 1;
    if (this.lives <= 0) {
      if (this.onGameOver) this.onGameOver();
      return;
    }
    this.pacman.reset(this.maze.pacmanSpawn);
    this.spawnGhosts();
  }

  advanceLevel() {
    this.level += 1;
    if (this.level > MAX_LEVEL) {
      if (this.onVictory) this.onVictory();
      return;
    }
    this.startLevel();
  }

  draw(ctx) {
    const palette = this.theme.palette;
    ctx.fillStyle = palette.background;
    ctx.fillRect(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT);
    drawMaze(ctx, this.maze, palette);
    drawFruit(ctx, this.fruit, palette);
    drawGhosts(ctx, this.ghosts, palette, this.frightenedTimer);
    drawPacman(ctx, this.pacman, palette);
    drawHud(ctx, this.score, this.lives, this.level, palette.hud);

    if (this.levelMessageTimer > 0) drawOverlayText(ctx, `NIVEL ${this.level}`);
    else if (this.paused) drawOverlayText(ctx, "PAUSA");
  }
}

/* ===================== UI State Machine ===================== */

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const pressedKeys = new Set();

const THEME_LIST = Object.values(THEMES);

const app = {
  state: "main_menu",
  session: new GameSession(),
  mainMenu: { options: ["Jugar", "Ranking"], selected: 0 },
  themeSelect: { selected: 0 },
  nameEntry: { text: loadLastUsername() },
  gameOver: { score: 0, playerName: "", themeKey: "classic", level: 1, status: "idle" },
  victory: { score: 0, playerName: "", themeKey: "classic", level: 1, status: "idle" },
  ranking: { status: "loading", scores: [] },
  playerName: "",
};

function switchState(name) { app.state = name; }

function enterGameOver(score, playerName, themeKey, level) {
  app.gameOver = { score, playerName, themeKey, level, status: "saving" };
  switchState("game_over");
  submitScore(playerName, score, themeKey, level).then((ok) => {
    app.gameOver.status = ok ? "saved" : "failed";
  });
}
function enterVictory(score, playerName, themeKey, level) {
  app.victory = { score, playerName, themeKey, level, status: "saving" };
  switchState("victory");
  submitScore(playerName, score, themeKey, level).then((ok) => {
    app.victory.status = ok ? "saved" : "failed";
  });
}
function enterRanking() {
  app.ranking = { status: "loading", scores: [] };
  switchState("ranking");
  fetchTopScores(10).then((result) => {
    if (result === null) app.ranking = { status: "offline", scores: [] };
    else app.ranking = { status: result.length ? "loaded" : "empty", scores: result };
  });
}

/* ---- input ---- */

window.addEventListener("keydown", (e) => {
  if (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", " "].includes(e.key)) e.preventDefault();
  pressedKeys.add(e.key);
  SoundManager.unlock();
  handleKeyDown(e.key);
});
window.addEventListener("keyup", (e) => pressedKeys.delete(e.key));
canvas.addEventListener("click", () => canvas.focus());

function handleKeyDown(k) {
  if (app.state === "main_menu") {
    const m = app.mainMenu;
    if (k === "ArrowUp" || k === "w" || k === "W") m.selected = (m.selected - 1 + m.options.length) % m.options.length;
    else if (k === "ArrowDown" || k === "s" || k === "S") m.selected = (m.selected + 1) % m.options.length;
    else if (k === "Enter" || k === " ") {
      const choice = m.options[m.selected];
      if (choice === "Jugar") { app.nameEntry.text = app.playerName || loadLastUsername(); switchState("name_entry"); }
      else if (choice === "Ranking") enterRanking();
    }
  } else if (app.state === "name_entry") {
    const n = app.nameEntry;
    if (k === "Enter") {
      const name = (n.text || "").trim() || "Jugador";
      app.playerName = name;
      saveLastUsername(name);
      switchState("theme_select");
    } else if (k === "Escape") switchState("main_menu");
    else if (k === "Backspace") n.text = n.text.slice(0, -1);
    else if (k.length === 1 && n.text.length < 12) n.text += k;
  } else if (app.state === "theme_select") {
    const t = app.themeSelect;
    if (k === "ArrowUp" || k === "w" || k === "W" || k === "ArrowLeft" || k === "a" || k === "A")
      t.selected = (t.selected - 1 + THEME_LIST.length) % THEME_LIST.length;
    else if (k === "ArrowDown" || k === "s" || k === "S" || k === "ArrowRight" || k === "d" || k === "D")
      t.selected = (t.selected + 1) % THEME_LIST.length;
    else if (k === "Enter" || k === " ") {
      const theme = THEME_LIST[t.selected];
      app.session = new GameSession();
      app.session.onGameOver = () => enterGameOver(app.session.score, app.playerName, theme.key, app.session.level);
      app.session.onVictory = () => enterVictory(app.session.score, app.playerName, theme.key, app.session.level);
      app.session.start(theme.key);
      switchState("gameplay");
    } else if (k === "Escape") switchState("main_menu");
  } else if (app.state === "gameplay") {
    if (k === "Escape") switchState("main_menu");
    else if (k === "p" || k === "P") app.session.togglePause();
  } else if (app.state === "game_over") {
    if (k === "r" || k === "R") enterRanking();
    else switchState("main_menu");
  } else if (app.state === "victory") {
    if (k === "r" || k === "R") enterRanking();
    else switchState("main_menu");
  } else if (app.state === "ranking") {
    switchState("main_menu");
  }
}

/* ---- drawing for menu-like states ---- */

function clear(bg = "#000000") { ctx.fillStyle = bg; ctx.fillRect(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT); }
function centerText(text, y, size, color, font = "Arial") {
  ctx.fillStyle = color;
  ctx.font = `${size}px ${font}`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText(text, CANVAS_WIDTH / 2, y);
}

function drawMainMenu() {
  clear();
  centerText("PAC-MAN", CANVAS_HEIGHT / 3, 56, "#ffdc00", "Arial Black, Arial");
  app.mainMenu.options.forEach((opt, i) => {
    centerText(opt, CANVAS_HEIGHT / 2 + i * 50, 32, i === app.mainMenu.selected ? "#ffffff" : "#787878");
  });
}

function drawNameEntry() {
  clear();
  centerText("Ingresa tu nombre", CANVAS_HEIGHT / 3, 40, "#ffdc00");
  const boxW = 340, boxH = 56;
  const bx = CANVAS_WIDTH / 2 - boxW / 2, by = CANVAS_HEIGHT / 2 - boxH / 2;
  ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 2;
  ctx.strokeRect(bx, by, boxW, boxH);
  const cursor = Math.floor(performance.now() / 500) % 2 === 0 ? "_" : "";
  ctx.fillStyle = "#ffffff"; ctx.font = "28px Arial"; ctx.textAlign = "left"; ctx.textBaseline = "middle";
  ctx.fillText(app.nameEntry.text + cursor, bx + 14, by + boxH / 2);
  centerText("Enter para continuar - Esc para volver", by + boxH + 40, 20, "#969696");
}

function drawThemeSelect() {
  clear();
  centerText("Elige un tema", CANVAS_HEIGHT / 4, 44, "#ffdc00");
  THEME_LIST.forEach((theme, i) => {
    centerText(theme.displayName, CANVAS_HEIGHT / 2 + i * 50, 30, i === app.themeSelect.selected ? "#ffffff" : "#787878");
  });
}

const THEME_NAMES_ES = { classic: "Clasico", beach: "Playa", halloween: "Halloween", christmas: "Navidad" };
const MEDAL_COLORS = ["#ffd700", "#c8c8c8", "#cd7f32"];

function drawRanking() {
  clear();
  centerText("Ranking Global", 60, 36, "#ffdc00");
  if (app.ranking.status === "loading") centerText("Cargando ranking...", CANVAS_HEIGHT / 2, 24, "#c8c8c8");
  else if (app.ranking.status === "offline") centerText("Sin conexion a internet", CANVAS_HEIGHT / 2, 24, "#dc6464");
  else if (app.ranking.status === "empty") centerText("Aun no hay puntajes guardados", CANVAS_HEIGHT / 2, 24, "#c8c8c8");
  else {
    ctx.textAlign = "left"; ctx.font = "22px monospace"; ctx.textBaseline = "middle";
    app.ranking.scores.forEach((entry, i) => {
      ctx.fillStyle = i < 3 ? MEDAL_COLORS[i] : "#ffffff";
      const theme = THEME_NAMES_ES[entry.theme] || entry.theme;
      const line = `${String(i + 1).padStart(2)}. ${entry.name.padEnd(12)} ${String(entry.score).padStart(6)}  ${theme}`;
      ctx.fillText(line, 60, 130 + i * 34);
    });
  }
  centerText("Presiona cualquier tecla para volver al menu", CANVAS_HEIGHT - 30, 18, "#969696");
}

function drawEndScreen(title, titleColor, data) {
  clear();
  centerText(title, CANVAS_HEIGHT / 2 - 40, 48, titleColor);
  centerText(`Puntaje final: ${data.score}`, CANVAS_HEIGHT / 2 + 20, 26, "#ffffff");
  const statusText = {
    saving: "Guardando puntaje en el ranking global...",
    saved: "Puntaje guardado en el ranking global",
    failed: "No se pudo guardar (sin conexion a internet)",
  }[data.status];
  const statusColor = { saving: "#c8c864", saved: "#64dc64", failed: "#dc6464" }[data.status];
  centerText(statusText, CANVAS_HEIGHT / 2 + 55, 18, statusColor);
  centerText("R: ver ranking - Otra tecla: volver al menu", CANVAS_HEIGHT / 2 + 100, 22, "#969696");
}

/* ===================== Main loop ===================== */

let lastTime = performance.now();

function frame(now) {
  let dt = (now - lastTime) / 1000;
  lastTime = now;
  dt = Math.min(dt, 0.05);

  if (app.state === "gameplay") {
    app.session.update(dt, pressedKeys);
    app.session.draw(ctx);
  } else if (app.state === "main_menu") drawMainMenu();
  else if (app.state === "name_entry") drawNameEntry();
  else if (app.state === "theme_select") drawThemeSelect();
  else if (app.state === "ranking") drawRanking();
  else if (app.state === "game_over") drawEndScreen("GAME OVER", "#ff2828", app.gameOver);
  else if (app.state === "victory") drawEndScreen("VICTORIA!", "#ffdc00", app.victory);

  requestAnimationFrame(frame);
}

requestAnimationFrame(frame);
canvas.focus();
