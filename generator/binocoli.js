// UltimateCraft: Guns Expansion - binoculars: crouch to look, use to change the zoom or to mark a target. Values are in BINOCULARS (scripts/config.js)
import { world, system } from "@minecraft/server";
import { BINOCULARS } from "./config.js";

/** @type {{ playSound: Function, isTarget: Function, markLiving: Function, trace: Function, scopeView: Function }} */
let game;
export const setupBinoculars = (tools) => { game = tools; };
export const isBinocular = (id) => !!BINOCULARS[id];
const attempt = (f) => { try { return f(); } catch { return undefined; } };
/** who is looking through a pair: zoom step, seen = what the last look found */
const looking = new Map(); // player id -> { id, step, used, text }
const POINTS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
const stateOf = (p) => { let s = looking.get(p.id); if (!s) looking.set(p.id, s = { id: "", on: false, step: 0, used: -99, text: "" }); return s; };
const write = (p, id, text, on) => attempt(() => p.onScreenDisplay.setActionBar(`ars:${String(BINOCULARS[id].hud).padStart(3, "0")}§f${text}${on ? game.scopeView(BINOCULARS[id].view) : ""}`));
const zoom = (p, id, s) => attempt(() => p.camera.setFov({ fov: BINOCULARS[id].zoom[s.step % BINOCULARS[id].zoom.length], easeOptions: { easeTime: .15 } }));

/** first thing on the line of sight: a living target, or a block */
function sight(p, reach) {
  const head = p.getHeadLocation(), d = p.getViewDirection(), b = attempt(() => p.dimension.getBlockFromRay(head, d, { maxDistance: reach, includeLiquidBlocks: true, includePassableBlocks: false })); let far = Infinity;
  if (b) { const q = b.block.location, f = b.faceLocation; far = Math.hypot(q.x + f.x - head.x, q.y + f.y - head.y, q.z + f.z - head.z); }
  const hit = (attempt(() => p.dimension.getEntitiesFromRay(head, d, { maxDistance: Math.min(reach, far) })) ?? []).filter((h) => game.isTarget(h.entity, p)).sort((x, y) => x.distance - y.distance)[0];
  return hit ? { far: hit.distance, target: hit.entity } : { far, target: undefined };
}
const nameOf = (e) => e.nameTag || (e.typeId === "minecraft:player" ? e.name : e.typeId.split(":")[1].split("_").map((w) => w[0].toUpperCase() + w.slice(1)).join(" "));
/** what the display says */
function reading(p, b) {
  if (b.kind === "compass") { const a = Math.round((p.getRotation().y + 540) % 360) % 360; return `${POINTS[Math.round(a / 45) % 8]} ${a}°`; }
  if (b.kind === "thermal") { const n = game.markLiving(p, b.reach); return n === 1 ? "1 target" : `${n} targets`; }
  const { far, target } = sight(p, b.reach); return far === Infinity ? "---" : `${far.toFixed(far < 20 ? 1 : 0)} m${target ? `\n§e${nameOf(target)}` : ""}`;
}
export function useBinoculars(p, id) {
  const s = stateOf(p), b = BINOCULARS[id], now = system.currentTick; if (now - s.used < 6) return; s.used = now; // some devices send the tap twice
  if (!p.isSneaking) { write(p, id, "\n§7Crouch to look", false); return; }
  if (!b.mark) { s.step++; zoom(p, id, s); game.playSound(p, "arsenale.selettore", .5, 1.2); return; }
  const { target, far } = sight(p, b.reach); if (!target) { game.playSound(p, "arsenale.vuoto", .4, 1.3); return; }
  const near = attempt(() => p.dimension.getPlayers({ location: p.location, maxDistance: 32 })) ?? [p]; for (const q of near) if (q.id !== target.id) { game.trace(q, target, b.mark * 20); if (q.id !== p.id) attempt(() => q.onScreenDisplay.setActionBar(`§e${p.name}§r marked ${nameOf(target)}, ${far.toFixed(0)} m from them`)); }
  attempt(() => p.playSound("arsenale.gran_bip", { volume: .5, pitch: 1.2 }));
}
/** every tick, while a pair is in the hand */
export function lookThrough(p, id, now) {
  const s = stateOf(p), b = BINOCULARS[id]; if (s.id !== id) { s.id = id; s.step = 0; s.on = false; }
  if (p.isSneaking !== s.on) { s.on = p.isSneaking; if (s.on) { zoom(p, id, s); game.playSound(p, "arsenale.selettore", .3, .9); } else attempt(() => p.camera.setFov()); s.text = ""; }
  if (!s.on) { if (now % 20 === 0) write(p, id, "", false); return; }
  if (now % 4) return; const text = reading(p, b); if (text !== s.text || now % 20 === 0) { s.text = text; write(p, id, text, true); }
}
/** another item in the hand */
export function lowerBinoculars(p) { const s = looking.get(p.id); if (!s) return; if (s.on) attempt(() => p.camera.setFov()); looking.delete(p.id); }
world.beforeEvents.playerLeave.subscribe(({ player }) => { looking.delete(player.id); });
