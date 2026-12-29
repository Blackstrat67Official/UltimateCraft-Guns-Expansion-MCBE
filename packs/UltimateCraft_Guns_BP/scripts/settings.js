// UltimateCraft: Guns Expansion - settings. Opened from the Field Manual or with /ucge:settings: three pages, each saved with its own button.
// The world settings belong to whoever runs the world; the others belong to each player. The starting values come from scripts/config.js
import { world, CommandPermissionLevel } from "@minecraft/server";
import { ActionFormData, ModalFormData } from "@minecraft/server-ui";
import { EXPLOSIONS, FLAMES, GRENADES } from "./config.js";

const WORLD = "ucge_settings", PLAYER = "ucge_prefs";
/** @typedef {{ key: string, label: string, tip: string, start: number | boolean, min?: number, max?: number, step?: number, options?: string[] }} Setting */
/** @type {Setting[]} */
const WORLD_SETTINGS = [
  { key: "damage", label: "Damage to mobs, %", tip: "Bullets, special moves, shrapnel, fire. Explosions keep theirs", start: 100, max: 300, step: 25 },
  { key: "playerDamage", label: "Damage to players, %", tip: "0 = no damage between players", start: 100, max: 300, step: 25 },
  { key: "breakBlocks", label: "Grenades and rockets break blocks", tip: "Impact and frag grenades, GL-6, RL-7", start: EXPLOSIONS.breakBlocks },
  { key: "openWalls", label: "Plastic explosive opens walls", tip: "It also follows the TNT explodes game rule", start: !!GRENADES.gr_sticky.breaks },
  { key: "burnBlocks", label: "Flamethrower sets blocks on fire", tip: "Off: its flames only hurt", start: FLAMES.burnBlocks },
  { key: "effects", label: "Smoke, sparks and casings", tip: "Fewer particles are lighter on the phone. Smoke and gas grenades keep theirs", start: 0, options: ["All", "Half", "Only a few"] },
  { key: "supplies", label: "Supply crates", tip: "Off: supply flares do not call any", start: true },
  { key: "freeAmmo", label: "Endless ammo", tip: "You still reload, but nothing is used up", start: false },
];
/** @type {Setting[]} */
const DISPLAY_SETTINGS = [
  { key: "hudLayout", label: "Weapon and ammo", tip: "How the picture of the weapon and its ammo are arranged", start: 0, options: ["Ammo under the weapon", "Ammo beside the weapon", "Only the ammo", "Only the weapon", "Hidden"] },
  { key: "hudSize", label: "Size, %", tip: "Of the picture and of the numbers", start: 100, min: 50, max: 200, step: 25 },
  { key: "hudCorner", label: "Corner", tip: "Where on the screen", start: 0, options: ["Top right", "Bottom right", "Top left", "Bottom left"] },
  { key: "hudX", label: "Move away from the side", tip: "0 = close to the edge", start: 0, max: 15, step: 1 },
  { key: "hudY", label: "Move away from the top or bottom", tip: "0 = close to the edge", start: 0, max: 15, step: 1 },
  { key: "crosshair", label: "Weapon crosshairs", tip: "Off: the crosshair of the game stays", start: true },
  { key: "crossSize", label: "Crosshair size, %", tip: "Hit marks follow it", start: 100, min: 50, max: 200, step: 25 },
  { key: "marks", label: "Hit marks", tip: "The X on the crosshair and its sound", start: true },
  { key: "green", label: "Green night vision screen", tip: "Off: the NV-4 goggles light up the dark without the green", start: true },
];
/** @type {Setting[]} */
const HANDLING_SETTINGS = [
  { key: "autoReload", label: "Reload when empty", tip: "Off: you reload only by swinging at nothing. Bows always take the next arrow", start: true },
  { key: "zoom", label: "Zoom while aiming, %", tip: "0 = the view does not change. Binoculars keep theirs", start: 100, max: 150, step: 10 },
  { key: "sprint", label: "Lower the weapon while sprinting", tip: "First person only", start: true },
  { key: "shake", label: "Camera shake, %", tip: "Lower it if it bothers you", start: 100, max: 100, step: 10 },
];
const PLAYER_SETTINGS = [...DISPLAY_SETTINGS, ...HANDLING_SETTINGS];
/** a value saved by another version may be out of the steps of today */
const fit = (s, v) => (typeof v !== "number" ? v : s.options ? (s.options[v] ? v : s.start) : Math.max(s.min ?? 0, Math.min(s.max, (s.min ?? 0) + Math.round((v - (s.min ?? 0)) / s.step) * s.step)));
const read = (owner, key, list) => {
  const o = {}; for (const s of list) o[s.key] = s.start;
  try { const v = JSON.parse(/** @type {string} */ (owner.getDynamicProperty(key) ?? "{}")); for (const s of list) if (typeof v[s.key] === typeof s.start) o[s.key] = fit(s, v[s.key]); } catch { /* first time, or damaged: the starting values */ }
  return o;
};
/** @type {any} */ let rules; const prefs = new Map();
/** @returns {{ damage: number, playerDamage: number, breakBlocks: boolean, openWalls: boolean, burnBlocks: boolean, effects: number, supplies: boolean, freeAmmo: boolean }} */
export const worldRules = () => (rules ??= read(world, WORLD, WORLD_SETTINGS));
/** @returns {{ hudLayout: number, hudSize: number, hudCorner: number, hudX: number, hudY: number, crosshair: boolean, crossSize: number, marks: boolean, green: boolean, autoReload: boolean, zoom: number, sprint: boolean, shake: number }} */
export function prefsOf(p) { let v = prefs.get(p.id); if (!v) prefs.set(p.id, v = read(p, PLAYER, PLAYER_SETTINGS)); return v; }
/** what a hit is worth in this world */
export const scaled = (amount, target) => amount * (target?.typeId === "minecraft:player" ? worldRules().playerDamage : worldRules().damage) / 100;

