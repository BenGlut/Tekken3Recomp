Tekken 3 for the PlayStation (Europe (PAL), SCES-01237), running as a native program.

New in 0.2.0:

- HD textures, made on your computer from your own disc. In the launcher, open the Mods page, switch on "HD Textures
  (from your disc)", then press PLAY. It took about 3 minutes on a Mac mini M4 and 430 MB of disk; the first time you need
  an internet connection (the Real-ESRGAN program is downloaded) and a graphics card with Metal or Vulkan. The films stay
  as they are.
- With HD textures on, the game no longer looks through every texture it follows at each drawing. It used up to 1.3 GB of
  memory in a session of arcade fights (about 260 MB without them).
- With HD textures on, a very short gap in the sound can happen when many shapes are drawn at once: 5 in 25 minutes on a
  Mac mini M4. Without HD: none in 10 minutes.
- Unpack it over your 0.1.0 folder: it asks to rebuild; saves, settings and mods stay.
- A disc of another pressing with the same game program is accepted (new in the engine; not tried with such a disc).

As before: you build it from your own disc image (.cue and 3 .bin files), no game data is included; no BIOS file to find
(the free OpenBIOS is built in); the console's own speed, about 50 pictures a second, at internal resolution 4x by default.

Tested by a script on macOS (Apple Silicon).

Not tested: a real controller, a person playing, Theatre, Tekken Ball, playing the unlocked fighters, Windows and Linux in
play, HD textures on Windows and Linux. Arcade was played to its ending only by a script that wins by writing the health
bars into the game's memory.
