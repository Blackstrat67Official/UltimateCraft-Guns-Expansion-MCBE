// UltimateCraft: Guns Expansion - weapon attachments and coatings. A modified weapon is its own item, "arsenale:<weapon>[_m<4 digits>][_s<coating>]":
// one digit per slot (optic, muzzle, rail, magazine), 0 = empty, otherwise the index of the attachment in config.js;
// a unique weapon is "arsenale:<weapon>_u<number of UNIQUES>": it keeps the animations, the ammo and the mastery of its weapon, and nothing can be mounted on it
// the coating is a number of SKINS and also covers the attachments. Swords and axes only have the coating
import { GUNS, MELEE, MODS, SKINS, UNIQUES } from "./config.js";

const NS = "arsenale:";
export const SLOTS = ["Optic", "Muzzle", "Rail", "Mag", "Skin"];
export const SKIN_SLOT = 4;
const PLAIN = "0000", NAME = /^(.+?)(?:_m(\d{4}))?(?:_s(\d))?(?:_u(\d+))?$/;

const parsed = new Map();
/** @returns {{ id: string, code: string, skin: number, unique: number }} the weapon behind an item; code "0000", skin 0 and unique 0 for anything else */
export function parse(typeId) {
  if (!typeId?.startsWith(NS)) return { id: "", code: PLAIN, skin: 0, unique: 0 };
  let r = parsed.get(typeId); if (r) return r;
  const name = typeId.slice(NS.length), m = NAME.exec(name);
  r = m && (GUNS[m[1]] || (MELEE[m[1]] && !m[2])) ? { id: m[1], code: m[2] ?? PLAIN, skin: Number(m[3] ?? 0), unique: UNIQUES[m[4]]?.weapon === m[1] ? Number(m[4]) : 0 } : { id: name, code: PLAIN, skin: 0, unique: 0 };
  parsed.set(typeId, r); return r;
}
export const itemOf = (id, code, skin = 0, unique = 0) => NS + id + (unique ? `_u${unique}` : (code === PLAIN ? "" : `_m${code}`) + (skin ? `_s${skin}` : ""));
export const nameOf = (id, skin = 0, unique = 0) => unique ? UNIQUES[unique].name : (GUNS[id] ?? MELEE[id]).name + (skin ? ` ${SKINS[skin].name}` : "");
/** three digits read by the HUD: hundreds = coating, the rest = weapon; unique weapons start from 901 */
export const hudOf = (id, skin = 0, unique = 0) => String(unique ? UNIQUES[unique].hud : skin * 100 + (GUNS[id] ?? MELEE[id]).hud).padStart(3, "0");
export const fits = (id, mod) => GUNS[id]?.mods.includes(mod);
export const hasSlot = (id, slot) => GUNS[id].mods.some((k) => MODS[k].slot === slot);
export const mounted = (id, code) => [0, 1, 2, 3].map((slot) => code[slot] === "0" ? "" : GUNS[id].mods.find((k) => MODS[k].slot === slot && String(MODS[k].index) === code[slot]) ?? "");
export const withMod = (code, slot, index) => code.slice(0, slot) + index + code.slice(slot + 1);

const cache = new Map();
/** the values of a gun with its attachments, or of a unique weapon */
export function statsOf(id, code, unique = 0) {
  const key = `${id}${code}u${unique}`; let g = cache.get(key); if (g) return g;
  const base = GUNS[id]; g = { ...base, id, aimSpread: 1, hipSpread: 1 };
  for (const k of mounted(id, code)) {
    const m = MODS[k]; if (!m) continue;
    for (const v of ["damage", "spread", "recoil", "range"]) if (m[v]) g[v] *= m[v];
    for (const v of ["aimSpread", "hipSpread"]) if (m[v]) g[v] *= m[v];
    if (m.magazine) g.magazine = Math.round(g.magazine * m.magazine);
    if (m.pellets) g.pellets = Math.round(g.pellets * m.pellets);
    if (m.blast && g.blast) g.blast = { ...g.blast, radius: g.blast.radius * m.blast };
    if (m.slot === 0) { g.scope = !!m.scope; g.altSight = !m.scope; g.view = m.view; g.aimDot = 13; if (m.fovSet) g.fov = Math.min(base.scope ? base.fov : m.fovSet, m.fovSet); else g.fov = Math.max(30, (base.scope ? 50 : base.fov) + (m.fov ?? 0)); }
    if (m.silenced) { g.sound = `sil_${g.quiet}`; g.tail = "silenziata"; g.silenced = true; }
    for (const v of ["laser", "thermal", "bipod", "guided"]) if (m[v]) g[v] = true;
  }
  if (unique) {
    const { stats: m } = UNIQUES[unique]; for (const v of ["damage", "spread", "recoil", "range", "aimSpread", "hipSpread"]) if (m[v]) g[v] *= m[v];
    if (m.magazine) g.magazine = Math.round(g.magazine * m.magazine); if (m.fov) g.fov = Math.max(30, g.fov + m.fov);
    if (m.reload) { g.reloadPace = g.reload; g.reload *= m.reload; }
    for (const v of ["aimDot", "sound", "view", "streak", "refund", "lastRound", "frost", "ember", "core", "storm", "collapse", "undertow"]) if (m[v] !== undefined) g[v] = m[v]; // from streak on they are gifts: see fire() in main.js
  }
  cache.set(key, g); return g;
}
/** the values of a melee weapon, plain or unique */
export function bladeOf(id, unique = 0) {
  const w = MELEE[id]; if (!unique) return w; const m = UNIQUES[unique].stats; return { ...w, damage: w.damage * (m.damage ?? 1), cooldown: w.cooldown * (m.cooldown ?? 1), bloom: m.bloom, reap: m.reap };
}
const clamp = (v) => Math.max(.05, Math.min(1, v));
/** 0..1 bars shown by the benches */
export const bars = (g) => [["Damage", clamp(g.blast ? g.blast.radius / 6.5 : Math.sqrt(g.damage * g.pellets / 44))], ["Accuracy", clamp(1 - Math.sqrt(g.spread * (g.hipSpread + g.aimSpread) / 2 / 9))], ["Range", clamp(g.range / 220)], ["Control", clamp(1 - g.recoil / 5)]];
