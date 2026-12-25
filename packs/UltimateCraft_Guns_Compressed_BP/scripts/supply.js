// UltimateCraft: Guns Expansion - flares and the supply crates they call. Contents and waiting time are in SUPPLY (scripts/config.js)
import { world, system, ItemStack } from "@minecraft/server";
import { SUPPLY, GUNS, UNIQUES } from "./config.js";
import { worldRules } from "./settings.js";

const NS = "arsenale:", CRATE = `${NS}supply_crate`, LANDED = `${NS}landed`, LIGHTS = "ucge_lights";
/** @type {{ hurt: Function, isTarget: Function, particle: Function, playSound: Function, farAway: Function }} */
let game;
export const setupSupply = (tools) => { game = tools; };
const attempt = (f) => { try { return f(); } catch { return undefined; } };
const sound = (dim, id, at, volume = 1, pitch = 1) => attempt(() => dim.playSound(`arsenale.${id}`, at, { volume, pitch }));
const between = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const tell = (p, text) => attempt(() => p.sendMessage(`§eSupply§r  ${text}`));

// ---------------------------------------------------------------- light: invisible light blocks in the air, taken away when the flare goes out
/** @type {{ dim: string, x: number, y: number, z: number, until: number }[]} */
const lights = [];
const saveLights = () => attempt(() => world.setDynamicProperty(LIGHTS, lights.length ? JSON.stringify(lights.map((l) => [l.dim, l.x, l.y, l.z])) : undefined));
function lightUp(dim, at, ticks) {
  const until = system.currentTick + ticks, place = (x, y, z) => { const b = attempt(() => dim.getBlock({ x, y, z })); if (b?.isAir && attempt(() => { b.setType("minecraft:light_block_14"); return true; })) lights.push({ dim: dim.id, x: b.location.x, y: b.location.y, z: b.location.z, until }); };
  place(at.x, at.y, at.z);
  for (let i = 0; i < 9; i++) { // a ring close to the ground, so that the light reaches it
    const a = i / 8 * Math.PI * 2, r = i === 8 ? 0 : 10, x = at.x + Math.cos(a) * r, z = at.z + Math.sin(a) * r, down = attempt(() => dim.getBlockFromRay({ x, y: at.y + .5, z }, { x: 0, y: -1, z: 0 }, { maxDistance: 48, includeLiquidBlocks: true, includePassableBlocks: false }));
    if (down) place(x, Math.min(at.y, down.block.location.y + 4), z);
  }
  saveLights();
}
function putOut(all = false) {
  let changed = false;
  for (let i = lights.length - 1; i >= 0; i--) { const l = lights[i]; if (!all && system.currentTick < l.until) continue; const b = attempt(() => world.getDimension(l.dim).getBlock(l)); if (!b) continue; if (/light_block/.test(b.typeId)) attempt(() => b.setType("minecraft:air")); lights.splice(i, 1); changed = true; }
  if (changed) saveLights();
}
system.run(() => attempt(() => { const v = world.getDynamicProperty(LIGHTS); if (typeof v === "string") for (const [dim, x, y, z] of JSON.parse(v)) lights.push({ dim, x, y, z, until: 0 }); })); // left on when the world was closed

