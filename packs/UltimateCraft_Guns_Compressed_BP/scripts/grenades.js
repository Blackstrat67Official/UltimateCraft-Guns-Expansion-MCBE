// UltimateCraft: Guns Expansion - hand grenades. Numbers are in GRENADES (scripts/config.js): fuse and duration in seconds, distances in blocks
import { world, system, ItemStack, EquipmentSlot, EntityDamageCause, GameMode } from "@minecraft/server";
import { GRENADES, EXPLOSIONS } from "./config.js";
import { worldRules } from "./settings.js";
import { perksOf, shieldFromBlast } from "./gear.js";

const NS = "arsenale:", RELEASE = 12; // tick of the animation in which the grenade leaves the hand
/** @type {{ playSound: Function, hurt: Function, isTarget: Function, particle: Function, farAway: Function, throughVest: Function, isCreative: Function, playOnce: Function, showCount: Function, using: Function }} */
let game;
export const setupGrenades = (tools) => { game = tools; };

const attempt = (f) => { try { return f(); } catch { return undefined; } };
const add = (a, b, k = 1) => ({ x: a.x + b.x * k, y: a.y + b.y * k, z: a.z + b.z * k });
const length = (v) => Math.hypot(v.x, v.y, v.z);
const distance = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
const unit = (v) => { const l = length(v) || 1; return { x: v.x / l, y: v.y / l, z: v.z / l }; };
const sound = (dim, id, at, volume = 1, pitch = 1) => attempt(() => dim.playSound(`arsenale.${id}`, at, { volume, pitch: pitch * (.96 + Math.random() * .08) }));
const solid = { includeLiquidBlocks: false, includePassableBlocks: false };
/** nothing solid between the two points */
function clear(dim, from, to) {
  const d = distance(from, to); if (d < .6) return true;
  return !attempt(() => dim.getBlockFromRay(from, unit(add(to, from, -1)), { maxDistance: d - .3, ...solid }));
}
const eyes = (e) => attempt(() => e.getHeadLocation()) ?? e.location;

// ---------------------------------------------------------------- throwing
const busy = new Map(); // tick in which the player can throw again
/** @returns {boolean} true if a grenade is on its way */
export function throwGrenade(p, id) {
  const now = system.currentTick; if (now < (busy.get(p.id) ?? 0)) return false;
  busy.set(p.id, now + 25); attempt(() => p.startItemCooldown(`${NS}granata`, 26));
  game.playOnce(p, "granata.lancio", "azione", 0); game.playSound(p, "arsenale.gran_spoletta", .9);
  system.runTimeout(() => attempt(() => {
    const hand = p.isValid && p.getComponent("minecraft:equippable")?.getEquipmentSlot(EquipmentSlot.Mainhand); if (!hand || hand.typeId !== NS + id) return;
    if (!game.isCreative(p)) { if (hand.amount > 1) hand.amount -= 1; else hand.setItem(undefined); }
    const g = GRENADES[id], eye = p.getHeadLocation(), look = p.getViewDirection(), v = p.getVelocity(), force = p.isSneaking ? .5 : 1.12;
    const ahead = attempt(() => p.dimension.getBlockFromRay(eye, look, { maxDistance: .9, ...solid })) ? .1 : .7, from = add(add(eye, look, ahead), { x: 0, y: -.15, z: 0 });
    const e = p.dimension.spawnEntity(/** @type {any} */ (`${NS}${id}_lanciata`), from), push = { x: look.x * force + v.x * .6, y: look.y * force + (p.isSneaking ? .1 : .14), z: look.z * force + v.z * .6 };
    e.applyImpulse(push); flying.push({ e, g, id, p, dim: p.dimension, at: from, v: push, age: 0, free: 3, lost: 0 });
    game.playSound(p, "arsenale.gran_lancio", .7); game.showCount(p, id);
  }), RELEASE);
  return true;
}
/** how many of this grenade the player carries */
export function countGrenades(p, id) {
  const c = p.getComponent("minecraft:inventory")?.container; let n = 0; if (c) for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it?.typeId === NS + id) n += it.amount; } return n;
}

