Tekken 3 for the PlayStation (Europe (PAL), SCES-01237), running as a native program.

New in 0.3.0:

- Optional 16:9: in the launcher, open the Mods page, switch on "Widescreen 16:9", then press PLAY. Fights show more of the
  arena on each side, nothing is stretched. Menus, the fighter choice, the versus screen and the films stay 4:3, and the bars
  at the top of a fight stay where they were. Tekken Force stays 4:3. OpenGL (the default).
- The two very late pictures at the end of a round are gone (in 16:9 they were heard as a short gap in the sound).
- The coarse checkerboard (the console's dithering) on the arenas is now drawn fine. If your folder keeps the old look, set
  "Dithering" to "Fine" in the launcher's settings.
- Unpack it over your older folder: it asks to rebuild; saves, settings and mods stay.

HD textures (since 0.2.0): in the launcher, open the Mods page, switch on "HD Textures (from your disc)", then press PLAY.
About 3 minutes on a Mac mini M4 and 430 MB of disk; the first time it needs an internet connection (for Real-ESRGAN) and a
graphics card with Metal or Vulkan. With them on, arcade fights used up to 1.3 GB of memory (about 260 MB without). Films
stay as they are.

As before: you build it from your own disc image (.cue and 3 .bin files), no game data included, no BIOS file needed; the
console's speed, about 50 pictures a second, internal resolution 4x by default.

Tested by a script on macOS (Apple Silicon): on a Mac mini M4, 20 minutes of arcade fights with 16:9 and HD textures on,
no sound gap.

Not tested: a real controller, a person playing, Theatre, Tekken Ball, playing the unlocked fighters, two players or an
ending in 16:9, this version in play on Windows and Linux, HD textures there. Arcade was played to its ending only by a
script that wins by writing the health bars into the game's memory.
