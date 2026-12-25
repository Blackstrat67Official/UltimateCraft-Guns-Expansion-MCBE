// UltimateCraft: Guns Expansion - workbenches. The recipes are in scripts/recipes.js
// The window is an ActionFormData drawn by ui/server_form.json: every button has a fixed place, given by its position in the list (SLOT)
import { system, world, ItemStack } from "@minecraft/server";
import { ActionFormData, FormCancelationReason } from "@minecraft/server-ui";
import { BENCHES, MATERIALS } from "./recipes.js";
import { GUNS, MELEE, MODS, AMMO, SKINS, UNIQUES } from "./config.js";
import { parse, itemOf, fits as modFits, hasSlot, mounted, withMod, statsOf, bladeOf, bars, nameOf, SLOTS, SKIN_SLOT } from "./mods.js";

const TITLE = "§u§c§g§e", SELECTED = "§0§1", READY = "§0§2", LOCKED = "§0§3"; // invisible marks read by the window
const TABS = 8, CELLS = 20, COSTS = 8;
const SLOT = { tab: 0, cell: 8, craft: 28, craftMany: 29, result: 30, name: 31, statNames: 32, statValues: 33, about: 34, category: 35, cost: 36, message: 44, total: 45 };
const MAX_BATCH = 8;
const open = new Set();
/** @type {{ playSound: Function, isCreative: Function, beforeOpen: Function }} */
let game;

const benchOf = (typeId) => (typeId?.startsWith("arsenale:") ? BENCHES[typeId.slice(9)] : undefined);
export function pointsAtBench(p) {
  if (open.has(p.id)) return true; if (p.isSneaking) return false;
  try { return !!benchOf(p.getBlockFromViewDirection({ maxDistance: 6 })?.block.typeId); } catch { return false; }
}

// ---------------------------------------------------------------- inventory
const fits = (material, typeId) => material.items ? material.items.includes(typeId) : typeId.startsWith("minecraft:") && typeId.endsWith(material.suffix);
const container = (p) => p.getComponent("minecraft:inventory")?.container;
function count(p, material) {
  const c = container(p); let n = 0; if (!c) return 0;
  for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it && fits(material, it.typeId)) n += it.amount; }
  return n;
}
function take(p, material, amount) {
  const c = container(p);
  for (let i = 0; i < c.size && amount > 0; i++) {
    const it = c.getItem(i); if (!it || !fits(material, it.typeId)) continue;
    if (it.amount <= amount) { amount -= it.amount; c.setItem(i, undefined); } else { it.amount -= amount; amount = 0; c.setItem(i, it); }
  }
}
function give(p, typeId, amount) {
  while (amount > 0) {
    const it = new ItemStack(typeId, 1); it.amount = Math.min(amount, it.maxAmount); amount -= it.amount;
    const left = container(p)?.addItem(it); if (left) p.dimension.spawnItem(left, p.location);
  }
}
const craftable = (p, recipe) => game.isCreative(p) ? MAX_BATCH : Math.min(MAX_BATCH, ...recipe.cost.map(([m, n]) => Math.floor(count(p, MATERIALS[m]) / n)));