// ---------------------------------------------------------------- flight: the game moves the entity, the script makes it bounce
// Slowing down is not proof of a contact: the entity can lose a tick in mid-air. A contact counts only if a block or a target is really there.
const flying = [], HALF = .12;
const middle = (at) => ({ x: at.x, y: at.y + HALF, z: at.z });
/** a solid surface right next to the grenade, on that side */
function touches(dim, c, axis, sign) {
  const d = { x: 0, y: 0, z: 0 }, [a, b] = ["x", "y", "z"].filter((k) => k !== axis); d[axis] = sign;
  return [[0, 0], [1, 1], [1, -1], [-1, 1], [-1, -1]].some(([m, n]) => attempt(() => dim.getBlockFromRay({ ...c, [a]: c[a] + m * .1, [b]: c[b] + n * .1 }, d, { maxDistance: HALF + .2, ...solid })));
}
/** what the grenade meets on the way it is going */
function meets(o, from, way) {
  const reach = length(way) + .2, d = unit(way), b = attempt(() => o.dim.getBlockFromRay(from, d, { maxDistance: reach, ...solid })), wall = b ? distance(add(b.block.location, b.faceLocation), from) : Infinity;
  const near = attempt(() => o.dim.getEntitiesFromRay(from, d, { maxDistance: reach }))?.find((h) => h.distance < wall && h.entity.id !== o.p.id && h.entity.id !== o.e.id && game.isTarget(h.entity, o.p));
  if (near) return { at: add(from, d, near.distance), face: "" }; return b ? { at: add(from, d, Math.max(0, wall - .1)), face: b.face } : undefined;
}
function fly(o) {
  const { e, g } = o; if (!e.isValid) return false;
  const ticks = ++o.age, at = e.location, now = e.getVelocity(), c = middle(at), was = o.v, moved = add(at, o.at, -1);
  if ((g.kind === "impact" || g.kind === "fire") && length(was) > .03) { const m = meets(o, middle(o.at), was); if (m && (g.kind === "impact" || m.face === "Up" || !m.face)) { burst(o, add(m.at, { x: 0, y: -HALF, z: 0 })); return false; } }
  const v = { ...now }, stopped = (k) => Math.min(Math.abs(now[k]), Math.abs(moved[k])) < Math.abs(was[k]) * .3; let hit = "", lost = false;
  const against = (k) => { if (touches(o.dim, c, k, Math.sign(was[k]))) return true; lost = true; return false; };
  if (ticks >= o.free) { // not right after a push, when the entity has not started to move yet
    for (const k of ["x", "z"]) if (Math.abs(was[k]) > .09 && stopped(k) && against(k)) { v[k] = -was[k] * .42; hit = "wall"; }
    if (was.y < -.1 && stopped("y")) { if (against("y")) { v.y = was.y < -.2 ? -was.y * .36 : 0; v.x = (hit ? v.x : was.x) * .66; v.z = (hit ? v.z : was.z) * .66; hit = "floor"; } }
    else if (was.y > .16 && stopped("y") && against("y")) { v.y = -was.y * .3; hit = hit || "wall"; }
    if (!hit && g.kind === "impact" && length(moved) < .02 && touches(o.dim, c, "y", -1)) hit = "floor"; // dropped at the feet
  }
  if (lost && !hit && ++o.lost < 6) { o.at = at; return true; } // a lost tick: the speed it had still counts
  if (lost && o.lost >= 6) hit = hit || "floor"; // caught in something that is not solid, like a cobweb
  o.lost = 0;
  if (hit) {
    if (g.kind === "impact") { burst(o, at); return false; }
    o.free = ticks + 3; if (length(was) > .14) sound(o.dim, "gran_rimbalzo", at, Math.min(1, .3 + length(was)));
    e.clearVelocity(); if (length(v) > .05) e.applyImpulse(v);
  }
  o.v = hit ? v : now; o.at = at;
  if (ticks >= g.fuse * 20) { burst(o, at); return false; } return true;
}
system.runInterval(() => {
  for (let i = flying.length - 1; i >= 0; i--) if (!attempt(() => fly(flying[i]))) flying.splice(i, 1);
  for (let i = zones.length - 1; i >= 0; i--) { const z = zones[i]; attempt(() => z.run(z)); if (++z.age >= z.ticks) zones.splice(i, 1); }
});
world.afterEvents.entityLoad.subscribe(({ entity }) => { if (attempt(() => entity.typeId.endsWith("_lanciata"))) attempt(() => entity.remove()); }); // left over from a closed world
world.beforeEvents.playerLeave.subscribe(({ player }) => { busy.delete(player.id); });

