// UltimateCraft: Guns Expansion - plastic explosive and its detonator. Numbers are in GRENADES.gr_sticky and DETONATOR (scripts/config.js)
import { world, system, ItemStack, EquipmentSlot, BlockPermutation } from "@minecraft/server";
import { GRENADES, DETONATOR } from "./config.js";
import { bar } from "./gear.js";
import { explode } from "./grenades.js";

const NS = "arsenale:", ITEM = "gr_sticky", BLOCK = `${NS}plastic_charge`, REACH = 4.5, SAVED = "ucge_charges", TURNS = ["North", "West", "South", "East"];
/** @type {{ playSound: Function, playOnce: Function, particle: Function, isCreative: Function, count: Function, held: Function, using: Function }} */
let game;
export const setupCharges = (tools) => { game = tools; };
export const isDetonator = (id) => id === "detonator";
const attempt = (f) => { try { return f(); } catch { return undefined; } };
const add = (a, b, k = 1) => ({ x: a.x + b.x * k, y: a.y + b.y * k, z: a.z + b.z * k });
const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
const NORMALS = { Up: { x: 0, y: 1, z: 0 }, Down: { x: 0, y: -1, z: 0 }, North: { x: 0, y: 0, z: -1 }, South: { x: 0, y: 0, z: 1 }, East: { x: 1, y: 0, z: 0 }, West: { x: -1, y: 0, z: 0 } };
const sound = (dim, id, at, volume = 1, pitch = 1) => attempt(() => dim.playSound(`arsenale.${id}`, at, { volume, pitch }));
const busy = new Map();
const ready = (p, ticks) => { const now = system.currentTick; if (now < (busy.get(p.id) ?? 0)) return false; busy.set(p.id, now + ticks); return true; };
const write = (p, hud, text) => attempt(() => bar(p, `ars:${String(hud).padStart(3, "0")}${text}`));

// Every charge is a block. Blocks remember nothing by themselves: who placed them is written in the world
/** @typedef {{ owner: string, dim: string, x: number, y: number, z: number, face: string, leaving?: boolean }} Charge */
/** @type {Map<string, Charge> | undefined} */ let known;
const keyOf = (dim, l) => `${dim}|${l.x}|${l.y}|${l.z}`;
function charges() {
  if (known) return known; known = new Map();
  try { for (const [owner, dim, x, y, z, face] of JSON.parse(/** @type {string} */ (world.getDynamicProperty(SAVED) ?? "[]"))) known.set(keyOf(dim, { x, y, z }), { owner, dim, x, y, z, face }); } catch { /* first time, or damaged */ }
  return known;
}
const save = () => attempt(() => world.setDynamicProperty(SAVED, JSON.stringify([...charges().values()].map((c) => [c.owner, c.dim, c.x, c.y, c.z, c.face]))));
const forget = (c) => { charges().delete(keyOf(c.dim, c)); save(); };
const outward = (c) => NORMALS[c.face] ?? NORMALS.Up;
/** a little out of the surface it is stuck to */
const centre = (c) => add({ x: c.x + .5, y: c.y + .5, z: c.z + .5 }, outward(c), -.38);
/** the player's own charges, nearest first */
export function ownCharges(p, range = DETONATOR.range) {
  const dim = p.dimension.id, eye = p.getHeadLocation();
  return [...charges().values()].filter((c) => c.owner === p.id && c.dim === dim && !c.leaving).map((c) => ({ c, far: distance(centre(c), eye) })).filter((q) => q.far <= range).sort((a, b) => a.far - b.far);
}
const FREE = /^minecraft:(air|water|flowing_water|short_grass|fern|deadbush|snow_layer|fire|seagrass|vine)$/;
/** the direction, among the four, the player is looking to */
const heading = (p) => { const d = p.getViewDirection(); return Math.abs(d.x) > Math.abs(d.z) ? (d.x > 0 ? "East" : "West") : d.z > 0 ? "South" : "North"; };
/** puts the block in its place: flat on the floor or on the ceiling, turned like the player, or standing against the wall @returns {boolean} */
function stick(dim, cell, face, turn, owner) {
  const there = dim.getBlock(cell); if (!there || !FREE.test(there.typeId)) return false; const flat = face === "Up" || face === "Down";
  there.setPermutation(BlockPermutation.resolve(BLOCK, { [`${NS}side`]: face === "Up" ? "floor" : face === "Down" ? "ceiling" : "wall", [`${NS}turn`]: TURNS.indexOf(flat ? turn : face) }));
  const l = there.location, c = { owner, dim: dim.id, x: l.x, y: l.y, z: l.z, face }; charges().set(keyOf(c.dim, c), c); save(); return true;
}

