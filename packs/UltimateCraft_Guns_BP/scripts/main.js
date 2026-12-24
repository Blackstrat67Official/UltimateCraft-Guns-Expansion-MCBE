// UltimateCraft: Guns Expansion - logica di gioco. Per ritoccare danni, cadenza e munizioni modifica scripts/config.js
import { world, system, EquipmentSlot, EntityDamageCause, GameMode, ItemStack, MolangVariableMap, CommandPermissionLevel, CustomCommandParamType, CustomCommandStatus, EntitySwingSource } from "@minecraft/server";
import { ARMI, MISCHIA, MUNIZIONI } from "./config.js";

const NS = "arsenale:";
const stati = new Map();
const rapporti = new Map(); // quanto danno passa davvero su ogni bersaglio (armature)
const cat = (id) => `${NS}ric_${id}`;
const mossaCat = (id) => `${NS}mossa_${id}`;

function stato(p) {
  let s = stati.get(p.id);
  if (!s) { s = { arma: "", premuto: false, tocco: -999, ultimo: -999, scossa: -999, ricarica: undefined, zoom: false, giri: 0, posa: -999, mosse: {}, colpi: {} }; stati.set(p.id, s); }
  return s;
}
function inMano(p) {
  const it = p.getComponent("minecraft:equippable")?.getEquipment(EquipmentSlot.Mainhand);
  if (!it || !it.typeId.startsWith(NS)) return "";
  return it.typeId.slice(NS.length);
}
const creativa = (p) => p.getGameMode() === GameMode.Creative;
const suono = (p, id, volume = 1, pitch = 1) => { try { p.dimension.playSound(id, p.getHeadLocation(), { volume, pitch }); } catch { } };
const prova = (f) => { try { return f(); } catch { return undefined; } };

// ---------------------------------------------------------------- munizioni
function colpi(p, id) {
  const s = stato(p);
  if (s.colpi[id] === undefined) { const v = p.getDynamicProperty(`colpi_${id}`); s.colpi[id] = typeof v === "number" ? v : ARMI[id].caricatore; }
  return s.colpi[id];
}
function setColpi(p, id, n, salva = false) { stato(p).colpi[id] = n; if (salva) p.setDynamicProperty(`colpi_${id}`, n); }
function riserva(p, tipo) {
  const c = p.getComponent("minecraft:inventory")?.container; let n = 0;
  if (c) for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it?.typeId === `${NS}muni_${tipo}`) n += it.amount; }
  return n;
}
function preleva(p, tipo, quanti) {
  const c = p.getComponent("minecraft:inventory")?.container; let resto = quanti;
  if (!c) return 0;
  for (let i = 0; i < c.size && resto > 0; i++) {
    const it = c.getItem(i);
    if (it?.typeId !== `${NS}muni_${tipo}`) continue;
    if (it.amount <= resto) { resto -= it.amount; c.setItem(i, undefined); } else { it.amount -= resto; resto = 0; c.setItem(i, it); }
  }
  return quanti - resto;
}
function mostra(p, id, stato_ = "") {
  // il testo "ars:NN..." viene intercettato da ui/hud_screen.json e disegnato in alto a destra con l'icona dell'arma
  const a = ARMI[id], n = colpi(p, id), infinite = creativa(p), r = infinite ? "∞" : riserva(p, a.munizione);
  const col = stato_ === "ricarica" ? "§6" : n === 0 ? "§c" : n <= a.caricatore * 0.25 ? "§e" : "§f";
  p.onScreenDisplay.setActionBar(`ars:${a.hud}${col}${n}§7 / ${r}${!infinite && r === 0 ? `\n§c${MUNIZIONI[a.munizione]}` : ""}`);
}
// una tantum: finisce da sola. In ciclo: resta finche' lo script non la sostituisce; l'espressione segnala anche quante braccia mostrare (v.ucge_mani)
const anima = (p, nome, controller) => prova(() => p.playAnimation(`animation.arsenale.g.${nome}`, { controller: `ucge_${controller}`, blendOutTime: 0.1 }));
const cicla = (p, nome, controller, espr = "return 0.0;") => prova(() => p.playAnimation(`animation.arsenale.g.${nome}`, { controller: `ucge_${controller}`, blendOutTime: 0.1, stopExpression: espr }));
function impugna(p, id) {
  const due = !!ARMI[id] || id === "motosega";
  cicla(p, `${id}.presa`, "presa", `v.ucge_mani = ${due ? "2.0" : "1.0"}; return 0.0;`);
  if (due) { cicla(p, "calma", "calma"); cicla(p, id === "tempesta" ? "terza_pesante" : id === "motosega" ? "terza_motosega" : "terza_arma", "terza"); }
  else { anima(p, "vuota", "calma"); anima(p, "vuota", "terza"); }
}
function lascia(p) { for (const c of ["presa", "calma", "terza", "mira", "azione"]) cicla(p, "vuota", c, "v.ucge_mani = 0.0; return q.any_animation_finished;"); }

