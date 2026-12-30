// UltimateCraft: Guns Expansion - the Weapon Mod Bench. Its slots are the container of the block itself, drawn around the weapon by ui/data_driven_container_screen.json
// Slot 0 holds the weapon. While someone has the bench open, slots 1-6 show what is mounted on it, as items marked "Mounted" that can be taken out:
// taking one out removes it from the weapon, dropping one in mounts it. When the bench closes those copies go away and only the weapon stays inside
import { world, system, ItemStack } from "@minecraft/server";
import { GUNS, MELEE, MODS, SKINS, UNIQUES } from "./config.js";
import { parse, itemOf, fits, mounted, withMod, nameOf, SKIN_SLOT } from "./mods.js";

const BENCH = "arsenale:mod_bench", NS = "arsenale:", MARK = "§r§8Mounted";
const SLOT = { weapon: 0, optic: 1, muzzle: 2, rail: 3, magazine: 4, coating: 5, module: 6, total: 7 };
/** @type {{ playSound: Function, isCreative: Function, beforeOpen: Function }} */
let game;
/** @type {Map<string, any>} benches open now */
const open = new Map();
/** pieces that went away together with the weapon they were on: player id -> Map(piece -> how many) */
const debts = new Map();
/** players who used a bench: their "Mounted" pieces are turned back into plain ones */
const recent = new Map();

const isWeapon = (it) => { const w = parse(it?.typeId); return !!(GUNS[w.id] || MELEE[w.id]); };
const marked = (it) => !!it && it.getLore()[0] === MARK;
const plainId = (it) => it.typeId.slice(NS.length);
const piece = (id, mark = false) => { const it = new ItemStack(NS + id, 1); if (mark) it.setLore([MARK]); return it; };
const bag = (p) => p.getComponent("minecraft:inventory")?.container;
const keyOf = (block) => `${block.dimension.id}|${block.x}|${block.y}|${block.z}`;
const boxOf = (block) => block.isValid && block.typeId === BENCH ? block.getComponent("minecraft:inventory")?.container : undefined;

/** what is on a weapon, one entry for each slot of the bench */
function worn(w) {
  const list = Array(SLOT.total).fill(""); if (!w.id) return list;
  if (w.unique) { list[SLOT.module] = UNIQUES[w.unique].module; return list; }
  if (GUNS[w.id]) mounted(w.id, w.code).forEach((k, i) => { list[SLOT.optic + i] = k; });
  if (w.skin) list[SLOT.coating] = SKINS[w.skin].item; return list;
}
/** @returns {{ slot: number, value: number } | undefined} where a piece goes on this weapon */
function placeOf(w, id) {
  if (w.unique) return undefined;
  if (MODS[id]) return GUNS[w.id] && fits(w.id, id) ? { slot: SLOT.optic + MODS[id].slot, value: MODS[id].index } : undefined;
  const skin = Object.keys(SKINS).find((n) => SKINS[n].item === id); if (skin) return { slot: SLOT.coating, value: Number(skin) };
  const unique = Object.keys(UNIQUES).find((n) => UNIQUES[n].module === id && UNIQUES[n].weapon === w.id); return unique ? { slot: SLOT.module, value: Number(unique) } : undefined;
}
/** the slot of a piece without a weapon on the bench */
const homeOf = (id) => MODS[id] ? SLOT.optic + MODS[id].slot : Object.values(SKINS).some((s) => s.item === id) ? SLOT.coating : Object.values(UNIQUES).some((u) => u.module === id) ? SLOT.module : -1;
/** the same weapon with one slot changed: name, wear and enchantments stay */
function changed(old, w, slot, value) {
  const code = slot >= SLOT.optic && slot <= SLOT.magazine ? withMod(w.code, slot - SLOT.optic, value) : slot === SLOT.module ? "0000" : w.code, skin = slot === SLOT.coating ? value : slot === SLOT.module ? 0 : w.skin, unique = slot === SLOT.module ? value : 0;
  const fresh = new ItemStack(itemOf(w.id, code, skin, unique), 1); if (old.nameTag) fresh.nameTag = old.nameTag;
  if (unique) fresh.setLore(["§6Unique weapon", ...UNIQUES[unique].lore.map((x) => `§7${x}`)]); else if (GUNS[w.id]) fresh.setLore(mounted(w.id, code).filter(Boolean).map((k) => `§7${MODS[k].name}`)); else fresh.setLore(w.unique ? [] : old.getLore());
  const wear = old.getComponent("minecraft:durability"), wearNow = fresh.getComponent("minecraft:durability"); if (wear && wearNow) wearNow.damage = Math.min(wear.damage, wearNow.maxDurability - 1);
  const spells = old.getComponent("minecraft:enchantable")?.getEnchantments() ?? []; if (spells.length) fresh.getComponent("minecraft:enchantable")?.addEnchantments(spells);
  fresh.keepOnDeath = old.keepOnDeath; fresh.lockMode = old.lockMode; return fresh;
}
function giveBack(s, it) {
  const p = s.viewers.find((v) => v.isValid); if (marked(it)) it.setLore([]);
  const left = p ? bag(p)?.addItem(it) : it; if (left) s.block.dimension.spawnItem(left, p ? p.location : s.block.center());
}
const owe = (s, id) => { for (const p of s.viewers) { const m = debts.get(p.id) ?? new Map(); m.set(id, (m.get(id) ?? 0) + 1); debts.set(p.id, m); break; } };
/** a copy that left with its weapon and comes back alone: it is worth nothing */
function pays(s, it) {
  if (!marked(it)) return false; const id = plainId(it);
  for (const p of s.viewers) { const m = debts.get(p.id), n = m?.get(id) ?? 0; if (n > 0) { if (n > 1) m.set(id, n - 1); else m.delete(id); return true; } } return false;
}
const say = (s, text) => { for (const p of s.viewers) if (p.isValid) p.onScreenDisplay.setActionBar(text); };
const sound = (s, name) => { const p = s.viewers.find((v) => v.isValid); if (p) game.playSound(p, name, .8); };

