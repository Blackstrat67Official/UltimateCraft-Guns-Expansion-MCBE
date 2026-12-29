// UltimateCraft: Guns Expansion - what the body gear does while it is worn (protection itself is in items/*.json)
import { world, system, EquipmentSlot, EntityDamageCause } from "@minecraft/server";

import { prefsOf, displayMarks } from "./settings.js";

const SLOTS = [EquipmentSlot.Head, EquipmentSlot.Chest, EquipmentSlot.Legs, EquipmentSlot.Feet];
const KESSLER = new Set(["combat_helmet", "nv_helmet", "plate_carrier", "combat_pants", "combat_boots"]);
const nightVision = new Set(); // players who got the effect from the goggles, so that potions are left alone
const quiet = (amplifier) => ({ amplifier, showParticles: false });
const attempt = (f) => { try { return f(); } catch { return undefined; } };

const NOTHING = { head: "", feet: "", set: "", breathes: false, fireproof: false };
const perks = new Map();
/** @returns {{ head: string, feet: string, set: string, breathes: boolean, fireproof: boolean }} what the player gets from the gear; set = name of the complete set */
export const perksOf = (p) => perks.get(p.id) ?? NOTHING;

// ---------------------------------------------------------------- night vision goggles
const GOGGLES = "nv_helmet", GOGGLES_OFF = "ucge_goggles_off", raised = new Map(); // player id -> { since: looking straight up since, used }
const bars = new Map(); // what the action bar of each player shows: the green screen is an image of the HUD, called by an invisible mark at the end of that text
const goggles = (p) => perksOf(p).head === GOGGLES && !p.getDynamicProperty(GOGGLES_OFF), GREEN = "§3§1§3§r";
const greenOf = (p) => attempt(() => (goggles(p) && prefsOf(p).green ? GREEN : "")) ?? "";
/** every text of the action bar of this add-on goes through here */
export function bar(p, text) { const green = greenOf(p); bars.set(p.id, { text, green, at: system.currentTick }); p.onScreenDisplay.setActionBar(text + green + (text.startsWith("ars:") ? attempt(() => displayMarks(p)) ?? "" : "")); }
function keepGreen(p) { // nothing else is written with empty hands: the last text again, without the mark of a hit
  const b = bars.get(p.id), green = greenOf(p); if (!green && !b?.green) return; if (b && b.green === green && system.currentTick - b.at < 26) return;
  bar(p, b?.text.startsWith("ars:") ? b.text.replace(/§1§\d§1§r/, "") : "ars:000");
}
/** @returns {boolean} false if the goggles are not on the head */
export function switchGoggles(p) {
  if (p.getComponent("minecraft:equippable")?.getEquipment(EquipmentSlot.Head)?.typeId !== `arsenale:${GOGGLES}`) return false;
  const off = !p.getDynamicProperty(GOGGLES_OFF); p.setDynamicProperty(GOGGLES_OFF, off || undefined); p.dimension.playSound("arsenale.selettore", p.location, { volume: 1, pitch: off ? .8 : 1.25 }); attempt(() => update(p)); keepGreen(p); return true;
}
/** crouch and look straight up for a moment: the goggles go on or off */
function lookUp(p) {
  if (perksOf(p).head !== GOGGLES) return; const now = system.currentTick, up = p.isSneaking && p.getRotation().x < -78; let r = raised.get(p.id); if (!r) raised.set(p.id, r = { since: -1, used: false });
  if (!up) { r.since = -1; r.used = false; return; } if (r.since < 0) r.since = now; if (!r.used && now - r.since >= 8) { r.used = true; switchGoggles(p); }
}