// ---------------------------------------------------------------- the display: invisible marks at the end of the HUD text choose size, layout and place (ui/hud_screen.json)
const SIZES = 7, LAYOUTS = 5, hex = (n) => n.toString(16), mark = (n, code) => `§${n}§${code}§${n}§r`;
export function displayMarks(p) {
  const o = prefsOf(p), size = (o.hudSize - 50) / 25, left = o.hudCorner >= 2, low = o.hudCorner % 2 === 1, shape = size + SIZES * (o.hudLayout + LAYOUTS * (left ? 1 : 0)); let t = "";
  if (shape !== 2) t += mark(4, `${hex(shape >> 4)}§${hex(shape & 15)}`);
  if (o.hudCorner) t += mark(5, hex(o.hudCorner)); if (o.hudX) t += mark(left ? 7 : 6, hex(o.hudX)); if (o.hudY) t += mark(low ? 9 : 8, hex(o.hudY));
  if (o.crossSize !== 100) t += mark("a", hex((o.crossSize - 50) / 25)); return t;
}

const managesWorld = (p) => { try { return p.commandPermissionLevel >= CommandPermissionLevel.GameDirectors; } catch { return false; } };
const open = new Set();
export async function openSettings(p) {
  if (open.has(p.id)) return; open.add(p.id);
  try {
    const all = managesWorld(p), menu = new ActionFormData().title("Guns Expansion Settings").body(all ? "" : "The settings of the world can be changed by whoever runs it.").button("Display\n§8Weapon icon, ammo, crosshair", "textures/items/arsenale/reflex_sight").button("Handling\n§8Reload, zoom, camera", "textures/items/arsenale/impugnatura");
    if (all) menu.button("This world\n§8Damage, explosions, ammo", "textures/items/arsenale/muni_556");
    const choice = await menu.show(p); if (!p.isValid || choice.canceled || choice.selection === undefined) return;
    const page = [["Display", DISPLAY_SETTINGS], ["Handling", HANDLING_SETTINGS], ["This World", WORLD_SETTINGS]][choice.selection], list = /** @type {Setting[]} */ (page[1]), ofWorld = list === WORLD_SETTINGS, now = ofWorld ? worldRules() : prefsOf(p);
    const form = new ModalFormData().title(/** @type {string} */ (page[0])).submitButton("Save");
    for (const s of list) {
      if (typeof s.start === "boolean") form.toggle(s.label, { defaultValue: now[s.key], tooltip: s.tip });
      else if (s.options) form.dropdown(s.label, s.options, { defaultValueIndex: now[s.key], tooltip: s.tip });
      else form.slider(s.label, s.min ?? 0, s.max ?? 100, { defaultValue: now[s.key], valueStep: s.step, tooltip: s.tip });
    }
    form.toggle("Back to the starting values", { defaultValue: false, tooltip: "Resets this page, whatever is written above" });
    const answer = await form.show(p); if (!p.isValid || answer.canceled || !answer.formValues) return;
    const values = answer.formValues.filter((v) => typeof v === "boolean" || typeof v === "number"); if (values.length !== list.length + 1) return;
    const reset = values.pop() === true; list.forEach((s, i) => { now[s.key] = reset ? s.start : fit(s, values[i]); });
    if (ofWorld) world.setDynamicProperty(WORLD, JSON.stringify(now)); else p.setDynamicProperty(PLAYER, JSON.stringify(now));
    p.playSound("arsenale.selettore", { volume: .8 }); p.sendMessage(`§eGuns Expansion§r  ${reset ? "Starting values restored" : "Settings saved"}${ofWorld ? " for this world" : ""}`);
  } catch (e) { if (p.isValid) console.warn(`[UltimateCraft Guns] settings: ${e}`); } finally { open.delete(p.id); }
}
world.beforeEvents.playerLeave.subscribe(({ player }) => { open.delete(player.id); prefs.delete(player.id); });
