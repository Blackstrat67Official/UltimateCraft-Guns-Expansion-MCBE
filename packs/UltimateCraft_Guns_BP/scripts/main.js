// UltimateCraft: Guns Expansion - game logic. Tweak damage, fire rate and ammo in scripts/config.js
import { world, system, EquipmentSlot, EntityDamageCause, GameMode, ItemStack, MolangVariableMap, CommandPermissionLevel, CustomCommandParamType, CustomCommandStatus, EntitySwingSource, HudElement, HudVisibility } from "@minecraft/server";
import { GUNS, MELEE, AMMO, EXPLOSIONS, GEAR, VESTS, MODS, SKINS, UNIQUES, SPECIAL_AMMO, SPECIAL_ROUNDS, BINOCULARS, SOUND_LEAD, GRENADES, MEDICINE, MATERIALS, TITANIUM, MASTERY } from "./config.js";
import { parse, statsOf, bladeOf, hudOf } from "./mods.js";
import { registerBenches, pointsAtBench } from "./benches.js";
import { registerDisplays } from "./displays.js";
import { perksOf, shieldFromBlast, bar, switchGoggles } from "./gear.js";
import { setupGrenades, throwGrenade, countGrenades, burnGround } from "./grenades.js";
import { setupCharges, placeCharge, showCharges, isDetonator, detonate, showDetonator, pointCharges } from "./charges.js";
import { setupMedicine, useMedicine, isHealing, showSupply } from "./medicine.js";
import { improve, addKill, rankOf } from "./mastery.js";
import { setupBinoculars, isBinocular, useBinoculars, lookThrough, lowerBinoculars } from "./binoculars.js";
import { setupSupply, launchFlare, supplyBlocked } from "./supply.js";
import { openManual, isManual } from "./manual.js";
import { openSettings, worldRules, prefsOf, scaled } from "./settings.js";

const NS = "arsenale:"; // item namespace, kept from the first release so worlds keep their weapons
const states = new Map();
const ratios = new Map(); // how much damage really gets through on each target (armor)
const reloadCategory = (id) => `${NS}ric_${id}`;
const specialCategory = (id) => `${NS}mossa_${id}`;

function stateOf(p) {
  let s = states.get(p.id);
  if (!s) { s = { weapon: "", raw: "", gun: undefined, held: false, tapped: -999, lastShot: -999, lastKick: -999, reload: undefined, aiming: false, spin: 0, posed: -999, specials: {}, rounds: {}, combo: 0, lastSwing: -999, burst: -999, lastHit: -999, skin: 0, unique: 0, streak: undefined, core: 0, coreAt: -999, volts: 0, collapsed: -999, reap: { n: 0, until: 0 }, molten: 0, loaded: {}, picked: {}, drawAt: -1, drawTap: 0, startUse: -999, told: -999, chosen: undefined, chosenAt: -999, traced: new Map(), tailAt: -999, place: "aperto", placeAt: -999, casingAt: -999, charging: -999, flameAt: -999, running: false, runAt: 0, ownSight: undefined, mark: { kind: 0, until: 0 }, heat: 0, open: 0, openAt: 0, used: "", usedAt: -999 }; states.set(p.id, s); }
  return s;
}
const itemAt = (p, slot) => p.getComponent("minecraft:equippable")?.getEquipment(slot)?.typeId ?? "";
const heldItem = (p) => p.getComponent("minecraft:equippable")?.getEquipment(EquipmentSlot.Mainhand)?.typeId ?? "";
const heldWeapon = (p) => parse(heldItem(p)).id;
/** values of the gun in hand, attachments included */
function gunOf(p, id) { const s = stateOf(p); return s.weapon === id && s.gun ? s.gun : GUNS[id]; }
const isCreative = (p) => p.getGameMode() === GameMode.Creative;
const endless = (p) => isCreative(p) || worldRules().freeAmmo;
const attempt = (f) => { try { return f(); } catch { return undefined; } };
const playSound = (p, id, volume = 1, pitch = 1) => attempt(() => p.dimension.playSound(id, p.getHeadLocation(), { volume, pitch }));
/** reload sound whose loudest click falls on the given tick */
const playClick = (p, name, ticks, valid) => system.runTimeout(() => { if (p.isValid && valid()) playSound(p, `arsenale.${name}`, .8); }, Math.max(1, ticks - (SOUND_LEAD[name] ?? 0)));

// ---------------------------------------------------------------- ammo
function rounds(p, id) {
  const s = stateOf(p);
  if (s.rounds[id] === undefined) { const v = p.getDynamicProperty(`colpi_${id}`); s.rounds[id] = typeof v === "number" ? v : gunOf(p, id).magazine; }
  return s.rounds[id];
}
function setRounds(p, id, n, save = false) { stateOf(p).rounds[id] = n; if (save) p.setDynamicProperty(`colpi_${id}`, n); }
function reserve(p, type) {
  const c = p.getComponent("minecraft:inventory")?.container; let n = 0;
  if (c) for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it?.typeId === `${NS}muni_${type}`) n += it.amount; }
  return n;
}
function takeAmmo(p, type, amount) {
  const c = p.getComponent("minecraft:inventory")?.container; let left = amount;
  if (!c) return 0;
  for (let i = 0; i < c.size && left > 0; i++) {
    const it = c.getItem(i);
    if (it?.typeId !== `${NS}muni_${type}`) continue;
    if (it.amount <= left) { left -= it.amount; c.setItem(i, undefined); } else { it.amount -= left; left = 0; c.setItem(i, it); }
  }
  return amount - left;
}
// special ammo: a box chosen by using it goes into the next magazines, one box each, together with the normal rounds
const takesSpecial = (g) => !(g.blast || g.arrow || g.charge || g.flames || g.flare || g.smoke);
/** bows and the flare gun: their special rounds take the place of the normal ones */
const familyOf = (g) => (g.draw ? "arrow" : g.flare ? "flare" : "");
const roundOf = (k) => SPECIAL_AMMO[k] ?? SPECIAL_ROUNDS[k];
function pickedRound(p, family) { const s = stateOf(p); if (s.picked[family] === undefined) { const v = p.getDynamicProperty(`ucge_round_${family}`); s.picked[family] = typeof v === "string" && SPECIAL_ROUNDS[v] ? v : ""; } return s.picked[family]; }
/** rounds the player still carries for this gun */
const stock = (p, id) => { const g = gunOf(p, id), k = familyOf(g) && nextAmmo(p, id); return k ? boxes(p, k) : reserve(p, g.ammo); };
function chosenAmmo(p) { const s = stateOf(p); if (s.chosen === undefined) { const v = p.getDynamicProperty("ucge_ammo"); s.chosen = typeof v === "string" && SPECIAL_AMMO[v] ? v : ""; } return s.chosen; }
function loadedAmmo(p, id) { const s = stateOf(p); if (s.loaded[id] === undefined) { const v = p.getDynamicProperty(`tipo_${id}`); s.loaded[id] = typeof v === "string" && roundOf(v) ? v : ""; } return s.loaded[id]; }
function boxes(p, kind) { const c = p.getComponent("minecraft:inventory")?.container; let n = 0; if (c) for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it?.typeId === NS + kind) n += it.amount; } return n; }
/** what the next magazine of this gun will hold */
const nextAmmo = (p, id) => { const f = familyOf(gunOf(p, id)); if (f) { const r = pickedRound(p, f); return r && (endless(p) || boxes(p, r) > 0) ? r : ""; } const k = chosenAmmo(p); return k && takesSpecial(gunOf(p, id)) && (endless(p) || boxes(p, k) > 0) ? k : ""; };
/** the arrow or flare that is ready is not of the chosen kind, and there are some of that kind */
const wantsOther = (p, id, g) => { const k = pickedRound(p, familyOf(g)); return k !== loadedAmmo(p, id) && (endless(p) || (k ? boxes(p, k) : reserve(p, g.ammo)) > 0); };
function takeBox(p, kind) { const c = p.getComponent("minecraft:inventory")?.container; for (let i = 0; c && i < c.size; i++) { const it = c.getItem(i); if (it?.typeId !== NS + kind) continue; if (it.amount > 1) { it.amount--; c.setItem(i, it); } else c.setItem(i, undefined); return; } }
function chooseAmmo(p, kind) {
  const s = stateOf(p), now = system.currentTick; if (now - s.chosenAt < 8) return; s.chosenAt = now; // some devices send the tap twice
  const r = SPECIAL_ROUNDS[kind]; if (r) {
    const on = pickedRound(p, r.for) !== kind; s.picked[r.for] = on ? kind : ""; p.setDynamicProperty(`ucge_round_${r.for}`, s.picked[r.for]); playSound(p, on ? "arsenale.freccia_dentro" : "arsenale.selettore", .8);
    attempt(() => bar(p, on ? `${r.color}${r.name}§r: your ${r.for === "arrow" ? "bows" : "flare gun"} will use them` : `Back to normal ${r.for === "arrow" ? "arrows" : "flares"}`)); return;
  }
  s.chosen = chosenAmmo(p) === kind ? "" : kind; p.setDynamicProperty("ucge_ammo", s.chosen); playSound(p, s.chosen ? "arsenale.cartuccia" : "arsenale.selettore", .8);
  const a = SPECIAL_AMMO[kind]; attempt(() => bar(p, s.chosen ? `${a.color}${a.name}§r: your next magazines will use it` : "Back to normal rounds"));
}
/** invisible marks that tell ui/hud_screen.json what to draw at the centre. Crosshair: 7 = grenades, 8 = melee, the others are in GUNS; open = 0..3 */
const crosshair = (n, open = 0) => `§0§${n.toString(16)}§${open}§r`;
/** nothing for who prefers the crosshair of the game */
const dot = (p, n, open = 0) => (prefsOf(p).crosshair ? crosshair(n, open) : "");
/** view through a scope: 1..6, an image of the HUD as tall as the screen */
const scopeView = (n) => `§2§${n.toString(16)}§2§r`;
const markOf = (p) => { const m = stateOf(p).mark; return system.currentTick < m.until ? `§1§${m.kind}§1§r` : ""; };
const showBlade = (p, id) => attempt(() => { const s = stateOf(p), k = reaping(s, bladeOf(id, s.unique)); bar(p, `ars:${hudOf(id, s.skin, s.unique)}${k > 1 ? `§6+${Math.round(k * 100 - 100)}%` : ""}${dot(p, 8)}${markOf(p)}`); });
/** gift of the Eclipse: how much stronger the blows are after the last kills */
const reaping = (s, w) => (w?.reap && system.currentTick < s.reap.until ? 1 + w.reap.step * Math.min(w.reap.max, s.reap.n) : 1);
function refresh(p) { const s = stateOf(p), id = s.weapon; if (GUNS[id]) showHud(p, id, !!s.reload); else if (MELEE[id]) showBlade(p, id); else if (GRENADES[id]) showCount(p, id); else if (isDetonator(id)) showDetonator(p); }
/** X on the crosshair: 1 hit, 2 head, 3 kill */
function hitMark(p, kind) {
  if (p?.typeId !== "minecraft:player" || !p.isValid || !prefsOf(p).marks) return; const s = stateOf(p), now = system.currentTick; if (now < s.mark.until && kind < s.mark.kind) return;
  const same = now < s.mark.until && kind === s.mark.kind && s.mark.at === now; s.mark = { kind, until: now + (kind === 3 ? 14 : 6), at: now };
  if (!same) attempt(() => p.playSound(`arsenale.${["", "segno_colpo", "segno_testa", "segno_ucciso"][kind]}`, { volume: .7 })); refresh(p);
}
/** gift of a unique weapon: every hit in a row on the same target does more damage. Without a target: the bonus reached so far */
function streakBonus(p, g, targetId = undefined) {
  const k = stateOf(p).streak; if (!g.streak || !k || system.currentTick - k.at > g.streak.seconds * 20 || (targetId && k.id !== targetId)) return 1;
  return 1 + g.streak.step * Math.min(k.hits, g.streak.max);
}
function addToStreak(p, g, targetId) {
  const s = stateOf(p), going = streakBonus(p, g, targetId) > 1; s.streak = { id: targetId, hits: going ? s.streak.hits + 1 : 1, at: system.currentTick };
  if (s.streak.hits === g.streak.max) attempt(() => p.playSound("arsenale.dono", { volume: .5 }));
}
function showHud(p, id, reloading = false) {
  // the "ars:NNN..." text is caught by ui/hud_screen.json, which draws the weapon icon and the counter in the top right corner
  const g = gunOf(p, id), n = rounds(p, id), infinite = endless(p), r = infinite ? "∞" : stock(p, id);
  const aiming = p.isSneaking && !reloading && !g.openAim, sight = !aiming ? dot(p, g.crosshair, stateOf(p).open) : g.scope ? scopeView(g.view) : dot(p, g.aimDot);
  // second line: what is in the magazine, and the gift of a unique weapon
  const s = stateOf(p), now = system.currentTick, bonus = g.streak ? streakBonus(p, g) : 1, kind = roundOf(loadedAmmo(p, id)), notes = [];
  if (kind && (takesSpecial(g) || (familyOf(g) && n > 0))) notes.push(kind.color + kind.short);
  if (bonus > 1) notes.push(`§6+${Math.round(bonus * 100 - 100)}%`); else if (g.lastRound && n === 1 && !reloading) notes.push(`§6x${g.lastRound}`);
  if (g.core) { if (now < s.molten) notes.push("§6MELTDOWN"); else if (s.core) notes.push(`§6${s.core}/${g.core.hits}`); }
  if (g.storm && s.volts) notes.push(`§b${s.volts}/${g.storm.every}`);
  const color = reloading ? "§6" : n === 0 ? "§c" : n <= g.magazine * 0.25 ? "§e" : "§f";
  bar(p, `ars:${hudOf(id, stateOf(p).skin, stateOf(p).unique)}${color}${n}§7 / ${r}${!infinite && r === 0 ? `\n§c${AMMO[g.ammo]}` : ""}${notes.length ? `\n${notes.join(" ")}` : ""}${sight}${markOf(p)}`);
}

