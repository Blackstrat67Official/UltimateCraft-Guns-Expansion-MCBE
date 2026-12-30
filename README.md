# UltimateCraft: Guns Expansion (MCBE)

Minecraft Bedrock add-on (26.70 or newer): 68 firearms, bows and melee weapons with detailed 3D models, held by the arms of your own player skin, 31 attachments made for each kind of gun, weapon coatings, unique weapons, sounds from real recordings, six hand grenades, plastic explosive with a remote detonator, animated healing items, wearable body gear, three workbenches and an in-game manual. No experiments required. Works with Vibrant Visuals: choose it as Graphics Mode in the video settings; every other resource pack in the world must support it too.

Installable files are published in [Releases](../../releases): open the `.mcaddon` with Minecraft and enable both packs in your world.

![Catalog](docs/catalog.png)

Preview computed from the models, not an in-game screenshot:

![First person](docs/first-person.png)

While you sprint the weapon drops across your chest and swings with your steps:

![Sprint](docs/sprint.png)

## Field Manual

A book with its own window: ratings, recipes and compatible attachments of everything in the add-on, plus a short guide. New players get one the first time they join; more can be made from a book and an iron nugget.

Preview computed from the window file, not an in-game screenshot:

![Field Manual](docs/manual.png)

## Crafting

Four workbenches with real slots: drag the items in and take the result out. They use Minecraft's own windows, so the recipe book lists every recipe, fills the slots for you and follows your texture pack.

- **Gunsmith Parts Bench**: materials, simple parts, weapon blueprints, the pieces of every weapon, attachments, coatings, unique modules and medicine. Recipe: 3 iron ingots, 4 planks, 1 crafting table, 1 redstone dust.
- **Ammunition Lab**: casings, bullet cores and primers, then all the ammunition, arrows, flares, grenades and explosives. Recipe: 2 copper ingots, 1 iron ingot, 4 planks, 1 crafting table, 1 gunpowder.
- **Weapon Assembly Bench**: puts the pieces together into weapons, and makes body gear and binoculars. Faint outlines in the slots show where each piece goes. Recipe: 2 iron ingots, 1 leather, 4 planks, 1 crafting table, 1 chest.
- **Weapon Mod Bench**: a large slot for the weapon, with the optic, muzzle, rail, magazine, coating and module slots around it. Recipe: 4 iron ingots, 1 redstone dust, 2 planks, 1 crafting table, 1 chest.

![Workbenches](docs/workbenches.png)

Preview computed from the interface files, not an in-game screenshot:

![Windows of the workbenches](docs/workbench-windows.png)

### From blueprint to weapon

1. Make the **blueprint** of the weapon at the Gunsmith Parts Bench: 2 paper, 1 lapis lazuli and two or three cheap materials that change with the weapon.
2. Put the blueprint in the first slot with the parts it asks for: you get one piece of that weapon, and the blueprint back.
3. Lay all the pieces out on the Weapon Assembly Bench, like the weapon seen from the side.

There are 240 pieces, two to six for each weapon, cut out of its own model. The Field Manual lists them on the page of each weapon.

![Weapon pieces](docs/weapon-parts.png)

### Materials

| Material | How to get it |
|---|---|
| Steel Ingot | Smelt Steel Blend (2 iron ingots and 2 coal make 2) in a furnace or blast furnace |
| Titanium Ingot | Smelt Raw Titanium: 15% chance from iron ore, 30% from deepslate iron ore, not with Silk Touch |
| Brass Ingot | 2 copper ingots and 1 iron nugget make 2 |
| Polymer Sheet | 2 dried kelp and 1 coal make 2 |
| Carbon Fiber | 3 coal, 2 string and 1 polymer sheet make 2 |
| Circuit Board | 2 redstone, 1 gold ingot, 1 copper ingot and 1 polymer sheet make 2 |

## Attachments

Every gun has up to four slots: optic, muzzle, rail and magazine. Attachments fit only their own kind of weapon and are visible on the model. Make them at the Gunsmith Parts Bench. At the Weapon Mod Bench, drop the weapon in the large slot: what it wears appears around it. Drop an attachment in to mount it, take it out to remove it; what doesn't fit comes back to you.

