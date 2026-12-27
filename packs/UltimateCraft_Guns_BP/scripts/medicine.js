// UltimateCraft: Guns Expansion - healing items. Times and amounts are in MEDICINE (scripts/config.js)
import { world, system, EquipmentSlot } from "@minecraft/server";
import { MEDICINE } from "./config.js";
import { bar } from "./gear.js";

const NS = "arsenale:";
/** @type {{ playSound: Function, playOnce: Function, isCreative: Function, held: Function }} */
let game;
export const setupMedicine = (tools) => { game = tools; };
const attempt = (f) => { try { return f(); } catch { return undefined; } };

/** treatments under way: player id -> what, since when, until when */
const healing = new Map();
const immune = new Map(); // tick until which the antitoxin keeps poison away
export const isHealing = (p) => healing.has(p.id);

const health = (p) => p.getComponent("minecraft:health");
const missing = (p) => { const h = health(p); return h ? h.effectiveMax - h.currentValue : 0; };
function supply(p, id) {
  const c = p.getComponent("minecraft:inventory")?.container; let n = 0; if (c) for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it?.typeId === NS + id) n += it.amount; } return n;
}
const write = (p, id, text) => attempt(() => bar(p, `ars:${String(MEDICINE[id].hud).padStart(3, "0")}${text}`));
export const showSupply = (p, id, note = "") => write(p, id, `§f${game.isCreative(p) ? "∞" : supply(p, id)}${note}`);

export function useMedicine(p, id) {
  if (healing.has(p.id)) return; const m = MEDICINE[id], now = system.currentTick;
  const useful = missing(p) > 0 || m.rush || m.cure || (m.absorb !== undefined && !p.getEffect("absorption")); // nothing is wasted at full health
  if (!useful) { showSupply(p, id, "\n§7Full health"); return; }
  const ticks = Math.round(m.time * 20), job = { id, m, start: now, end: now + ticks }; healing.set(p.id, job);
  attempt(() => p.startItemCooldown(`${NS}cura`, ticks)); game.playOnce(p, `${id}.uso`, "azione", 0);
  for (const [t, name] of m.sounds) system.runTimeout(() => { if (p.isValid && healing.get(p.id) === job) game.playSound(p, `arsenale.${name}`, .8, .97 + Math.random() * .06); }, Math.max(1, Math.round(t * ticks)));
}
function stop(p) { healing.delete(p.id); attempt(() => p.startItemCooldown(`${NS}cura`, 0)); attempt(() => p.removeEffect("slowness")); }

function finish(p, { id, m }) {
  stop(p);
  if (!game.isCreative(p)) {
    const hand = p.getComponent("minecraft:equippable")?.getEquipmentSlot(EquipmentSlot.Mainhand); if (hand?.typeId !== NS + id) return;
    if (hand.amount > 1) hand.amount -= 1; else hand.setItem(undefined);
  }
  if (m.rush) { for (const k of ["slowness", "weakness", "mining_fatigue"]) attempt(() => p.removeEffect(k)); p.addEffect("speed", m.rush * 20, { amplifier: 1, showParticles: false }); p.addEffect("jump_boost", m.rush * 20, { amplifier: 0, showParticles: false }); }
  if (m.cure) { immune.set(p.id, system.currentTick + m.cure * 20); for (const k of ["poison", "fatal_poison", "wither", "nausea", "blindness", "darkness", "hunger"]) attempt(() => p.removeEffect(k)); }
  if (m.absorb !== undefined) p.addEffect("absorption", m.absorbTime * 20, { amplifier: m.absorb, showParticles: false });
  if (m.regen) p.addEffect("regeneration", m.regen * 20, { amplifier: 0, showParticles: false });
  if (m.heal) { const h = health(p); h.setCurrentValue(Math.min(h.effectiveMax, h.currentValue + m.heal)); }
  attempt(() => p.playSound("random.orb", { volume: .2, pitch: .8 })); if (game.held(p) === id) showSupply(p, id);
}
system.runInterval(() => {
  const now = system.currentTick;
  for (const p of world.getAllPlayers()) {
    const until = immune.get(p.id); if (until !== undefined) { if (now >= until) immune.delete(p.id); else if (now % 5 === 0) attempt(() => { for (const k of ["poison", "fatal_poison"]) if (p.getEffect(k)) p.removeEffect(k); }); }
    const job = healing.get(p.id); if (!job) continue;
    if (game.held(p) !== job.id) { stop(p); continue; } // the new item already has its own animations
    if ((health(p)?.currentValue ?? 0) <= 0) { stop(p); game.playOnce(p, "vuota", "azione"); continue; }
    if (now >= job.end) { attempt(() => finish(p, job)); continue; }
    if ((now - job.start) % 8 === 0) attempt(() => p.addEffect("slowness", 12, { amplifier: 1, showParticles: false })); // hands busy, slower steps
    if ((now - job.start) % 2 === 0) write(p, job.id, `§e${((job.end - now) / 20).toFixed(1)}s`);
  }
});
world.beforeEvents.playerLeave.subscribe(({ player }) => { healing.delete(player.id); immune.delete(player.id); });