// ---------------------------------------------------------------- player animations
// one-shot: ends by itself. Looping: stays until replaced; its expression also tells the render controller how many arms to show (v.ucge_mani)
const playOnce = (p, name, controller, blend = 0.1) => attempt(() => p.playAnimation(`animation.arsenale.g.${name}`, { controller: `ucge_${controller}`, blendOutTime: blend }));
const playLoop = (p, name, controller, expression = "return 0.0;") => attempt(() => p.playAnimation(`animation.arsenale.g.${name}`, { controller: `ucge_${controller}`, blendOutTime: 0.1, stopExpression: expression }));
/** tells the model of the bow what to show, 0 = ready, 300 = no arrow, 900 = string drawn: a public variable of the player that the game itself writes only for spears */
const STRING = "v.fp_melee_spear_use_attachable_rotation_z";
const playString = (p, name, value) => playLoop(p, name, "azione", `${STRING} = ${value}.0; return ${value === 900 ? "0.0" : "q.any_animation_finished"};`);
function holdPose(p, id) {
  const gun = !!GUNS[id] || id === "motosega", both = gun || MELEE[id].twoHanded;
  playLoop(p, `${id}.presa`, "presa", `v.ucge_mani = ${both ? "2.0" : "1.0"}; v.ucge_zoom = ${GUNS[id] && gunOf(p, id).scope ? "1.0" : "0.0"}; return 0.0;`);
  playLoop(p, gun ? "calma" : "calma_mischia", "calma");
  if (both) playLoop(p, id === "tempesta" ? "terza_pesante" : id === "motosega" ? "terza_motosega" : gun ? "terza_arma" : "terza_due_mani", "terza");
  else playOnce(p, "vuota", "terza");
}
/** a weapon in the off hand is worn on the back or on the leg: the left arm, that the game raises to hold it, goes back down */
function wearOffhand(p, s, id, now) {
  const off = parse(itemAt(p, EquipmentSlot.Offhand)).id, busy = GUNS[id] || MELEE[id]?.twoHanded || MEDICINE[id] || isBinocular(id) || isCharge(id) || isDetonator(id), worn = !!(GUNS[off] || MELEE[off]) && !busy;
  if (worn && (!s.worn || now - s.wornAt >= 100)) { s.wornAt = now; playLoop(p, "braccio_libero", "braccio"); } else if (!worn && s.worn) playOnce(p, "vuota", "braccio");
  s.worn = worn;
}
/** both arms: the left one waits out of sight until it pulls the ring */
function holdGrenade(p) { playLoop(p, "granata.presa", "presa", "v.ucge_mani = 2.0; v.ucge_zoom = 0.0; return 0.0;"); playLoop(p, "calma_mischia", "calma"); playOnce(p, "vuota", "terza"); }
const holdMedicine = (p, id) => { playLoop(p, `${id}.presa`, "presa", "v.ucge_mani = 2.0; v.ucge_zoom = 0.0; return 0.0;"); playLoop(p, "calma_mischia", "calma"); playOnce(p, "vuota", "terza"); };
/** in third person the arms bring them to the eyes when the player crouches */
const holdBinoculars = (p, id) => { playLoop(p, `${id}.presa`, "presa", "v.ucge_mani = 2.0; v.ucge_zoom = 1.0; return 0.0;"); playLoop(p, "calma_mischia", "calma"); playLoop(p, "terza_binocolo", "terza"); };
/** first person only: lowers what is in the hands while sprinting. free = the hands are not busy with something else */
function sprint(p, s, name, free) {
  const now = system.currentTick, v = p.getVelocity(), run = free && prefsOf(p).sprint && p.isSprinting && !p.isSneaking && !p.isFlying && !p.isGliding && !p.isSwimming && Math.hypot(v.x, v.z) > .12;
  if (run && !s.running) { s.running = true; s.runAt = now; playLoop(p, `${name}.corsa_su`, "corsa"); }
  else if (!run && s.running) { s.running = false; playOnce(p, `${name}.corsa_via`, "corsa"); }
  else if (run && (now - s.runAt - 5) % 240 === 0) playLoop(p, `${name}.corsa`, "corsa"); // 240 ticks = 20 whole cycles, so a repeat does not show
}
const isCharge = (id) => GRENADES[id]?.kind === "charge", isThrown = (id) => !!GRENADES[id] && !isCharge(id);
const showCount = (p, id) => { if (isCharge(id)) { showCharges(p, markOf(p)); return; } const n = isCreative(p) ? "∞" : countGrenades(p, id); attempt(() => bar(p, `ars:${String(GRENADES[id].hud).padStart(3, "0")}§f${n}${dot(p, 7)}${markOf(p)}`)); };
function clearPose(p) { for (const c of ["presa", "calma", "terza", "mira", "azione", "corsa"]) playLoop(p, "vuota", c, "v.ucge_mani = 0.0; v.ucge_zoom = 0.0; return q.any_animation_finished;"); }

// ---------------------------------------------------------------- reloading
function startReload(p, id) {
  const s = stateOf(p), g = gunOf(p, id), now = system.currentTick;
  if (s.reload || (rounds(p, id) >= g.magazine && (familyOf(g) ? !wantsOther(p, id, g) : ["", loadedAmmo(p, id)].includes(nextAmmo(p, id))))) return;
  if (!endless(p) && rounds(p, id) < g.magazine && stock(p, id) === 0) {
    if (rounds(p, id) === 0) { playSound(p, "arsenale.vuoto", 0.6); showHud(p, id); s.lastShot = now + 6; s.held = false; attempt(() => p.startItemCooldown(reloadCategory(id), 8)); }
    return;
  }
  const ticks = Math.round(g.reload * 20), pace = Math.round((g.reloadPace ?? g.reload) * 20);
  s.reload = { id, end: now + ticks }; s.held = false; s.spin = 0;
  attempt(() => p.startItemCooldown(reloadCategory(id), ticks));
  const load = s.reload; for (const [t, name] of g.reloadSounds) playClick(p, name, Math.min(ticks, Math.round(pace * t)), () => s.reload === load);
  if (g.draw) playString(p, `${id}.ricarica`, 0); else playOnce(p, `${id}.ricarica`, "azione"); showHud(p, id, true);
}
function finishReload(p) {
  const s = stateOf(p), { id } = s.reload, g = gunOf(p, id); s.reload = undefined;
  const missing = g.magazine - rounds(p, id), kind = nextAmmo(p, id);
  if (familyOf(g)) { nock(p, id, g, kind); showHud(p, id); return; }
  if (kind && !endless(p)) takeBox(p, kind); if (kind !== loadedAmmo(p, id)) { s.loaded[id] = kind; p.setDynamicProperty(`tipo_${id}`, kind); }
  setRounds(p, id, rounds(p, id) + (endless(p) ? missing : takeAmmo(p, g.ammo, missing)), true);
  showHud(p, id);
}

/** one arrow or one flare: the one that was already there goes back to the inventory */
function nock(p, id, g, kind) {
  const s = stateOf(p), old = loadedAmmo(p, id), back = rounds(p, id) > 0 && !endless(p) ? old || `muni_${g.ammo}` : "";
  let got = 1; if (!endless(p)) { if (kind) takeBox(p, kind); else got = takeAmmo(p, g.ammo, 1); }
  if (back) { const rest = p.getComponent("minecraft:inventory").container.addItem(new ItemStack(NS + back, 1)); if (rest) p.dimension.spawnItem(rest, p.location); }
  s.loaded[id] = kind; p.setDynamicProperty(`tipo_${id}`, kind); setRounds(p, id, got, true);
}

