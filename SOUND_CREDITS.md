# Sound credits

The gun, reload and blade sounds are built from real recordings, all dedicated to the public domain (CC0 1.0). Credit is not required, but it is deserved:

| Recordings | Authors | Where they come from |
|---|---|---|
| The Free Firearm Sound Library: shots, magazines, bolts, slides, pumps, levers, cylinders, dry fires | Ben Jaszczak, Brian Nelson, Kevin Heras, Matthew Nanney (Still North Media) | [mirror on GitHub](https://github.com/buddingmonkey/FreeFirearmsSFXLibrary), [OpenGameArt page](https://opengameart.org/content/the-free-firearm-sound-library) |
| Medieval Sound Effects: swings, draws, blade strikes | Ben Jaszczak, Brian Nelson (Still North Media) | [sidekick-sounds on GitHub](https://github.com/blkpanfa/sidekick-sounds) |

The takes in use are in `generator/registrazioni/`. `generator/registra.py` lists the original file and position of each one, `generator/suoni.py` layers and masters them. The railgun and the crossbow mix recordings with synthesised sounds; the flamethrower, medical items, hit markers, range target, detonator, brass cases, chainsaw, spray can and flesh hits are synthesised by the same script; grenade bounces, hiss, fire and pages are synthesised too, and explosions mix slowed-down gunshots with synthesised rumble and debris.