// ---------------------------------------------------------------- ricarica
function avviaRicarica(p, id) {
  const s = stato(p), a = ARMI[id], ora = system.currentTick;
  if (s.ricarica || colpi(p, id) >= a.caricatore) return;
  if (!creativa(p) && riserva(p, a.munizione) === 0) {
    if (colpi(p, id) === 0) { suono(p, "arsenale.vuoto", 0.6); mostra(p, id); s.ultimo = ora + 6; s.premuto = false; prova(() => p.startItemCooldown(cat(id), 8)); }
    return;
  }
  const T = Math.round(a.ricarica * 20);
  s.ricarica = { id, fine: ora + T }; s.premuto = false; s.giri = 0;
  prova(() => p.startItemCooldown(cat(id), T));
  const passi = a.tipoRicarica === "colpi" ? [[.2, "cartuccia"], [.32, "cartuccia"], [.44, "cartuccia"], [.56, "cartuccia"], [.68, "cartuccia"], [.9, a.azione || "carrello"]]
    : a.tipoRicarica === "tamburo" ? [[.15, "caricatore_via"], [.4, "bossolo"], [.6, "cartuccia"], [.7, "cartuccia"], [.84, "caricatore_dentro"]]
      : [[.2, "caricatore_via"], [.62, "caricatore_dentro"], [.82, "carrello"]];
  for (const [t, n] of passi) system.runTimeout(() => { if (p.isValid && s.ricarica?.id === id) suono(p, `arsenale.${n}`, 0.6); }, Math.round(T * t));
  anima(p, `${id}.ricarica`, "azione"); mostra(p, id, "ricarica");
}
function finisciRicarica(p) {
  const s = stato(p), { id } = s.ricarica, a = ARMI[id]; s.ricarica = undefined;
  const servono = a.caricatore - colpi(p, id);
  setColpi(p, id, colpi(p, id) + (creativa(p) ? servono : preleva(p, a.munizione, servono)), true);
  mostra(p, id);
}

// ---------------------------------------------------------------- danni
function ferisci(e, quanto, da) {
  const vita = e.getComponent("minecraft:health"); if (!vita) return false;
  if (e.typeId === "minecraft:player" && (!world.gameRules.pvp || e.getGameMode() === GameMode.Creative || e.getGameMode() === GameMode.Spectator)) return false;
  const prima = vita.currentValue; if (prima <= 0) return false;
  const opz = { cause: EntityDamageCause.entityAttack, damagingEntity: da };
  prova(() => e.applyDamage(quanto, opz));
  if (!e.isValid) return true;
  const persa = prima - (prova(() => vita.currentValue) ?? 0), ora = system.currentTick, r = rapporti.get(e.id);
  if (persa > 0 && !(r && ora - r.t < 10)) { rapporti.set(e.id, { k: Math.min(1, persa / quanto), t: ora }); return true; }
  // raffiche: dopo un colpo il gioco rende immune il bersaglio per mezzo secondo, qui si applica il resto
  if (r && ora - r.t < 10) {
    const manca = quanto * r.k - persa;
    if (manca > 0.01) prova(() => { const v = vita.currentValue; if (v > manca) vita.setCurrentValue(v - manca); else e.applyDamage(1000, opz); });
    return true;
  }
  return persa > 0;
}
const bersaglio = (e, p) => e.id !== p.id && e.isValid && !!prova(() => e.getComponent("minecraft:health")) && !e.getComponent("minecraft:is_tamed")?.isValid
  && prova(() => p.getComponent("minecraft:riding")?.entityRidingOn?.id) !== e.id;

