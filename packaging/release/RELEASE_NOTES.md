Tekken 3 for the PlayStation (Europe (PAL), SCES-01237), running as a native program.

New in 0.2.1:

- With HD textures on, the short gaps in the sound of 0.2.0 are corrected: 30 minutes of arcade fights without one on a
  Mac mini M4, where 0.2.0 had 4.
- A disc of another pressing with the same game program is accepted (new in the engine; not tried with such a disc).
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
