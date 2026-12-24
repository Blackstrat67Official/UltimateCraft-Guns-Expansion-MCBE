# UltimateCraft: Guns Expansion (MCBE)

Minecraft Bedrock add-on (26.0 or newer): 40 weapons with detailed 3D models, held by the arms of your own player skin. No experiments required.

**Status: beta.** Installable files are published in [Releases](../../releases): open the `.mcaddon` with Minecraft and enable both packs in your world.

![Catalog](docs/catalog.png)

Preview computed from the models, not an in-game screenshot:

![First person](docs/first-person.png)

## Controls

| Action | How |
|---|---|
| Fire | Use / hold (the "Fire" button on touch) |
| Aim | Sneak |
| Reload | Swing at the air, or run out of rounds |
| Melee combo | Attack repeatedly: three different swings in a row |
| Melee special move | Use |
| Get the weapons | `/ucge:kit <group>` with cheats on: `handguns`, `smgs`, `rifles`, `snipers`, `shotguns`, `heavy`, `melee` |

All brands and model names are fictional.

## Folders

- `packs/` the two packs. They are generated: don't edit them by hand, except `scripts/config.js` to try out different values.
- `generator/` the Python code that creates models, textures, animations, sounds and packs. `python3 generator/costruisci.py` rebuilds `packs/` and the `.mcaddon` in `dist/` (needs numpy, numba, opencv-python and ffmpeg).
- `generator/verifica_pose.py` checks that the exported animations put weapon and arms where they should be.

## Compatibility

The pack replaces `controller.render.player.first_person` to show the skin's arms and adds a panel to `ui/hud_screen.json`. Other add-ons that touch the same parts may conflict.

Item identifiers still use the `arsenale:` prefix, so weapons in existing worlds are kept.