// ---------------------------------------------------------------- vettori
const som = (a, b, k = 1) => ({ x: a.x + b.x * k, y: a.y + b.y * k, z: a.z + b.z * k });
const norm = (v) => { const l = Math.hypot(v.x, v.y, v.z) || 1; return { x: v.x / l, y: v.y / l, z: v.z / l }; };
const vett = (a, b) => ({ x: a.y * b.z - a.z * b.y, y: a.z * b.x - a.x * b.z, z: a.x * b.y - a.y * b.x });
function devia(d, gradi) {
  if (gradi <= 0) return d;
  const destra = norm(vett(d, Math.abs(d.y) > .99 ? { x: 1, y: 0, z: 0 } : { x: 0, y: 1, z: 0 })), su = vett(destra, d);
  const r = Math.tan(gradi * Math.PI / 180) * Math.sqrt(Math.random()), a = Math.random() * Math.PI * 2;
  return norm(som(som(d, destra, Math.cos(a) * r), su, Math.sin(a) * r));
}
function particella(dim, id, pos, dir, extra = {}) {
  prova(() => {
    const m = new MolangVariableMap(); m.setFloat("variable.dx", dir.x); m.setFloat("variable.dy", dir.y); m.setFloat("variable.dz", dir.z);
    for (const k in extra) m.setFloat(`variable.${k}`, extra[k]);
    dim.spawnParticle(NS + id, pos, m);
  });
}
const NORMALI = { Up: { x: 0, y: 1, z: 0 }, Down: { x: 0, y: -1, z: 0 }, North: { x: 0, y: 0, z: -1 }, South: { x: 0, y: 0, z: 1 }, East: { x: 1, y: 0, z: 0 }, West: { x: -1, y: 0, z: 0 } };