// ---------------------------------------------------------------- damage
const blame = new Map(); // who hurt a target last, and with which weapon: decides who gets the kill
/** @param {boolean} [silent] damage over time: no mark on the crosshair */
function hurt(e, amount, by, silent = false) {
  const hp = e.getComponent("minecraft:health"); if (!hp) return false;
  if (e.typeId === "minecraft:player" && (!world.gameRules.pvp || e.getGameMode() === GameMode.Creative || e.getGameMode() === GameMode.Spectator)) return false;
  const before = hp.currentValue; if (before <= 0) return false; amount = scaled(amount, e); if (amount <= 0) return false;
  if (by?.typeId === "minecraft:player") { const s = stateOf(by); blame.set(e.id, { by: by.id, weapon: s.used, t: system.currentTick }); if (!silent) hitMark(by, 1); }
  const options = { cause: EntityDamageCause.entityAttack, damagingEntity: by };
  attempt(() => e.applyDamage(amount, options));
  if (!e.isValid) return true;
  const lost = before - (attempt(() => hp.currentValue) ?? 0), now = system.currentTick, r = ratios.get(e.id);
  if (lost > 0 && !(r && now - r.t < 10)) { ratios.set(e.id, { k: Math.min(1, lost / amount), t: now }); return true; }
  // rapid fire: the game makes a target immune for half a second after a hit, so the missing part is applied here
  if (r && now - r.t < 10) {
    const missing = amount * r.k - lost;
    if (missing > 0.01) attempt(() => { const v = hp.currentValue; if (v > missing) hp.setCurrentValue(v - missing); else e.applyDamage(1000, options); });
    return true;
  }
  return lost > 0;
}
/** remembers what the player is attacking with */
const using = (p, id) => { const s = stateOf(p); s.used = id; s.usedAt = system.currentTick; };
world.afterEvents.entityDie.subscribe(({ deadEntity: e, damageSource }) => {
  const now = system.currentTick, b = blame.get(e.id), fresh = b && now - b.t < 100; blame.delete(e.id);
  const killer = damageSource.damagingEntity?.typeId === "minecraft:player" ? damageSource.damagingEntity : fresh ? attempt(() => world.getEntity(b.by)) : undefined; if (!killer?.isValid || killer.id === e.id) return;
  const p = /** @type {import("@minecraft/server").Player} */ (killer), s = stateOf(p), weapon = fresh && b.by === p.id ? b.weapon : now - s.usedAt < 100 ? s.used : ""; if (!weapon) return;
  hitMark(p, 3); if (!GUNS[weapon] && !MELEE[weapon]) return;
  if (e.typeId !== "minecraft:player" && !attempt(() => e.matches({ families: ["monster"] }))) return; // farm animals teach nothing
  if (s.unique && s.weapon === weapon) killGift(p, s, weapon, e);
  if (addKill(p, weapon) && s.weapon === weapon && GUNS[weapon]) s.gun = improve(statsOf(weapon, parse(s.raw).code, s.unique), rankOf(p, weapon));
});
/** gifts of the unique weapons that need a kill: flames that spread, petals that heal and recharge the special move, a black hole, shells that come back, blows that get stronger */
function killGift(p, s, weapon, dead) {
  const g = GUNS[weapon] ? s.gun : bladeOf(weapon, s.unique), at = attempt(() => dead.location), dim = p.dimension;
  if (g?.ember && at) {
    for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; particle(dim, i % 2 ? "fiammata" : "brace", add(at, { x: Math.cos(a) * .7, y: .4 + (i % 3) * .4, z: Math.sin(a) * .7 }), { x: Math.cos(a), y: .6, z: Math.sin(a) }); }
    for (const e of attempt(() => dim.getEntities({ location: at, maxDistance: g.ember.radius })) ?? []) if (e.id !== dead.id && isTarget(e, p) && (e.typeId !== "minecraft:player" || world.gameRules.pvp)) attempt(() => e.setOnFire(g.ember.seconds, true));
    attempt(() => dim.playSound("arsenale.gran_vampata", at, { volume: 1, pitch: 1.15 }));
  }
  if (g?.collapse && at && system.currentTick - s.collapsed > 12) { s.collapsed = system.currentTick; collapse(p, g, dim, add(at, { x: 0, y: 1, z: 0 }), dead.id); }
  if (g?.undertow && !s.reload) { setRounds(p, weapon, Math.min(g.magazine, rounds(p, weapon) + g.undertow.shells)); playSound(p, "arsenale.cartuccia", .8); showHud(p, weapon); }
  if (g?.reap) {
    const now = system.currentTick, before = now < s.reap.until ? s.reap.n : 0; s.reap = { n: Math.min(g.reap.max, before + 1), until: now + g.reap.seconds * 20 }; showBlade(p, weapon);
    attempt(() => p.playSound("arsenale.dono", { volume: .5, pitch: .7 + s.reap.n * .1 })); if (at) for (let i = 0; i < 4; i++) particle(dim, "brace", add(at, { x: 0, y: .4 + i * .4, z: 0 }), { x: 0, y: .5, z: 0 });
  }
  if (g?.bloom) {
    attempt(() => { const h = p.getComponent("minecraft:health"); if (h.currentValue > 0) h.setCurrentValue(Math.min(h.effectiveMax, h.currentValue + g.bloom.heal)); });
    s.specials[weapon] = 0; attempt(() => p.startItemCooldown(specialCategory(weapon), 0)); attempt(() => p.playSound("arsenale.dono", { volume: .5, pitch: 1.2 }));
    if (at) for (let i = 0; i < 6; i++) particle(dim, "petalo", add(at, { x: 0, y: .5 + i * .25, z: 0 }), { x: 0, y: .4, z: 0 });
  }
}
/** drags a target towards a point, stronger if it is far; it stops right before it */
const drag = (e, to, force, up = .16) => attempt(() => { const dx = to.x - e.location.x, dz = to.z - e.location.z, l = Math.hypot(dx, dz); if (l < 1.6) return; const k = force * Math.min(1.6, .35 + l / 7); e.applyKnockback({ x: dx / l * k, z: dz / l * k }, up); });
/** gift of the Event Horizon: where an enemy falls a black hole opens, pulls the others in and crushes them */
function collapse(p, g, dim, at, deadId) {
  const { radius, damage } = g.collapse, near = () => (attempt(() => dim.getEntities({ location: at, maxDistance: radius })) ?? []).filter((e) => e.id !== deadId && isTarget(e, p) && (e.typeId !== "minecraft:player" || world.gameRules.pvp));
  particle(dim, "buco_nero", at, { x: 0, y: 1, z: 0 }); particle(dim, "gorgo", at, { x: 0, y: 1, z: 0 }, { raggio: radius * .55 }); attempt(() => dim.playSound("arsenale.rail_carica", at, { volume: 2, pitch: .55 }));
  for (const t of [1, 6, 11]) system.runTimeout(() => { for (const e of near()) drag(e, at, .95, t === 1 ? .28 : .08); }, t);
  system.runTimeout(() => {
    for (const e of near()) { const d = Math.hypot(e.location.x - at.x, e.location.y - at.y, e.location.z - at.z); hurt(e, damage * Math.max(.35, 1 - d / radius), p, true); }
    particle(dim, "bagliore", at, { x: 0, y: 1, z: 0 }, { grande: 2.6, r: 1, g: .62, b: .24 }); attempt(() => dim.playSound("arsenale.gran_vampata", at, { volume: 1.6, pitch: .6 }));
  }, 16);
}
/** gift of the Stormglass: the bolt goes from one enemy to the closest one that was not hit yet */
function chainLightning(p, g, dim, first) {
  const done = new Set([first.e.id]); let from = first.point; attempt(() => dim.playSound("arsenale.rail_pronto", from, { volume: 1.6, pitch: 1.5 })); attempt(() => p.playSound("arsenale.dono", { volume: .35, pitch: 1.6 }));
  for (let n = 0; n < g.storm.jumps; n++) {
    let next, best = Infinity; for (const e of attempt(() => dim.getEntities({ location: from, maxDistance: g.storm.reach })) ?? []) {
      if (done.has(e.id) || !isTarget(e, p) || (e.typeId === "minecraft:player" && !world.gameRules.pvp)) continue; const q = add(e.location, { x: 0, y: .9, z: 0 }), d = Math.hypot(q.x - from.x, q.y - from.y, q.z - from.z); if (d < best) { best = d; next = { e, q }; }
    }
    if (!next) return; done.add(next.e.id); lightning(dim, from, next.q); hurt(next.e, g.damage * g.storm.share * (1 - n * .15), p, true); from = next.q;
  }
}
/** a broken line of sparks */
function lightning(dim, a, b) {
  const l = Math.hypot(b.x - a.x, b.y - a.y, b.z - a.z), steps = Math.max(2, Math.min(6, Math.round(l / 1.1))); let last = a;
  for (let i = 1; i <= steps; i++) {
    const k = i / steps, w = i < steps ? .55 : 0, q = { x: a.x + (b.x - a.x) * k + (Math.random() - .5) * w, y: a.y + (b.y - a.y) * k + (Math.random() - .5) * w, z: a.z + (b.z - a.z) * k + (Math.random() - .5) * w }, d = add(q, last, -1), m = Math.hypot(d.x, d.y, d.z) || 1;
    particle(dim, "fulmine", add(last, d, .5), { x: d.x / m, y: d.y / m, z: d.z / m }, { lungo: m * .55 }); last = q;
  }
  particle(dim, "scossa", b, { x: 0, y: 1, z: 0 });
}
/** part of a bullet that gets through the vest */
function throughVest(e) {
  if (e.typeId !== "minecraft:player") return 1;
  const worn = attempt(() => e.getComponent("minecraft:equippable").getEquipment(EquipmentSlot.Chest)?.typeId); return 1 - (VESTS[worn?.slice(NS.length)] ?? 0);
}
const isTarget = (e, p) => e.id !== p.id && e.isValid && !!attempt(() => e.getComponent("minecraft:health")) && !e.getComponent("minecraft:is_tamed")?.isValid
  && attempt(() => p.getComponent("minecraft:riding")?.entityRidingOn?.id) !== e.id;

// ---------------------------------------------------------------- vectors and particles
const add = (a, b, k = 1) => ({ x: a.x + b.x * k, y: a.y + b.y * k, z: a.z + b.z * k });
const normalize = (v) => { const l = Math.hypot(v.x, v.y, v.z) || 1; return { x: v.x / l, y: v.y / l, z: v.z / l }; };
const cross = (a, b) => ({ x: a.y * b.z - a.z * b.y, y: a.z * b.x - a.x * b.z, z: a.x * b.y - a.y * b.x });
function scatter(d, degrees) {
  if (degrees <= 0) return d;
  const right = normalize(cross(d, Math.abs(d.y) > .99 ? { x: 1, y: 0, z: 0 } : { x: 0, y: 1, z: 0 })), up = cross(right, d);
  const r = Math.tan(degrees * Math.PI / 180) * Math.sqrt(Math.random()), a = Math.random() * Math.PI * 2;
  return normalize(add(add(d, right, Math.cos(a) * r), up, Math.sin(a) * r));
}
const DECOR = new Set(["fumo", "fumogeno", "scintille", "foro", "bossolo", "colpito", "brace", "petalo", "gelo", "spruzzo"]), SHARE = [1, .5, .15]; // what the "effects" setting thins out
function particle(dim, id, pos, dir, extra = {}) {
  if (DECOR.has(id)) { const share = SHARE[worldRules().effects] ?? 1; if (share < 1 && Math.random() > share) return; }
  attempt(() => {
    const m = new MolangVariableMap(); m.setFloat("variable.dx", dir.x); m.setFloat("variable.dy", dir.y); m.setFloat("variable.dz", dir.z);
    for (const k in extra) m.setFloat(`variable.${k}`, extra[k]);
    dim.spawnParticle(NS + id, pos, m);
  });
}
// The ray starts a little behind the eyes: a target that touches the player would otherwise contain the origin and be missed
const BACK = .9;
function entitiesAhead(p, head, d, distance) {
  const hits = attempt(() => p.dimension.getEntitiesFromRay(add(head, d, -BACK), d, { maxDistance: distance + BACK })) ?? [], out = [];
  for (const h of hits) {
    if (!isTarget(h.entity, p)) continue;
    if (h.distance < BACK) { const e = h.entity.location; if ((e.x - p.location.x) * d.x + (e.z - p.location.z) * d.z < 0 && Math.abs(d.y) < .8) continue; } // behind the player
    out.push({ entity: h.entity, distance: Math.max(0, h.distance - BACK) });
  }
  return out;
}
const NORMALS = { Up: { x: 0, y: 1, z: 0 }, Down: { x: 0, y: -1, z: 0 }, North: { x: 0, y: 0, z: -1 }, South: { x: 0, y: 0, z: 1 }, East: { x: 1, y: 0, z: 0 }, West: { x: -1, y: 0, z: 0 } };

// ---------------------------------------------------------------- sound of a shot
// Three layers: the shot itself, the answer of the place around the shooter (open air, room, cave) and, for players far away,
// a muffled boom that arrives late, because sound travels about 17 blocks per tick
const SPEED_OF_SOUND = 17, FAR = 44, FARTHEST = 230;
const SIDES = [{ x: 1, y: 0, z: 0 }, { x: -1, y: 0, z: 0 }, { x: 0, y: 0, z: 1 }, { x: 0, y: 0, z: -1 }];
function placeOf(p, s, head, now) {
  if (now - s.placeAt < 20) return s.place; s.placeAt = now;
  const reach = (d, max) => { const b = attempt(() => p.dimension.getBlockFromRay(head, d, { maxDistance: max, includeLiquidBlocks: false, includePassableBlocks: false })); if (!b) return max; const q = b.block.location; return Math.hypot(q.x - head.x, q.y - head.y, q.z - head.z); };
  const roof = reach({ x: 0, y: 1, z: 0 }, 24); if (roof >= 24) return (s.place = "aperto");
  const walls = SIDES.map((d) => reach(d, 24)), closed = walls.filter((w) => w < 24).length; if (closed < 2) return (s.place = "aperto");
  return (s.place = roof > 6 || walls.reduce((a, w) => a + w, 0) / 4 > 9 || (p.dimension.id === "minecraft:overworld" && head.y < 45) || p.dimension.id === "minecraft:nether" ? "grotta" : "stanza");
}
function gunshot(p, s, g, head, now) {
  const quiet = g.tail === "silenziata", dim = p.dimension;
  const loud = quiet ? 1 : 4; playSound(p, `arsenale.sparo_${g.sound}`, loud, .985 + Math.random() * .03);
  if (now - s.tailAt >= (g.fireDelay <= 3 ? 5 : 1)) { // in a burst the echoes would pile up: one every few shots is enough
    s.tailAt = now; playSound(p, `arsenale.coda_${placeOf(p, s, head, now)}_${g.tail}`, loud, .97 + Math.random() * .06);
    if (!quiet) farAway(dim, head, `arsenale.lontano_${g.tail}`, 1);
  }
  // revolvers and double barrels keep their cases
  if (!(g.blast || g.arrow || g.charge || g.flare || g.smoke) && !/^(tamburo|canne)/.test(g.reloadSounds[0][1]) && now - s.casingAt >= 6) { s.casingAt = now; system.runTimeout(() => { if (p.isValid) playSound(p, g.pellets > 1 ? "arsenale.bossolo_cal12" : "arsenale.bossolo", .8, .94 + Math.random() * .12); }, (g.action ? 19 : 9) + (Math.random() * 4 | 0)); }
}
/** heard by whoever is too far for the real sound: played near them, in the right direction */
function farAway(dim, from, id, volume) {
  for (const q of attempt(() => dim.getPlayers({ location: from, minDistance: FAR, maxDistance: FARTHEST })) ?? []) {
    const ear = q.getHeadLocation(), d = Math.hypot(from.x - ear.x, from.y - ear.y, from.z - ear.z), k = 10 / d;
    system.runTimeout(() => attempt(() => { const e = q.getHeadLocation(); q.playSound(id, { location: { x: e.x + (from.x - ear.x) * k, y: e.y + (from.y - ear.y) * k, z: e.z + (from.z - ear.z) * k }, volume: volume * Math.max(.12, 1 - (d - FAR) / (FARTHEST - FAR)), pitch: .96 + Math.random() * .08 }); }), Math.round(d / SPEED_OF_SOUND));
  }
}

