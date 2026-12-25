// UltimateCraft: Guns Expansion - plastic explosive and its detonator. Numbers are in GRENADES.gr_sticky and DETONATOR (scripts/config.js)
import { world, system, ItemStack, EquipmentSlot } from "@minecraft/server";
import { GRENADES, DETONATOR } from "./config.js";
import { explode } from "./grenades.js";

const NS = "arsenale:", ITEM = "gr_sticky", ENTITY = `${NS}charge`, REACH = 4.5, OWNER = "ucge_owner", BASE = "ucge_base", FACE = "ucge_face";
/** @type {{ playSound: Function, playOnce: Function, particle: Function, isCreative: Function, count: Function, held: Function, using: Function }} */
let game;
export const setupCharges = (tools) => { game = tools; };
export const isDetonator = (id) => id === "detonator";
const attempt = (f) => { try { return f(); } catch { return undefined; } };
const add = (a, b, k = 1) => ({ x: a.x + b.x * k, y: a.y + b.y * k, z: a.z + b.z * k });
const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
const NORMALS = { Up: { x: 0, y: 1, z: 0 }, Down: { x: 0, y: -1, z: 0 }, North: { x: 0, y: 0, z: -1 }, South: { x: 0, y: 0, z: 1 }, East: { x: 1, y: 0, z: 0 }, West: { x: -1, y: 0, z: 0 } };
const YAW = { South: 0, West: 90, North: 180, East: -90 };
const LOWER = { Up: 0, Down: .4 }; // the entity stands a little lower than the point of contact (walls .2), the model makes up for it
const sound = (dim, id, at, volume = 1, pitch = 1) => attempt(() => dim.playSound(`arsenale.${id}`, at, { volume, pitch }));
const busy = new Map(), leaving = new Set(); // charges already told to explode
const ready = (p, ticks) => { const now = system.currentTick; if (now < (busy.get(p.id) ?? 0)) return false; busy.set(p.id, now + ticks); return true; };
const write = (p, hud, text) => attempt(() => p.onScreenDisplay.setActionBar(`ars:${String(hud).padStart(3, "0")}${text}`));

