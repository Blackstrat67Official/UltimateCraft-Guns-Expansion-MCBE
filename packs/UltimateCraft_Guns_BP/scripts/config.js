// Weapon ids are kept from the first release so existing worlds do not lose items; 'name' is what players see (see also texts/*.lang).
// fireDelay = ticks between shots (20 ticks = 1 second); reload in seconds (the animation keeps its original length);
// spread in degrees; fov = zoom while aiming (30 minimum, 110 maximum)
export const GUNS = {
  vipera: {"name": "Kessler P9 Compact", "group": "handguns", "damage": 5, "fireDelay": 4, "auto": false, "magazine": 15, "reload": 1.5, "ammo": "9mm", "range": 48, "spread": 2.2, "pellets": 1, "fov": 58, "sound": "pistola", "recoil": 1.0, "pierce": 1, "scope": false, "hud": "01", "mods": ["h_dot", "h_sup", "h_comp", "h_laser", "h_mag"]},
  centurione: {"name": "Harlan M45 Classic", "group": "handguns", "damage": 7, "fireDelay": 5, "auto": false, "magazine": 8, "reload": 1.6, "ammo": "magnum", "range": 50, "spread": 2.2, "pellets": 1, "fov": 58, "sound": "pistola_pesante", "recoil": 1.3, "pierce": 1, "scope": false, "hud": "02", "mods": ["h_dot", "h_sup", "h_comp", "h_laser", "h_mag"]},
  falco: {"name": "Kessler P9 Match", "group": "handguns", "damage": 6, "fireDelay": 4, "auto": false, "magazine": 17, "reload": 1.6, "ammo": "9mm", "range": 60, "spread": 1.5, "pellets": 1, "fov": 52, "sound": "pistola", "recoil": 0.9, "pierce": 1, "scope": false, "hud": "03", "mods": ["h_dot", "h_sup", "h_comp", "h_laser", "h_mag"]},
  scorpione: {"name": "Varga MP-9R", "group": "handguns", "damage": 4, "fireDelay": 2, "auto": true, "magazine": 30, "reload": 1.8, "ammo": "9mm", "range": 36, "spread": 3.6, "pellets": 1, "fov": 60, "sound": "pistola", "recoil": 0.8, "pierce": 1, "scope": false, "hud": "04", "mods": ["h_dot", "h_sup", "h_comp", "h_laser"]},
  ombra: {"name": "Norden SP9 SD", "group": "handguns", "damage": 6, "fireDelay": 5, "auto": false, "magazine": 15, "reload": 1.6, "ammo": "9mm", "range": 50, "spread": 1.8, "pellets": 1, "fov": 56, "sound": "silenziata", "recoil": 0.7, "pierce": 1, "scope": false, "hud": "05", "mods": ["h_dot", "h_mag"]},
  titano: {"name": "Ravelin Goliath .50", "group": "handguns", "damage": 14, "fireDelay": 9, "auto": false, "magazine": 7, "reload": 1.9, "ammo": "magnum", "range": 64, "spread": 2.6, "pellets": 1, "fov": 54, "sound": "magnum", "recoil": 2.4, "pierce": 1, "scope": false, "hud": "06", "mods": ["h_dot", "h_sup", "h_comp", "h_laser", "h_mag"]},
  sceriffo: {"name": "Cordell Ranger .357", "group": "handguns", "damage": 11, "fireDelay": 9, "auto": false, "magazine": 6, "reload": 2.4, "ammo": "magnum", "range": 64, "spread": 1.8, "pellets": 1, "fov": 52, "sound": "magnum", "recoil": 2.0, "pierce": 1, "scope": false, "hud": "07", "reloadType": "cylinder", "mods": ["h_dot", "h_comp", "h_laser"]},
  mastino: {"name": "Cordell Snub .357", "group": "handguns", "damage": 9, "fireDelay": 7, "auto": false, "magazine": 5, "reload": 2.2, "ammo": "magnum", "range": 40, "spread": 2.8, "pellets": 1, "fov": 58, "sound": "magnum", "recoil": 1.8, "pierce": 1, "scope": false, "hud": "08", "reloadType": "cylinder", "mods": ["h_dot", "h_comp", "h_laser"]},
  vespa: {"name": "Varga PDW-9", "group": "smgs", "damage": 4, "fireDelay": 2, "auto": true, "magazine": 32, "reload": 1.9, "ammo": "9mm", "range": 44, "spread": 3.0, "pellets": 1, "fov": 54, "sound": "smg", "recoil": 0.7, "pierce": 1, "scope": false, "hud": "09", "mods": ["s_holo", "s_sup", "s_barrel", "s_laser", "s_mag"]},
  cobra: {"name": "Norden MP-95", "group": "smgs", "damage": 5, "fireDelay": 2, "auto": true, "magazine": 30, "reload": 2.2, "ammo": "9mm", "range": 52, "spread": 2.6, "pellets": 1, "fov": 52, "sound": "smg", "recoil": 0.7, "pierce": 1, "scope": false, "hud": "10", "mods": ["s_holo", "s_sup", "s_barrel", "s_laser", "s_mag"]},
  gangster: {"name": "Harlan M1926 SMG", "group": "smgs", "damage": 5.5, "fireDelay": 2, "auto": true, "magazine": 50, "reload": 2.8, "ammo": "magnum", "range": 48, "spread": 3.4, "pellets": 1, "fov": 54, "sound": "pistola_pesante", "recoil": 0.9, "pierce": 1, "scope": false, "hud": "11", "mods": ["s_holo", "s_sup", "s_barrel", "s_laser"]},
  mantide: {"name": "Falk TX-57", "group": "smgs", "damage": 3, "fireDelay": 1, "auto": true, "magazine": 50, "reload": 2.4, "ammo": "9mm", "range": 52, "spread": 3.0, "pellets": 1, "fov": 52, "sound": "smg", "recoil": 0.5, "pierce": 1, "scope": false, "hud": "12", "mods": ["s_holo", "s_sup", "s_barrel", "s_laser"]},
  lupo: {"name": "Arden CR-556", "group": "rifles", "damage": 6, "fireDelay": 2, "auto": true, "magazine": 30, "reload": 2.1, "ammo": "556", "range": 90, "spread": 2.2, "pellets": 1, "fov": 48, "sound": "fucile", "recoil": 0.9, "pierce": 1, "scope": false, "hud": "13", "mods": ["a_holo", "a_scope", "a_sup", "a_brake", "a_grip", "a_mag"]},
  orso: {"name": "Volkov VK-62", "group": "rifles", "damage": 8, "fireDelay": 3, "auto": true, "magazine": 30, "reload": 2.4, "ammo": "762", "range": 88, "spread": 2.8, "pellets": 1, "fov": 50, "sound": "battaglia", "recoil": 1.3, "pierce": 1, "scope": false, "hud": "14", "mods": ["a_holo", "a_scope", "a_sup", "a_brake", "a_grip", "a_mag"]},
  grifone: {"name": "Falk BX-21 Bullpup", "group": "rifles", "damage": 6.5, "fireDelay": 2, "auto": true, "magazine": 30, "reload": 2.4, "ammo": "556", "range": 90, "spread": 2.0, "pellets": 1, "fov": 48, "sound": "fucile", "recoil": 0.9, "pierce": 1, "scope": false, "hud": "15", "mods": ["a_holo", "a_scope", "a_sup", "a_brake", "a_grip", "a_mag"]},
  drago: {"name": "Arden DMR-308", "group": "rifles", "damage": 12, "fireDelay": 5, "auto": false, "magazine": 20, "reload": 2.4, "ammo": "762", "range": 130, "spread": 2.6, "pellets": 1, "fov": 34, "sound": "battaglia", "recoil": 1.6, "pierce": 1, "scope": true, "hud": "16", "mods": ["a_holo", "a_scope", "a_sup", "a_brake", "a_grip", "a_mag"]},
  spettro: {"name": "Norden HX-5 SD", "group": "rifles", "damage": 6, "fireDelay": 2, "auto": true, "magazine": 30, "reload": 2.2, "ammo": "556", "range": 70, "spread": 2.0, "pellets": 1, "fov": 50, "sound": "silenziata", "recoil": 0.7, "pierce": 1, "scope": false, "hud": "17", "mods": ["a_holo", "a_scope", "a_grip", "a_mag"]},
  veterano: {"name": "Harlan M1944", "group": "rifles", "damage": 11, "fireDelay": 5, "auto": false, "magazine": 20, "reload": 2.5, "ammo": "762", "range": 110, "spread": 2.0, "pellets": 1, "fov": 46, "sound": "battaglia", "recoil": 1.7, "pierce": 1, "scope": false, "hud": "18", "mods": ["a_holo", "a_scope", "a_sup", "a_brake", "a_grip", "a_mag"]},
  aquila: {"name": "Brenner Alpine .308", "group": "snipers", "damage": 26, "fireDelay": 26, "auto": false, "magazine": 5, "reload": 2.8, "ammo": "762", "range": 180, "spread": 5.0, "pellets": 1, "fov": 30, "sound": "cecchino", "recoil": 2.8, "pierce": 3, "scope": true, "hud": "19", "action": "otturatore", "mods": ["n_thermal", "n_sup", "n_brake", "n_bipod", "n_mag"]},
  artico: {"name": "Norden LRS-7", "group": "snipers", "damage": 32, "fireDelay": 30, "auto": false, "magazine": 5, "reload": 3.0, "ammo": "762", "range": 200, "spread": 5.0, "pellets": 1, "fov": 30, "sound": "cecchino", "recoil": 3.0, "pierce": 3, "scope": true, "hud": "20", "action": "otturatore", "mods": ["n_thermal", "n_sup", "n_brake", "n_bipod", "n_mag"]},
  tuono: {"name": "Ravelin AMR-50", "group": "snipers", "damage": 44, "fireDelay": 22, "auto": false, "magazine": 10, "reload": 3.6, "ammo": "50", "range": 220, "spread": 7.0, "pellets": 1, "fov": 30, "sound": "antimateriale", "recoil": 4.4, "pierce": 3, "scope": true, "hud": "21", "mods": ["n_thermal", "n_sup", "n_brake", "n_mag"]},
  cacciatore: {"name": "Cordell 1891 Lever-Action", "group": "snipers", "damage": 17, "fireDelay": 14, "auto": false, "magazine": 8, "reload": 2.8, "ammo": "magnum", "range": 100, "spread": 1.8, "pellets": 1, "fov": 44, "sound": "cecchino", "recoil": 2.0, "pierce": 3, "scope": false, "hud": "22", "action": "otturatore", "reloadType": "shells", "mods": ["n_thermal", "n_sup", "n_brake"]},
  rinoceronte: {"name": "Harlan PG-12", "group": "shotguns", "damage": 3, "fireDelay": 18, "auto": false, "magazine": 6, "reload": 2.8, "ammo": "cal12", "range": 26, "spread": 6.0, "pellets": 8, "fov": 56, "sound": "pompa", "recoil": 2.8, "pierce": 1, "scope": false, "hud": "23", "action": "pompa_azione", "reloadType": "shells", "mods": ["g_reflex", "g_choke", "g_duck", "g_grip", "g_mag"]},
  doppietta: {"name": "Brenner Double 12", "group": "shotguns", "damage": 3.5, "fireDelay": 6, "auto": false, "magazine": 2, "reload": 2.0, "ammo": "cal12", "range": 22, "spread": 8.0, "pellets": 10, "fov": 58, "sound": "pompa", "recoil": 3.4, "pierce": 1, "scope": false, "hud": "24", "reloadType": "cylinder", "mods": ["g_reflex", "g_grip"]},
  bufalo: {"name": "Varga XS-12", "group": "shotguns", "damage": 2.5, "fireDelay": 7, "auto": false, "magazine": 12, "reload": 2.8, "ammo": "cal12", "range": 24, "spread": 6.5, "pellets": 7, "fov": 56, "sound": "pompa", "recoil": 2.2, "pierce": 1, "scope": false, "hud": "25", "mods": ["g_reflex", "g_choke", "g_duck", "g_grip"]},
  martello_mg: {"name": "Falk LMG-88", "group": "heavy", "damage": 7, "fireDelay": 2, "auto": true, "magazine": 100, "reload": 4.2, "ammo": "762", "range": 100, "spread": 3.4, "pellets": 1, "fov": 50, "sound": "mitragliatrice", "recoil": 1.0, "pierce": 1, "scope": false, "hud": "26", "mods": ["v_sight", "v_barrel", "v_belt"]},
  tempesta: {"name": "Ravelin Cyclone XM-9", "group": "heavy", "damage": 5, "fireDelay": 1, "auto": true, "magazine": 200, "reload": 5.0, "ammo": "556", "range": 90, "spread": 4.0, "pellets": 1, "fov": 58, "sound": "minigun", "recoil": 0.6, "pierce": 1, "scope": false, "hud": "27", "spinUp": 12, "mods": ["v_barrel", "v_belt"]},
  tk30: {"name": "Volkov TK-30", "group": "handguns", "damage": 7, "fireDelay": 4, "auto": false, "magazine": 8, "reload": 1.5, "ammo": "9mm", "range": 54, "spread": 2.0, "pellets": 1, "fov": 56, "sound": "pistola", "recoil": 1.2, "pierce": 1, "scope": false, "hud": "41", "mods": ["h_dot", "h_sup", "h_comp", "h_laser", "h_mag"]},
  um45: {"name": "Norden UM-45", "group": "smgs", "damage": 7, "fireDelay": 3, "auto": true, "magazine": 25, "reload": 2.1, "ammo": "magnum", "range": 54, "spread": 2.4, "pellets": 1, "fov": 52, "sound": "smg", "recoil": 0.9, "pierce": 1, "scope": false, "hud": "42", "mods": ["s_holo", "s_sup", "s_barrel", "s_laser", "s_mag"]},
  gx36: {"name": "Norden GX-36", "group": "rifles", "damage": 6.5, "fireDelay": 2, "auto": true, "magazine": 30, "reload": 2.2, "ammo": "556", "range": 95, "spread": 1.9, "pellets": 1, "fov": 46, "sound": "fucile", "recoil": 0.85, "pierce": 1, "scope": false, "hud": "43", "mods": ["a_holo", "a_scope", "a_sup", "a_brake", "a_grip", "a_mag"]},
  av9: {"name": "Volkov AV-9 Silent", "group": "rifles", "damage": 10, "fireDelay": 3, "auto": true, "magazine": 20, "reload": 2.3, "ammo": "762", "range": 75, "spread": 1.8, "pellets": 1, "fov": 46, "sound": "silenziata", "recoil": 0.8, "pierce": 1, "scope": false, "hud": "44", "mods": ["a_holo", "a_scope", "a_grip", "a_mag"]},
  svk63: {"name": "Volkov SVK-63", "group": "snipers", "damage": 21, "fireDelay": 10, "auto": false, "magazine": 10, "reload": 2.8, "ammo": "762", "range": 170, "spread": 4.0, "pellets": 1, "fov": 30, "sound": "battaglia", "recoil": 2.2, "pierce": 3, "scope": true, "hud": "45", "mods": ["n_thermal", "n_sup", "n_brake", "n_bipod", "n_mag"]},
  ks12: {"name": "Volkov KS-12", "group": "shotguns", "damage": 2.8, "fireDelay": 7, "auto": false, "magazine": 8, "reload": 2.5, "ammo": "cal12", "range": 26, "spread": 6.0, "pellets": 8, "fov": 54, "sound": "pompa", "recoil": 2.4, "pierce": 1, "scope": false, "hud": "46", "mods": ["g_reflex", "g_choke", "g_duck", "g_grip", "g_mag"]},
  gl6: {"name": "Ravelin GL-6", "group": "heavy", "damage": 14, "fireDelay": 14, "auto": false, "magazine": 6, "reload": 4.0, "ammo": "40mm", "range": 90, "spread": 1.2, "pellets": 1, "fov": 50, "sound": "lanciagranate", "recoil": 2.0, "pierce": 1, "scope": false, "hud": "47", "reloadType": "cylinder", "blast": {"radius": 3.2, "speed": 1.7, "gravity": 0.045}, "mods": ["v_sight", "v_he"]},
  rl7: {"name": "Volkov RL-7", "group": "heavy", "damage": 30, "fireDelay": 8, "auto": false, "magazine": 1, "reload": 3.4, "ammo": "rocket", "range": 140, "spread": 0.8, "pellets": 1, "fov": 46, "sound": "razzo", "recoil": 2.8, "pierce": 1, "scope": false, "hud": "48", "blast": {"radius": 4.6, "speed": 3.0, "gravity": 0.004}, "mods": ["v_sight", "v_he", "v_guid"]},
};