// ---------------------------------------------------------------- shooting
/** incendiary rounds burn, tracers leave the target in sight for a while */
function ammoEffect(p, s, dim, load, { e, point }, now) {
  if (!e.isValid) return;
  if (load.burn) { attempt(() => e.setOnFire(load.burn, true)); particle(dim, "brace", point, { x: 0, y: .6, z: 0 }); }
  if (load.trace) s.traced.set(e.id, now + load.trace * 20);
}
function showTraced(p, s, now) { // marks seen only by the shooter, also through walls
  const eye = p.getHeadLocation();
  for (const [id, until] of s.traced) {
    const e = now < until ? attempt(() => world.getEntity(id)) : undefined, at = e?.isValid && e.dimension.id === p.dimension.id ? attempt(() => e.getHeadLocation()) : undefined; if (!at) { s.traced.delete(id); continue; }
    const v = add(at, eye, -1), l = Math.hypot(v.x, v.y, v.z); if (l > 2 && l < 96) attempt(() => p.spawnParticle(`${NS}termico`, add(eye, v, Math.min(1, 14 / l) - .04)));
  }
}
/** gift of the Fiend: hits warm the core; when it is full it melts for a few seconds */
function heatCore(p, s, g, now) {
  if (now - s.coreAt > 200) s.core = 0; s.coreAt = now; if (++s.core < g.core.hits) return;
  s.core = 0; s.molten = now + g.core.seconds * 20; playSound(p, "arsenale.gran_vampata", 1, .8); attempt(() => p.playSound("arsenale.dono", { volume: .7, pitch: .5 }));
  const at = add(p.getHeadLocation(), p.getViewDirection(), 1); for (let i = 0; i < 5; i++) particle(p.dimension, "brace", add(at, { x: (Math.random() - .5) * .6, y: -.25, z: (Math.random() - .5) * .6 }), { x: 0, y: .7, z: 0 });
  system.runTimeout(() => { if (p.isValid && s.weapon && s.gun?.core) refresh(p); }, g.core.seconds * 20 + 1);
}
function erupt(p, g, dim, { e, q, point }) {
  attempt(() => e.setOnFire(4, true)); particle(dim, "fiammata", point, { x: 0, y: 1, z: 0 }); particle(dim, "brace", point, { x: 0, y: .6, z: 0 });
  for (const other of attempt(() => dim.getEntities({ location: point, maxDistance: g.core.radius })) ?? []) if (other.id !== e.id && isTarget(other, p) && hurt(other, q * .4, p, true)) attempt(() => other.setOnFire(4, true));
}
/** gifts of the unique weapons that act on whoever is hit: cold or fire */
function shotGift(g, dim, { e, point, headshot }) {
  if (!e.isValid) return;
  if (g.ember) { attempt(() => e.setOnFire(g.ember.seconds, true)); particle(dim, "brace", point, { x: 0, y: .6, z: 0 }); }
  if (g.frost) {
    attempt(() => e.addEffect("slowness", g.frost.seconds * 20, { amplifier: 2, showParticles: false })); particle(dim, "gelo", point, { x: 0, y: .3, z: 0 });
    if (headshot) { attempt(() => e.addEffect("slowness", Math.round(g.frost.head * 20), { amplifier: 9, showParticles: false })); attempt(() => e.addEffect("weakness", Math.round(g.frost.head * 20), { amplifier: 4, showParticles: false })); for (let i = 0; i < 3; i++) particle(dim, "gelo", add(e.location, { x: 0, y: .4 + i * .6, z: 0 }), { x: 0, y: .2, z: 0 }); attempt(() => dim.playSound("random.glass", point, { volume: .7, pitch: 1.4 })); }
  }
}
/** @param {boolean} [follows] a shot that comes from an earlier press: the rest of a burst, or the end of a charge */
function fire(p, id, follows = false) {
  const s = stateOf(p), g = gunOf(p, id), now = system.currentTick, dim = p.dimension;
  if (s.reload || (!follows && now - s.lastShot < g.fireDelay)) return;
  if (rounds(p, id) <= 0) { if (follows) return; if (prefsOf(p).autoReload || now - s.lastShot > 6 && !s.held) startReload(p, id); else playSound(p, "arsenale.vuoto", .5); return; }
  if (g.draw) return; // bows have their own way: startDraw and loose
  if (g.charge && !follows) { charge(p, s, g, id, now); return; }
  const signal = g.flare && SPECIAL_ROUNDS[loadedAmmo(p, id)]?.supply, no = signal ? supplyBlocked(p) : ""; if (no) { if (now - s.told > 20) { s.told = now; playSound(p, "arsenale.vuoto", .5); attempt(() => p.sendMessage(`§eSupply§r  ${no}`)); } return; }
  if (g.spinUp && s.spin < g.spinUp) return;
  s.lastShot = now; using(p, id); const molten = !!g.core && now < s.molten; if (!molten) setRounds(p, id, rounds(p, id) - 1);
  const load = takesSpecial(g) ? SPECIAL_AMMO[loadedAmmo(p, id)] : undefined, power = load?.damage ?? 1, pierce = g.pierce + (load?.pierce ?? 0);
  const head = p.getHeadLocation(), view = p.getViewDirection(), v = p.getVelocity();
  const aim = p.isSneaking ? g.aimSpread ?? 1 : g.hipSpread ?? 1, rested = g.bipod && p.isSneaking && p.isOnGround;
  let spread = g.spread * aim * (p.isSneaking ? (g.scope ? 0.02 : 0.25) : 1) * (1 + Math.min(1.2, Math.hypot(v.x, v.z) * 5)) * (p.isOnGround ? 1 : 1.5);
  if (g.pellets > 1) spread = g.spread * aim * (p.isSneaking ? 0.7 : 1);
  spread *= (1 + .25 * s.heat) * (load?.spread ?? 1); s.heat = Math.min(1, s.heat + .08 + g.recoil * .08); if (rested) spread = 0;
  const ghillie = p.isSneaking && perksOf(p).set === "wraith"; if (ghillie) spread *= .5; const exo = perksOf(p).set === "exo"; if (exo) spread *= .7;
  const kick = g.recoil * (rested ? .4 : 1) * (ghillie ? .6 : 1) * (exo ? .65 : 1);
  if (g.burst && !follows) for (let k = 1; k < g.burst; k++) system.runTimeout(() => { if (p.isValid && heldWeapon(p) === id) fire(p, id, true); }, k * 2);
  const right = normalize(cross(view, { x: 0, y: 1, z: 0 })), muzzle = add(add(add(head, view, 1.1), right, p.isSneaking ? 0 : .28), { x: 0, y: p.isSneaking ? -.12 : -.22, z: 0 });
  const finale = g.lastRound && rounds(p, id) === 0 ? g.lastRound : 1; if (finale > 1) playSound(p, "arsenale.dono", .8, .6); // gift: the last round of the cylinder
  const hits = new Map(); let practice; // practice = what the shot does to a Range Target
  if (g.flames) spray(p, s, g, head, view, muzzle, now);
  else if (g.flare) launchFlare(p, !!signal, g.flare, add(head, view, .7), scatter(view, spread), g.damage);
  else if (g.blast || g.arrow) launch(p, g, add(head, view, .6), scatter(view, spread));
  else for (let i = 0; i < g.pellets; i++) {
    const d = scatter(view, spread); let end = g.range, impact;
    const b = attempt(() => dim.getBlockFromRay(head, d, { maxDistance: g.range, includeLiquidBlocks: false, includePassableBlocks: false }));
    if (b) { impact = add(b.block.location, b.faceLocation); end = Math.hypot(impact.x - head.x, impact.y - head.y, impact.z - head.z); }
    const targets = entitiesAhead(p, head, d, Math.max(.5, end)).filter((h) => h.distance <= end + .1).sort((x, y) => x.distance - y.distance).slice(0, pierce);
    targets.forEach((h, n) => {
      const point = add(head, d, h.distance), t = attempt(() => h.entity.getHeadLocation());
      const headshot = !!t && point.y > t.y - .28 && h.entity.typeId !== "minecraft:ender_dragon";
      const falloff = Math.max(.45, 1 - Math.max(0, h.distance / g.range - .4) * .9);
      const o = hits.get(h.entity.id) ?? { e: h.entity, q: 0, headshot: false, point };
      o.q += g.damage * power * finale * streakBonus(p, g, h.entity.id) * falloff * (headshot ? 1.6 : 1) * (n ? .6 : 1); o.headshot ||= headshot; hits.set(h.entity.id, o);
      if (n === pierce - 1) { end = h.distance; impact = undefined; }
    });
    if (g.charge) beam(dim, muzzle, add(head, d, end));
    else if (g.pellets === 1 || i % 3 === 0) { const c = load?.trail ?? (molten ? [1, .5, .15] : undefined); particle(dim, c ? "tracciante_c" : "tracciante", add(muzzle, d, .6), normalize(add(add(head, d, end), muzzle, -1)), { vel: 140, vita: Math.max(.02, Math.min(1, end / 140)), ...(c ? { r: c[0], g: c[1], b: c[2] } : {}) }); }
    if (impact && b?.block.typeId === TARGET) { const a = aimAt(b.block, head, d); if (a) { const bull = a.r < BULL; practice ??= { block: b.block, damage: 0, bull: false, at: a.at }; practice.damage += g.damage * power * finale * streakBonus(p, g, "range_target") * Math.max(.45, 1 - Math.max(0, end / g.range - .4) * .9) * (bull ? 1.6 : 1); practice.bull ||= bull; impact = undefined; } }
    if (impact && b) { const n = NORMALS[b.face] ?? NORMALS.Up, q = add(impact, n, .02); particle(dim, "foro", q, n); particle(dim, "scintille", q, n); if (i === 0) attempt(() => dim.playSound("hit.stone", q, { volume: .5, pitch: 1.4 })); }
  }
  if (practice) { practice.damage = scaled(practice.damage); scoreTarget(p, practice); }
  let headshot = false, landed = false, struck = practice ? "range_target" : "";
  for (const [target, o] of hits) if (hurt(o.e, o.q * (load?.piercesVests ? 1 : throughVest(o.e)), p)) { landed = true; struck ||= target; headshot ||= o.headshot; particle(dim, "colpito", o.point, view); if (g.frost || g.ember) shotGift(g, dim, o); if (g.undertow && o.e.isValid) { const pull = o.e; system.run(() => { if (pull.isValid) drag(pull, p.location, g.undertow.force); }); particle(dim, "spruzzo", o.point, { x: 0, y: .6, z: 0 }); } if (load) ammoEffect(p, s, dim, load, o, now); if (molten) erupt(p, g, dim, o); }
  if (landed && headshot) hitMark(p, 2);
  if (g.streak && struck) addToStreak(p, g, struck);
  if (g.core && struck && !molten) heatCore(p, s, g, now);
  if (g.storm && landed && ++s.volts >= g.storm.every) { s.volts = 0; chainLightning(p, g, dim, hits.values().next().value); }
  if (g.refund && !struck && Math.random() < g.refund) setRounds(p, id, rounds(p, id) + 1); // a miss can come back
  if (!g.auto || now - s.lastKick >= 4) { s.lastKick = now; playOnce(p, `${id}.sparo`, "azione"); }
  const cased = !(g.blast || g.arrow || g.flames || g.charge || g.flare || g.smoke);
  if (!g.flames) { gunshot(p, s, g, head, now); if (g.smoke) for (let k = 0; k < g.smoke; k++) particle(dim, "fumogeno", add(add(muzzle, view, .5 + k * .55), { x: (Math.random() - .5) * .5, y: Math.random() * .3, z: (Math.random() - .5) * .5 }), view); else if (!g.arrow) particle(dim, "fumo", muzzle, view); } if (cased) particle(dim, "bossolo", add(muzzle, view, -.6), add(right, { x: 0, y: .9, z: 0 }), { cal: g.pellets > 1 ? 1 : 0 });
  const f = (kick * (p.isSneaking ? .05 : .09) * prefsOf(p).shake / 100).toFixed(3); if (Number(f) > 0) attempt(() => p.runCommand(`camerashake add @s ${f} 0.12 rotational`));
  if (g.action) playClick(p, g.action, 9, () => heldWeapon(p) === id && !s.reload);
  if (kick >= 3) attempt(() => p.applyKnockback({ x: -view.x * .25 * (kick - 2), z: -view.z * .25 * (kick - 2) }, 0));
  showHud(p, id);
  if (rounds(p, id) === 0) { s.held = false; s.burst = -999; if (prefsOf(p).autoReload) system.runTimeout(() => { if (p.isValid && heldWeapon(p) === id) startReload(p, id); }, Math.max(6, g.fireDelay)); }
}

