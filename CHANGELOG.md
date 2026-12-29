# Changelog

Newest first. Versions follow `0.MINOR.PATCH`: MINOR for something new for the player, PATCH for corrections only.

## 0.3.0 - 2026-12-29

- Widescreen 16:9, a switch in the launcher's Mods page: fights fill the whole screen, with more of the arena at both sides
  and nothing stretched. Menus, the fighter choice, the versus screen and the films keep their 4:3 picture, and the bars at
  the top of a fight stay where they were.
- Tekken Force keeps its 4:3 picture: wider, its street showed wrong pieces at the sides.
- The game is built a little differently for this (the arenas' left and right tests are widened by the engine): unpack it
  over your older folder and let it rebuild.
- At the end of a round, two pictures came very late: the game's list of shapes loops on itself there and the engine drew
  it over and over, about 260,000 shapes a picture. It now stops drawing after 64 turns, with the same picture. In 4:3 the
  two pictures were 60 to 85 ms late, in 16:9 about 110 ms, enough for a short gap in the sound.
- The console's dithering is now drawn fine by default: on the arenas, the coarse checkerboard of 0.2 is gone. The
  launcher's "Dithering" setting gives it back ("On").

## 0.2.1 - 2026-12-28

- With HD textures on, the short sound gaps of 0.2.0 are corrected: the engine fills flat shapes a row at a time on the
  processor and no longer reserves memory at each one (Mac mini M4, arcade fights at 4x: 30 minutes without a gap, where
  0.2.0 had 4).
- A disc of another pressing with the same game program is accepted and built ahead of time (new in the engine; not tried
  with such a disc).

## 0.2.0 - 2026-12-28

- HD textures made on your computer from your own disc: the switch "HD Textures (from your disc)" in the launcher's Mods page.
  Films stay original.
- With HD textures on, the engine no longer looks through every texture it follows at each drawing (MacBook Pro M1, a practice
  fight at 4x: 44.87 pictures a second with sound gaps before, 49.99 and none after).
- With HD textures on, a very short gap in the sound can happen when many shapes are drawn at once (arcade fights at 4x on a
  Mac mini M4: 4 in 30 minutes, 5 in another 25 minutes; without HD textures, none in 10 minutes).
- A new version unpacked over an older folder now asks to rebuild, instead of starting the old game, and compiles everything again; saves, settings and mods stay (tried from 0.1.0 on a Mac mini).
- A game folder that was moved or copied sets itself up again, and keeps your saves (new in the engine; not tried with this game).
- The setup can download its tools with a Python from python.org that has no certificates installed (new in the engine; not tried with this game).

## 0.1.0 - 2026-12-27

First public version.

- Tekken 3 (Europe, Australia, SCES-01237) built on your computer from your own disc, for macOS, Windows and Linux.
- The console's own speed: 49.99 pictures a second in the menus and fights (the PAL interlaced rate, new in the engine for
  this game), 49.75 in the opening film.
- Arcade, VS, team battle, time attack, survival, Tekken Force, practice and option modes.
- The memory card works; the free OpenBIOS is built in.
- Drawn at internal resolution 4x by default.
- Nothing is recorded while you play.

## 0.0.1 - not released

- Project folder and settings. Nothing was built or played.