function update(p) {
  const e = p.getComponent("minecraft:equippable"); if (!e) return;
  const worn = SLOTS.map((s) => { const t = e.getEquipment(s)?.typeId; return t?.startsWith("arsenale:") ? t.slice(9) : ""; });
  const pieces = (name) => worn.filter((w) => w.startsWith(name + "_")).length;
  const set = worn.every((w) => KESSLER.has(w)) ? "kessler" : ["bulwark", "wraith", "mastiff", "biosafe", "airborne", "exo"].find((k) => pieces(k) === 4) ?? "", breathes = worn[0] === "gas_mask" || worn[0] === "biosafe_hood";
  perks.set(p.id, { head: worn[0], feet: worn[3], set, breathes, fireproof: set === "biosafe" });
  if (worn[0] === GOGGLES && !p.getDynamicProperty("ucge_goggles_tip")) { p.setDynamicProperty("ucge_goggles_tip", true); p.sendMessage("§eNV-4§r  Crouch and look straight up for a moment to switch the goggles on or off, or use §e/ucge:goggles§r. The green screen has its own switch in §e/ucge:settings§r"); }
  if (goggles(p)) { p.addEffect("night_vision", 260, quiet(0)); nightVision.add(p.id); } // longer than 10 seconds: below that the screen blinks
  else if (nightVision.delete(p.id)) p.removeEffect("night_vision");
  if (breathes) for (const k of ["poison", "fatal_poison", "nausea"]) if (p.getEffect(k)) p.removeEffect(k);
  if (set === "kessler") p.addEffect("speed", 30, quiet(0));
  if (pieces("bulwark") >= 3 || pieces("mastiff") >= 3) p.addEffect("slowness", 30, quiet(0));
  if (set === "bulwark") p.addEffect("resistance", 30, quiet(0));
  if (set === "exo") p.addEffect("speed", 30, quiet(0));
  if (worn[3] === "exo_boots") p.addEffect("jump_boost", 30, quiet(0));
  if (set === "biosafe") p.addEffect("fire_resistance", 30, quiet(0));
}
system.runInterval(() => { for (const p of world.getAllPlayers()) { attempt(() => update(p)); attempt(() => keepGreen(p)); } }, 10);
world.beforeEvents.playerLeave.subscribe(({ player }) => { nightVision.delete(player.id); perks.delete(player.id); chutes.delete(player.id); legs.delete(player.id); shielded.delete(player.id); raised.delete(player.id); bars.delete(player.id); });

// ---------------------------------------------------------------- falling: parachute of the Airborne set and soft boots
const chutes = new Set();
function fall(p) {
  const k = perks.get(p.id); if (!k || (k.set !== "airborne" && k.feet !== "airborne_boots")) return;
  const open = chutes.has(p.id), air = !p.isOnGround && !p.isInWater && !p.isFlying && !p.isGliding, down = p.getVelocity().y;
  if (k.set === "airborne" && air && p.isSneaking && (open || down < -.45)) {
    if (!open) { chutes.add(p.id); p.dimension.playSound("arsenale.paracadute", p.location, { volume: 1.5 }); }
    p.addEffect("slow_falling", 12, quiet(0));
  } else { if (open) { chutes.delete(p.id); p.removeEffect("slow_falling"); } if (air && down < -.6 && k.feet === "airborne_boots") p.addEffect("resistance", 6, quiet(1)); }
}
/** full EX-1 set: motors that take every fall, and a great leap for whoever crouches for a moment and then jumps */
const legs = new Map(); // player id -> { since: crouched on the ground since, last: last tick on the ground, ready }
function powered(p) {
  if (perks.get(p.id)?.set !== "exo") return; const now = system.currentTick, v = p.getVelocity(); let s = legs.get(p.id); if (!s) legs.set(p.id, s = { since: -1, last: 0, ready: 0 });
  if (p.isOnGround) { if (p.isSneaking) { if (s.since < 0) s.since = now; } else s.since = -1; s.last = now; }
  else if (s.since >= 0 && v.y > .15 && now - s.last <= 4 && s.last - s.since >= 8 && now >= s.ready && !p.isInWater && !p.isFlying) {
    const d = p.getViewDirection(), l = Math.hypot(d.x, d.z) || 1; s.since = -1; s.ready = now + 60; p.applyKnockback({ x: d.x / l * 1.9, z: d.z / l * 1.9 }, .92); p.dimension.playSound("arsenale.eso_salto", p.location, { volume: 1.2 });
  } else if (now - s.last > 4) s.since = -1;
  if (!p.isOnGround && v.y < -.6 && !p.isGliding && !p.isFlying) p.addEffect("resistance", 6, quiet(4));
}
system.runInterval(() => { for (const p of world.getAllPlayers()) attempt(() => { fall(p); powered(p); lookUp(p); }); }, 2);

// ---------------------------------------------------------------- explosions against the full Mastiff set
const shielded = new Map(); // tick of an explosion of this add-on that was already weakened
/** to call right before an explosion */
export function shieldFromBlast(dim, at, radius) {
  for (const p of attempt(() => dim.getPlayers({ location: at, maxDistance: radius * 2 + 2 })) ?? []) if (perksOf(p).set === "mastiff") { shielded.set(p.id, system.currentTick); attempt(() => p.addEffect("resistance", 4, quiet(3))); }
}
world.afterEvents.entityHurt.subscribe(({ hurtEntity, damage, damageSource }) => {
  if (hurtEntity.typeId !== "minecraft:player" || (damageSource.cause !== EntityDamageCause.entityExplosion && damageSource.cause !== EntityDamageCause.blockExplosion)) return;
  const k = perks.get(hurtEntity.id); if (k?.set !== "mastiff" || system.currentTick - (shielded.get(hurtEntity.id) ?? -99) < 3) return;
  attempt(() => { const h = hurtEntity.getComponent("minecraft:health"); if (h.currentValue > 0) h.setCurrentValue(Math.min(h.effectiveMax, h.currentValue + damage * .8)); }); // creepers and TNT
});