// ---------------------------------------------------------------- Range Target
const TARGET = `${NS}range_target`, BULL = 1.45 / 16, DISC = 6.6 / 16;
const series = new Map(); // player id -> the shots of this series, summed up in chat when it ends
/** point of the disc on the line of fire, and its distance from the centre; nothing if the shot goes by */
function aimAt(block, from, d) {
  const c = block.location, dir = attempt(() => block.permutation.getState("minecraft:cardinal_direction")) ?? "north", z = dir === "north" || dir === "south";
  const plane = (z ? c.z : c.x) + .5, k = (plane - (z ? from.z : from.x)) / (z ? d.z : d.x); if (!Number.isFinite(k) || k < 0) return undefined;
  const at = add(from, d, k), r = Math.hypot((z ? at.x - c.x : at.z - c.z) - .5, at.y - c.y - 8.6 / 16); return r <= DISC ? { at, r } : undefined;
}
/** @param {any} p @param {{ damage: number, bull: boolean, at: any, block?: any }} shot */
function scoreTarget(p, { damage, bull, at }) {
  const now = system.currentTick, dim = p.dimension, eye = p.getHeadLocation(), look = p.getViewDirection(), right = normalize(cross(look, { x: 0, y: 1, z: 0 })), far = Math.hypot(at.x - eye.x, at.y - eye.y, at.z - eye.z);
  let q = series.get(p.id); if (!q) series.set(p.id, q = { hits: 0, damage: 0, bulls: 0, first: now, last: now, shown: -9, far }); q.hits++; q.damage += damage; q.last = now; q.far = far; if (bull) q.bulls++;
  particle(dim, "scintille", add(at, look, -.12), { x: -look.x, y: -look.y, z: -look.z }); if (now - q.shown < 3) return; q.shown = now; // fast weapons: not a number for every bullet
  hitMark(p, bull ? 2 : 1); attempt(() => dim.playSound("arsenale.bersaglio", at, { volume: 1.2, pitch: (bull ? 1.25 : 1) * (.97 + Math.random() * .06) }));
  const text = damage >= 10 ? String(Math.round(damage)) : damage.toFixed(1), size = .075 + Math.min(40, far) * .008, base = add(add(at, look, -.3), { x: 0, y: .25 + size, z: 0 }), side = (Math.random() - .5) * .3;
  [...text].forEach((c, i) => particle(dim, "cifra", add(base, right, side + (i - (text.length - 1) / 2) * size * 1.35), look, { n: c === "." ? 10 : Number(c), grande: size, g: bull ? .78 : 1, b: bull ? .2 : 1 }));
}
system.runInterval(() => {
  for (const [id, q] of series) if (system.currentTick - q.last > 40) {
    series.delete(id); const p = /** @type {import("@minecraft/server").Player | undefined} */ (attempt(() => world.getEntity(id))); if (!p?.isValid) continue; const seconds = (q.last - q.first) / 20;
    p.sendMessage(`§eRange Target§r  ${q.hits} hit${q.hits > 1 ? "s" : ""}, ${q.damage.toFixed(1)} damage${seconds >= .5 ? `, ${(q.damage / seconds).toFixed(1)} per second` : ""}${q.bulls ? `, ${q.bulls} bullseye${q.bulls > 1 ? "s" : ""}` : ""}, ${q.far.toFixed(0)} m`);
  }
}, 10);

// ---------------------------------------------------------------- railgun and flamethrower
function charge(p, s, g, id, now) {
  if (now < s.charging) return; s.charging = now + g.charge + 2; playSound(p, "arsenale.rail_carica", 1);
  for (let t = 3; t < g.charge; t += 3) system.runTimeout(() => { if (p.isValid && s.weapon === id) particle(p.dimension, "scossa", add(add(p.getHeadLocation(), p.getViewDirection(), 1.3), { x: 0, y: -.2, z: 0 }), p.getViewDirection()); }, t);
  system.runTimeout(() => { if (p.isValid && heldWeapon(p) === id && !s.reload) fire(p, id, true); }, g.charge);
}
function beam(dim, from, to) {
  const d = normalize(add(to, from, -1)), l = Math.min(72, Math.hypot(to.x - from.x, to.y - from.y, to.z - from.z));
  for (let k = 1; k < l; k += 2) { particle(dim, "raggio", add(from, d, k), d); if (k % 6 === 1) particle(dim, "scossa", add(from, d, k), d); }
  for (let k = 0; k < 4; k++) particle(dim, "scossa", to, d);
}
// plants that burn away, and blocks that keep a fire on their sides. Real fire: it spreads as usual if the world lets it
const TINDER = /:(short_grass|tall_grass|fern|large_fern|leaf_litter|deadbush|short_dry_grass|tall_dry_grass|bush|firefly_bush|vine|snow_layer)$/;
const FLAMMABLE = /(oak|spruce|birch|jungle|acacia|mangrove|cherry|bamboo|_log|_wood|planks|leaves|azalea|wool|carpet|hay_block|bookshelf|lectern|composter|:tnt|coal_block|dried_kelp_block|beehive|bee_nest|scaffolding|:target)/;
function setAlight(p, dim, head, d, range) {
  const ray = (passable) => dim.getBlockFromRay(head, d, { maxDistance: range, includeLiquidBlocks: true, includePassableBlocks: passable });
  const near = ray(true); if (!near || near.block.isLiquid || /fire$/.test(near.block.typeId)) return;
  let spot = near.block;
  if (!TINDER.test(spot.typeId)) {
    const hit = ray(false); if (!hit || hit.block.isLiquid) return; const n = NORMALS[hit.face]; if (!n || (hit.face !== "Up" && !FLAMMABLE.test(hit.block.typeId))) return;
    spot = dim.getBlock(add(hit.block.location, n)); if (!spot || !(spot.isAir || TINDER.test(spot.typeId))) return;
  }
  const at = spot.center(); if (Math.hypot(at.x - p.location.x, at.y - p.location.y, at.z - p.location.z) < 2.2) return; // not under your own feet
  spot.setType("minecraft:fire");
  if (!world.gameRules.doFireTick) { const { location } = spot; system.runTimeout(() => attempt(() => { const b = dim.getBlock(location); if (b?.typeId === "minecraft:fire") b.setType("minecraft:air"); }), 160); } // where fire does not spread it would never go out
}
function spray(p, s, g, head, view, muzzle, now) {
  const dim = p.dimension; if (p.isInWater) { if (now - s.flameAt >= 8) { s.flameAt = now; playSound(p, "arsenale.vuoto", .6); } return; }
  particle(dim, "fiammone", muzzle, scatter(view, 4)); if (now % 4 === 0) particle(dim, "fumo", add(muzzle, view, 5), view);
  const wall = (d, far) => { const b = attempt(() => dim.getBlockFromRay(head, d, { maxDistance: far, includeLiquidBlocks: true, includePassableBlocks: false })); return b ? add(b.block.location, b.faceLocation) : undefined; };
  for (const e of attempt(() => dim.getEntities({ location: head, maxDistance: g.range + 1 })) ?? []) {
    if (!isTarget(e, p)) continue; const to = add(add(e.location, { x: 0, y: .9, z: 0 }), head, -1), l = Math.hypot(to.x, to.y, to.z), d = normalize(to);
    if (l > g.range || (l > 1.5 && d.x * view.x + d.y * view.y + d.z * view.z < Math.cos(g.flames * Math.PI / 180)) || wall(d, Math.max(.1, l - .5))) continue;
    if (hurt(e, g.damage * (1 - l / g.range * .4), p)) attempt(() => e.setOnFire(5, true));
  }
  if (worldRules().burnBlocks && now % 4 === 0 && p.getGameMode() !== GameMode.Adventure) for (let i = 0; i < 2; i++) attempt(() => setAlight(p, dim, head, scatter(view, g.flames * .8), g.range));
  const face = attempt(() => dim.getBlockFromRay(head, view, { maxDistance: g.range, includeLiquidBlocks: false, includePassableBlocks: false }))?.block; if (face?.typeId === TARGET) { const a = aimAt(face, head, view); if (a) scoreTarget(p, { block: face, damage: g.damage, bull: false, at: a.at }); }
  if (now - s.flameAt >= 8) { // sound and flames on the ground, a few times per second
    s.flameAt = now; playSound(p, `arsenale.sparo_${g.sound}`, 2); const hit = wall(view, g.range), end = hit ?? add(head, view, g.range * .8); if (hit || end.y < head.y + 1) burnGround(p, dim, add(end, view, -.4), 1.5, 4);
  }
}

// ---------------------------------------------------------------- bows: hold to draw, let go to shoot
const drawn = (s, g) => (s.drawAt < 0 ? 0 : Math.min(1, (system.currentTick - s.drawAt) / g.draw));
/** @param {boolean} [tap] the device says nothing when the finger goes up: the arrow leaves by itself at full draw */
function startDraw(p, id, tap = false) {
  const s = stateOf(p), g = gunOf(p, id), now = system.currentTick; if (s.reload || now - s.lastShot < g.fireDelay) return;
  if (s.drawAt >= 0) { if (!tap) s.drawTap = 0; return; } if (rounds(p, id) <= 0) { startReload(p, id); return; }
  s.drawAt = now; s.drawTap = tap ? now + g.draw + 2 : 0; playString(p, `${id}.tendi`, 900); playSound(p, "arsenale.arco_tendi", .7, Math.max(.7, Math.min(1.5, 14 / g.draw)));
}
function loose(p, id) {
  const s = stateOf(p), g = gunOf(p, id), k = drawn(s, g), now = system.currentTick; if (s.drawAt < 0) return; s.drawAt = -1; s.drawTap = 0; const early = k < .3 || rounds(p, id) <= 0; playString(p, `${id}.sparo`, early ? 0 : 300);
  if (early) { showHud(p, id); return; } // let go too early: the arrow stays on the string
  const kind = loadedAmmo(p, id), load = SPECIAL_ROUNDS[kind], head = p.getHeadLocation(), view = p.getViewDirection(), v = p.getVelocity(), set = perksOf(p).set; s.lastShot = now; using(p, id);
  const spread = g.spread * (p.isSneaking ? .25 : 1) * (1 + Math.min(1.2, Math.hypot(v.x, v.z) * 5)) * (1 + (1 - k) * 3) * (set === "exo" ? .7 : 1) * (set === "wraith" && p.isSneaking ? .5 : 1), flight = { ...g.arrow, speed: g.arrow.speed * (.45 + .55 * k) };
  setRounds(p, id, 0); launch(p, { ...g, id, load, item: kind || `muni_${g.ammo}`, damage: g.damage * (.3 + .7 * k) * (load?.damage ?? 1), arrow: flight, pierces: load?.pierce ?? 0 }, add(head, view, .7), scatter(view, spread));
  playSound(p, "arsenale.sparo_arco", 1, (1.12 - g.recoil * .25) * (.97 + Math.random() * .06)); const f = (g.recoil * .06 * prefsOf(p).shake / 100).toFixed(3); if (Number(f) > 0) attempt(() => p.runCommand(`camerashake add @s ${f} 0.1 rotational`));
  if (endless(p) || stock(p, id) > 0) startReload(p, id); else showHud(p, id);
}
/** arrows that burst, or that pass their charge on to whoever is near */
function arrowEffect(o, at, target) {
  const { g, p, dim } = o, load = g.load; if (!load) return;
  if (load.blast) {
    const rule = { breaksBlocks: worldRules().breakBlocks, causesFire: false, allowUnderwater: true }; shieldFromBlast(dim, at, load.blast); attempt(() => dim.createExplosion(at, load.blast, p.isValid ? { ...rule, source: p } : rule)); attempt(() => dim.playSound("arsenale.esplosione", at, { volume: 2.5, pitch: 1.25 })); farAway(dim, at, "arsenale.esplosione_lontana", .6);
  }
  if (load.shock) {
    const q = load.shock, stun = (e) => { attempt(() => e.addEffect("slowness", Math.round(q.stun * 20), { amplifier: 9, showParticles: false })); attempt(() => e.addEffect("weakness", Math.round(q.stun * 20), { amplifier: 4, showParticles: false })); for (let i = 0; i < 4; i++) particle(dim, "scossa", add(e.location, { x: 0, y: .3 + i * .45, z: 0 }), { x: 0, y: 1, z: 0 }); };
    attempt(() => dim.playSound("arsenale.freccia_scossa", at, { volume: 1.6 })); for (let i = 0; i < 6; i++) particle(dim, "scossa", at, { x: 0, y: 1, z: 0 }); if (target?.isValid) stun(target);
    const near = (attempt(() => dim.getEntities({ location: at, maxDistance: q.radius })) ?? []).filter((e) => e.id !== target?.id && isTarget(e, p)).slice(0, q.targets);
    for (const e of near) { const to = add(e.location, { x: 0, y: 1, z: 0 }), d = normalize(add(to, at, -1)), l = Math.hypot(to.x - at.x, to.y - at.y, to.z - at.z); if (hurt(e, q.damage * throughVest(e), p)) stun(e); for (let k = .5; k < l; k += .8) particle(dim, "raggio", add(at, d, k), d); }
  }
}

