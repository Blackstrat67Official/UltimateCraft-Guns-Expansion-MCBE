// UltimateCraft: Guns Expansion - the Weapon Display. The weapon is kept in the container of the block, so it drops by itself when the block breaks;
// an entity without a body holds a copy of it in its hand: that is how attachments, coatings and unique weapons are shown as they are
import { world, system, EquipmentSlot, ItemStack } from "@minecraft/server";
import { GUNS, MELEE } from "./config.js";
import { parse } from "./mods.js";
import { POSES } from "./poses.js";

const BLOCK = "arsenale:weapon_display", SHOWN = "arsenale:shown_weapon";
const YAW = { south: 0, west: 90, north: 180, east: -90 };
const WALLS = new Set(["north", "south", "east", "west"]);
/** @type {{ playSound: Function }} */
let game;
const busy = new Map();
const attempt = (f) => { try { return f(); } catch { return undefined; } };
const isWeapon = (it) => { const w = parse(it?.typeId); return !!(GUNS[w.id] || MELEE[w.id]); };
const boxOf = (block) => block.getComponent("minecraft:inventory")?.container;
const shownAt = (block) => block.dimension.getEntities({ type: SHOWN, location: block.bottomCenter(), maxDistance: .6 });

/** makes the entity on the block hold what the block contains */
export function refresh(block) {
  const it = boxOf(block)?.getItem(0), [first, ...others] = shownAt(block); others.forEach((e) => e.remove());
  if (!isWeapon(it)) { first?.remove(); return; }
  if (first?.getDynamicProperty("item") === it.typeId) return;
  const face = String(block.permutation.getState("minecraft:block_face")), wall = WALLS.has(face), turn = wall ? face : String(block.permutation.getState("minecraft:cardinal_direction"));
  first?.remove(); // a new entity: the weapon never slides from one place to another
  const at = block.bottomCenter(), e = block.dimension.spawnEntity(/** @type {any} */ (SHOWN), at, { initialPersistence: true, initialRotation: YAW[turn] ?? 0 }), p = POSES[parse(it.typeId).id][wall ? 0 : 1];
  e.setRotation({ x: 0, y: YAW[turn] ?? 0 }); e.setDynamicProperty("item", it.typeId);
  ["rx", "ry", "rz", "px", "py", "pz", "size"].forEach((k, i) => e.setProperty(`arsenale:${k}`, p[i]));
  const hands = attempt(() => e.getComponent("minecraft:equippable")); if (!hands || !attempt(() => hands.setEquipment(EquipmentSlot.Mainhand, new ItemStack(it.typeId, 1)))) e.runCommand(`replaceitem entity @s slot.weapon.mainhand 0 ${it.typeId}`);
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
    for (const id of new Set(world.getAllPlayers().map((p) => p.dimension.id))) for (const e of world.getDimension(id).getEntities({ type: SHOWN })) { const b = attempt(() => e.dimension.getBlock(e.location)); if (b && b.typeId !== BLOCK) e.remove(); }
  }), 10);
}