/** where the charge really is, and the direction away from the wall */
const outward = (e) => NORMALS[/** @type {string} */ (e.getDynamicProperty(FACE))] ?? NORMALS.Up;
const centre = (e) => { const f = e.getDynamicProperty(FACE); return add(add(e.location, { x: 0, y: LOWER[f] ?? .2, z: 0 }), outward(e), .15); };
/** the player's own charges, nearest first */
export function ownCharges(p, range = DETONATOR.range) {
  return (attempt(() => p.dimension.getEntities({ type: ENTITY, location: p.location, maxDistance: range })) ?? []).filter((e) => !leaving.has(e.id) && e.getDynamicProperty(OWNER) === p.id)
    .map((e) => ({ e, far: distance(e.location, p.getHeadLocation()) })).sort((a, b) => a.far - b.far);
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
    const n = NORMALS[hit.face], at = add(add(hit.block.location, hit.faceLocation), n, .01), flat = hit.face === "Up" || hit.face === "Down", dim = p.dimension;
    const e = dim.spawnEntity(/** @type {any} */ (ENTITY), { x: at.x, y: at.y - (LOWER[hit.face] ?? .2), z: at.z }, { initialPersistence: true, initialRotation: flat ? p.getRotation().y : YAW[hit.face] });
    e.setProperty(`${NS}face`, hit.face === "Up" ? 1 : hit.face === "Down" ? 2 : 0); e.setDynamicProperty(OWNER, p.id); e.setDynamicProperty(BASE, hit.block.location); e.setDynamicProperty(FACE, hit.face);
    if (!game.isCreative(p)) { if (hand.amount > 1) hand.amount -= 1; else hand.setItem(undefined); }
    sound(dim, "gran_adesiva", at, 1); system.runTimeout(() => sound(dim, "gran_bip", at, .7), 7); showCharges(p);
  }), 10);
  return true;
}
/** the owner takes it back by hitting or touching it */
export function takeCharge(p, e) {
  if (e.typeId !== ENTITY || !e.isValid || leaving.has(e.id)) return;
  if (e.getDynamicProperty(OWNER) !== p.id) { attempt(() => p.onScreenDisplay.setActionBar("§7This charge is not yours")); return; }
  const at = centre(e), dim = e.dimension; e.remove(); sound(dim, "gran_adesiva", at, .7, 1.2); if (game.isCreative(p)) return;
  const left = p.getComponent("minecraft:inventory")?.container?.addItem(new ItemStack(NS + ITEM, 1)); if (left) dim.spawnItem(left, at);
}
world.beforeEvents.playerInteractWithEntity.subscribe((ev) => { if (ev.target.typeId !== ENTITY) return; ev.cancel = true; const { player: p, target: e } = ev; system.run(() => attempt(() => takeCharge(p, e))); });
world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: p, hitEntity: e }) => { if (e.isValid && e.typeId === ENTITY && p.typeId === "minecraft:player") attempt(() => takeCharge(/** @type {any} */ (p), e)); });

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
      const eye = p.getHeadLocation(), look = p.getViewDirection(), facing = ({ e }) => { const c = centre(e), d = distance(c, eye) || 1; return ((c.x - eye.x) * look.x + (c.y - eye.y) * look.y + (c.z - eye.z) * look.z) / d; };
      own = [own.reduce((a, b) => facing(b) > facing(a) ? b : a)];
    }
    own.forEach(({ e }, i) => { leaving.add(e.id); system.runTimeout(() => attempt(() => blow(p, e)), 3 + i * 2); }); // one after the other, like a chain
    showDetonator(p, own.length ? `\n§e${own.length} fired` : undefined);
  }), 9);
  return true;
}
function blow(p, e) {
  leaving.delete(e.id); if (!e.isValid) return; const dim = e.dimension, at = centre(e), n = outward(e); e.remove(); if (p.isValid) game.using(p, ITEM);
  explode({ dim, g: GRENADES[ITEM], p }, add(at, n, .05));
}
/** marks on the screen towards every charge, also through walls; called every other tick while the detonator is held */
export function pointCharges(p) {
  const eye = p.getHeadLocation(), look = p.getViewDirection(), v = p.getVelocity();
  for (const { e, far } of ownCharges(p).slice(0, 16)) {
    const c = centre(e), d = add(c, eye, -1), l = Math.hypot(d.x, d.y, d.z) || 1; if ((d.x * look.x + d.y * look.y + d.z * look.z) / l < .4) continue;
    const k = Math.min(1.7, l * .8); game.particle(p, "segnale", add(add(eye, d, k / l), v), look, { grande: .05 * k * (far < 12 ? 1.3 : 1) }); // only this player sees it
  }
  if (system.currentTick % 40 === 0) for (const { e } of ownCharges(p, 24)) sound(p.dimension, "gran_bip", centre(e), .5);
}

// ---------------------------------------------------------------- a charge whose block is gone falls off
system.runInterval(() => {
  const seen = new Set();
  for (const p of world.getAllPlayers()) {
    if (seen.has(p.dimension.id)) continue; seen.add(p.dimension.id);
    for (const e of attempt(() => p.dimension.getEntities({ type: ENTITY })) ?? []) attempt(() => {
      if (leaving.has(e.id)) return; const base = /** @type {any} */ (e.getDynamicProperty(BASE)), b = base ? e.dimension.getBlock(base) : undefined; if (base && !b) return; // not loaded
      if (b && !b.isAir && !b.isLiquid) return; const at = centre(e), dim = e.dimension; e.remove(); if (base) dim.spawnItem(new ItemStack(NS + ITEM, 1), at);
    });
  }
}, 30);
world.beforeEvents.playerLeave.subscribe(({ player }) => { busy.delete(player.id); });