// ---------------------------------------------------------------- sparo
function spara(p, id) {
  const s = stato(p), a = ARMI[id], ora = system.currentTick, dim = p.dimension;
  if (s.ricarica || ora - s.ultimo < a.cadenza) return;
  if (colpi(p, id) <= 0) { avviaRicarica(p, id); return; }
  if (a.avvio && s.giri < a.avvio) { return; }
  s.ultimo = ora; setColpi(p, id, colpi(p, id) - 1);
  const testa = p.getHeadLocation(), vista = p.getViewDirection(), v = p.getVelocity();
  let disp = a.dispersione * (p.isSneaking ? (a.ottica ? 0.02 : 0.25) : 1) * (1 + Math.min(1.2, Math.hypot(v.x, v.z) * 5)) * (p.isOnGround ? 1 : 1.5);
  if (a.pallini > 1) disp = a.dispersione * (p.isSneaking ? 0.7 : 1);
  const destra = norm(vett(vista, { x: 0, y: 1, z: 0 })), bocca = som(som(som(testa, vista, 1.1), destra, p.isSneaking ? 0 : .28), { x: 0, y: p.isSneaking ? -.12 : -.22, z: 0 });
  const danni = new Map();
  for (let i = 0; i < a.pallini; i++) {
    const d = devia(vista, disp); let fine = a.gittata, imp;
    const b = prova(() => dim.getBlockFromRay(testa, d, { maxDistance: a.gittata, includeLiquidBlocks: false, includePassableBlocks: false }));
    if (b) { imp = som(b.block.location, b.faceLocation); fine = Math.hypot(imp.x - testa.x, imp.y - testa.y, imp.z - testa.z); }
    const colpiti = (prova(() => dim.getEntitiesFromRay(testa, d, { maxDistance: Math.max(.5, fine) })) ?? []).filter((h) => bersaglio(h.entity, p) && h.distance <= fine + .1).sort((x, y) => x.distance - y.distance).slice(0, a.perfora);
    colpiti.forEach((h, n) => {
      const pt = som(testa, d, h.distance), t = prova(() => h.entity.getHeadLocation());
      const capo = !!t && pt.y > t.y - .28 && h.entity.typeId !== "minecraft:ender_dragon";
      const lontano = Math.max(.45, 1 - Math.max(0, h.distance / a.gittata - .4) * .9);
      const o = danni.get(h.entity.id) ?? { e: h.entity, q: 0, capo: false, pt };
      o.q += a.danno * lontano * (capo ? 1.6 : 1) * (n ? .6 : 1); o.capo ||= capo; danni.set(h.entity.id, o);
      if (n === a.perfora - 1) { fine = h.distance; imp = undefined; }
    });
    if (a.pallini === 1 || i % 3 === 0) particella(dim, "tracciante", som(bocca, d, .6), norm(som(som(testa, d, fine), bocca, -1)), { vel: 140, vita: Math.max(.02, Math.min(1, fine / 140)) });
    if (imp && b) { const n = NORMALI[b.face] ?? NORMALI.Up, q = som(imp, n, .02); particella(dim, "foro", q, n); particella(dim, "scintille", q, n); if (i === 0) prova(() => dim.playSound("hit.stone", q, { volume: .5, pitch: 1.4 })); }
  }
  let capo = false, preso = false;
  for (const o of danni.values()) if (ferisci(o.e, o.q, p)) { preso = true; capo ||= o.capo; particella(dim, "colpito", o.pt, vista); }
  if (preso) prova(() => p.playSound("random.orb", { volume: .25, pitch: capo ? 2 : 1.5 }));
  if (!a.auto || ora - s.scossa >= 4) { s.scossa = ora; anima(p, `${id}.sparo`, "azione"); }
  suono(p, `arsenale.sparo_${a.suono}`, a.suono === "silenziata" ? 1 : 4, .96 + Math.random() * .08);
  particella(dim, "fumo", bocca, vista); particella(dim, "bossolo", som(bocca, vista, -.6), som(destra, { x: 0, y: .9, z: 0 }), { cal: a.pallini > 1 ? 1 : 0 });
  const f = (a.rinculo * (p.isSneaking ? .05 : .09)).toFixed(3); prova(() => p.runCommand(`camerashake add @s ${f} 0.12 rotational`));
  if (a.azione) system.runTimeout(() => { if (p.isValid) suono(p, `arsenale.${a.azione}`, .6); }, 7);
  if (a.rinculo >= 3) prova(() => p.applyKnockback({ x: -vista.x * .25 * (a.rinculo - 2), z: -vista.z * .25 * (a.rinculo - 2) }, 0));
  mostra(p, id);
  if (colpi(p, id) === 0) { s.premuto = false; system.runTimeout(() => { if (p.isValid && inMano(p) === id) avviaRicarica(p, id); }, Math.max(6, a.cadenza)); }
}