| | Optic | Muzzle | Rail | Magazine |
|---|---|---|---|---|
| Handguns | Pistol Micro Dot | Pistol Suppressor, Pistol Compensator | Pistol Laser | Extended Pistol Magazine |
| Submachine guns | SMG Holo Sight | SMG Suppressor, SMG Extended Barrel | SMG Laser | SMG Extended Magazine |
| Assault rifles | Rifle Holo Sight, Rifle 4x Scope | Rifle Suppressor, Rifle Muzzle Brake | Rifle Angled Grip | Rifle Drum Magazine |
| Sniper rifles | Sniper Thermal Scope | Sniper Suppressor, Sniper Muzzle Brake | Sniper Bipod | Extended Sniper Magazine |
| Shotguns | Shotgun Reflex Sight | Shotgun Choke, Shotgun Duckbill | Shotgun Foregrip | Shotgun Extended Tube |
| Heavy weapons | Heavy Reflex Sight | Heavy Cooled Barrel | High-Explosive Loader, Rocket Guidance Unit | Heavy Ammo Box |

Some guns lack a slot: revolvers take no suppressor, guns with a built-in suppressor keep it.

![Attachments](docs/attachments.png)

## Coatings

A coating repaints a whole weapon, attachments included, whether they are mounted before or after. Make it at the Gunsmith Parts Bench, then drop it next to the weapon in the Weapon Mod Bench. Taking it out of its slot gives it back. It works on all 68 weapons; melee weapons keep wear, enchantments and name.

| Coating | Look | Cost |
|---|---|---|
| All Black | Blued steel, matte polymer and ebony | 2 black dye, 1 coal, 2 iron nuggets |
| Crimson Tiger | Deep red with black stripes | 2 red dye, 1 black dye, 2 iron nuggets |
| Ender | Dark purple with bright teal cracks | 1 ender pearl, 1 black dye, 2 iron nuggets |
| Woodland | Classic forest camouflage | 2 green dye, 1 coal, 2 iron nuggets |
| Neon Circuit | Midnight blue with bright cyan and magenta tracks | 2 redstone, 1 black dye, 2 iron nuggets |
| Koi | Pearl white with orange and black patches | 2 orange dye, 1 nether quartz, 2 iron nuggets |

![Coatings](docs/coatings.png)

## Sounds

Shots, reloads and blades come from real public domain recordings, layered and mastered for the game: each firearm has its own voice. The echo changes in the open, in a room or in a cave, and far players hear the shot later and muffled. Credits in [SOUND_CREDITS.md](SOUND_CREDITS.md).

## Healing

![Healing items](docs/medical.png)

| Item | Time | Effect |
|---|---|---|
| Field Bandage | 3 s | 2 hearts |
| First Aid Kit | 4 s | 5 hearts |
| Trauma Kit | 6 s | Full health and 2 extra hearts for a minute |
| Painkillers | 2.4 s | 4 extra hearts for a minute and a slow recovery |
| Adrenaline Injector | 1.6 s | 2 hearts, then speed and higher jumps for 12 seconds |
| Antitoxin Syringe | 2.8 s | 1 heart, cures poison, wither, blindness and nausea, no poison for 30 seconds |

The treatment slows you down. Being hit does not stop it, changing item does, and nothing is used up until the end.

## Grenades

![Grenades](docs/grenades.png)

| Grenade | What it does |
|---|---|
| Harlan MK-4 Frag Grenade | Bounces, explodes after 3 seconds and throws shrapnel |
| Volkov IG-5 Impact Grenade | Explodes on the first thing it touches |
| Norden SM-2 Smoke Grenade | 14 seconds of thick smoke that slows and weakens monsters |
| Kessler FB-7 Flashbang | Blinds players who look at it, stuns monsters |
| Ravelin IN-3 Incendiary | 9 seconds of flames that do not spread to blocks |
| Varga TG-4 Gas Grenade | 12 seconds of toxic gas, stopped by a gas mask |

Use throws, crouching makes a short toss. Numbers are in `scripts/config.js`.

## Body gear

![Body gear](docs/gear.png)

| Gear | Effect |
|---|---|
| Kessler set (helmet, plate carrier, pants, boots) | Full set: Speed I. The night vision helmet counts too |
| Ravelin Bulwark set (helmet, armor, leg plates, boots) | The strongest protection. Three or more pieces slow you down, full set: Resistance I |
| Norden NV-4 Night Vision | See in the dark through a green screen. Crouch and look straight up for a moment, or use `/ucge:goggles`, to switch it on or off; the green has its own switch in the settings |
| Norden GM-12 Gas Mask | Removes poison and nausea |

Special sets:

![Special gear](docs/special-gear.png)

