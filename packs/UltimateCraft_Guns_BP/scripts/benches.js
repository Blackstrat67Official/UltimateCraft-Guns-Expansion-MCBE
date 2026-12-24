// UltimateCraft: Guns Expansion - workbenches. The recipes are in scripts/recipes.js
// The window is an ActionFormData drawn by ui/server_form.json: every button has a fixed place, given by its position in the list (SLOT)
import { system, world, ItemStack } from "@minecraft/server";
import { ActionFormData, FormCancelationReason } from "@minecraft/server-ui";
import { GUNS, AMMO } from "./config.js";
import { BENCHES, MATERIALS } from "./recipes.js";

const TITLE = "§u§c§g§e", SELECTED = "§0§1", READY = "§0§2", LOCKED = "§0§3", WIDE = "§0§4"; // invisible marks read by the window
const TABS = 6, CELLS = 12, COSTS = 8;
const SLOT = { tab: 0, cell: 6, craft: 18, craftMany: 19, preview: 20, name: 21, statNames: 22, statValues: 23, about: 24, category: 25, cost: 26, message: 34, total: 35 };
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
const bar = (v) => { const n = Math.max(1, Math.min(20, Math.round(v * 20))); return `§f${"|".repeat(n)}§8${"|".repeat(20 - n)}`; };
function describe(recipe) {
  const g = GUNS[recipe.id]; if (!g) return { about: `§7${recipe.about}`, names: "", values: "" };
  const damage = g.damage * g.pellets;
  return {
    about: `§7${g.magazine} rounds, ${AMMO[g.ammo]}`,
    names: "§7Damage\n§7Fire rate\n§7Range\n§7Control",
    values: [Math.sqrt(damage / 44), Math.sqrt(1 / g.fireDelay), g.range / 220, 1 - g.recoil / 5].map(bar).join("\n"),
  };
}
function buildForm(p, bench, view) {
  const tab = bench.tabs[view.tab], recipe = tab.recipes[view.cell], creative = game.isCreative(p), able = craftable(p, recipe), text = describe(recipe);
  const slots = Array.from({ length: SLOT.total }, () => ["", undefined]);
  bench.tabs.forEach((t, i) => { slots[SLOT.tab + i] = [t.name + (i === view.tab ? SELECTED : ""), t.icon]; });
  tab.recipes.forEach((r, i) => { slots[SLOT.cell + i] = [r.name + (i === view.cell ? SELECTED : "") + (craftable(p, r) ? READY : ""), r.icon]; });
  slots[SLOT.craft] = [(recipe.count > 1 ? `CRAFT x${recipe.count}` : "CRAFT") + (able ? "" : LOCKED)];
  if (able > 1 && !GUNS[recipe.id]) slots[SLOT.craftMany] = [`x${able * recipe.count}`];
  slots[SLOT.preview] = ["§r" + (recipe.wide ? WIDE : ""), recipe.picture];
  slots[SLOT.name] = [recipe.name]; slots[SLOT.about] = [text.about]; slots[SLOT.statNames] = [text.names]; slots[SLOT.statValues] = [text.values];
  slots[SLOT.category] = [`§7${tab.name}`]; slots[SLOT.message] = [view.message];
  recipe.cost.forEach(([m, n], i) => { const have = count(p, MATERIALS[m]); slots[SLOT.cost + i] = [`${creative || have >= n ? "§a" : "§c"}${creative ? n : Math.min(have, 99)}§7/${n}`, MATERIALS[m].icon]; });
  const form = new ActionFormData().title(TITLE + bench.theme).body(`${bench.name}: ${recipe.name}`);
  for (const [label, icon] of slots) form.button(label, icon);
  return form;
}
function craft(p, recipe, times) {
  if (craftable(p, recipe) < times) {
    const missing = recipe.cost.filter(([m, n]) => count(p, MATERIALS[m]) < n).map(([m, n]) => `${n - count(p, MATERIALS[m])} ${MATERIALS[m].name}`);
    game.playSound(p, "arsenale.vuoto", .7); return `§cMissing: ${missing.slice(0, 2).join(", ")}${missing.length > 2 ? ` and ${missing.length - 2} more` : ""}`;
  }
  if (!game.isCreative(p)) for (const [m, n] of recipe.cost) take(p, MATERIALS[m], n * times);
  give(p, `arsenale:${recipe.id}`, recipe.count * times);
  const amount = recipe.count * times; return `§aCrafted ${amount > 1 ? `${amount} x ` : ""}${recipe.name}`;
}
const pause = (ticks) => new Promise((done) => system.runTimeout(() => done(undefined), ticks));
async function openBench(p, block, bench) {
  if (open.has(p.id)) return; open.add(p.id); game.beforeOpen(p);
  const view = { tab: 0, cell: 0, message: `§7${bench.hint}` }, { typeId, dimension } = block, centre = block.center();
  try {
    for (let busy = 0; p.isValid;) {
      const answer = await buildForm(p, bench, view).show(p);
      if (!p.isValid) return;
      if (answer.canceled) { if (answer.cancelationReason !== FormCancelationReason.UserBusy || ++busy > 20) return; await pause(4); continue; }
      busy = 0;
      const gone = !block.isValid || block.typeId !== typeId || p.dimension.id !== dimension.id || Math.hypot(p.location.x - centre.x, p.location.y - centre.y, p.location.z - centre.z) > 8;
      if (gone) return;
      const n = answer.selection ?? -1, tab = bench.tabs[view.tab], recipe = tab.recipes[view.cell];
      if (n < SLOT.tab + TABS) { if (bench.tabs[n]) { view.tab = n; view.cell = 0; view.message = `§7${bench.hint}`; } }
      else if (n < SLOT.cell + CELLS) { if (tab.recipes[n - SLOT.cell]) { view.cell = n - SLOT.cell; view.message = `§7${bench.hint}`; } }
      else if (n >= SLOT.cost && n < SLOT.cost + COSTS && recipe.cost[n - SLOT.cost]) { const [m, need] = recipe.cost[n - SLOT.cost]; view.message = `§f${MATERIALS[m].name}\n§7You have ${count(p, MATERIALS[m])}, you need ${need}`; }
      else if (n === SLOT.craft || n === SLOT.craftMany) {
        view.message = craft(p, recipe, n === SLOT.craft ? 1 : Math.max(1, craftable(p, recipe)));
        if (view.message.startsWith("§a")) for (const [i, sound] of bench.sounds.entries()) system.runTimeout(() => { if (p.isValid) game.playSound(p, sound, .7); }, i * 6);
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