// ---------------------------------------------------------------- grenades, rockets and crossbow bolts
// flown by the script one tick at a time: position, speed and gravity in blocks per tick
const flying = [];
function strike(o, at, target) { // a bolt: hurts what it hits and can often be picked up again
  const { g, p, dim } = o, d = normalize(o.v); if (p.isValid) using(p, g.id ?? stateOf(p).used); let where = add(at, d, -.25);
  if (target) {
    const t = attempt(() => target.getHeadLocation()), headshot = !!t && at.y > t.y - .28; where = target.location;
    if (hurt(target, g.damage * (headshot ? 1.6 : 1) * (g.load?.piercesVests ? 1 : throughVest(target)), p)) { particle(dim, "colpito", at, d); if (headshot) hitMark(p, 2); attempt(() => dim.playSound("arsenale.impatto_lama", at, { volume: .7, pitch: 1.2 })); }
  } else { const a = o.block?.typeId === TARGET && aimAt(o.block, add(at, d, -1), d); if (a && p.isValid) scoreTarget(p, { block: o.block, damage: g.damage * (a.r < BULL ? 1.6 : 1), bull: a.r < BULL, at: a.at }); particle(dim, "scintille", where, { x: -d.x, y: -d.y, z: -d.z }); attempt(() => dim.playSound("random.bowhit", at, { volume: 1, pitch: .9 + Math.random() * .2 })); }
  arrowEffect(o, where, target); if (o.g.load?.blast || o.g.load?.shock || (target && g.pierces > 0)) return; // spent, or still flying
  if (p.isValid && !endless(p) && Math.random() < g.arrow.recover * (target ? .6 : 1)) attempt(() => dim.spawnItem(new ItemStack(NS + (g.item ?? `muni_${g.ammo}`), 1), where));
}
/** the arrow everyone sees: it leaves the bow, a little below the eye, and meets the real one on its way */
function showArrow(p, g, from, dir) {
  const { speed, gravity } = g.arrow, head = p.getHeadLocation(), view = p.getViewDirection(), right = normalize(cross(view, { x: 0, y: 1, z: 0 })), aim = p.isSneaking;
  const start = add(add(add(head, view, 1), right, aim ? .06 : .24), { x: 0, y: aim ? -.16 : -.2, z: 0 }), near = (attempt(() => p.dimension.getEntitiesFromRay(head, view, { maxDistance: 48 })) ?? []).filter((h) => isTarget(h.entity, p)).sort((a, b) => a.distance - b.distance)[0];
  const ticks = Math.max(3, Math.min(near?.distance ?? 26, 40) / speed), v = add({ x: dir.x * speed, y: dir.y * speed, z: dir.z * speed }, add(from, start, -1), 1 / ticks), pace = Math.hypot(v.x, v.y, v.z);
  const values = { vel: pace * 20, g: -gravity * 400, vita: near && !(g.pierces > 0) ? Math.max(.05, (near.distance - 1) / speed / 20) : 6 }; for (const k of ["freccia", "freccia_coda"]) particle(p.dimension, k, start, normalize(v), values);
}
function launch(p, g, from, dir) {
  const flight = g.blast ?? g.arrow; if (g.arrow) { flying.push({ p, g, flight, dim: p.dimension, at: from, v: { x: dir.x * flight.speed, y: dir.y * flight.speed, z: dir.z * flight.speed }, age: 0, end: strike }); showArrow(p, g, from, dir); return; }
  if (g.blast.speed > 2.5) for (const k of [1.2, 1.8, 2.4]) particle(p.dimension, "scia", add(p.getHeadLocation(), dir, -k), { x: -dir.x, y: -dir.y, z: -dir.z }); // back blast
  flying.push({ p, g, flight, dim: p.dimension, at: from, v: { x: dir.x * g.blast.speed, y: dir.y * g.blast.speed, z: dir.z * g.blast.speed }, age: 0, end: explode });
}
function explode(o, at, target) {
  if (target) hurt(target, o.g.damage, o.p);
  const back = normalize(o.v), centre = add(at, back, -.3), options = { breaksBlocks: worldRules().breakBlocks, causesFire: EXPLOSIONS.causeFire, allowUnderwater: true };
  shieldFromBlast(o.dim, centre, o.g.blast.radius);
  attempt(() => o.dim.createExplosion(centre, o.g.blast.radius, o.p.isValid ? { ...options, source: o.p } : options));
  attempt(() => o.dim.spawnParticle("minecraft:huge_explosion_emitter", centre));
  attempt(() => o.dim.playSound("arsenale.esplosione", centre, { volume: 4, pitch: .95 + Math.random() * .1 })); farAway(o.dim, centre, "arsenale.esplosione_lontana", 1);
  for (const p of o.dim.getPlayers({ location: centre, maxDistance: 18 })) attempt(() => p.runCommand("camerashake add @s 0.4 0.4 positional"));
}
/** @returns {boolean} true while it is still flying */
function fly(o) {
  if (o.g.guided && o.p.isValid && o.p.dimension.id === o.dim.id) { // turns towards the crosshair of the shooter
    const eye = o.p.getHeadLocation(), look = o.p.getViewDirection(), far = Math.hypot(o.at.x - eye.x, o.at.y - eye.y, o.at.z - eye.z) + 10, speed = Math.hypot(o.v.x, o.v.y, o.v.z);
    const want = normalize(add(add(eye, look, far), o.at, -1)), now = normalize(o.v), turn = normalize(add(now, want, .3)); o.v = { x: turn.x * speed, y: turn.y * speed, z: turn.z * speed };
  }
  const step = Math.hypot(o.v.x, o.v.y, o.v.z), d = normalize(o.v); if (++o.age > 120) { if (o.g.blast) explode(o, o.at); return false; }
  const b = o.dim.getBlockFromRay(o.at, d, { maxDistance: step, includeLiquidBlocks: false, includePassableBlocks: false });
  let reach = step; if (b) { const q = add(b.block.location, b.faceLocation); reach = Math.hypot(q.x - o.at.x, q.y - o.at.y, q.z - o.at.z); }
  const hit = o.dim.getEntitiesFromRay(o.at, d, { maxDistance: Math.max(.3, reach) }).filter((h) => isTarget(h.entity, o.p) && !o.passed?.has(h.entity.id) && h.distance <= reach + .1).sort((x, y) => x.distance - y.distance)[0];
  if (hit) { o.end(o, add(o.at, d, hit.distance), hit.entity); if (o.g.pierces > 0) { o.g.pierces--; (o.passed ??= new Set()).add(hit.entity.id); o.at = add(o.at, d, hit.distance); return true; } return false; }
  if (b) { o.block = b.block; o.end(o, add(o.at, d, reach)); return false; }
  if (o.g.arrow) { o.at = add(o.at, d, step); o.v.y -= o.flight.gravity; return true; }
  const rocket = o.g.blast.speed > 2.5;
  particle(o.dim, "proiettile", o.at, d, { vel: step * 20, largo: rocket ? .42 : .16, alto: rocket ? .16 : .1 });
  if (rocket) { particle(o.dim, "vampa", o.at, { x: -d.x, y: -d.y, z: -d.z }); particle(o.dim, "scia", add(o.at, d, step * .5), d); }
  if (rocket || o.age % 2) particle(o.dim, "scia", o.at, d);
  o.at = add(o.at, d, step); o.v.y -= o.flight.gravity; return true;
}
system.runInterval(() => { for (let i = flying.length - 1; i >= 0; i--) if (!attempt(() => fly(flying[i]))) flying.splice(i, 1); });

// ---------------------------------------------------------------- melee
function nearby(p, radius, angle) {
  const v = p.getViewDirection(), o = p.location, h = Math.hypot(v.x, v.z) || 1, cosine = Math.cos(angle * Math.PI / 360);
  return p.dimension.getEntities({ location: o, maxDistance: radius }).filter((e) => {
    if (!isTarget(e, p)) return false; const dx = e.location.x - o.x, dz = e.location.z - o.z, l = Math.hypot(dx, dz);
    return l < .8 || (dx * v.x + dz * v.z) / (l * h) >= cosine;
  });
}
const push = (e, p, force, up) => attempt(() => { const dx = e.location.x - p.location.x, dz = e.location.z - p.location.z, l = Math.hypot(dx, dz) || 1; e.applyKnockback({ x: dx / l * force, z: dz / l * force }, up); });
function ring(p, r) { for (let i = 0; i < 20; i++) { const a = i / 20 * Math.PI * 2; attempt(() => p.dimension.spawnParticle("minecraft:basic_crit_particle", { x: p.location.x + Math.cos(a) * r, y: p.location.y + .8, z: p.location.z + Math.sin(a) * r })); } }
const thud = (p, volume, pitch) => playSound(p, "arsenale.impatto_pesante", volume, pitch);
// hit = tick of the animation in which the blow lands
const SPECIALS = {
  bleed: { hit: 3, run(p, w) {
    for (const e of nearby(p, 3.6, 80).slice(0, 2)) {
      hurt(e, w.damage * 1.3, p); particle(p.dimension, "colpito", e.getHeadLocation(), p.getViewDirection()); playSound(p, "arsenale.impatto_lama", .8);
      for (let i = 1; i <= 4; i++) system.runTimeout(() => { if (e.isValid) { hurt(e, 1.5, p, true); particle(p.dimension, "colpito", add(e.location, { x: 0, y: 1, z: 0 }), { x: 0, y: -1, z: 0 }); } }, i * 15);
    }
  } },
  spin: { hit: 6, run(p, w) { for (const e of nearby(p, 4.2, 360)) { hurt(e, w.damage * 1.1, p); push(e, p, .7, .3); } ring(p, 2.6); } },
  reap: { hit: 6, run(p, w) {
    let n = 0; for (const e of nearby(p, 4.8, 200)) if (hurt(e, w.damage * 1.2, p)) n++;
    if (n) attempt(() => { const h = p.getComponent("minecraft:health"); h.setCurrentValue(Math.min(h.effectiveMax, h.currentValue + Math.min(6, n * 2))); });
    ring(p, 3.2);
  } },
  dash: { hit: 4, run(p, w) {
    const v = p.getViewDirection(), h = Math.hypot(v.x, v.z) || 1; attempt(() => p.applyKnockback({ x: v.x / h * 2.6, z: v.z / h * 2.6 }, .18)); playSound(p, "arsenale.scatto_lama", 1.2);
    const done = new Set(); for (let i = 1; i <= 7; i++) system.runTimeout(() => { if (!p.isValid) return; for (const e of nearby(p, 2.8, 360)) if (!done.has(e.id)) { done.add(e.id); hurt(e, w.damage * 1.5, p); particle(p.dimension, "colpito", e.getHeadLocation(), v); playSound(p, "arsenale.impatto_lama", .8); } }, i);
  } },
  slam: { hit: 9, run(p, w) {
    for (const e of nearby(p, 5, 360)) { hurt(e, w.damage * 1.1, p); push(e, p, 1.1, .75); }
    ring(p, 2); ring(p, 4); thud(p, 1.6); attempt(() => p.runCommand("camerashake add @a[r=8] 0.35 0.3 positional"));
  } },
  thrust: { hit: 6, run(p, w) {
    const t = p.getHeadLocation(), v = p.getViewDirection();
    for (const h of (attempt(() => p.dimension.getEntitiesFromRay(t, v, { maxDistance: 7 })) ?? []).filter((x) => isTarget(x.entity, p))) { hurt(h.entity, w.damage * 1.6, p); push(h.entity, p, .9, .2); playSound(p, "arsenale.impatto_lama", .8); }
  } },
  homerun: { hit: 7, run(p, w) { for (const e of nearby(p, 4, 100)) { hurt(e, w.damage * 1.2, p); push(e, p, 3.2, .7); thud(p, .7, 1.5); } } },
};
function useSpecial(p, id) {
  const s = stateOf(p), w = bladeOf(id, s.unique), now = system.currentTick, move = SPECIALS[w.special]; if (!move || now < (s.specials[id] ?? 0)) return;
  const wait = Math.round(w.cooldown * 20 * (1 - MASTERY.cooldown * rankOf(p, id))); using(p, id); s.specials[id] = now + wait; s.lastSwing = now + 8; attempt(() => p.startItemCooldown(specialCategory(id), wait));
  playOnce(p, `${id}.mossa`, "azione", 0);
  system.runTimeout(() => { if (p.isValid) playSound(p, w.heavy ? "arsenale.fendente_pesante" : "arsenale.fendente", 1); }, Math.max(1, move.hit - 3));
  system.runTimeout(() => { if (p.isValid && heldWeapon(p) === id) move.run(p, { ...w, damage: w.damage * reaping(s, w) }); }, move.hit);
}
function swing(p, id) {
  // three different blows in a row; the chain restarts after a pause
  const s = stateOf(p), now = system.currentTick; if (now < s.lastSwing + 3) return;
  s.combo = now - s.lastSwing > 24 ? 1 : s.combo % 3 + 1; s.lastSwing = now; using(p, id);
  playOnce(p, `${id}.colpo${s.combo}`, "azione", 0);
  playSound(p, MELEE[id].heavy ? "arsenale.fendente_pesante" : "arsenale.fendente", .5, .92 + s.combo * .05);
}
function chainsaw(p, now) {
  if (now % 16 === 0) playSound(p, "arsenale.motosega_taglio", .9, .95 + Math.random() * .1);
  if (now % 4) return; using(p, "motosega"); playOnce(p, "motosega.taglio", "azione");
  const t = p.getHeadLocation(), v = p.getViewDirection();
  for (const h of (attempt(() => p.dimension.getEntitiesFromRay(t, v, { maxDistance: 3.6 })) ?? []).filter((x) => isTarget(x.entity, p)).slice(0, 3)) { hurt(h.entity, MELEE.motosega.damage * .6, p); particle(p.dimension, "colpito", add(t, v, h.distance), v); }
}