/** writes in slots 1-6 what the weapon wears; pieces waiting there for no reason go back to the player */
function layOut(s, c, w) {
  const list = worn(w); s.type = c.getItem(0)?.typeId ?? ""; s.list = list;
  for (let i = 1; i < SLOT.total; i++) {
    const it = c.getItem(i), id = list[i];
    if (it && !(marked(it) && plainId(it) === id)) { if (!marked(it)) giveBack(s, it); c.setItem(i, undefined); }
    if (id && !(it && marked(it) && plainId(it) === id)) c.setItem(i, piece(id, true));
  }
}
/** takes the copies away: the weapon is alone in the bench, or there is no weapon at all */
function clearCopies(c) { for (let i = 1; i < SLOT.total; i++) if (marked(c.getItem(i))) c.setItem(i, undefined); }

/** the weapon was taken out with everything it wears: its copies go too, wherever they are */
function retire(s, c) {
  for (const id of s.list.filter(Boolean)) {
    const i = Array.from({ length: SLOT.total }, (_, k) => k).find((k) => { const it = c.getItem(k); return marked(it) && plainId(it) === id; });
    if (i === undefined) owe(s, id); else c.setItem(i, undefined);
  }
}
function step(s) {
  const c = boxOf(s.block); if (!c) return false;
  let top = c.getItem(SLOT.weapon);
  // the weapon can be dropped in any slot
  if (!isWeapon(top)) for (let i = 1; i < SLOT.total; i++) {
    const it = c.getItem(i); if (!isWeapon(it)) continue;
    c.setItem(i, undefined); if (top) giveBack(s, top); c.setItem(SLOT.weapon, it); top = it; break;
  }
  if (!isWeapon(top)) {
    if (s.type) { retire(s, c); s.type = ""; s.list = worn({ id: "" }); }
    for (let i = 0; i < SLOT.total; i++) { // pieces may wait here for a weapon
      const it = c.getItem(i); if (!it) continue; const home = homeOf(plainId(it)); if (it.typeId.startsWith(NS) && home === i && !marked(it)) continue;
      c.setItem(i, undefined); if (pays(s, it)) continue; if (it.typeId.startsWith(NS) && home > 0 && !c.getItem(home)) { it.setLore([]); c.setItem(home, it); } else giveBack(s, it);
    }
    return true;
  }
  let w = parse(top.typeId), waiting = [];
  if (top.typeId !== s.type) { // another weapon: the copies of the one before go away, the pieces that wait are mounted below
    if (s.type) retire(s, c); for (let i = 1; i < SLOT.total; i++) { const it = c.getItem(i); if (it) { waiting.push(it); c.setItem(i, undefined); } }
    layOut(s, c, w);
  }
  let news = false;
  for (let i = 1; i < SLOT.total; i++) { // copies taken out, pieces dropped in
    const it = c.getItem(i), was = s.list[i]; if (it ? marked(it) && plainId(it) === was : !was) continue;
    if (it) { waiting.push(it); c.setItem(i, undefined); }
    if (was) { top = changed(top, w, i, 0); w = parse(top.typeId); news = true; sound(s, "arsenale.via_bolt"); }
  }
  for (const it of waiting) {
    if (pays(s, it)) continue;
    const id = it.typeId.startsWith(NS) ? plainId(it) : "", to = id ? placeOf(w, id) : undefined;
    if (!to) { giveBack(s, it); say(s, isWeapon(it) ? "§7One weapon at a time" : `§7This does not fit the ${nameOf(w.id, 0, w.unique)}`); sound(s, "arsenale.vuoto"); continue; }
    const before = worn(w); if (before[to.slot] === id) { giveBack(s, it); continue; }
    top = changed(top, w, to.slot, to.value); w = parse(top.typeId); news = true;
    (to.slot === SLOT.module ? before.filter(Boolean) : [before[to.slot]]).forEach((k) => { if (k) giveBack(s, piece(k)); });
    if (it.amount > 1) { it.amount -= 1; giveBack(s, it); }
    sound(s, to.slot === SLOT.module ? "arsenale.dono" : to.slot === SLOT.coating ? "arsenale.spruzzo" : "arsenale.dentro_bolt");
  }
  if (news) { c.setItem(SLOT.weapon, top); layOut(s, c, w); }
  return true;
}
/** "Mounted" pieces in the bag become plain ones, or disappear if they left together with their weapon */
function tidy(p) {
  const c = bag(p); if (!c) return; const owed = debts.get(p.id);
  for (let i = 0; i < c.size; i++) {
    const it = c.getItem(i); if (!marked(it)) continue; const id = plainId(it), n = owed?.get(id) ?? 0; c.setItem(i, undefined);
    if (n > 0) { if (n > 1) owed.set(id, n - 1); else owed.delete(id); continue; }
    it.setLore([]); const left = c.addItem(it); if (left) p.dimension.spawnItem(left, p.location);
  }
  if (owed && !owed.size) debts.delete(p.id);
}
/** copies that fell on the ground because the bench broke while it was open */
function sweepDrops(dim, at) {
  for (const e of dim.getEntities({ type: "minecraft:item", location: at, maxDistance: 4 })) if (marked(e.getComponent("minecraft:item")?.itemStack)) e.remove();
}
function close(key, s) { open.delete(key); const c = boxOf(s.block); if (c) clearCopies(c); else sweepDrops(s.dimension, s.at); }

