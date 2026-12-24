# UltimateCraft: Guns Expansion (MCBE)

Minecraft Bedrock add-on (26.0 or newer): 48 weapons with detailed 3D models, held by the arms of your own player skin, plus wearable body gear and two workbenches. No experiments required.

**Status: beta.** Installable files are published in [Releases](../../releases): open the `.mcaddon` with Minecraft and enable both packs in your world.

![Catalog](docs/catalog.png)

Preview computed from the models, not an in-game screenshot:

![First person](docs/first-person.png)

## Crafting

Two workbenches, made on the normal crafting table, each with its own window built from Minecraft's own interface pieces, so it follows your texture pack:

- **Gunsmith Parts Bench**: turns materials into barrels, frames, mechanisms, stocks, sights, gear parts and ammunition. Recipe: 3 iron ingots, 4 planks, 1 crafting table, 1 redstone dust.
- **Weapon Assembly Bench**: puts the parts together into the 35 firearms and the body gear. Recipe: 2 iron ingots, 1 leather, 4 planks, 1 crafting table, 1 chest.

Melee weapons and ammunition can still be made on the normal crafting table.

Preview computed from the models and the window file, not an in-game screenshot:

![Workbenches](docs/workbenches.png)

## Body gear

![Body gear](docs/gear.png)

| Gear | Effect |
|---|---|
| Kessler set (helmet, plate carrier, pants, boots) | Full set: Speed I. The night vision helmet counts too |
| Ravelin Bulwark set (helmet, armor, leg plates, boots) | The strongest protection. Three or more pieces slow you down, full set: Resistance I |
| Norden NV-4 Night Vision | See in the dark |
| Norden GM-12 Gas Mask | Removes poison and nausea |

## Explosives

The Ravelin GL-6 fires grenades that fall in an arc, the Volkov RL-7 fires rockets. By default explosions do not destroy blocks: set `breakBlocks` to `true` in `scripts/config.js` to change that.

## Controls

| Action | How |
|---|---|
| Fire | Use / hold (the "Fire" button on touch) |
| Aim | Sneak |
| Reload | Swing at the air, or run out of rounds |
| Melee combo | Attack repeatedly: three different swings in a row |
| Melee special move | Use |
| Get the weapons | `/ucge:kit <group>` with cheats on: `handguns`, `smgs`, `rifles`, `snipers`, `shotguns`, `heavy`, `melee`, `benches`, `gear` |

All brands and model names are fictional.

## Folders

- `packs/` the two packs. They are generated: don't edit them by hand, except `scripts/config.js` (weapon values) and `scripts/recipes.js` (workbench recipes) to try out different values.
- `generator/` the Python code that creates models, textures, animations, sounds and packs. `python3 generator/costruisci.py` rebuilds `packs/` and the `.mcaddon` in `dist/` (needs numpy, numba, opencv-python, cairocffi and ffmpeg).
- `generator/verifica_pose.py` checks that the exported animations put weapon and arms where they should be.

## Compatibility

The pack replaces `controller.render.player.first_person` to show the skin's arms and adds a panel to `ui/hud_screen.json` and the workbench window to `ui/server_form.json`. Other add-ons that touch the same parts may conflict.

Item identifiers still use the `arsenale:` prefix, so weapons in existing worlds are kept.