| Set | Bonus of the full set |
|---|---|
| Norden Wraith (ghillie suit) | Crouched shots are twice as tight, with less recoil |
| Ravelin Mastiff (bomb suit) | 80% less explosion damage, but slower. The helmet alone stops flashbangs |
| Varga Biosafe (hazmat suit) | Fire does not hurt you. The hood alone stops gas and poison |
| Falk Airborne (paratrooper) | Crouch while falling to open the parachute. The boots alone soften landings |
| Arden EX-1 (powered frame) | Faster, steadier aim and less recoil, no fall damage. Crouch for a moment and jump: a great leap. The boots alone make you jump a block higher |

Single bulletproof vests, to wear on their own:

![Vests](docs/vests.png)

| Vest | Bullet damage stopped |
|---|---|
| Soft Vest IIA | 15% |
| Patrol Vest IIIA | 25% |
| Tactical Vest III | 35% |
| Ceramic Vest IV | 50% |

The Kessler Plate Carrier stops 30%, the Bulwark Armor 45%. This comes on top of the normal armor points.

## Special weapons

![New weapons](docs/new-weapons.png)

| Weapon | How it works |
|---|---|
| Ravelin FT-2 Salamander | Hold to spray fire up to 10 blocks. Sets blocks and grass on fire. Useless under water |
| Norden XB-4 Crossbow | Silent. Bolts drop with distance and can often be picked up again |
| Norden RG-1 Railgun | Charges for almost a second, then pierces up to six enemies |
| Kessler P9 Burst | Three shots per pull |

### Added in 3.0

![Weapons added in 3.0](docs/new-weapons-3.png)

| Weapon | Ammo | How it works |
|---|---|---|
| Brenner 1777 Flintlock | Powder & Ball | One heavy shot, then a slow reload from the muzzle |
| Harlan 1766 Musket | Powder & Ball | One very strong long shot. The bayonet deals 7 damage up close |
| Cordell Blunderbuss | Powder & Ball | Fourteen pellets at once, only good at short range |
| Falk Trident 12 | 12 Gauge | Three barrels, three quick shots |
| Norden P-57 Tactical | 9mm | 20 rounds that go through the first enemy |
| Varga HX-64 Helical | 9mm | 64 rounds in a helical magazine |
| Boarding Cutlass | - | Fast blade, its special move is a full spin |

The three black powder weapons make a cloud of smoke and take coatings, but no attachments and no special ammo. Powder & Ball Cartridges are made in the Ammunition Lab.

## Special ammo

![Special ammo](docs/special-ammo.png)

Boxes of special rounds, for every modern gun that fires bullets or shells. Four at a time from the Ammunition Lab.

| Box | Effect |
|---|---|
| Armor-Piercing Rounds | Go through two more enemies and through every vest, 15% more damage |
| Incendiary Rounds | Set the target on fire for 4 seconds |
| Tracer Rounds | 30% tighter shots, and whoever is hit stays marked for you, even behind walls |

Hold a box and use it to choose it: from the next reload, each magazine uses one box together with the normal rounds. Use it again to go back to normal rounds. The counter shows what is loaded. Numbers are in `SPECIAL_AMMO` (`scripts/config.js`).

## Bows

![Compound bows](docs/bows.png)

| Bow | Full draw | Character |
|---|---|---|
| Falk Kestrel 35 | 0.4 s | Short, light and quick |
| Cordell Buckhorn 55 | 0.7 s | The balanced hunting bow |
| Norden Longshot 70 | 0.9 s | Target bow with a lens: flat, fast, precise |
| Ravelin Ironhorn 90 | 1.3 s | The strongest hit, and the slowest |

Hold Use to draw and let go to shoot: the crosshair closes while the string comes back. A full draw flies faster and hits harder. Bows are silent, and most arrows can be picked up again.

Besides broadheads there are **bodkin** arrows (through two more enemies and every vest), **shock** arrows (stop the target and jump to four enemies nearby) and **explosive** arrows. Hold them and use them to choose, like special ammo.

## Flares and supply crates

![New gear](docs/new-gear.png)

The Falk SP-12 fires **illumination flares**, that hang in the air and light the ground for half a minute, and **supply flares**: fired outdoors in the Overworld, they call a crate that comes down with a parachute where the red smoke rises. Hit it or tap it to open it: ammo, medicine, parts, sometimes a weapon and very rarely a unique module. One crate every 4 minutes for each player. Contents and times are in `SUPPLY` (`scripts/config.js`), and the settings can turn crates off.

## Binoculars

Hold them and crouch to look. The **Brenner 8x30** has a compass, the **Norden RF-10** reads the distance and marks a target for you and the players around you, the **Norden TH-7** shows every living thing, even in the dark. Use changes the zoom, or marks the target with the RF-10.

## Settings

Open them from the first page of the Field Manual, or with `/ucge:settings`.