// ---------------------------------------------------------------- the charge
export const showCharges = (p, note = "") => { const n = game.isCreative(p) ? "∞" : game.count(p, ITEM); write(p, GRENADES[ITEM].hud, `§f${n}${note}`); };
const surface = (p) => attempt(() => p.dimension.getBlockFromRay(p.getHeadLocation(), p.getViewDirection(), { maxDistance: REACH, includeLiquidBlocks: false, includePassableBlocks: false }));
/** @returns {boolean} true if the hands are at work */
export function placeCharge(p) {
  if (system.currentTick < (busy.get(p.id) ?? 0)) return false; const g = GRENADES[ITEM];
  if (!surface(p)) { showCharges(p, "\n§7No surface in reach"); return false; }
  if (ownCharges(p, 256).length >= g.limit) { showCharges(p, `\n§cLimit: ${g.limit} charges`); return false; }
  ready(p, 24); attempt(() => p.startItemCooldown(`${NS}carica`, 22)); game.playOnce(p, `${ITEM}.uso`, "azione", 0); game.playSound(p, "arsenale.selettore", .6);
  system.runTimeout(() => attempt(() => {
    const hand = p.isValid && p.getComponent("minecraft:equippable")?.getEquipmentSlot(EquipmentSlot.Mainhand), hit = surface(p); if (!hand || hand.typeId !== NS + ITEM) return;
    if (!hit) { showCharges(p, "\n§7No surface in reach"); return; }
    const n = NORMALS[hit.face], dim = p.dimension, cell = add(hit.block.location, n), at = add(add(hit.block.location, hit.faceLocation), n, .1);
    if (hit.block.typeId === BLOCK || !stick(dim, cell, hit.face, heading(p), p.id)) { showCharges(p, "\n§7No room there"); return; }
    if (!game.isCreative(p)) { if (hand.amount > 1) hand.amount -= 1; else hand.setItem(undefined); }
    sound(dim, "gran_adesiva", at, 1); system.runTimeout(() => sound(dim, "gran_bip", at, .7), 7); showCharges(p);
  }), 10);
  return true;
}
/** the owner takes it back by touching it; breaking it works too */
export function takeCharge(p, block) {
  if (!block?.isValid || block.typeId !== BLOCK) return; const c = charges().get(keyOf(block.dimension.id, block.location)); if (c?.leaving) return;
  if (c && c.owner !== p.id) { attempt(() => bar(p, "§7This charge is not yours")); return; }
  const at = block.center(), dim = block.dimension; block.setType("minecraft:air"); if (c) forget(c); sound(dim, "gran_adesiva", at, .7, 1.2); if (game.isCreative(p)) return;
  const left = p.getComponent("minecraft:inventory")?.container?.addItem(new ItemStack(NS + ITEM, 1)); if (left) dim.spawnItem(left, at);
}
world.beforeEvents.playerInteractWithBlock.subscribe((ev) => {
  if (ev.block.typeId !== BLOCK || ev.itemStack?.typeId === `${NS}detonator`) return; ev.cancel = true; const { player: p, block, isFirstEvent } = ev; if (isFirstEvent) system.run(() => attempt(() => takeCharge(p, block)));
});
world.beforeEvents.playerBreakBlock.subscribe((ev) => {
  if (ev.block.typeId !== BLOCK) return; const c = charges().get(keyOf(ev.dimension.id, ev.block.location)), p = ev.player; if (!c || c.owner === p.id) return;
  ev.cancel = true; system.run(() => attempt(() => bar(p, "§7This charge is not yours")));
});
world.afterEvents.playerBreakBlock.subscribe(({ brokenBlockPermutation: was, block, dimension }) => { if (was.type.id !== BLOCK) return; const c = charges().get(keyOf(dimension.id, block.location)); if (c) forget(c); });
world.afterEvents.playerPlaceBlock.subscribe(({ player, block }) => { // the block itself, picked in creative
  if (block.typeId === BLOCK) { const l = block.location; charges().set(keyOf(block.dimension.id, l), { owner: player.id, dim: block.dimension.id, x: l.x, y: l.y, z: l.z, face: "Up" }); save(); }
});

