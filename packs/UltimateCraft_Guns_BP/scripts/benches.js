// UltimateCraft: Guns Expansion - workbenches. The recipes are in scripts/recipes.js
// The window is an ActionFormData drawn by ui/server_form.json: every button has a fixed place, given by its position in the list (SLOT)
import { system, world, ItemStack } from "@minecraft/server";
import { ActionFormData, FormCancelationReason } from "@minecraft/server-ui";
import { BENCHES, MATERIALS } from "./recipes.js";
import { GUNS, MODS, AMMO } from "./config.js";
import { parse, itemOf, fits as modFits, hasSlot, mounted, withMod, statsOf, bars, SLOTS } from "./mods.js";

const TITLE = "§u§c§g§e", SELECTED = "§0§1", READY = "§0§2", LOCKED = "§0§3"; // invisible marks read by the window
const TABS = 7, CELLS = 20, COSTS = 8;
const SLOT = { tab: 0, cell: 7, craft: 27, craftMany: 28, result: 29, name: 30, statNames: 31, statValues: 32, about: 33, category: 34, cost: 35, message: 43, total: 44 };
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
// ---------------------------------------------------------------- attachments
// the same places of the window, used differently: first two rows = guns carried, last two = attachments that fit
const GUN_CELLS = 10;
function carriedGuns(p) {
  const c = container(p), list = []; if (!c) return list;
  for (let i = 0; i < c.size && list.length < GUN_CELLS; i++) { const { id, code } = parse(c.getItem(i)?.typeId); if (GUNS[id]) list.push({ slot: i, id, code }); }
  return list;
}
const carriedMods = (p, id) => Object.keys(MODS).filter((k) => modFits(id, k) && count(p, { items: [`arsenale:${k}`] }) > 0).slice(0, CELLS - GUN_CELLS);
function buildInstallForm(p, bench, view) {
  const guns = carriedGuns(p); view.cell = Math.max(0, Math.min(view.cell, guns.length - 1)); const gun = guns[view.cell];
  const slots = Array.from({ length: SLOT.total }, () => ["", undefined]);
  bench.tabs.forEach((t, i) => { slots[SLOT.tab + i] = [t.name + (i === view.tab ? SELECTED : ""), t.icon]; });
  slots[SLOT.category] = ["Your weapons"]; slots[SLOT.message] = [gun ? view.message : "Carry a gun to modify it here."];
  guns.forEach((g, i) => { slots[SLOT.cell + i] = [GUNS[g.id].name + (i === view.cell ? SELECTED : ""), `textures/items/arsenale/${g.id}${g.code === "0000" ? "" : "_mod"}`]; });
  if (gun) {
    const g = statsOf(gun.id, gun.code), on = mounted(gun.id, gun.code), list = bars(g);
    slots[SLOT.about] = ["Attachments that fit"]; slots[SLOT.result] = [g.name, `textures/ui/ucge/${gun.id}`]; slots[SLOT.name] = [`${g.name}`];
    carriedMods(p, gun.id).forEach((k, i) => { slots[SLOT.cell + GUN_CELLS + i] = [MODS[k].name, `textures/items/arsenale/${k}`]; });
    on.forEach((k, i) => { slots[SLOT.cost + i] = [SLOTS[i] + (hasSlot(gun.id, i) ? "" : LOCKED), k ? `textures/items/arsenale/${k}` : undefined]; });
    slots[SLOT.statNames] = [list.map((s) => s[0]).join("\n")]; slots[SLOT.statValues] = [list.map((s) => bar(s[1])).join("\n")];
  }
  const form = new ActionFormData().title(TITLE + bench.install).body(`${bench.name}${gun ? `: ${GUNS[gun.id].name}` : ""}`);
  for (const [label, icon] of slots) form.button(label, icon);
  return form;
}
function swapGun(p, gun, code) {
  const c = container(p), old = c.getItem(gun.slot); if (!old || parse(old.typeId).id !== gun.id) return false;
  const fresh = new ItemStack(itemOf(gun.id, code), 1); if (old.nameTag) fresh.nameTag = old.nameTag;
  fresh.setLore(mounted(gun.id, code).filter(Boolean).map((k) => `§7${MODS[k].name}`)); c.setItem(gun.slot, fresh); return true;
}
/** @returns {string} what happened; starts with §2 when something changed */
function pressInstall(p, view, n) {
  const guns = carriedGuns(p), gun = guns[view.cell], cell = n - SLOT.cell;
  if (cell >= 0 && cell < GUN_CELLS) { if (guns[cell]) { view.cell = cell; const g = statsOf(guns[cell].id, guns[cell].code); return `${g.magazine} rounds, ${AMMO[g.ammo]}`; } return view.message; }
  if (!gun) return "";
  if (cell >= GUN_CELLS && cell < CELLS) {
    const k = carriedMods(p, gun.id)[cell - GUN_CELLS]; if (!k) return view.message;
    const m = MODS[k], old = mounted(gun.id, gun.code)[m.slot]; if (old === k) return `${m.name} is already mounted.`;
    if (!swapGun(p, gun, withMod(gun.code, m.slot, m.index))) return "";
    take(p, { items: [`arsenale:${k}`] }, 1); if (old) give(p, `arsenale:${old}`, 1);
    return `§2Mounted ${m.name}`;
  }
  const slot = n - SLOT.cost;
  if (slot >= 0 && slot < SLOTS.length) {
    const k = mounted(gun.id, gun.code)[slot]; if (!k) return hasSlot(gun.id, slot) ? `${SLOTS[slot]}: empty. Tap an attachment on the left.` : `This gun has no place for a ${SLOTS[slot].toLowerCase()} attachment.`;
    if (!swapGun(p, gun, withMod(gun.code, slot, 0))) return ""; give(p, `arsenale:${k}`, 1); return `§2Removed ${MODS[k].name}`;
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
  const first = bench.tabs[0].install ? "Tap an attachment to mount it, tap a slot to remove it." : bench.hint, view = { tab: 0, cell: 0, message: first }, { typeId, dimension } = block, centre = block.center();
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
        if (view.message.startsWith("§2")) game.playSound(p, view.message.startsWith("§2Mounted") ? bench.sounds[1] : bench.sounds[0], .8);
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