// ---------------------------------------------------------------- player input
function press(p, itemId, holding) {
  const { id } = parse(itemId); if (!id) return; if (holding) stateOf(p).startUse = system.currentTick; const s = stateOf(p), g = GUNS[id];
  if (pointsAtBench(p)) return; // the tap opens the bench
  if (isCharge(id)) { if (placeCharge(p)) stateOf(p).lastShot = system.currentTick; return; }
  if (isDetonator(id)) { if (detonate(p)) stateOf(p).lastShot = system.currentTick; return; }
  if (GRENADES[id]) { if (throwGrenade(p, id)) { s.lastShot = system.currentTick; using(p, id); } return; }
  if (MEDICINE[id]) { useMedicine(p, id); return; }
  if (isBinocular(id)) { useBinoculars(p, id); return; }
  if (roundOf(id)) { if (!holding) chooseAmmo(p, id); return; }
  if (isManual(id)) { if (!holding) openManual(p); return; }
  if (g?.draw) { startDraw(p, id, !holding && system.currentTick - s.startUse > 1); return; }
  if (g) { if (holding && (g.auto || g.spinUp)) s.held = true; if (!holding) s.tapped = system.currentTick; if (!g.spinUp) fire(p, id); }
  else if (id === "motosega") { if (holding) s.held = true; else s.tapped = system.currentTick; }
  else if (MELEE[id]) useSpecial(p, id);
}
world.afterEvents.itemStartUse.subscribe((ev) => press(ev.source, ev.itemStack?.typeId, true));
world.afterEvents.itemUse.subscribe((ev) => press(ev.source, ev.itemStack?.typeId, false));
const release = (ev) => { const s = stateOf(ev.source); s.held = false; s.tapped = -999; if (s.drawAt >= 0 && !s.drawTap && GUNS[s.weapon]?.draw) loose(ev.source, s.weapon); };
world.afterEvents.itemReleaseUse.subscribe(release);
world.afterEvents.itemStopUse.subscribe(release);
const NOT_ATTACKS = new Set([EntitySwingSource.Interact, EntitySwingSource.UseItem, EntitySwingSource.DropItem, EntitySwingSource.ThrowItem, EntitySwingSource.Build, EntitySwingSource.Event]);
// Shot asked for with a punch or an interaction. There is no "released" event here, so automatic weapons fire a short burst
// that lasts as long as the taps keep coming
function shootClose(p, id) {
  const s = stateOf(p), g = GUNS[id], now = system.currentTick; s.lastHit = now; if (g.draw) { startDraw(p, id, true); return; }
  if (g.auto || g.spinUp) s.burst = now + (g.spinUp ? g.spinUp + 10 : 6);
  if (!g.spinUp) fire(p, id);
}
world.beforeEvents.playerInteractWithEntity.subscribe((ev) => {
  const p = ev.player, { id } = parse(ev.itemStack?.typeId); if ((!GUNS[id] && !GRENADES[id] && !MEDICINE[id] && !isDetonator(id)) || !isTarget(ev.target, p)) return;
  ev.cancel = true; if (MEDICINE[id]) { system.run(() => { if (p.isValid) useMedicine(p, id); }); return; } if (GRENADES[id] || isDetonator(id)) { system.run(() => { if (!p.isValid) return; if (isDetonator(id)) detonate(p); else if (isCharge(id)) placeCharge(p); else throwGrenade(p, id); }); return; }
  system.run(() => { if (p.isValid && heldWeapon(p) === id) shootClose(p, id); }); // no trading or milking with a gun in hand
});
world.afterEvents.playerSwingStart.subscribe((ev) => {
  if (NOT_ATTACKS.has(ev.swingSource)) return; const p = ev.player, id = heldWeapon(p);
  if (GUNS[id]) {
    // Within reach of an entity the game turns the tap into a punch: that must shoot, only a swing at nothing reloads.
    // The hit event arrives together with the swing or right after it, so the reload waits two ticks.
    if (entitiesAhead(p, p.getHeadLocation(), p.getViewDirection(), 4).length) { shootClose(p, id); return; }
    system.runTimeout(() => { if (!p.isValid || heldWeapon(p) !== id) return; const s = stateOf(p), now = system.currentTick; if (now - s.lastShot > 4 && now - s.lastHit > 4) startReload(p, id); }, 2);
  } else if (MELEE[id] && id !== "motosega") swing(p, id);
});
world.afterEvents.entityHitEntity.subscribe((ev) => {
  const p = /** @type {import("@minecraft/server").Player} */ (ev.damagingEntity); if (p?.typeId !== "minecraft:player") return; const id = heldWeapon(p), w = MELEE[id];
  if (GUNS[id]) { shootClose(p, id); return; }
  if (w && isTarget(ev.hitEntity, p)) {
    using(p, id); hitMark(p, 1); const s = stateOf(p), b = s.weapon === id ? bladeOf(id, s.unique) : w, k = reaping(s, b); if (k > 1) hurt(ev.hitEntity, b.damage * (k - 1), p, true); // the blow itself is dealt by the game
  }
  if (w) playSound(p, w.heavy ? "arsenale.impatto_pesante" : "arsenale.impatto_lama", w.heavy ? .5 : .6, 1.1);
});