- **Display**: layout of the weapon and ammo panel (ammo under or beside the weapon, only one of the two, hidden), size from 50% to 200%, corner of the screen, distance from the edges, crosshairs and their size, hit marks, green night vision screen.
- **Handling**: automatic reload, aiming zoom, sprint pose, camera shake.
- **This world**, only for whoever runs it: damage to mobs and to players, blocks broken by explosions, walls opened by plastic explosive, fires from the flamethrower, amount of smoke, sparks and casings, supply crates, endless ammo.

Every page can go back to its starting values. Preview computed from the interface file, not an in-game screenshot:

![Panel layouts](docs/hud-layouts.png)

They are saved in the world and need no file editing. What they don't cover is in `scripts/config.js`.

## Unique weapons

![Unique weapons](docs/unique-weapons.png)

A **unique module** turns a plain weapon into a one of a kind version, with its own model, colors, sound, values and gift. Make the module at the Gunsmith Parts Bench, then drop it next to the weapon in the Weapon Mod Bench: whatever was on the weapon comes back to you. Unique weapons take no attachments and no coatings; take the module out to get the plain weapon back.

| Unique weapon | Made from | Gift |
|---|---|---|
| Opus | Arden CR-556 | **Iteration**: every hit in a row on the same target does 5% more damage, up to 40%. Half of the missed rounds go back into the magazine |
| Last Word | Cordell Ranger .357 | **Final Say**: the last round in the cylinder does three times the damage |
| Polaris | Brenner Alpine .308 | **Deep Freeze**: hits slow the target for 4 seconds, headshots freeze it in place. It has its own reticle |
| Cinder | Harlan PG-12 | **Embers**: sets targets on fire; an enemy that falls to it spreads the flames to everyone within 4 blocks |
| Hanami | Tamahagane Katana | **Petal Storm**: every kill gives back 1.5 hearts and recharges the dash at once |
| Fiend | Volkov VK-62 | **Meltdown**: 12 hits fill the core. Then, for 5 seconds, every round burns and bursts for 3 blocks around, without using ammo |
| Stormglass | Varga PDW-9 | **Chain Lightning**: every fifth hit throws a bolt that jumps to three enemies within 6 blocks |
| Event Horizon | Norden RG-1 Railgun | **Collapse**: a kill opens a black hole that pulls in every enemy within 8 blocks and crushes them |
| Leviathan | Varga XS-12 | **Undertow**: hits drag the target towards you, every kill puts two shells back into the magazine |
| Eclipse | Reaper War Scythe | **Totality**: every kill gives 15% more damage, up to 60%, for 12 seconds |

![Stormglass, Event Horizon, Leviathan and Eclipse](docs/unique-weapons-2.png)

![Opus](docs/unique-opus.png)

The Opus is a CR-556 that broke and was mended with gold: it is the weapon of Claude, the AI that builds this add-on together with its author and that designed all of them but the Fiend. All the values are in `UNIQUES`, in `scripts/config.js`.

![Fiend](docs/unique-fiend.png)

The Fiend is the weapon of Blackstrat67, the author of the add-on, and follows his skin: dark stone, a red cape, fire at the feet and a glowing core.

## Weapon display

![Weapon display](docs/weapon-display.png)

Place it on a wall or on top of a block, then use it with a weapon in your hand: everyone sees the weapon there, with its attachments and coating. Use it again to take the weapon back or to swap it. When the display breaks, the weapon drops. Recipe: 2 iron ingots, 3 planks.

## Carrying a second weapon

![Weapons carried on the back and on the leg](docs/carried.png)

Put a weapon in the off hand slot of the inventory and everyone sees it on you (you see it in third person): rifles, submachine guns, shotguns, launchers and long blades hang across the back, handguns and the combat knife sit in a holster on the right leg. Attachments and coatings stay visible, and the weapon moves outwards when you wear armor.

These are too big or awkward and can only be held: Cyclone XM-9 minigun, FT-2 flamethrower, AMR-50, chainsaw, halberd, scythe and karambit.

## Crosshairs

While you hold a weapon, Minecraft's crosshair gives way to one made for that kind of weapon. It opens when you run or fire long bursts, and marks every hit. While you aim it becomes a small dot, red with a red dot sight; scoped weapons fill the screen with the view through the scope.

![Crosshairs](docs/crosshairs.png)

## Scopes

![Scopes](docs/scopes.png)

## Weapon mastery

Every weapon counts the monsters and players you defeat with it. The count and the rank are on its page in the Field Manual, and they are kept for each player.