// ---------------------------------------------------------------- corpo a corpo
function vicini(p, raggio, angolo) {
  const v = p.getViewDirection(), o = p.location, h = Math.hypot(v.x, v.z) || 1, cosa = Math.cos(angolo * Math.PI / 360);
  return p.dimension.getEntities({ location: o, maxDistance: raggio }).filter((e) => {
    if (!bersaglio(e, p)) return false; const dx = e.location.x - o.x, dz = e.location.z - o.z, l = Math.hypot(dx, dz);
    return l < .8 || (dx * v.x + dz * v.z) / (l * h) >= cosa;
  });
}
const spingi = (e, p, forza, su) => prova(() => { const dx = e.location.x - p.location.x, dz = e.location.z - p.location.z, l = Math.hypot(dx, dz) || 1; e.applyKnockback({ x: dx / l * forza, z: dz / l * forza }, su); });
const MOSSE = {
  sanguina(p, a) {
    for (const e of vicini(p, 3.6, 80).slice(0, 2)) {
      ferisci(e, a.danno * 1.3, p); particella(p.dimension, "colpito", e.getHeadLocation(), p.getViewDirection());
      for (let i = 1; i <= 4; i++) system.runTimeout(() => { if (e.isValid) { ferisci(e, 1.5, p); particella(p.dimension, "colpito", som(e.location, { x: 0, y: 1, z: 0 }), { x: 0, y: -1, z: 0 }); } }, i * 15);
    }
    suono(p, "arsenale.fendente", 1, 1.3);
  },
  giro(p, a) { for (const e of vicini(p, 4.2, 360)) { ferisci(e, a.danno * 1.1, p); spingi(e, p, .7, .3); } anello(p, 2.6); suono(p, "arsenale.fendente_pesante"); },
  mietitura(p, a) {
    let n = 0; for (const e of vicini(p, 4.8, 200)) { if (ferisci(e, a.danno * 1.2, p)) n++; }
    if (n) prova(() => { const h = p.getComponent("minecraft:health"); h.setCurrentValue(Math.min(h.effectiveMax, h.currentValue + Math.min(6, n * 2))); });
    anello(p, 3.2); suono(p, "arsenale.fendente_pesante", 1, .85);
  },
  scatto(p, a) {
    const v = p.getViewDirection(), h = Math.hypot(v.x, v.z) || 1; prova(() => p.applyKnockback({ x: v.x / h * 2.6, z: v.z / h * 2.6 }, .18)); suono(p, "arsenale.scatto_lama", 1.2);
    const presi = new Set(); for (let i = 1; i <= 7; i++) system.runTimeout(() => { if (!p.isValid) return; for (const e of vicini(p, 2.8, 360)) if (!presi.has(e.id)) { presi.add(e.id); ferisci(e, a.danno * 1.5, p); particella(p.dimension, "colpito", e.getHeadLocation(), v); suono(p, "arsenale.impatto_lama", .8); } }, i);
  },
  onda(p, a) {
    system.runTimeout(() => {
      if (!p.isValid) return; for (const e of vicini(p, 5, 360)) { ferisci(e, a.danno * 1.1, p); spingi(e, p, 1.1, .75); }
      anello(p, 2); anello(p, 4); suono(p, "arsenale.impatto_pesante", 1.6); prova(() => p.runCommand("camerashake add @a[r=8] 0.35 0.3 positional"));
    }, 6);
  },
  affondo(p, a) {
    const t = p.getHeadLocation(), v = p.getViewDirection(); suono(p, "arsenale.fendente", 1, .9);
    for (const h of (prova(() => p.dimension.getEntitiesFromRay(t, v, { maxDistance: 7 })) ?? []).filter((x) => bersaglio(x.entity, p))) { ferisci(h.entity, a.danno * 1.6, p); spingi(h.entity, p, .9, .2); suono(p, "arsenale.impatto_lama", .8); }
  },
  fuoricampo(p, a) { for (const e of vicini(p, 4, 100)) { ferisci(e, a.danno * 1.2, p); spingi(e, p, 3.2, .7); suono(p, "arsenale.impatto_pesante", .7, 1.5); } suono(p, "arsenale.fendente_pesante", 1, 1.2); },
};
function anello(p, r) { for (let i = 0; i < 20; i++) { const g = i / 20 * Math.PI * 2; prova(() => p.dimension.spawnParticle("minecraft:basic_crit_particle", { x: p.location.x + Math.cos(g) * r, y: p.location.y + .8, z: p.location.z + Math.sin(g) * r })); } }
function usaMossa(p, id) {
  const m = MISCHIA[id], s = stato(p), ora = system.currentTick; if (!MOSSE[m.mossa] || ora < (s.mosse[id] ?? 0)) return;
  s.mosse[id] = ora + m.attesa * 20; prova(() => p.startItemCooldown(mossaCat(id), m.attesa * 20));
  anima(p, `${id}.mossa`, "azione");
  MOSSE[m.mossa](p, m);
}
function sega(p, ora) {
  if (ora % 16 === 0) suono(p, "arsenale.motosega_taglio", .9, .95 + Math.random() * .1);
  if (ora % 4) return; anima(p, "motosega.taglio", "azione");
  const t = p.getHeadLocation(), v = p.getViewDirection();
  for (const h of (prova(() => p.dimension.getEntitiesFromRay(t, v, { maxDistance: 3.6 })) ?? []).filter((x) => bersaglio(x.entity, p)).slice(0, 3)) { ferisci(h.entity, MISCHIA.motosega.danno * .6, p); particella(p.dimension, "colpito", som(t, v, h.distance), v); }
}