// cooldown = seconds between two special moves
export const MELEE = {
  coltello: {"damage": 6, "special": "bleed", "cooldown": 4, "heavy": false, "hud": "28", "name": "KM-7 Combat Knife", "twoHanded": false},
  artiglio: {"damage": 7, "special": "bleed", "cooldown": 4, "heavy": false, "hud": "29", "name": "Talon Karambit", "twoHanded": false},
  machete: {"damage": 8, "special": "spin", "cooldown": 5, "heavy": false, "hud": "30", "name": "Tracker 18 Machete", "twoHanded": false},
  katana: {"damage": 10, "special": "dash", "cooldown": 4, "heavy": false, "hud": "31", "name": "Tamahagane Katana", "twoHanded": true},
  templare: {"damage": 10, "special": "spin", "cooldown": 5, "heavy": false, "hud": "32", "name": "Oakeshott Longsword", "twoHanded": true},
  ascia: {"damage": 11, "special": "spin", "cooldown": 6, "heavy": true, "hud": "33", "name": "Double-Bit Battle Axe", "twoHanded": true},
  mazza_ferrata: {"damage": 10, "special": "slam", "cooldown": 7, "heavy": true, "hud": "34", "name": "Spiked War Mace", "twoHanded": false},
  maglio: {"damage": 13, "special": "slam", "cooldown": 8, "heavy": true, "hud": "35", "name": "Siege Warhammer", "twoHanded": true},
  alabarda: {"damage": 11, "special": "thrust", "cooldown": 5, "heavy": false, "hud": "36", "name": "Swiss Halberd", "twoHanded": true},
  mazza_chiodata: {"damage": 8, "special": "homerun", "cooldown": 5, "heavy": true, "hud": "37", "name": "Nailed Baseball Bat", "twoHanded": true},
  piede_di_porco: {"damage": 7, "special": "homerun", "cooldown": 5, "heavy": true, "hud": "38", "name": "Forged Steel Crowbar", "twoHanded": false},
  falce: {"damage": 12, "special": "reap", "cooldown": 7, "heavy": false, "hud": "39", "name": "Reaper War Scythe", "twoHanded": true},
  motosega: {"damage": 5, "special": "chainsaw", "cooldown": 0, "heavy": false, "hud": "40", "name": "Timberline CS-50 Chainsaw", "twoHanded": true},
};