| Rank | Kills |
|---|---|
| Trained | 10 |
| Skilled | 30 |
| Veteran | 75 |
| Elite | 150 |
| Legend | 300 |

Each rank gives 3% faster reloads, 4% less recoil and 4% tighter shots with that gun, or a special move that recharges 5% faster with a melee weapon. Change the numbers in `MASTERY` (`scripts/config.js`).

## Range Target

![Range Target](docs/target.png)

A block that shows the damage of every shot, falloff included. The yellow centre counts as a head. When you stop, the chat sums up the series: hits, damage, damage per second, bullseyes and distance. Recipe: 4 planks, 2 sticks, 1 iron ingot, 1 red dye.

## Plastic explosive

![Plastic explosive and detonator](docs/plastic-explosive.png)

- **Norden PX-4 Plastic Explosive**: use it on a wall, floor or ceiling within reach. It becomes a block that faces the way you placed it, and stays there, even after you leave the world, until you fire it. Touch or break a charge of yours to take it back; other players can't. If its block is removed it drops as an item. Up to 16 charges for each player.
- **Norden RD-2 Remote Detonator**: while you hold it, it finds your own charges within 64 blocks: marks point to them, also through walls, and the counter shows how many there are and how far the nearest is. Use fires them all, crouch and use fires only the one you are facing.

![Plastic explosive on a wall, on the floor and on the ceiling](docs/plastic-explosive-block.png)

This is the only explosive that breaks blocks by default. It can be turned off in the [settings](#settings); it also follows the `tntExplodes` game rule.

## Launchers

The Ravelin GL-6 fires grenades that fall in an arc, the Volkov RL-7 fires rockets. By default their explosions do not destroy blocks, while the flamethrower does burn them: both can be changed in the [settings](#settings).

## Controls

| Action | How |
|---|---|
| Fire | Use / hold (the "Fire" button on touch) |
| Aim | Sneak |
| Carry a second weapon | Put it in the off hand slot of the inventory |
| Reload | Swing at the air, or run out of rounds |
| Throw a grenade | Use. Crouch for a short toss |
| Place plastic explosive | Use, facing a surface within reach |
| Detonate | Use, with the detonator in hand. Crouch to fire only the charge you are facing |
| Shoot a bow | Hold Use to draw, let go to shoot |
| Choose special ammo, arrows or flares | Use, with them in hand. Again to go back |
| Look through binoculars | Crouch. Use changes the zoom or marks a target |
| Great leap (EX-1 set) | Crouch for a moment, then jump |
| Heal | Use, with a healing item in hand |
| Melee combo | Attack repeatedly: three different swings in a row |
| Melee special move | Use |
| Get the weapons | `/ucge:kit <group>` with cheats on: `handguns`, `smgs`, `rifles`, `snipers`, `shotguns`, `heavy`, `bows`, `melee`, `benches`, `gear`, `binoculars`, `attachments`, `coatings`, `uniques`, `ammo`, `grenades`, `medical`, `materials`, `manual` |

All brands and model names are fictional.

## Size

Since 3.0.0 the compressed version is the official one, and the only one published.

| | Uncompressed | Official |
|---|---|---|
| Download | 80.1 MB | 42.7 MB |
| Installed | 111.0 MB | 80.8 MB |
| Weapon and gear textures, if all loaded in memory | 576 MB | 324 MB |

Images use 256-color palettes where the difference can't be seen (full color for the scopes), and model textures are repacked without empty space.

**Updating**: it keeps the identity of the old `[Compressed]` packs, so worlds that used those update by themselves. In a world that used the normal version, turn off the old packs and turn on the new ones: items and weapons stay, while kill counts, settings and loaded rounds start again.

## Folders

- `packs/` the two packs. They are generated: don't edit them by hand, except `scripts/config.js` (weapon and healing values) and `scripts/recipes.js` (workbench recipes) to try out different values.
- `generator/` the Python code that creates models, textures, animations, sounds and packs. `costruisci.py` writes the uncompressed packs to `build/`, then `comprimi.py` makes `packs/` and the `.mcaddon` in `dist/` from them; run both from that folder (needs numpy, scipy, numba, opencv-python, cairocffi, pillow, imagequant, pyoxipng and ffmpeg).
- `generator/verifica_pose.py` checks that the exported animations put weapon and arms where they should be.

## Compatibility

The pack replaces `controller.render.player.first_person` to show the skin's arms and adds a panel to `ui/hud_screen.json` and the workbench window to `ui/server_form.json`. Other add-ons that touch the same parts may conflict.

Item identifiers still use the `arsenale:` prefix, so weapons in existing worlds are kept.
