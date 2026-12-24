// UltimateCraft: Guns Expansion - weapon attachments. A modified gun is its own item, "arsenale:<gun>_m<4 digits>":
// one digit per slot (optic, muzzle, rail, magazine), 0 = empty, otherwise the index of the attachment in config.js
import { GUNS, MODS } from "./config.js";

const NS = "arsenale:";
export const SLOTS = ["Optic", "Muzzle", "Rail", "Magazine"];
const PLAIN = "0000";

/** @returns {{ id: string, code: string }} the gun behind an item; code is "0000" for anything else */
export function parse(typeId) {
  if (!typeId?.startsWith(NS)) return { id: "", code: PLAIN };
  const name = typeId.slice(NS.length), cut = name.length - 6;
  if (cut > 0 && name.startsWith("_m", cut) && GUNS[name.slice(0, cut)]) return { id: name.slice(0, cut), code: name.slice(cut + 2) };
  return { id: name, code: PLAIN };
}
export const itemOf = (id, code) => NS + id + (code === PLAIN ? "" : `_m${code}`);
export const fits = (id, mod) => GUNS[id]?.mods.includes(mod);
export const hasSlot = (id, slot) => GUNS[id].mods.some((k) => MODS[k].slot === slot);
export const mounted = (id, code) => [0, 1, 2, 3].map((slot) => code[slot] === "0" ? "" : GUNS[id].mods.find((k) => MODS[k].slot === slot && String(MODS[k].index) === code[slot]) ?? "");
export const withMod = (code, slot, index) => code.slice(0, slot) + index + code.slice(slot + 1);

const cache = new Map();
/** the values of a gun with its attachments */
export function statsOf(id, code) {
  const key = id + code; let g = cache.get(key); if (g) return g;
  const base = GUNS[id]; g = { ...base, id, aimSpread: 1, hipSpread: 1 };
  for (const k of mounted(id, code)) {
    const m = MODS[k]; if (!m) continue;
    for (const v of ["damage", "spread", "recoil", "range"]) if (m[v]) g[v] *= m[v];
    for (const v of ["aimSpread", "hipSpread"]) if (m[v]) g[v] *= m[v];
    if (m.magazine) g.magazine = Math.round(g.magazine * m.magazine);
    if (m.pellets) g.pellets = Math.round(g.pellets * m.pellets);
    if (m.blast && g.blast) g.blast = { ...g.blast, radius: g.blast.radius * m.blast };
    if (m.slot === 0) { g.scope = !!m.scope; g.altSight = !m.scope; if (m.fovSet) g.fov = Math.min(base.scope ? base.fov : m.fovSet, m.fovSet); else g.fov = Math.max(30, (base.scope ? 50 : base.fov) + (m.fov ?? 0)); }
    if (m.silenced) { g.sound = "silenziata"; g.silenced = true; }
    for (const v of ["laser", "thermal", "bipod", "guided"]) if (m[v]) g[v] = true;
  }
  cache.set(key, g); return g;
}
const clamp = (v) => Math.max(.05, Math.min(1, v));
/** 0..1 bars shown by the benches */
export const bars = (g) => [["Damage", clamp(g.blast ? g.blast.radius / 6.5 : Math.sqrt(g.damage * g.pellets / 44))], ["Accuracy", clamp(1 - Math.sqrt(g.spread * (g.hipSpread + g.aimSpread) / 2 / 9))], ["Range", clamp(g.range / 220)], ["Control", clamp(1 - g.recoil / 5)]];
