Tekken 3 for the PlayStation (Europe (PAL), SCES-01237), running as a native program.

New in 0.3.0:

- Optional 16:9: in the launcher, open the Mods page, switch on "Widescreen 16:9", then press PLAY. Fights show more of the
  arena on each side, nothing is stretched. Menus, the fighter choice, the versus screen and the films stay 4:3, and the bars
  at the top of a fight stay where they were. Tekken Force stays 4:3. OpenGL (the default).
- The two very late pictures at the end of a round are gone (in 16:9 they were heard as a short gap in the sound).
- Unpack it over your older folder: it asks to rebuild; saves, settings and mods stay.

HD textures (since 0.2.0): in the launcher, open the Mods page, switch on "HD Textures (from your disc)", then press PLAY.
It took about 3 minutes on a Mac mini M4 and 430 MB of disk; the first time you need an internet connection (the
Real-ESRGAN program is downloaded) and a graphics card with Metal or Vulkan. With them on, the game used up to 1.3 GB of
memory in a session of arcade fights (about 260 MB without them). The films stay as they are.

As before: you build it from your own disc image (.cue and 3 .bin files), no game data is included; no BIOS file to find
(the free OpenBIOS is built in); the console's own speed, about 50 pictures a second, at internal resolution 4x by default.

Tested by a script on macOS (Apple Silicon).

Not tested: a real controller, a person playing, Theatre, Tekken Ball, playing the unlocked fighters, Windows and Linux in
play, HD textures on Windows and Linux. Arcade was played to its ending only by a script that wins by writing the health
bars into the game's memory.