export const AMMO = {"9mm": "9mm Ammo", "magnum": ".357 Magnum / .45 Ammo", "556": "5.56mm Ammo", "762": "7.62mm Ammo", "cal12": "12 Gauge Shells", "50": ".50 Cal Ammo", "40mm": "40mm Grenade", "rocket": "HE Rocket"};

// Grenades and rockets: set breakBlocks to true to let them destroy the terrain
export const EXPLOSIONS = { breakBlocks: false, causeFire: false };

export const GEAR = ["combat_helmet", "plate_carrier", "combat_pants", "combat_boots", "bulwark_helmet", "bulwark_armor", "bulwark_legs", "bulwark_boots", "vest_soft", "vest_patrol", "vest_tactical", "vest_ceramic", "nv_helmet", "gas_mask"];

// Part of the bullet damage stopped by each vest
export const VESTS = {"vest_soft": 0.15, "vest_patrol": 0.25, "vest_tactical": 0.35, "vest_ceramic": 0.5, "plate_carrier": 0.3, "bulwark_armor": 0.45};

// Attachments: slot 0 optic, 1 muzzle, 2 rail, 3 magazine. The numbers multiply the values of the gun; fov is added, fovSet replaces it
export const MODS = {
  h_dot: {"name": "Pistol Micro Dot", "slot": 0, "index": 1, "aimSpread": 0.6, "fov": -6},
  h_sup: {"name": "Pistol Suppressor", "slot": 1, "index": 1, "silenced": 1, "damage": 0.95},
  h_comp: {"name": "Pistol Compensator", "slot": 1, "index": 2, "recoil": 0.55, "spread": 0.85},
  h_laser: {"name": "Pistol Laser", "slot": 2, "index": 1, "hipSpread": 0.5, "laser": 1},
  h_mag: {"name": "Extended Pistol Magazine", "slot": 3, "index": 1, "magazine": 1.6},
  s_holo: {"name": "SMG Holo Sight", "slot": 0, "index": 1, "aimSpread": 0.6, "fov": -6},
  s_sup: {"name": "SMG Suppressor", "slot": 1, "index": 1, "silenced": 1, "damage": 0.95},
  s_barrel: {"name": "SMG Extended Barrel", "slot": 1, "index": 2, "range": 1.4, "damage": 1.1},
  s_laser: {"name": "SMG Laser", "slot": 2, "index": 1, "hipSpread": 0.5, "laser": 1},
  s_mag: {"name": "SMG Extended Magazine", "slot": 3, "index": 1, "magazine": 1.7},
  a_holo: {"name": "Rifle Holo Sight", "slot": 0, "index": 1, "aimSpread": 0.55, "fov": -6},
  a_scope: {"name": "Rifle 4x Scope", "slot": 0, "index": 2, "aimSpread": 0.25, "scope": 1, "fovSet": 32, "range": 1.2},
  a_sup: {"name": "Rifle Suppressor", "slot": 1, "index": 1, "silenced": 1, "damage": 0.95},
  a_brake: {"name": "Rifle Muzzle Brake", "slot": 1, "index": 2, "recoil": 0.5, "spread": 0.85},
  a_grip: {"name": "Rifle Angled Grip", "slot": 2, "index": 1, "recoil": 0.7, "hipSpread": 0.65},
  a_mag: {"name": "Rifle Drum Magazine", "slot": 3, "index": 1, "magazine": 2},
  n_thermal: {"name": "Sniper Thermal Scope", "slot": 0, "index": 1, "aimSpread": 0.8, "scope": 1, "fovSet": 30, "thermal": 1},
  n_sup: {"name": "Sniper Suppressor", "slot": 1, "index": 1, "silenced": 1, "damage": 0.95},
  n_brake: {"name": "Sniper Muzzle Brake", "slot": 1, "index": 2, "recoil": 0.5, "damage": 1.05},
  n_bipod: {"name": "Sniper Bipod", "slot": 2, "index": 1, "bipod": 1},
  n_mag: {"name": "Extended Sniper Magazine", "slot": 3, "index": 1, "magazine": 1.6},
  g_reflex: {"name": "Shotgun Reflex Sight", "slot": 0, "index": 1, "aimSpread": 0.75, "fov": -5},
  g_choke: {"name": "Shotgun Choke", "slot": 1, "index": 1, "spread": 0.55, "range": 1.35},
  g_duck: {"name": "Shotgun Duckbill", "slot": 1, "index": 2, "pellets": 1.5, "spread": 1.35},
  g_grip: {"name": "Shotgun Foregrip", "slot": 2, "index": 1, "recoil": 0.55},
  g_mag: {"name": "Shotgun Extended Tube", "slot": 3, "index": 1, "magazine": 1.5},
  v_sight: {"name": "Heavy Reflex Sight", "slot": 0, "index": 1, "aimSpread": 0.6, "fov": -6},
  v_barrel: {"name": "Heavy Cooled Barrel", "slot": 1, "index": 1, "spread": 0.55, "recoil": 0.8},
  v_he: {"name": "High-Explosive Loader", "slot": 2, "index": 1, "blast": 1.4},
  v_guid: {"name": "Rocket Guidance Unit", "slot": 2, "index": 2, "guided": 1},
  v_belt: {"name": "Heavy Ammo Box", "slot": 3, "index": 1, "magazine": 1.5},
};
