// UltimateCraft: Guns Expansion - what the body gear does while it is worn (protection itself is in items/*.json)
import { world, system, EquipmentSlot, EntityDamageCause } from "@minecraft/server";

const SLOTS = [EquipmentSlot.Head, EquipmentSlot.Chest, EquipmentSlot.Legs, EquipmentSlot.Feet];
const KESSLER = new Set(["combat_helmet", "nv_helmet", "plate_carrier", "combat_pants", "combat_boots"]);
const nightVision = new Set(); // players who got the effect from the goggles, so that potions are left alone
const quiet = (amplifier) => ({ amplifier, showParticles: false });
const attempt = (f) => { try { return f(); } catch { return undefined; } };

const NOTHING = { head: "", feet: "", set: "", breathes: false, fireproof: false };
const perks = new Map();
/** @returns {{ head: string, feet: string, set: string, breathes: boolean, fireproof: boolean }} what the player gets from the gear; set = name of the complete set */
export const perksOf = (p) => perks.get(p.id) ?? NOTHING;

function update(p) {
  const e = p.getComponent("minecraft:equippable"); if (!e) return;
  const worn = SLOTS.map((s) => { const t = e.getEquipment(s)?.typeId; return t?.startsWith("arsenale:") ? t.slice(9) : ""; });
  const pieces = (name) => worn.filter((w) => w.startsWith(name + "_")).length;
  const set = worn.every((w) => KESSLER.has(w)) ? "kessler" : ["bulwark", "wraith", "mastiff", "biosafe", "airborne", "exo"].find((k) => pieces(k) === 4) ?? "", breathes = worn[0] === "gas_mask" || worn[0] === "biosafe_hood";
  perks.set(p.id, { head: worn[0], feet: worn[3], set, breathes, fireproof: set === "biosafe" });
  if (worn[0] === "nv_helmet") { p.addEffect("night_vision", 260, quiet(0)); nightVision.add(p.id); } // longer than 10 seconds: below that the screen blinks
  else if (nightVision.delete(p.id)) p.removeEffect("night_vision");
  if (breathes) for (const k of ["poison", "fatal_poison", "nausea"]) if (p.getEffect(k)) p.removeEffect(k);
  if (set === "kessler") p.addEffect("speed", 30, quiet(0));
  if (pieces("bulwark") >= 3 || pieces("mastiff") >= 3) p.addEffect("slowness", 30, quiet(0));
  if (set === "bulwark") p.addEffect("resistance", 30, quiet(0));
  if (set === "exo") p.addEffect("speed", 30, quiet(0));
  if (worn[3] === "exo_boots") p.addEffect("jump_boost", 30, quiet(0));
  if (set === "biosafe") p.addEffect("fire_resistance", 30, quiet(0));
}
system.runInterval(() => { for (const p of world.getAllPlayers()) attempt(() => update(p)); }, 10);
world.beforeEvents.playerLeave.subscribe(({ player }) => { nightVision.delete(player.id); perks.delete(player.id); chutes.delete(player.id); legs.delete(player.id); shielded.delete(player.id); });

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
system.runInterval(() => { for (const p of world.getAllPlayers()) attempt(() => { fall(p); powered(p); }); }, 2);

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