// ---------------------------------------------------------------- comandi del giocatore
function premi(p, itemId, tieni) {
  if (!itemId?.startsWith(NS)) return; const id = itemId.slice(NS.length), s = stato(p);
  if (ARMI[id]) { if (tieni && (ARMI[id].auto || ARMI[id].avvio)) s.premuto = true; if (!tieni) s.tocco = system.currentTick; if (!ARMI[id].avvio) spara(p, id); }
  else if (id === "motosega") { if (tieni) s.premuto = true; else s.tocco = system.currentTick; }
  else if (MISCHIA[id]) usaMossa(p, id);
}
world.afterEvents.itemStartUse.subscribe((ev) => premi(ev.source, ev.itemStack?.typeId, true));
world.afterEvents.itemUse.subscribe((ev) => premi(ev.source, ev.itemStack?.typeId, false));
for (const n of ["itemReleaseUse", "itemStopUse"]) world.afterEvents[n].subscribe((ev) => { const s = stato(ev.source); s.premuto = false; s.tocco = -999; });
const NO_GESTI = new Set([EntitySwingSource.Interact, EntitySwingSource.UseItem, EntitySwingSource.DropItem, EntitySwingSource.ThrowItem, EntitySwingSource.Build, EntitySwingSource.Event]);
world.afterEvents.playerSwingStart.subscribe((ev) => {
  if (NO_GESTI.has(ev.swingSource)) return; const p = ev.player, id = inMano(p);
  if (ARMI[id]) { if (system.currentTick - stato(p).ultimo > 4) avviaRicarica(p, id); }
  else if (MISCHIA[id] && id !== "motosega") suono(p, MISCHIA[id].pesante ? "arsenale.fendente_pesante" : "arsenale.fendente", .5, .95 + Math.random() * .15);
});
world.afterEvents.entityHitEntity.subscribe((ev) => {
  const p = ev.damagingEntity; if (p.typeId !== "minecraft:player") return; const m = MISCHIA[inMano(p)];
  if (m) suono(p, m.pesante ? "arsenale.impatto_pesante" : "arsenale.impatto_lama", m.pesante ? .5 : .6, 1.1);
});