// ---------------------------------------------------------------- the flare
const flares = [];
const WHITE = { r: 1, g: .95, b: .8 }, RED = { r: 1, g: .22, b: .16 };
export function launchFlare(p, supply, flight, from, dir, damage) {
  flares.push({ p, dim: p.dimension, supply, flight, damage, at: from, v: { x: dir.x * flight.speed, y: dir.y * flight.speed, z: dir.z * flight.speed }, age: 0, glow: 0, color: supply ? RED : WHITE });
}
function burst(f, onGround) {
  f.glow = f.supply ? 220 : 600; f.onGround = onGround; f.v = { x: 0, y: onGround ? 0 : -.035, z: 0 }; sound(f.dim, "razzo_scoppio", f.at, 3); if (!onGround) for (let i = 0; i < 6; i++) game.particle(f.dim, "vampa", f.at, { x: 0, y: 0, z: 0 });
  if (f.supply) callSupply(f); else lightUp(f.dim, f.at, f.glow);
}
/** @returns {boolean} false when it is over */
function step(f) {
  f.age++; const { dim, at, v } = f;
  if (f.glow > 0) {
    if (f.age % 2 === 0) game.particle(dim, "bagliore", at, { x: 0, y: 0, z: 0 }, { grande: 1.5, ...f.color }); if (f.age % 5 === 0) game.particle(dim, f.supply ? "fumo_rosso" : "scia", at, { x: 0, y: .4, z: 0 }); if (f.age % 60 === 0) sound(dim, "gran_fumo", at, .5, 1.5);
    if (!f.onGround) { const next = attempt(() => dim.getBlock({ x: at.x, y: at.y - .6, z: at.z })); if (next && !next.isAir && !/light_block/.test(next.typeId)) f.v.y = 0; f.at = { x: at.x, y: at.y + f.v.y, z: at.z }; }
    return --f.glow > 0;
  }
  const speed = Math.hypot(v.x, v.y, v.z), d = { x: v.x / speed, y: v.y / speed, z: v.z / speed }, wall = dim.getBlockFromRay(at, d, { maxDistance: speed, includeLiquidBlocks: true, includePassableBlocks: false }); let reach = speed;
  if (wall) { const q = wall.block.location, w = wall.faceLocation; reach = Math.hypot(q.x + w.x - at.x, q.y + w.y - at.y, q.z + w.z - at.z); }
  const hit = dim.getEntitiesFromRay(at, d, { maxDistance: Math.max(.3, reach) }).filter((h) => game.isTarget(h.entity, f.p) && h.distance <= reach + .1)[0], to = (k) => ({ x: at.x + d.x * k, y: at.y + d.y * k, z: at.z + d.z * k });
  if (hit) { const e = hit.entity; if (game.hurt(e, f.damage, f.p)) attempt(() => e.setOnFire(8, true)); f.at = to(Math.max(0, hit.distance - .3)); burst(f, false); f.v.y = -.2; return true; }
  if (wall) { if (wall.block.isLiquid) { sound(dim, "gran_fumo", at, .6, 2); return false; } f.at = to(Math.max(0, reach - .25)); burst(f, true); return true; }
  game.particle(dim, "bagliore", at, d, { grande: .5, ...f.color }); game.particle(dim, f.supply ? "fumo_rosso" : "scia", at, { x: 0, y: 0, z: 0 });
  f.at = to(speed); v.y -= f.flight.gravity; v.x *= .985; v.z *= .985; if (v.y < .05 && f.age > 8 && d.y > -.4) burst(f, false); return f.age < 200;
}
system.runInterval(() => { for (let i = flares.length - 1; i >= 0; i--) if (!attempt(() => step(flares[i]))) flares.splice(i, 1); });
system.runInterval(() => putOut(), 20);