// ---------------------------------------------------------------- bursting
const KINDS = { frag: explode, impact: explode, smoke, flash, fire, gas };
function burst(o, at) { if (o.p.isValid) game.using(o.p, o.id); const centre = add(at, { x: 0, y: .2, z: 0 }); attempt(() => o.e.remove()); attempt(() => KINDS[o.g.kind](o, centre)); }

/** @param {{ dim: any, g: any, p: any }} o */
export function explode(o, at) {
  const { dim, g, p } = o; shieldFromBlast(dim, at, g.radius);
  const options = { breaksBlocks: g.kind === "charge" ? (worldRules().openWalls && attempt(() => world.gameRules.tntExplodes) !== false) : worldRules().breakBlocks, causesFire: EXPLOSIONS.causeFire, allowUnderwater: true };
  attempt(() => dim.createExplosion(at, g.radius, p.isValid ? { ...options, source: p } : options));
  attempt(() => dim.spawnParticle("minecraft:huge_explosion_emitter", at)); sound(dim, "esplosione", at, 4, 1.08); game.farAway(dim, at, "arsenale.esplosione_lontana", 1);
  for (let i = 0; i < 16; i++) { // shrapnel: one ray each, to draw the streaks and the marks on the walls
    const a = i * 2.4, y = 1 - (i + .5) / 9, r = Math.sqrt(Math.max(0, 1 - y * y)), d = { x: Math.cos(a) * r, y, z: Math.sin(a) * r }, b = attempt(() => dim.getBlockFromRay(at, d, { maxDistance: g.reach, ...solid }));
    const end = b ? distance(add(b.block.location, b.faceLocation), at) : g.reach; game.particle(dim, "tracciante", add(at, d, .3), d, { vel: 60, vita: Math.max(.02, end / 60) });
    if (b) { const q = add(add(b.block.location, b.faceLocation), d, -.02), n = { Up: [0, 1, 0], Down: [0, -1, 0], North: [0, 0, -1], South: [0, 0, 1], East: [1, 0, 0], West: [-1, 0, 0] }[b.face] ?? [0, 1, 0]; game.particle(dim, "foro", q, { x: n[0], y: n[1], z: n[2] }); }
  }
  for (const e of attempt(() => dim.getEntities({ location: at, maxDistance: g.reach })) ?? []) {
    if (!game.isTarget(e, p)) continue; const d = distance(eyes(e), at); if (!clear(dim, at, eyes(e)) && !clear(dim, at, add(e.location, { x: 0, y: .3, z: 0 }))) continue;
    if (game.hurt(e, g.shrapnel * Math.max(.3, 1 - d / g.reach * .7) * game.throughVest(e), p)) game.particle(dim, "colpito", eyes(e), unit(add(eyes(e), at, -1)));
  }
  for (const q of dim.getPlayers({ location: at, maxDistance: 16 })) attempt(() => q.runCommand("camerashake add @s 0.35 0.4 positional"));
}
function flash(o, at) {
  const { dim, g, p } = o; sound(dim, "gran_lampo", at, 4); game.farAway(dim, at, "arsenale.lontano_pistola", 1); attempt(() => dim.spawnParticle(`${NS}lampo`, at));
  for (const q of dim.getPlayers({ location: at, maxDistance: g.radius })) {
    const eye = q.getHeadLocation(), d = distance(eye, at); if (perksOf(q).head === "mastiff_helmet" || !clear(dim, at, eye)) continue;
    const look = q.getViewDirection(), to = unit(add(at, eye, -1)), facing = look.x * to.x + look.y * to.y + look.z * to.z, k = (facing > .3 ? 1 : .3) * (1 - d / g.radius * .55);
    attempt(() => q.camera.fade({ fadeColor: { red: 1, green: 1, blue: 1 }, fadeTime: { fadeInTime: 0, holdTime: 2.2 * k, fadeOutTime: 2.4 * k } })); attempt(() => q.playSound("arsenale.gran_acufene", { volume: Math.min(1, .35 + k) }));
  }
  for (const e of attempt(() => dim.getEntities({ location: at, maxDistance: g.radius * .7 })) ?? []) {
    if (e.typeId === "minecraft:player" || !game.isTarget(e, p) || !clear(dim, at, eyes(e))) continue;
    attempt(() => e.addEffect("slowness", 90, { amplifier: 6, showParticles: false })); attempt(() => e.addEffect("weakness", 90, { amplifier: 4 }));
  }
}

