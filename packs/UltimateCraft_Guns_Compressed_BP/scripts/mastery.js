// UltimateCraft: Guns Expansion - weapon mastery: every player has a kill count for each weapon, and a rank that makes it a little better
import { system, world } from "@minecraft/server";
import { GUNS, MELEE, MASTERY } from "./config.js";

const known = new Map(); // player id + weapon -> kills, so that the property is read only once
const key = (weapon) => `ucge_kills_${weapon}`;
const nameOf = (weapon) => (GUNS[weapon] ?? MELEE[weapon]).name;
export function killsWith(p, weapon) {
  const k = p.id + weapon; let n = known.get(k); if (n === undefined) { const v = p.getDynamicProperty(key(weapon)); n = typeof v === "number" ? v : 0; known.set(k, n); } return n;
}
/** 0 = no rank yet */
export const rankFor = (kills) => MASTERY.kills.filter((n) => kills >= n).length;
export const rankOf = (p, weapon) => (GUNS[weapon] || MELEE[weapon] ? rankFor(killsWith(p, weapon)) : 0);
/** the values of a gun in the hands of who knows it: the animation and the sounds of the reload keep their pace, only the end comes earlier */
export const improve = (g, rank) => rank ? { ...g, reloadPace: g.reloadPace ?? g.reload, reload: g.reload * (1 - MASTERY.reload * rank), recoil: g.recoil * (1 - MASTERY.recoil * rank), spread: g.spread * (1 - MASTERY.spread * rank) } : g;
/** @returns {boolean} true when the weapon reaches a new rank */
export function addKill(p, weapon) {
  const before = killsWith(p, weapon), now = before + 1, rank = rankFor(now); known.set(p.id + weapon, now); p.setDynamicProperty(key(weapon), now);
  if (rank === rankFor(before)) return false;
  system.run(() => { if (!p.isValid) return;
    p.onScreenDisplay.setTitle("§r ", { fadeInDuration: 5, stayDuration: 50, fadeOutDuration: 15, subtitle: `§e${MASTERY.names[rank - 1]}§r  ${nameOf(weapon)}` }); p.playSound("arsenale.grado", { volume: .9 }); });
  return true;
}
/** two short lines for the Field Manual */
export function masteryLines(p, item) {
  const weapon = item.replace(/_u\d+$/, ""); // unique weapons share the count of their weapon
  if (!GUNS[weapon] && !MELEE[weapon]) return ""; const kills = killsWith(p, weapon), rank = rankFor(kills), next = MASTERY.kills[rank];
  return `§4${rank ? MASTERY.names[rank - 1] : "No rank yet"}§r\n${next ? `${kills} / ${next} kills` : `${kills} kills`}`;
}
world.beforeEvents.playerLeave.subscribe(({ player }) => { for (const k of known.keys()) if (k.startsWith(player.id)) known.delete(k); });