// ---------------------------------------------------------------- the crate
const busyUntil = new Map(); // player id -> tick from which another crate can be called
const openSky = (dim, at) => { const top = attempt(() => dim.getTopmostBlock({ x: Math.floor(at.x), z: Math.floor(at.z) })); return !top || top.location.y <= at.y + 1; };
/** why a supply flare would be wasted now; "" when it can be fired */
export function supplyBlocked(p) {
  if (!worldRules().supplies) return "Supply crates are off in this world"; if (p.dimension.id !== "minecraft:overworld") return "No plane flies over this place"; if (!openSky(p.dimension, p.getHeadLocation())) return "Go outdoors: the plane must see the smoke";
  const wait = (busyUntil.get(p.id) ?? 0) - system.currentTick; return wait > 0 ? `The plane is refuelling: ${Math.floor(wait / 1200)}:${String(Math.floor(wait / 20) % 60).padStart(2, "0")}` : "";
}
const drops = new Map(); // crate id -> { e, ground }
/** first solid thing under a point of the sky */
function groundAt(dim, x, z) { const top = attempt(() => dim.getTopmostBlock({ x: Math.floor(x), z: Math.floor(z) })); return top ? top.location.y + 1 : undefined; }
function callSupply({ p, dim, at }) {
  busyUntil.set(p.id, system.currentTick + SUPPLY.minutes * 1200); const x = Math.floor(at.x) + .5, z = Math.floor(at.z) + .5; tell(p, "Smoke in sight. The crate is on its way");
  system.runTimeout(() => { sound(dim, "aereo", { x, y: at.y + 20, z }, 4); }, 30);
  for (let t = 0; t < 400; t += 7) system.runTimeout(() => { const y = groundAt(dim, x, z); if (y !== undefined) game.particle(dim, "fumo_rosso", { x, y: y + .3, z }, { x: 0, y: 1, z: 0 }); }, t);
  system.runTimeout(() => attempt(() => {
    const y = groundAt(dim, x, z) ?? at.y, e = dim.spawnEntity(/** @type {any} */ (CRATE), { x, y: Math.min(dim.heightRange.max - 4, y + SUPPLY.height), z }, { initialPersistence: true }); drops.set(e.id, { e, ground: y }); sound(dim, "paracadute", e.location, 3);
  }), 110);
}
function lower(o) {
  const { e } = o; if (!e.isValid) return false; const at = e.location, y = at.y - .24, inside = attempt(() => e.dimension.getBlock({ x: at.x, y: y - .05, z: at.z }));
  if (!inside) return true; // out of the loaded world: it waits
  if ((!inside.isAir && !/light_block|leaves|grass$|flower|fern/.test(inside.typeId)) || y <= e.dimension.heightRange.min) {
    e.teleport({ x: at.x, y: inside.isLiquid ? at.y : inside.location.y + 1, z: at.z }); e.setProperty(LANDED, true); sound(e.dimension, "cassa_atterra", at, 2); for (let i = 0; i < 6; i++) game.particle(e.dimension, "fumogeno", { x: at.x + Math.cos(i) * .9, y: at.y + .1, z: at.z + Math.sin(i) * .9 }, { x: 0, y: .2, z: 0 });
    for (const q of attempt(() => e.dimension.getPlayers({ location: at, maxDistance: 96 })) ?? []) tell(q, `A crate landed ${Math.round(Math.hypot(at.x - q.location.x, at.z - q.location.z))} m from you`); return false;
  }
  e.teleport({ x: at.x, y, z: at.z }, { keepVelocity: false }); return true;
}
system.runInterval(() => { for (const [id, o] of drops) if (!(attempt(() => lower(o)) ?? !!o.e.isValid)) drops.delete(id); });
system.runInterval(() => { for (const p of world.getAllPlayers()) attempt(() => { for (const e of p.dimension.getEntities({ type: CRATE, location: p.location, maxDistance: 96 })) if (!drops.has(e.id) && !e.getProperty(LANDED)) drops.set(e.id, { e, ground: 0 }); }); }, 60); // still in the air when the world was closed

/** one entry, the heavier the likelier */
function pick(loot) { let r = Math.random() * loot.reduce((a, l) => a + l[3], 0); for (const l of loot) if ((r -= l[3]) < 0) return l; return loot[0]; }
/** @returns {[string, number][]} */
export function contents() {
  /** @type {[string, number][]} */ const out = [];
  for (const g of SUPPLY.groups) { const left = [...g.loot]; for (let i = 0; i < g.picks && left.length; i++) { const l = /** @type {any[]} */ (pick(left)); left.splice(left.indexOf(l), 1); out.push([l[0], between(l[1], l[2])]); } }
  if (Math.random() < SUPPLY.weapon) { const all = Object.keys(GUNS); out.push([all[Math.floor(Math.random() * all.length)], 1]); }
  if (Math.random() < SUPPLY.module) { const all = Object.values(UNIQUES); out.push([all[Math.floor(Math.random() * all.length)].module, 1]); }
  return out;
}
function openCrate(e) {
  if (!e.isValid || e.typeId !== CRATE || !e.getProperty(LANDED)) return; const at = e.location, dim = e.dimension; e.remove(); sound(dim, "cassa_apri", at, 1.5);
  for (let i = 0; i < 5; i++) game.particle(dim, "scia", { x: at.x, y: at.y + .5, z: at.z }, { x: 0, y: .5, z: 0 });
  for (const [id, n] of contents()) attempt(() => {
    const most = new ItemStack(NS + id, 1).maxAmount;
    for (let left = n; left > 0; left -= most) { const drop = dim.spawnItem(new ItemStack(NS + id, Math.min(left, most)), { x: at.x, y: at.y + .7, z: at.z }), a = Math.random() * Math.PI * 2; drop.applyImpulse({ x: Math.cos(a) * .12, y: .28, z: Math.sin(a) * .12 }); }
  });
}
world.beforeEvents.playerInteractWithEntity.subscribe((ev) => { if (ev.target.typeId !== CRATE) return; ev.cancel = true; const e = ev.target; system.run(() => attempt(() => openCrate(e))); });
world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: p, hitEntity: e }) => { if (e.isValid && e.typeId === CRATE && p.typeId === "minecraft:player") attempt(() => openCrate(e)); });
world.beforeEvents.playerLeave.subscribe(({ player }) => { busyUntil.delete(player.id); });