world.afterEvents.entityHitBlock.subscribe(({ damagingEntity: p, hitBlock }) => {
  if (hitBlock.typeId !== TARGET || p.typeId !== "minecraft:player") return; const q = /** @type {import("@minecraft/server").Player} */ (p), held = parse(heldItem(q)), w = MELEE[held.id] && bladeOf(held.id, held.unique); if (!w) return;
  scoreTarget(q, { damage: w.damage, bull: false, at: add(hitBlock.location, { x: .5, y: .6, z: .5 }) });
});
/** how open the crosshair should be: running, jumping and long bursts open it, crouching closes it */
function openness(p, s) {
  if (s.gun?.draw) return s.drawAt < 0 ? 3 : 3 * (1 - drawn(s, s.gun)); // it closes while the string comes back
  const v = p.getVelocity(), x = (Math.min(2, Math.max(0, Math.hypot(v.x, v.z) - .15) * 15.4) + s.heat * 2 + (p.isOnGround ? 0 : 1)) * (p.isSneaking ? .4 : 1); // walking 1, sprinting 2
  return Math.min(3, x);
}
const sightPose = (g) => (g.altSight ? "_o" : ""); // poses at the height of the mounted sight
function stopAiming(p, s, id) { s.aiming = false; const g = id && gunOf(p, id); if (g && !g.scope) playOnce(p, `${id}.mira_via${sightPose(g)}`, "mira"); attempt(() => p.camera.setFov()); }
/** a smaller magazine after removing the extended one: the rounds that do not fit go back to the inventory */
function emptyExtraRounds(p, id, g) {
  const extra = rounds(p, id) - g.magazine; if (extra <= 0) return; setRounds(p, id, g.magazine, true); if (endless(p)) return;
  for (let left = extra; left > 0; left -= 64) { const rest = p.getComponent("minecraft:inventory").container.addItem(new ItemStack(`${NS}muni_${g.ammo}`, Math.min(64, left))); if (rest) p.dimension.spawnItem(rest, p.location); }
}
function laserDot(p) {
  const head = p.getHeadLocation(), d = p.getViewDirection(); let reach = 48;
  const b = attempt(() => p.dimension.getBlockFromRay(head, d, { maxDistance: reach, includeLiquidBlocks: false, includePassableBlocks: false }));
  if (b) { const q = add(b.block.location, b.faceLocation); reach = Math.hypot(q.x - head.x, q.y - head.y, q.z - head.z); }
  const e = entitiesAhead(p, head, d, reach).sort((x, y) => x.distance - y.distance)[0]; if (e) reach = Math.min(reach, e.distance); else if (!b) return;
  attempt(() => p.dimension.spawnParticle(`${NS}laser`, add(head, d, Math.max(.4, reach - .06))));
}
function markTargets(p, reach = 72) { // seen only by the player who aims
  const head = p.getHeadLocation(), d = p.getViewDirection(); let n = 0;
  for (const e of attempt(() => p.dimension.getEntities({ location: p.location, maxDistance: reach, excludeTypes: ["minecraft:item", "minecraft:xp_orb"] })) ?? []) {
    if (!isTarget(e, p)) continue; const t = attempt(() => e.getHeadLocation()); if (!t) continue;
    const v = add(t, head, -1), l = Math.hypot(v.x, v.y, v.z); if ((v.x * d.x + v.y * d.y + v.z * d.z) / (l || 1) > .9) { n++; attempt(() => p.spawnParticle(`${NS}termico`, add(t, v, -.6 / (l || 1)))); }
  }
  return n;
}
system.runInterval(() => {
  const now = system.currentTick;
  for (const p of world.getAllPlayers()) attempt(() => {
    const s = stateOf(p), raw = heldItem(p), { id, code, skin, unique } = parse(raw), w = MELEE[id];
    const own = prefsOf(p).crosshair && !!(GUNS[id] || w || isThrown(id) || (isBinocular(id) && p.isSneaking)); // the crosshair of the game leaves its place to the one of the weapon
    if (own !== s.ownSight) { s.ownSight = own; attempt(() => p.onScreenDisplay.setHudVisibility(own ? HudVisibility.Hide : HudVisibility.Reset, [HudElement.Crosshair])); }
    if (now % 5 === 0) wearOffhand(p, s, id, now);
    if (s.traced.size && now % 4 === 0) showTraced(p, s, now);
    if (raw !== s.raw && (raw.startsWith(NS) || s.weapon)) {
      if (GUNS[s.weapon]) { p.setDynamicProperty(`colpi_${s.weapon}`, rounds(p, s.weapon)); attempt(() => p.startItemCooldown(reloadCategory(s.weapon), 0)); }
      s.raw = raw; s.weapon = id; s.skin = skin; s.unique = unique; s.streak = undefined; s.core = s.molten = s.volts = 0; s.gun = GUNS[id] ? improve(statsOf(id, code, unique), rankOf(p, id)) : undefined; s.heat = s.open = 0; s.drawAt = -1; s.drawTap = 0; lowerBinoculars(p); s.held = false; s.tapped = s.burst = -999; s.reload = undefined; s.spin = 0; s.combo = 0; if (s.aiming) stopAiming(p, s);
      if (s.gun) emptyExtraRounds(p, id, s.gun);
      if (s.running) { s.running = false; playOnce(p, "vuota", "corsa"); }
      if (isCharge(id) || isDetonator(id)) { s.posed = now; holdMedicine(p, id); playOnce(p, "estrai", "azione"); refresh(p); playSound(p, isCharge(id) ? "arsenale.gran_adesiva" : "arsenale.selettore", .4); return; }
      if (isBinocular(id)) { s.posed = now; holdBinoculars(p, id); playOnce(p, "estrai", "azione"); bar(p, `ars:${String(BINOCULARS[id].hud).padStart(3, "0")}`); playSound(p, "arsenale.selettore", .4); return; }
      const grenade = GRENADES[id];
      if (MEDICINE[id]) { s.posed = now; holdMedicine(p, id); playOnce(p, "estrai", "azione"); showSupply(p, id); playSound(p, "arsenale.med_benda", .4); return; }
      if (grenade) { s.posed = now; holdGrenade(p); playOnce(p, "estrai", "azione"); showCount(p, id); playSound(p, "arsenale.selettore", .6); return; }
      if (s.gun || w) { s.posed = now; playOnce(p, "vuota", "mira"); holdPose(p, id); if (s.gun?.draw) playString(p, "estrai", rounds(p, id) > 0 ? 0 : 300); else playOnce(p, "estrai", "azione"); } else clearPose(p);
      if (s.gun) { showHud(p, id); playSound(p, "arsenale.selettore", .8); } else { if (w && id !== "motosega") playSound(p, w.heavy ? "arsenale.fendente_pesante" : id === "coltello" || id === "artiglio" ? "arsenale.estrai_pugnale" : "arsenale.estrai_lama", .5); if (w) showBlade(p, id); else bar(p, "ars:000"); }
    }
    s.raw = raw; const g = s.gun; if (s.mark.until && now >= s.mark.until) { s.mark.until = 0; refresh(p); }
    if (isBinocular(id)) { sprint(p, s, id, true); if (now - s.posed >= 100) { s.posed = now; holdBinoculars(p, id); } lookThrough(p, id, now); return; }
    if (MEDICINE[id]) { sprint(p, s, id, !isHealing(p)); if (now - s.posed >= 100) { s.posed = now; holdMedicine(p, id); } if (now % 20 === 0 && !isHealing(p)) showSupply(p, id); return; }
    if (isCharge(id) || isDetonator(id)) {
      sprint(p, s, id, now - s.lastShot > 24); if (now - s.posed >= 100) { s.posed = now; holdMedicine(p, id); } if (now % 20 === 0 && now - s.lastShot > 24) refresh(p); if (isDetonator(id) && now % 2 === 0) pointCharges(p); return;
    }
    if (GRENADES[id]) { sprint(p, s, "granata", now - s.lastShot > 24); if (now - s.posed >= 100) { s.posed = now; holdGrenade(p); } if (now % 20 === 0) showCount(p, id); return; }
    if (!g && !w) return;
    const pressed = s.held || now - s.tapped < 5 || now < s.burst; // some devices repeat the tap instead of holding it
    if (now - s.posed >= 100) { s.posed = now; holdPose(p, id); } // repeated for players who join later or change dimension
    sprint(p, s, id, w ? now - s.lastSwing > 14 && !(id === "motosega" && pressed) : !s.reload && !pressed && s.drawAt < 0 && now - s.lastShot > 9 && now > s.charging);
    if (w) { if (id === "motosega" && pressed) chainsaw(p, now); if (now % 20 === 0) showBlade(p, id); return; }
    if (s.reload && now >= s.reload.end) finishReload(p);
    const aiming = p.isSneaking && !s.reload;
    if (aiming !== s.aiming) { if (aiming) { s.aiming = true; if (!g.scope) playLoop(p, `${id}.mira${sightPose(g)}`, "mira"); attempt(() => p.camera.setFov({ fov: Math.max(30, Math.min(110, 70 - (70 - g.fov) * prefsOf(p).zoom / 100)), easeOptions: { easeTime: .15 } })); } else stopAiming(p, s, id); if (!s.reload) showHud(p, id); }
    if (g.draw) {
      if (s.drawAt >= 0) { if (now - s.drawAt === g.draw) attempt(() => p.playSound("arsenale.arco_pieno", { volume: .7 })); if (s.drawTap && now >= s.drawTap) loose(p, id); }
      else if (!s.reload && now - s.posed === 9 && now - s.lastShot > 20 && wantsOther(p, id, g) && rounds(p, id) > 0) startReload(p, id); // other arrows were chosen meanwhile
      else if (!s.reload && now % 10 === 0 && rounds(p, id) <= 0 && (g.draw || prefsOf(p).autoReload) && (endless(p) || stock(p, id) > 0)) startReload(p, id);
    }
    if (pressed && g.spinUp) { if (s.spin < g.spinUp) { if (s.spin === 0) playSound(p, "arsenale.canne_giro", 1); s.spin++; } }
    else if (s.spin > 0) s.spin = Math.max(0, s.spin - 2);
    if (pressed && (g.auto || g.spinUp)) fire(p, id);
    if (g.laser && now % 2 === 0 && !s.reload) laserDot(p);
    if (g.thermal && aiming && now % 4 === 0) markTargets(p);
    s.heat = Math.max(0, s.heat - .035); const want = openness(p, s); // one step at a time, and only when it is worth it
    if (now - s.openAt >= 2 && Math.abs(want - s.open) > .65) { s.open += want > s.open ? 1 : -1; s.openAt = now; showHud(p, id, !!s.reload); } else if (now % 20 === 0) showHud(p, id, !!s.reload);
  });
  if (now % 200 === 0) { for (const [k, r] of ratios) if (now - r.t > 100) ratios.delete(k); for (const [k, b] of blame) if (now - b.t > 200) blame.delete(k); }
});
setupBinoculars({ playSound, isTarget, markLiving: markTargets, scopeView, trace: (q, e, ticks) => stateOf(q).traced.set(e.id, system.currentTick + ticks) });
setupSupply({ hurt, isTarget, particle, playSound, farAway });
setupMedicine({ playSound, playOnce, isCreative, held: heldWeapon });
setupGrenades({ playSound, hurt, isTarget, particle, farAway, throughVest, isCreative, playOnce, showCount, using });
setupCharges({ playSound, playOnce, particle, isCreative, count: countGrenades, held: heldWeapon, using });
// titanium hides in iron ore: no new ore to generate, so it works in worlds that already exist
world.afterEvents.playerBreakBlock.subscribe(({ player, block, brokenBlockPermutation, itemStackBeforeBreak: tool, dimension }) => {
  const chance = TITANIUM[brokenBlockPermutation.type.id]; if (!chance || isCreative(player) || Math.random() >= chance) return;
  if (!tool || !/(stone|copper|iron|diamond|netherite)_pickaxe$/.test(tool.typeId) || attempt(() => tool.getComponent("minecraft:enchantable")?.getEnchantment("silk_touch"))) return;
  attempt(() => dimension.spawnItem(new ItemStack(`${NS}raw_titanium`, 1), block.center()));
});
world.afterEvents.playerSpawn.subscribe(({ player, initialSpawn }) => {
  if (initialSpawn && !player.getDynamicProperty("ucge_manual")) attempt(() => { player.setDynamicProperty("ucge_manual", true); player.getComponent("minecraft:inventory").container.addItem(new ItemStack(`${NS}field_manual`, 1)); }); // only the first time
  if (initialSpawn) attempt(() => player.camera.setFov()); const s = stateOf(player); s.aiming = false; s.held = false; s.posed = -999; });
world.beforeEvents.playerLeave.subscribe(({ player }) => { const s = states.get(player.id); if (s && GUNS[s.weapon]) attempt(() => player.setDynamicProperty(`colpi_${s.weapon}`, s.rounds[s.weapon])); states.delete(player.id); });

// ---------------------------------------------------------------- /ucge:kit <category>
registerDisplays({ playSound });
registerBenches({ playSound, isCreative, beforeOpen(p) { const s = stateOf(p); s.held = false; s.tapped = s.burst = -999; } });
system.beforeEvents.startup.subscribe(({ customCommandRegistry: r }) => {
  const categories = [...new Set(Object.values(GUNS).map((g) => g.group)), "melee", "benches", "gear", "binoculars", "attachments", "coatings", "uniques", "ammo", "grenades", "medical", "materials", "blueprints", "manual"];
  r.registerEnum("ucge:category", categories);
  r.registerCommand({ name: "ucge:settings", description: "Opens the settings of the Guns Expansion", permissionLevel: CommandPermissionLevel.Any, cheatsRequired: false }, (origin) => {
    const p = /** @type {import("@minecraft/server").Player} */ (origin.sourceEntity); if (p?.typeId !== "minecraft:player") return { status: CustomCommandStatus.Failure, message: "This command must be run by a player" };
    system.runTimeout(() => { if (p.isValid) openSettings(p); }, 10); return { status: CustomCommandStatus.Success }; // the chat must close first
  });
  r.registerCommand({ name: "ucge:goggles", description: "Switches the night vision goggles on or off", permissionLevel: CommandPermissionLevel.Any, cheatsRequired: false }, (origin) => {
    const p = /** @type {import("@minecraft/server").Player} */ (origin.sourceEntity); if (p?.typeId !== "minecraft:player") return { status: CustomCommandStatus.Failure, message: "This command must be run by a player" };
    system.run(() => { if (p.isValid && !switchGoggles(p)) p.sendMessage("§eNV-4§r  Put the night vision goggles on first"); }); return { status: CustomCommandStatus.Success };
  });
  r.registerCommand({ name: "ucge:kit", description: "Gives every weapon of a category, with ammo", permissionLevel: CommandPermissionLevel.GameDirectors, cheatsRequired: true, mandatoryParameters: [{ name: "ucge:category", type: CustomCommandParamType.Enum }] }, (origin, category) => {
    const p = /** @type {import("@minecraft/server").Player} */ (origin.sourceEntity); if (p?.typeId !== "minecraft:player") return { status: CustomCommandStatus.Failure, message: "This command must be run by a player" };
    system.run(() => {
      const give = (t, n = 1) => { const left = p.getComponent("minecraft:inventory").container.addItem(new ItemStack(NS + t, n)); if (left) p.dimension.spawnItem(left, p.location); };
      if (category === "benches") return ["parts_bench", "ammo_bench", "assembly_bench", "mod_bench", "weapon_display", "range_target"].forEach((k) => give(k));
      if (category === "attachments") return Object.keys(MODS).forEach((k) => give(k));
      if (category === "grenades") { Object.keys(GRENADES).forEach((k) => give(k, 16)); give("detonator", 1); return; }
      if (category === "medical") return Object.keys(MEDICINE).forEach((k) => give(k, 16));
      if (category === "materials") return MATERIALS.forEach((k) => give(k, 64));
      if (category === "blueprints") return [...Object.keys(GUNS), ...Object.keys(MELEE)].forEach((k) => give(`bp_${k}`));
      if (category === "manual") return give("field_manual");
      if (category === "ammo") return [...Object.keys(AMMO).map((k) => `muni_${k}`), ...Object.keys(SPECIAL_AMMO), ...Object.keys(SPECIAL_ROUNDS)].forEach((k) => give(k, k === "muni_rocket" || SPECIAL_AMMO[k] || k === "fl_supply" ? 16 : 64));
      if (category === "binoculars") return Object.keys(BINOCULARS).forEach((k) => give(k));
      if (category === "uniques") return Object.entries(UNIQUES).forEach(([n, u]) => { give(`${u.weapon}_u${n}`, 1); give(u.module, 1); if (GUNS[u.weapon]) give(`muni_${GUNS[u.weapon].ammo}`, 64); });
      if (category === "coatings") return Object.values(SKINS).forEach((k) => give(k.item, 16));
      if (category === "gear") return GEAR.forEach((k) => give(k));
      if (category === "melee") return Object.keys(MELEE).forEach((k) => give(k));
      const list = Object.entries(GUNS).filter(([, g]) => g.group === category); list.forEach(([k]) => give(k)); new Set(list.map(([, g]) => g.ammo)).forEach((a) => { give(`muni_${a}`, 64); give(`muni_${a}`, 64); }); if (category === "bows") Object.keys(SPECIAL_ROUNDS).filter((k) => SPECIAL_ROUNDS[k].for === "arrow").forEach((k) => give(k, 32));
    });
    return { status: CustomCommandStatus.Success };
  });
});
