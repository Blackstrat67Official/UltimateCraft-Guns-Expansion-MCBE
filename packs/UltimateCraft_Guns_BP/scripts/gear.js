// UltimateCraft: Guns Expansion - what the body gear does while it is worn (protection itself is in items/*.json)
import { world, system, EquipmentSlot } from "@minecraft/server";

const SLOTS = [EquipmentSlot.Head, EquipmentSlot.Chest, EquipmentSlot.Legs, EquipmentSlot.Feet];
const KESSLER = new Set(["combat_helmet", "nv_helmet", "plate_carrier", "combat_pants", "combat_boots"]);
const BULWARK = new Set(["bulwark_helmet", "bulwark_armor", "bulwark_legs", "bulwark_boots"]);
const nightVision = new Set(); // players who got the effect from the goggles, so that potions are left alone
const quiet = (amplifier) => ({ amplifier, showParticles: false });

function update(p) {
  const e = p.getComponent("minecraft:equippable"); if (!e) return;
  const worn = SLOTS.map((s) => { const t = e.getEquipment(s)?.typeId; return t?.startsWith("arsenale:") ? t.slice(9) : ""; });
  if (worn[0] === "nv_helmet") { p.addEffect("night_vision", 260, quiet(0)); nightVision.add(p.id); } // longer than 10 seconds: below that the screen blinks
  else if (nightVision.delete(p.id)) p.removeEffect("night_vision");
  if (worn[0] === "gas_mask") for (const k of ["poison", "fatal_poison", "nausea"]) if (p.getEffect(k)) p.removeEffect(k);
  if (worn.every((w) => KESSLER.has(w))) p.addEffect("speed", 30, quiet(0));
  const heavy = worn.filter((w) => BULWARK.has(w)).length;
  if (heavy >= 3) p.addEffect("slowness", 30, quiet(0));
  if (heavy === 4) p.addEffect("resistance", 30, quiet(0));
}
system.runInterval(() => { for (const p of world.getAllPlayers()) try { update(p); } catch { /* left the world */ } }, 10);
world.beforeEvents.playerLeave.subscribe(({ player }) => { nightVision.delete(player.id); });
