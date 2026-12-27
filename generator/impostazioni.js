// UltimateCraft: Guns Expansion - settings. Opened from the Field Manual or with /ucge:settings: one page, saved with one button.
// The world settings belong to whoever runs the world; the others belong to each player. The starting values come from scripts/config.js
import { world, CommandPermissionLevel } from "@minecraft/server";
import { ModalFormData } from "@minecraft/server-ui";
import { EXPLOSIONS, FLAMES, GRENADES } from "./config.js";

const WORLD = "ucge_settings", PLAYER = "ucge_prefs";
/** @typedef {{ key: string, label: string, tip: string, start: number | boolean, max?: number, step?: number }} Setting */
/** @type {Setting[]} */
const WORLD_SETTINGS = [
  { key: "damage", label: "Damage to mobs, %", tip: "Bullets, special moves, shrapnel, fire. Explosions keep theirs", start: 100, max: 300, step: 25 },
  { key: "playerDamage", label: "Damage to players, %", tip: "0 = no damage between players", start: 100, max: 300, step: 25 },
  { key: "breakBlocks", label: "Grenades and rockets break blocks", tip: "Impact and frag grenades, GL-6, RL-7", start: EXPLOSIONS.breakBlocks },
  { key: "openWalls", label: "Plastic explosive opens walls", tip: "It also follows the TNT explodes game rule", start: !!GRENADES.gr_sticky.breaks },
  { key: "burnBlocks", label: "Flamethrower sets blocks on fire", tip: "Off: its flames only hurt", start: FLAMES.burnBlocks },
  { key: "supplies", label: "Supply crates", tip: "Off: supply flares do not call any", start: true },
  { key: "freeAmmo", label: "Endless ammo", tip: "You still reload, but nothing is used up", start: false },
];
/** @type {Setting[]} */
const PLAYER_SETTINGS = [
  { key: "crosshair", label: "Weapon crosshairs", tip: "Off: the crosshair of the game stays", start: true },
  { key: "marks", label: "Hit marks", tip: "The X on the crosshair and its sound", start: true },
  { key: "sprint", label: "Lower the weapon while sprinting", tip: "First person only", start: true },
  { key: "green", label: "Green night vision screen", tip: "Off: the NV-4 goggles light up the dark without the green", start: true },
  { key: "shake", label: "Camera shake, %", tip: "Lower it if it bothers you", start: 100, max: 100, step: 10 },
];
const read = (owner, key, list) => {
  const o = {}; for (const s of list) o[s.key] = s.start;
  try { const v = JSON.parse(/** @type {string} */ (owner.getDynamicProperty(key) ?? "{}")); for (const s of list) if (typeof v[s.key] === typeof s.start) o[s.key] = v[s.key]; } catch { /* first time, or damaged: the starting values */ }
  return o;
};
/** @type {any} */ let rules; const prefs = new Map();
/** @returns {{ damage: number, playerDamage: number, breakBlocks: boolean, openWalls: boolean, burnBlocks: boolean, supplies: boolean, freeAmmo: boolean }} */
export const worldRules = () => (rules ??= read(world, WORLD, WORLD_SETTINGS));
/** @returns {{ crosshair: boolean, marks: boolean, sprint: boolean, green: boolean, shake: number }} */
export function prefsOf(p) { let v = prefs.get(p.id); if (!v) prefs.set(p.id, v = read(p, PLAYER, PLAYER_SETTINGS)); return v; }
/** what a hit is worth in this world */
export const scaled = (amount, target) => amount * (target?.typeId === "minecraft:player" ? worldRules().playerDamage : worldRules().damage) / 100;

const managesWorld = (p) => { try { return p.commandPermissionLevel >= CommandPermissionLevel.GameDirectors; } catch { return false; } };
const open = new Set();
export async function openSettings(p) {
  if (open.has(p.id)) return; open.add(p.id);
  try {
    const all = managesWorld(p), mine = prefsOf(p), ours = worldRules(), form = new ModalFormData().title("Guns Expansion Settings").submitButton("Save");
    const add = (list, now) => list.forEach((s) => typeof s.start === "boolean" ? form.toggle(s.label, { defaultValue: now[s.key], tooltip: s.tip }) : form.slider(s.label, 0, s.max, { defaultValue: now[s.key], valueStep: s.step, tooltip: s.tip }));
    form.header("Yours"); add(PLAYER_SETTINGS, mine);
    form.divider(); if (all) { form.header("This world"); add(WORLD_SETTINGS, ours); } else form.label("The settings of the world can be changed by whoever runs it.");
    const answer = await form.show(p); if (!p.isValid || answer.canceled || !answer.formValues) return;
    const values = answer.formValues.filter((v) => typeof v === "boolean" || typeof v === "number"); // titles and lines have no value
    const list = [...PLAYER_SETTINGS, ...(all ? WORLD_SETTINGS : [])]; if (values.length !== list.length) return;
    list.forEach((s, i) => { (i < PLAYER_SETTINGS.length ? mine : ours)[s.key] = values[i]; });
    p.setDynamicProperty(PLAYER, JSON.stringify(mine)); if (all) world.setDynamicProperty(WORLD, JSON.stringify(ours));
    p.playSound("arsenale.selettore", { volume: .8 }); p.sendMessage(`§eGuns Expansion§r  Settings saved${all ? "" : " for you"}`);
  } catch (e) { if (p.isValid) console.warn(`[UltimateCraft Guns] settings: ${e}`); } finally { open.delete(p.id); }
}
world.beforeEvents.playerLeave.subscribe(({ player }) => { open.delete(player.id); prefs.delete(player.id); });