function togliZoom(p, s, id) { s.zoom = false; if (id && !ARMI[id].ottica) anima(p, `${id}.mira_via`, "mira"); prova(() => p.camera.setFov()); }
system.runInterval(() => {
  const ora = system.currentTick;
  for (const p of world.getAllPlayers()) prova(() => {
    const s = stato(p), id = inMano(p), a = ARMI[id];
    if (id !== s.arma) {
      if (ARMI[s.arma]) { p.setDynamicProperty(`colpi_${s.arma}`, colpi(p, s.arma)); prova(() => p.startItemCooldown(cat(s.arma), 0)); }
      s.arma = id; s.premuto = false; s.tocco = -999; s.ricarica = undefined; s.giri = 0; s.posa = -999; if (s.zoom) togliZoom(p, s);
      if (a || MISCHIA[id]) { s.posa = ora; anima(p, "vuota", "mira"); impugna(p, id); anima(p, "estrai", "azione"); } else lascia(p);
      if (a) { mostra(p, id); suono(p, "arsenale.cartuccia", .4); } else p.onScreenDisplay.setActionBar(`ars:${MISCHIA[id]?.hud ?? "00"}`);
    }
    if (!id) return;
    const giu = s.premuto || ora - s.tocco < 5; // alcuni dispositivi ripetono il tocco invece di tenerlo premuto
    if (id === "motosega") { if (giu) sega(p, ora); }
    if (!a && !MISCHIA[id]) return;
    // posa delle braccia della skin (ripetuta per chi arriva dopo o cambia dimensione)
    if (ora - s.posa >= 100) { s.posa = ora; impugna(p, id); }
    if (!a) { if (ora % 40 === 0) p.onScreenDisplay.setActionBar(`ars:${MISCHIA[id].hud}`); return; }
    if (s.ricarica && ora >= s.ricarica.fine) finisciRicarica(p);
    const mira = p.isSneaking && !s.ricarica;
    if (mira !== s.zoom) { if (mira) { s.zoom = true; if (!a.ottica) cicla(p, `${id}.mira`, "mira"); prova(() => p.camera.setFov({ fov: a.fov, easeOptions: { easeTime: .15 } })); } else togliZoom(p, s, id); }
    if (giu && a.avvio) { if (s.giri < a.avvio) { if (s.giri === 0) suono(p, "arsenale.motosega_taglio", .35, 1.6); s.giri++; } }
    else if (s.giri > 0) s.giri = Math.max(0, s.giri - 2);
    if (giu && (a.auto || a.avvio)) spara(p, id);
    if (ora % 20 === 0 && !s.ricarica) mostra(p, id);
  });
  if (ora % 200 === 0) for (const [k, r] of rapporti) if (ora - r.t > 100) rapporti.delete(k);
});
world.afterEvents.playerSpawn.subscribe(({ player, initialSpawn }) => { if (initialSpawn) prova(() => player.camera.setFov()); const s = stato(player); s.zoom = false; s.premuto = false; s.posa = -999; });
world.beforeEvents.playerLeave.subscribe(({ player }) => { const s = stati.get(player.id); if (s && ARMI[s.arma]) prova(() => player.setDynamicProperty(`colpi_${s.arma}`, s.colpi[s.arma])); stati.delete(player.id); });

// ---------------------------------------------------------------- /arsenale:kit <gruppo>
system.beforeEvents.startup.subscribe(({ customCommandRegistry: r }) => {
  const gruppi = [...new Set(Object.values(ARMI).map((a) => a.gruppo)), "mischia"];
  r.registerEnum(`${NS}gruppo`, gruppi);
  r.registerCommand({ name: `${NS}kit`, description: "Consegna tutte le armi di un gruppo con le munizioni", permissionLevel: CommandPermissionLevel.GameDirectors, cheatsRequired: true, mandatoryParameters: [{ name: `${NS}gruppo`, type: CustomCommandParamType.Enum }] }, (o, g) => {
    const p = o.sourceEntity; if (p?.typeId !== "minecraft:player") return { status: CustomCommandStatus.Failure, message: "Usa il comando da giocatore" };
    system.run(() => {
      const dai = (t, n = 1) => { const it = new ItemStack(NS + t, n), resto = p.getComponent("minecraft:inventory").container.addItem(it); if (resto) p.dimension.spawnItem(resto, p.location); };
      if (g === "mischia") return Object.keys(MISCHIA).forEach((k) => dai(k));
      const l = Object.entries(ARMI).filter(([, a]) => a.gruppo === g); l.forEach(([k]) => dai(k)); new Set(l.map(([, a]) => a.munizione)).forEach((m) => { dai(`muni_${m}`, 64); dai(`muni_${m}`, 64); });
    });
    return { status: CustomCommandStatus.Success };
  });
});
