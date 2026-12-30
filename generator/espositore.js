// UltimateCraft: Guns Expansion - the Weapon Display. The weapon is kept in the container of the block, so it drops by itself when the block breaks;
// an entity with the shape of that weapon shows it, with the attachments and the coating it has
import { world, system, EquipmentSlot } from "@minecraft/server";
import { GUNS, MELEE } from "./config.js";
import { parse, mounted } from "./mods.js";
import { POSES } from "./poses.js";

const BLOCK = "arsenale:weapon_display", SHOWN = "arsenale:shown_", FAMILY = "arsenale_mostra";
const YAW = { south: 0, west: 90, north: 180, east: -90 }, FRONT = { south: [0, 1], west: [-1, 0], north: [0, -1], east: [1, 0] };
const WALLS = new Set(["north", "south", "east", "west"]);
/** @type {{ playSound: Function }} */
let game;
const busy = new Map();
const attempt = (f) => { try { return f(); } catch (e) { console.warn(`[UltimateCraft Guns] weapon display: ${e}`); return undefined; } };
const isWeapon = (it) => { const w = parse(it?.typeId); return !!(GUNS[w.id] || MELEE[w.id]); };
const boxOf = (block) => block.getComponent("minecraft:inventory")?.container;
const within = (e, b) => Math.floor(e.location.x) === b.x && Math.floor(e.location.y) === b.y && Math.floor(e.location.z) === b.z;
const shownAt = (block) => block.dimension.getEntities({ families: [FAMILY], location: block.center(), maxDistance: 1.2 }).filter((e) => within(e, block));

/** puts on the block an entity with the shape of the weapon inside it: there is one for every weapon, attachments and coating are its properties */
export function refresh(block) {
  const it = boxOf(block)?.getItem(0), [first, ...others] = shownAt(block); others.forEach((e) => e.remove());
  if (!isWeapon(it)) { first?.remove(); return; }
  if (first?.getDynamicProperty("item") === it.typeId) return;
  first?.remove(); // a new entity: the weapon never slides from one place to another
  const w = parse(it.typeId), name = w.id + (w.unique ? `_u${w.unique}` : ""), pose = POSES[name];
  const face = String(block.permutation.getState("minecraft:block_face")), wall = WALLS.has(face), turn = wall ? face : String(block.permutation.getState("minecraft:cardinal_direction"));
  // the pose looks north: height and distance towards the back of the block
  const [up, back] = pose.at[wall ? 0 : 1], [fx, fz] = FRONT[turn] ?? FRONT.north, c = block.center(), at = { x: c.x - fx * back, y: block.y + up, z: c.z - fz * back };
  const e = block.dimension.spawnEntity(/** @type {any} */ (SHOWN + name), at, { initialPersistence: true, initialRotation: YAW[turn] ?? 180 }); e.setRotation({ x: 0, y: YAW[turn] ?? 180 });
  if (!w.unique) {
    e.setProperty("arsenale:skin", w.skin);
    if (GUNS[w.id]) mounted(w.id, w.code).forEach((k, i) => { if (!k) return; e.setProperty(`arsenale:m${i}`, Number(w.code[i])); (pose.hides?.[k] ?? []).forEach((x) => e.setProperty(`arsenale:${x}`, true)); });
  }
  e.setDynamicProperty("item", it.typeId);
}
function use(p, block) {
  if (!p.isValid || !block.isValid || block.typeId !== BLOCK) return; const c = boxOf(block), hand = p.getComponent("minecraft:equippable"); if (!c || !hand) return;
  const held = hand.getEquipment(EquipmentSlot.Mainhand), old = c.getItem(0);
  if (isWeapon(held)) { c.setItem(0, held); hand.setEquipment(EquipmentSlot.Mainhand, old); game.playSound(p, "arsenale.dentro_fucile", .7); }
  else if (old) {
    c.setItem(0, undefined); if (!held) hand.setEquipment(EquipmentSlot.Mainhand, old); else { const left = p.getComponent("minecraft:inventory").container.addItem(old); if (left) p.dimension.spawnItem(left, p.location); }
    game.playSound(p, "arsenale.via_fucile", .7);
  } else { p.onScreenDisplay.setActionBar("§7Hold a weapon to show it here"); return; }
  refresh(block);
}
export function registerDisplays(tools) {
  game = tools;
  system.beforeEvents.startup.subscribe(({ blockComponentRegistry: r }) => r.registerCustomComponent("arsenale:display", { onTick({ block }) { attempt(() => refresh(block)); } }));
  world.beforeEvents.playerInteractWithBlock.subscribe((ev) => { // the block would open its container: the tap puts the weapon up or takes it down instead
    if (ev.block.typeId !== BLOCK) return; ev.cancel = true; const { player, block } = ev, now = system.currentTick;
    if (!ev.isFirstEvent || now - (busy.get(player.id) ?? -99) < 6) return; busy.set(player.id, now); system.run(() => attempt(() => use(player, block)));
  });
  world.beforeEvents.playerLeave.subscribe(({ player }) => { busy.delete(player.id); });
  system.runInterval(() => attempt(() => { // no display under it any more
    for (const id of new Set(world.getAllPlayers().map((p) => p.dimension.id))) for (const e of world.getDimension(id).getEntities({ families: [FAMILY] })) { const b = e.dimension.getBlock(e.location); if (b && b.typeId !== BLOCK) e.remove(); }
  }), 10);
}