// ---------------------------------------------------------------- the detonator
export function showDetonator(p, note) {
  const own = ownCharges(p); write(p, DETONATOR.hud, `§f${own.length}${note ?? (own.length ? `\n§7${own[0].far.toFixed(0)} m` : "\n§7No charges near")}`);
}
export function detonate(p) {
  if (!ready(p, 20)) return false; const aimed = p.isSneaking;
  attempt(() => p.startItemCooldown(`${NS}detonatore`, 18)); game.playOnce(p, "detonator.uso", "azione", 0); game.playSound(p, "arsenale.selettore", .7);
  system.runTimeout(() => attempt(() => {
    if (!p.isValid || !isDetonator(game.held(p))) return; let own = ownCharges(p); game.playSound(p, own.length ? "arsenale.detonatore" : "arsenale.vuoto", 1);
    if (aimed && own.length) { // the one nearest to where the player is looking
      const eye = p.getHeadLocation(), look = p.getViewDirection(), facing = (q) => { const c = centre(q.c), d = distance(c, eye) || 1; return ((c.x - eye.x) * look.x + (c.y - eye.y) * look.y + (c.z - eye.z) * look.z) / d; };
      own = [own.reduce((a, b) => facing(b) > facing(a) ? b : a)];
    }
    own.forEach(({ c }, i) => { c.leaving = true; system.runTimeout(() => attempt(() => blow(p, c)), 3 + i * 2); }); // one after the other, like a chain
    showDetonator(p, own.length ? `\n§e${own.length} fired` : undefined);
  }), 9);
  return true;
}
function blow(p, c) {
  c.leaving = false; const dim = world.getDimension(c.dim), block = dim.getBlock(c); if (!block) return; forget(c); if (block.typeId !== BLOCK) return; // too far away: it stays there
  const at = centre(c), n = outward(c); block.setType("minecraft:air"); if (p.isValid) game.using(p, ITEM); explode({ dim, g: GRENADES[ITEM], p }, add(at, n, .05));
}
/** marks on the screen towards every charge, also through walls; called every other tick while the detonator is held */
export function pointCharges(p) {
  const eye = p.getHeadLocation(), look = p.getViewDirection(), v = p.getVelocity();
  for (const { c: charge, far } of ownCharges(p).slice(0, 16)) {
    const c = centre(charge), d = add(c, eye, -1), l = Math.hypot(d.x, d.y, d.z) || 1; if ((d.x * look.x + d.y * look.y + d.z * look.z) / l < .4) continue;
    const k = Math.min(1.7, l * .8); game.particle(p, "segnale", add(add(eye, d, k / l), v), look, { grande: .05 * k * (far < 12 ? 1.3 : 1) }); // only this player sees it
  }
  if (system.currentTick % 40 === 0) for (const { c } of ownCharges(p, 24)) sound(p.dimension, "gran_bip", centre(c), .5);
}

// ---------------------------------------------------------------- a charge whose support is gone falls off
system.runInterval(() => {
  for (const c of [...charges().values()]) attempt(() => {
    if (c.leaving) return; const dim = world.getDimension(c.dim), block = dim.getBlock(c), base = dim.getBlock(add(c, outward(c), -1)); if (!block || !base) return; // not loaded
    if (block.typeId !== BLOCK) { forget(c); return; } if (!base.isAir && !base.isLiquid) return;
    const at = centre(c); block.setType("minecraft:air"); forget(c); dim.spawnItem(new ItemStack(NS + ITEM, 1), at);
  });
  const seen = new Set(); // charges placed before 3.0.0 were entities: they turn into blocks, or into the item if there is no room
  for (const p of world.getAllPlayers()) {
    if (seen.has(p.dimension.id)) continue; seen.add(p.dimension.id);
    for (const e of attempt(() => p.dimension.getEntities({ type: `${NS}charge` })) ?? []) attempt(() => {
      const face = /** @type {string} */ (e.getDynamicProperty("ucge_face") ?? "Up"), owner = /** @type {string} */ (e.getDynamicProperty("ucge_owner") ?? ""), n = NORMALS[face] ?? NORMALS.Up, l = add(e.location, n, .2), dim = e.dimension;
      const cell = { x: Math.floor(l.x), y: Math.floor(e.location.y + (face === "Up" ? .2 : face === "Down" ? 0 : .2)), z: Math.floor(l.z) }; if (!dim.getBlock(cell)) return;
      e.remove(); if (!stick(dim, cell, face, "North", owner)) dim.spawnItem(new ItemStack(NS + ITEM, 1), l);
    });
  }
}, 30);
world.beforeEvents.playerLeave.subscribe(({ player }) => { busy.delete(player.id); });