// ---------------------------------------------------------------- clouds and flames
const zones = [];
const zone = (o, at, run) => zones.push({ dim: o.dim, p: o.p, g: o.g, at, run, age: 0, ticks: o.g.lasts * 20, spots: [], cloud: o.g.kind === "smoke" || o.g.kind === "gas" ? o.g.kind : "" });
const inside = (z, down = 2) => (attempt(() => z.dim.getEntities({ location: z.at, maxDistance: z.g.radius + 1 })) ?? []).filter((e) => Math.hypot(e.location.x - z.at.x, e.location.z - z.at.z) < z.g.radius && Math.abs(e.location.y - z.at.y) < down + 1);
/** A cloud is a single particle emitter, called again every two seconds: few large puffs that last long. Many small ones cover each other and weigh on phones.
 * With more than two clouds in the world each one thins out a little */
function puff(z, name, rate) {
  const start = z.age === 0; if (!start && (z.age < 20 || (z.age - 20) % 40)) return; const left = z.ticks - z.age; if (left < 30) return;
  const clouds = zones.filter((q) => q.cloud).length; if (clouds > 2) rate *= 2 / clouds;
  game.particle(z.dim, name, z.at, { x: 0, y: 1, z: 0 }, start ? { raggio: z.g.radius * .45, ritmo: rate * 2, durata: 1 } : { raggio: z.g.radius * .85, ritmo: left < 70 ? rate / 2 : rate, durata: 2 });
}
/** a second grenade in the same cloud makes it last longer, instead of adding another cloud on top */
function sameCloud(o, at, kind) { const old = zones.find((z) => z.cloud === kind && z.dim.id === o.dim.id && distance(z.at, at) < o.g.radius * .6); if (!old) return false; if (old.age > 60) old.age = 20; old.p = o.p; return true; }
function smoke(o, at) {
  sound(o.dim, "gran_fumo", at, 1.5); if (sameCloud(o, at, "smoke")) return;
  zone(o, at, (z) => {
    puff(z, "nube_fumo", 6.5); if (z.age % 50 === 0 && z.age && z.ticks - z.age > 60) sound(z.dim, "gran_fumo", z.at, .7);
    if (z.age % 20 === 10) for (const e of inside(z, 3)) if (e.typeId !== "minecraft:player" && attempt(() => e.matches({ families: ["monster"] }))) { attempt(() => e.addEffect("slowness", 40, { amplifier: 2, showParticles: false })); attempt(() => e.addEffect("weakness", 40, { amplifier: 1, showParticles: false })); }
  });
}
function gas(o, at) {
  sound(o.dim, "gran_fumo", at, 1.5, .85); if (sameCloud(o, at, "gas")) return;
  zone(o, at, (z) => {
    puff(z, "nube_gas", 4.5); if (z.age % 50 === 0 && z.age && z.ticks - z.age > 60) sound(z.dim, "gran_fumo", z.at, .6, .85);
    if (z.age % 20 !== 10) return;
    for (const e of inside(z, 3)) {
      if (e.typeId === "minecraft:player") { const q = /** @type {any} */ (e); if (perksOf(q).breathes || (q.id !== z.p.id && !world.gameRules.pvp)) continue; attempt(() => q.addEffect("poison", 60, { amplifier: 1 })); attempt(() => q.addEffect("nausea", 140)); }
      else if (game.isTarget(e, z.p)) { game.hurt(e, 2.5, z.p, true); attempt(() => e.addEffect("slowness", 40, { amplifier: 1, showParticles: false })); }
    }
  });
}
function fire(o, at) {
  const { dim, g } = o, wet = (q) => attempt(() => dim.getBlock(q)?.isLiquid) === true;
  if (wet(at)) { sound(dim, "gran_fumo", at, 1); return; }
  const small = g.radius < 2, count = small ? 7 : 26; if (!small) { sound(dim, "gran_vampata", at, 2.5); attempt(() => dim.spawnParticle(`${NS}lampo`, at)); }
  zone(o, at, (z) => {
    if (!z.spots.length) for (let i = 0; i < count; i++) { // where the flames stand: on the ground, not behind walls
      const a = i * 2.4, r = g.radius * Math.sqrt((i + .5) / count), q = { x: at.x + Math.cos(a) * r, y: at.y + .9, z: at.z + Math.sin(a) * r }, b = attempt(() => dim.getBlockFromRay(q, { x: 0, y: -1, z: 0 }, { maxDistance: 4, ...solid }));
      const spot = b ? { x: q.x, y: b.block.location.y + b.faceLocation.y, z: q.z } : undefined; if (spot && !wet(add(spot, { x: 0, y: .2, z: 0 })) && clear(dim, add(at, { x: 0, y: .5, z: 0 }), add(spot, { x: 0, y: .4, z: 0 }))) z.spots.push(spot);
    }
    if (!z.spots.length) { z.age = z.ticks; return; }
    const fading = z.ticks - z.age < 40;
    if (z.age % 3 === 0) for (let i = 0; i < (small ? 2 : fading ? 3 : 8); i++) attempt(() => dim.spawnParticle(`${NS}fiammata`, add(z.spots[Math.random() * z.spots.length | 0], { x: (Math.random() - .5) * .8, y: .1, z: (Math.random() - .5) * .8 })));
    if (z.age % 45 === 0 && !fading && !small) sound(dim, "gran_fuoco", at, 1.2);
    if (z.age % 10 === 5) for (const e of inside(z, 1)) {
      if (e.typeId === "minecraft:player") { const q = /** @type {any} */ (e); if (perksOf(q).fireproof || q.getGameMode() === GameMode.Creative || q.getGameMode() === GameMode.Spectator || (q.id !== z.p.id && !world.gameRules.pvp)) continue; attempt(() => q.setOnFire(3, true)); attempt(() => q.applyDamage(2, { cause: EntityDamageCause.fire })); }
      else if (game.isTarget(e, z.p)) { attempt(() => e.setOnFire(4, true)); game.hurt(e, 2, z.p, true); }
    }
  });
}
/** a small patch of flames, left by the flamethrower; the same spot only burns longer */
export function burnGround(p, dim, at, radius, lasts) {
  const old = zones.find((z) => z.patch && z.dim.id === dim.id && distance(z.at, at) < radius); if (old) { old.age = Math.min(old.age, 5); return; }
  if (zones.filter((z) => z.patch).length >= 24) return; const before = zones.length; fire({ dim, p, g: { radius, lasts } }, at); if (zones.length > before) zones[zones.length - 1].patch = true;
}