const TABLES = new Set(["parts_bench", "ammo_bench", "assembly_bench", "mod_bench", "weapon_display"].map((k) => NS + k));
/** a tap on a bench or on a weapon display is not a shot */
export function pointsAtBench(p) {
  if (p.isSneaking) return false; try { return TABLES.has(p.getBlockFromViewDirection({ maxDistance: 6 })?.block.typeId ?? ""); } catch { return false; }
}
export function registerBenches(tools) {
  game = tools;
  world.afterEvents.blockContainerOpened.subscribe(({ block, openSource }) => {
    const p = openSource.entity; if (p?.typeId !== "minecraft:player" || block.typeId !== BENCH) return;
    game.beforeOpen(p); recent.set(p.id, system.currentTick); const key = keyOf(block); let s = open.get(key);
    if (!s) { s = { block, dimension: block.dimension, at: block.center(), viewers: [], type: "", list: worn({ id: "" }) }; open.set(key, s); const c = boxOf(block); if (c) clearCopies(c); }
    s.viewers = [...s.viewers.filter((v) => v.isValid && v.id !== p.id), p];
  });
  world.afterEvents.blockContainerClosed.subscribe(({ block, closeSource }) => {
    const key = keyOf(block), s = open.get(key); if (!s) return; recent.set(closeSource.entity?.id, system.currentTick);
    try { step(s); } catch { /* the block is gone */ }
    s.viewers = closeSource.entity ? s.viewers.filter((v) => v.isValid && v.id !== closeSource.entity.id) : []; if (!s.viewers.length) close(key, s);
  });
  system.runInterval(() => {
    for (const [key, s] of open) {
      s.viewers = s.viewers.filter((v) => v.isValid && Math.hypot(v.location.x - s.at.x, v.location.y - s.at.y, v.location.z - s.at.z) < 12);
      let there = false; try { there = step(s); } catch (e) { console.warn(`[UltimateCraft Guns] mod bench: ${e}`); }
      if (!there || !s.viewers.length) close(key, s);
    }
  }, 1);
  system.runInterval(() => { // until a minute after the bench was used
    if (!recent.size) return; for (const p of world.getAllPlayers()) if (recent.has(p.id)) tidy(p);
    for (const [id, t] of recent) if (system.currentTick - t > 1200 && ![...open.values()].some((s) => s.viewers.some((v) => v.id === id))) { recent.delete(id); debts.delete(id); }
  }, 10);
  world.afterEvents.playerBreakBlock.subscribe(({ brokenBlockPermutation, block }) => { if (brokenBlockPermutation.type.id !== BENCH) return; const dim = block.dimension, at = block.center(); sweepDrops(dim, at); system.runTimeout(() => sweepDrops(dim, at), 2); });
}