// ---------------------------------------------------------------- window
// colors: §2 green, §4 dark red; everything else keeps the dark grey of the vanilla containers
const bar = (v) => { const n = Math.max(1, Math.min(24, Math.round(v * 24))); return `§2${"|".repeat(n)}§8${".".repeat(24 - n)}`; };
function buildForm(p, bench, view) {
  const tab = bench.tabs[view.tab], recipe = tab.recipes[view.cell], creative = game.isCreative(p), able = craftable(p, recipe), stats = recipe.stats ?? [];
  const slots = Array.from({ length: SLOT.total }, () => ["", undefined]);
  bench.tabs.forEach((t, i) => { slots[SLOT.tab + i] = [t.name + (i === view.tab ? SELECTED : ""), t.icon]; });
  tab.recipes.forEach((r, i) => { slots[SLOT.cell + i] = [r.name + (i === view.cell ? SELECTED : "") + (craftable(p, r) ? READY : ""), r.icon]; });
  slots[SLOT.craft] = [(recipe.count > 1 ? `CRAFT x${recipe.count}` : "CRAFT") + (able ? "" : LOCKED)];
  if (able > 1 && !recipe.stats) slots[SLOT.craftMany] = [`x${able * recipe.count}`];
  slots[SLOT.result] = [recipe.name + (able ? READY : ""), recipe.icon];
  slots[SLOT.name] = [recipe.name]; slots[SLOT.about] = [recipe.about]; slots[SLOT.statNames] = [stats.map((s) => s[0]).join("\n")]; slots[SLOT.statValues] = [stats.map((s) => bar(s[1])).join("\n")];
  slots[SLOT.category] = [tab.name]; slots[SLOT.message] = [view.message];
  recipe.cost.forEach(([m, n], i) => { const have = count(p, MATERIALS[m]); slots[SLOT.cost + i] = [`${creative || have >= n ? "§2" : "§4"}${creative ? n : Math.min(have, 99)}/${n}`, MATERIALS[m].icon]; });
  const form = new ActionFormData().title(TITLE + bench.theme).body(`${bench.name}: ${recipe.name}`);
  for (const [label, icon] of slots) form.button(label, icon);
  return form;
}
// ---------------------------------------------------------------- attachments and coatings
// the same places of the window, used differently: first two rows = weapons carried, last two = attachments that fit, coatings and unique modules
// a unique module turns the plain weapon into another one, that takes nothing else; taking it off gives the plain weapon back
const WEAPON_CELLS = 10, UNIQUE_SLOT = 5;
function carriedWeapons(p) {
  const c = container(p), list = []; if (!c) return list;
  for (let i = 0; i < c.size && list.length < WEAPON_CELLS; i++) { const w = parse(c.getItem(i)?.typeId); if (GUNS[w.id] || MELEE[w.id]) list.push({ slot: i, ...w }); }
  return list;
}
const has = (p, id) => count(p, { items: [`arsenale:${id}`] }) > 0;
/** @returns {{ item: string, name: string, slot: number, value: number }[]} what the player carries that goes on this weapon */
function carriedPieces(p, { id, unique }) {
  if (unique) return []; const modules = Object.entries(UNIQUES).filter(([, u]) => u.weapon === id && has(p, u.module)).map(([n, u]) => ({ item: u.module, name: u.moduleName, slot: UNIQUE_SLOT, value: Number(n) }));
  const coats = Object.entries(SKINS).filter(([, s]) => has(p, s.item)).map(([n, s]) => ({ item: s.item, name: s.name, slot: SKIN_SLOT, value: Number(n) }));
  const mods = Object.keys(MODS).filter((k) => modFits(id, k) && has(p, k)).map((k) => ({ item: k, name: MODS[k].name, slot: MODS[k].slot, value: MODS[k].index }));
  return [...modules, ...coats, ...mods].slice(0, CELLS - WEAPON_CELLS);
}
/** what is on the weapon now, one place per slot */
const wornBy = (w) => w.unique ? ["", "", "", "", UNIQUES[w.unique].module] : [...(GUNS[w.id] ? mounted(w.id, w.code) : ["", "", "", ""]), w.skin ? SKINS[w.skin].item : ""];
const takes = ({ id, unique }, slot) => unique ? slot === SKIN_SLOT : slot === SKIN_SLOT || (!!GUNS[id] && hasSlot(id, slot));
const iconOf = (w) => `textures/items/arsenale/${w.id}${w.unique ? `_u${w.unique}` : (w.code === "0000" ? "" : "_mod") + (w.skin ? `_s${w.skin}` : "")}`;
const labelOf = (w) => nameOf(w.id, w.skin, w.unique);
const pieceName = (item) => MODS[item]?.name ?? Object.values(SKINS).find((s) => s.item === item)?.name ?? "";
const describe = (w) => { if (w.unique) return UNIQUES[w.unique].short; if (!GUNS[w.id]) return "A melee weapon takes a coating only."; const g = statsOf(w.id, w.code); return `${g.magazine} rounds, ${AMMO[g.ammo]}`; };
const meleeBars = (w) => { const b = bladeOf(w.id, w.unique); return [["Damage", Math.min(1, b.damage / 14)], ["Special", Math.max(.1, 1 - b.cooldown / 10)]]; };
function buildInstallForm(p, bench, view) {
  const weapons = carriedWeapons(p); view.cell = Math.max(0, Math.min(view.cell, weapons.length - 1)); const w = weapons[view.cell];
  const slots = Array.from({ length: SLOT.total }, () => ["", undefined]);
  bench.tabs.forEach((t, i) => { slots[SLOT.tab + i] = [t.name + (i === view.tab ? SELECTED : ""), t.icon]; });
  slots[SLOT.category] = ["Your weapons"]; slots[SLOT.message] = [w ? view.message : "Carry a weapon to modify it here."];
  weapons.forEach((g, i) => { slots[SLOT.cell + i] = [labelOf(g) + (i === view.cell ? SELECTED : ""), iconOf(g)]; });
  if (w) {
    const list = GUNS[w.id] ? bars(statsOf(w.id, w.code, w.unique)) : meleeBars(w);
    slots[SLOT.about] = [w.unique ? "Nothing fits this one" : "Pieces you carry"]; slots[SLOT.result] = [labelOf(w), `textures/ui/ucge/${w.id}${w.unique ? `_u${w.unique}` : w.skin ? `_s${w.skin}` : ""}`]; slots[SLOT.name] = [labelOf(w)];
    carriedPieces(p, w).forEach((k, i) => { slots[SLOT.cell + WEAPON_CELLS + i] = [k.name, `textures/items/arsenale/${k.item}`]; });
    wornBy(w).forEach((k, i) => { slots[SLOT.cost + i] = [(w.unique && i === SKIN_SLOT ? "Module" : SLOTS[i]) + (takes(w, i) ? "" : LOCKED), k ? `textures/items/arsenale/${k}` : undefined]; });
    slots[SLOT.statNames] = [list.map((s) => s[0]).join("\n")]; slots[SLOT.statValues] = [list.map((s) => bar(s[1])).join("\n")];
  }
  const form = new ActionFormData().title(TITLE + bench.install).body(`${bench.name}${w ? `: ${labelOf(w)}` : ""}`);
  for (const [label, icon] of slots) form.button(label, icon);
  return form;
}
/** changes one slot of a weapon: a different item takes its place, with the same name, wear and enchantments */
function change(p, w, slot, value, unique = 0) {
  const c = container(p), old = c.getItem(w.slot); if (!old || parse(old.typeId).id !== w.id) return false;
  const code = slot === SKIN_SLOT ? w.code : withMod(w.code, slot, value), skin = slot === SKIN_SLOT ? value : w.skin;
  const fresh = new ItemStack(itemOf(w.id, code, skin, unique), 1); if (old.nameTag) fresh.nameTag = old.nameTag;
  if (unique) fresh.setLore(["§6Unique weapon", ...UNIQUES[unique].lore.map((x) => `§7${x}`)]); else if (GUNS[w.id]) fresh.setLore(mounted(w.id, code).filter(Boolean).map((k) => `§7${MODS[k].name}`)); else fresh.setLore(w.unique ? [] : old.getLore());
  const wear = old.getComponent("minecraft:durability"), wearNow = fresh.getComponent("minecraft:durability"); if (wear && wearNow) wearNow.damage = Math.min(wear.damage, wearNow.maxDurability - 1);
  const spells = old.getComponent("minecraft:enchantable")?.getEnchantments() ?? []; if (spells.length) fresh.getComponent("minecraft:enchantable")?.addEnchantments(spells);
  fresh.keepOnDeath = old.keepOnDeath; fresh.lockMode = old.lockMode; c.setItem(w.slot, fresh); return true;
}
/** @returns {string} what happened; starts with §2 when something changed */
function pressInstall(p, view, n) {
  const weapons = carriedWeapons(p), w = weapons[view.cell], cell = n - SLOT.cell;
  if (cell >= 0 && cell < WEAPON_CELLS) { if (weapons[cell]) { view.cell = cell; return describe(weapons[cell]); } return view.message; }
  if (!w) return "";
  if (cell >= WEAPON_CELLS && cell < CELLS) {
    const k = carriedPieces(p, w)[cell - WEAPON_CELLS]; if (!k) return view.message;
    if (k.slot === UNIQUE_SLOT) { // what was on the plain weapon goes back to the inventory
      const worn = wornBy(w).filter(Boolean); if (!change(p, w, SKIN_SLOT, 0, k.value)) return "";
      take(p, { items: [`arsenale:${k.item}`] }, 1); for (const x of worn) give(p, `arsenale:${x}`, 1); return `§2Unique weapon ready: ${UNIQUES[k.value].name}`;
    }
    const old = wornBy(w)[k.slot]; if (old === k.item) return `${k.name} is already on this weapon.`;
    if (!change(p, w, k.slot, k.value)) return "";
    take(p, { items: [`arsenale:${k.item}`] }, 1); if (old) give(p, `arsenale:${old}`, 1);
    return k.slot === SKIN_SLOT ? `§2Painted ${k.name}` : `§2Mounted ${k.name}`;
  }
  const slot = n - SLOT.cost;
  if (slot >= 0 && slot < SLOTS.length) {
    const k = wornBy(w)[slot]; if (w.unique && !k) return "A unique weapon cannot be changed. Tap its module to take it off.";
    if (!k) return slot === SKIN_SLOT ? "Skin: factory finish. Tap a coating on the left." : takes(w, slot) ? `${SLOTS[slot]}: empty. Tap an attachment on the left.` : `This weapon has no ${SLOTS[slot].toLowerCase()} slot.`;
    if (!change(p, w, slot, 0)) return ""; give(p, `arsenale:${k}`, 1); return `§2Removed ${w.unique ? UNIQUES[w.unique].moduleName : pieceName(k)}`;
  }
  return view.message;
}
function craft(p, recipe, times) {
  if (craftable(p, recipe) < times) {
    const missing = recipe.cost.filter(([m, n]) => count(p, MATERIALS[m]) < n).map(([m, n]) => `${n - count(p, MATERIALS[m])} ${MATERIALS[m].name}`);
    game.playSound(p, "arsenale.vuoto", .7); return `§4Missing: ${missing.slice(0, 2).join(", ")}${missing.length > 2 ? ` and ${missing.length - 2} more` : ""}`;
  }
  if (!game.isCreative(p)) for (const [m, n] of recipe.cost) take(p, MATERIALS[m], n * times);
  give(p, `arsenale:${recipe.id}`, recipe.count * times);
  const amount = recipe.count * times; return `§2Crafted ${amount > 1 ? `${amount} x ` : ""}${recipe.name}`;
}
const pause = (ticks) => new Promise((done) => system.runTimeout(() => done(undefined), ticks));
async function openBench(p, block, bench) {
  if (open.has(p.id)) return; open.add(p.id); game.beforeOpen(p);
  const first = bench.tabs[0].install ? "Tap a piece on the left to put it on, tap a slot to take it off." : bench.hint, view = { tab: 0, cell: 0, message: first }, { typeId, dimension } = block, centre = block.center();
  try {
    for (let busy = 0; p.isValid;) {
      const answer = await (bench.tabs[view.tab].install ? buildInstallForm : buildForm)(p, bench, view).show(p);
      if (!p.isValid) return;
      if (answer.canceled) { if (answer.cancelationReason !== FormCancelationReason.UserBusy || ++busy > 20) return; await pause(4); continue; }
      busy = 0;
      const gone = !block.isValid || block.typeId !== typeId || p.dimension.id !== dimension.id || Math.hypot(p.location.x - centre.x, p.location.y - centre.y, p.location.z - centre.z) > 8;
      if (gone) return;
      const n = answer.selection ?? -1, tab = bench.tabs[view.tab], recipe = tab.recipes[view.cell];
      if (n < SLOT.tab + TABS) { if (bench.tabs[n]) { view.tab = n; view.cell = 0; view.message = bench.tabs[n].install ? first : bench.hint; } }
      else if (tab.install) {
        view.message = pressInstall(p, view, n);
        if (view.message.startsWith("§2")) game.playSound(p, view.message.startsWith("§2Unique") ? "arsenale.dono" : view.message.startsWith("§2Painted") ? "arsenale.spruzzo" : view.message.startsWith("§2Mounted") ? bench.sounds[1] : bench.sounds[0], .8);
      }
      else if (n < SLOT.cell + CELLS) { if (tab.recipes[n - SLOT.cell]) { view.cell = n - SLOT.cell; view.message = bench.hint; } }
      else if (n >= SLOT.cost && n < SLOT.cost + COSTS && recipe.cost[n - SLOT.cost]) { const [m, need] = recipe.cost[n - SLOT.cost]; view.message = `${MATERIALS[m].name}\nYou have ${count(p, MATERIALS[m])}, you need ${need}`; }
      else if (n === SLOT.craft || n === SLOT.craftMany) {
        view.message = craft(p, recipe, n === SLOT.craft ? 1 : Math.max(1, craftable(p, recipe)));
        if (view.message.startsWith("§2")) for (const [i, sound] of bench.sounds.entries()) system.runTimeout(() => { if (p.isValid) game.playSound(p, sound, .7); }, i * 6);
      }
    }
  } catch (e) { if (p.isValid) console.warn(`[UltimateCraft Guns] bench window: ${e}`); }
  finally { open.delete(p.id); }
}
export function registerBenches(tools) {
  game = tools;
  system.beforeEvents.startup.subscribe(({ blockComponentRegistry: r }) => r.registerCustomComponent("arsenale:bench", {
    onPlayerInteract({ player, block }) { const bench = benchOf(block.typeId); if (player && bench) system.run(() => { openBench(player, block, bench); }); },
  }));
  world.beforeEvents.playerLeave.subscribe(({ player }) => { open.delete(player.id); });
}
