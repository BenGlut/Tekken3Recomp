# Tekken 3 (Europe (PAL)): notes

"Read" means read in the code or on the disc; "Run" means seen in the running game (Mac mini M4, hidden window, 2026-12-27).

Helped by (read, nothing copied): SomeoneIsWorking/tekken3-decomp, psxports/Tekken3-xport and xan1242/Tek3Ex (MIT, US and JP
versions): archive table, overlay slots, LZ code. ai-tdd-labs/tekken3-psxrecomp-macos (notes of a first start). Addresses above are
the European ones, checked on our disc.

## Run (Mac mini, hidden window, the disc as it is)

- Seen: opening film, title menu, fighter choice, VS screen, fights, "Continue", option menu, memory card page.
- Screen state (0x800AE1CC): 3 film and title, 4 menu, 9 fighter choice, 11 VS screen, 8 fight, 5 option menu.
- START opens the menu and chooses there; CROSS does nothing on the title.
- Picture: film 256x240 24 bits; menu, fighter choice and fight 368x480 interlaced. No combing in the pictures taken.
- Speed, engine f33b5dde (PAL interlaced field of 312.5 lines), the kit set up from the disc: fight 3,515 VBlanks in
  70.3 s = 49.99 a second; opening film 1,514 in 30.4 s = 49.75. A console's rates are 49.99 interlaced and 49.75 progressive.
  With 64014b5e, without the interlaced rate, the fight ran at 49.75, 0.5 % slow.
- Sound, dummy driver: 0 gaps in both windows; the device takes less than real time and drops the rest.
- **The kit a player gets** is built without the engine's diagnostic recorders (CMakeLists.txt). The figures below are of the macOS zip
  of the "Setup kit" run 52079150970 (commit ad162b2; its Windows smoke test is run 52080986360), set up from the disc as a player does: 117 s on the Mac mini, folder 1.4 GB,
  `build-release` 282 MB. A new player gets internal resolution 4x (the framework's default; `PLAYER_VIDEO=1` in `run.sh`).
- 30 minutes of arcade at 4x (that kit, Mac mini, `soak.py`, random moves): 17 fights, 49.98 to 50.00 pictures a second each minute,
  0 sound gaps, 0 unknown dispatches, 436,036 instructions interpreted, memory 231 to 242 MB. The same run with the recorders on
  (kit before): same speed, memory 646 to 762 MB. A kit without recorders keeps no CD history: GetlocP is counted on the routes above
  (none). The silent test device takes less than real time and drops the rest, with or without recorders.
- Real sound device at 4x (MacBook Pro, Apple M1, that program, `sound_job.sh` then `soak.py`, volume 0, 5 minutes of arcade): 0 gaps,
  0 samples dropped, 49.98 to 49.99 pictures a second, memory 189 to 218 MB.
- Each of the ten arenas of the starting fighters (`stages.py`: practice against each of the ten fighters, a save state at the start, 15 s of
  random moves; MacBook Pro M1, real device, 4x): 49.99 to 50.01 pictures a second, 0 gaps, 0 samples dropped, on all ten.
- A 30 s fight of the film at 4x (Mac mini, kit with the recorders): 1,500 VBlanks in 30.0 s = 49.99.
- Pictures and film (`IR=4x`, `screenshot_hires`): 1472x1920, scaled to 4:3. No combing seen on moving limbs: each picture is
  one whole drawn frame. The film's fight replayed from its save state ends on the same picture byte for byte, and its sound
  is the same as the first take's, byte for byte.
- Level of the music (`tools/run/music.py`, `music_check.py`, 6 s of an arcade fight): the music streamed from TEKKEN3.XAS,
  decoded again by a second decoder, against what the game received: likeness 1.0000, gain 0.7422. The game sets the CD
  drive's own volume to 95 of 128 in the fight, which is that gain exactly (read in a saved state). The chip's output is within
  0.01 dB of voices + music at the game's volumes. Not compared with a recording of a console.
- Memory card (f33b5dde; done again with the kit above): ROUND TIME moved to 50 s, MEMORY CARD SAVE answered "SAVE OK!", the card holds
  BESCES-01237TEKKEN-3; after a new start the value was still 50 s before any press (the game loads its file by itself), and
  MEMORY CARD LOAD answered "LOAD OK!".
- A new picture every VBlank in a fight (the display is set once a VBlank): the game already draws 50 pictures a second.
- Button to picture, option menu: 3 VBlanks in 8 tries out of 8 (60 ms at 50 a second); the host adds 0.3 ms from reading
  the pad to the swap (median of 600 pictures). Not measured in a fight, nor with a real screen or pad.
- Unknown dispatches 0; 12 to 348 instructions interpreted in a run, under 0.001 %, with the ten code members translated.
- CD: no command 0x11 (GetlocP) on the routes so far (film, menu, fighter choice, fight, options).
- Option menu: game option, button configuration, records, display adjust, memory card, exit. Game option: difficulty, fight
  count, round time, character change at continue, guard damage, select cursor hold, quick select, BGM, speaker out. No
  language line: the game is in English only.
- Title menu, from arcade downwards: arcade, VS (skipped while only one pad is plugged in), team battle, time attack,
  survival, Tekken Force, practice, option. Theatre and Tekken Ball are not there on a fresh card.
- A fight reached (screen 8) in arcade, time attack, survival, Tekken Force and practice; team battle stops on screen 10 (team
  choice) until the team is full. VS and team battle reach a fight with two pads. 0 unknown dispatches and no GetlocP in any.

## Disc

- 3 tracks, 2 of them CD audio.
- Track 1: 632,530,416 bytes, MD5 f50622c42b3a579a16d140e587456c1c, SHA-1 d5ed4d66cd09fd2be5e67f8de33372d36137496f, CRC-32 7eb2ae00.
- Serial SCES-01237, volume TEKKEN3. Program SCES_012.37: load 0x80010000, entry 0x80079C58, size 0x126800.

## Code (read on the disc, PAL; how to find each again is in tools/)

- Program: BSS 0x8009B970 to 0x800B0510 (crt0 at 0x80079C58), game main 0x80028BA0. Screen state: s16 at 0x800AE1CC, 20 values
  (switch at 0x80028C64).
- TEKKEN3.BNS has no header: 303 {sector, size} pairs at 0x80024400, contiguous, ending exactly at the file's end.
- Ten members are code: match modes 5 to 8 at 0x800B0510, members 0, 9, 10, 11, 301, 302 at 0x800B8E78 (loader, 0x80052B6C to
  0x80052BAC). `tools/make_overlay_recipe.py` writes `aot/overlays.json`; `overlay_region_floor` in `game.toml` is 0x000B0510.
- Video region: the program never reads the BIOS region byte (0xBFC7FF52).
- Two pads.

## Pictures on the disc (HD textures)

Read by `tools/assets/tekken3_disc.py`; counted on the whole disc:

- TEKKEN3.BNS (303 parts) and the program: 6,387 different pictures (5,941 of 16 colours, 446 of 256 colours) and 4,985
  palettes, in 106 of the parts and in the program. 40 pictures come without a palette.
- By place: arenas (parts 34 to 70) 4,226, menus and code parts 1,231, fighters (parts 71 to 294) 830, portraits 98.
- Three ways they lie there: as they are (or as parts of a list), packed with the game's own LZ code, and packed streams
  that start anywhere inside a part that holds code (title backgrounds, menus, the versus portraits).
- Two portraits masks of the fighter choice state a wrong size in their header; the game never reads it.
- TEKKEN3.XAS: 22 MDEC films and the streamed music. TEKKEN3.DA and .DMY lie outside the data track (audio).
- Large pictures that the game cuts in pieces (title 3 x 2) are joined before they are made larger, so that no seam shows.

What stays original: the films, and what the game draws without a texture.

Of the 6,387 pictures, 6,347 get both passes and 40, which come without a palette, the first only. A palette that the game
computes (text, menus, fades) is served by the first-pass picture that follows every palette (`*-index.png`).

A big portrait (8 bits, 126x252) is drawn in four strips of 64 lines, each with its own 64 of the 256 colours, strips 0 and 3
see-through: the pack holds one file for each strip and each way (`replacements/texupload-...`), cut from the finished
picture.

## HD textures: run (2026-12-28)

- Counted in the running game (`hd_coverage.py`, draws with an HD picture out of all textured draws; engine 54d44ba7, Mac
  mini M4, 4x): 99.8 to 100 % in the intro, menus, versus screen, a fight, the options and each of the ten arenas. With the
  palette-following pictures removed, the share with colours of its own: fights and arenas 88 to 94 %, fighter choice 85 %,
  intro 39 %, title menu 32 %, options 1 %.
- Menu texts (`texts.py`: option pages, records, memory card messages, pause menu) read the same with and without the pack.
- macOS kit of commit 804b069: set up over a 0.1.0 folder (message, rebuild, save state of 0.1.0 loads, cards, settings and
  pack unchanged); as a new player, the switch then PLAY in the launcher (Mac mini M6): the pack was made and the game
  answered 174 s after PLAY, 12,849 pictures and the portrait strips.
- Cost on a MacBook Pro M1 (`fight_speed.py 60`, a practice fight, 4x, real sound device, 2026-12-28, other programs
  running). Engine a10dd7b4: 44.87 pictures a second, 29 gaps, main thread 93 % (without HD 49.99, 0, 37 %). A `sample`
  showed `hashed_texture_pack_invalidate` looking through every tracked texture at each drawing. Engine 4b01f6d9 (a bitmap
  of the VRAM cells that hold something tracked): 49.56, 3, 77 %; measured again with nothing else in the job queue
  (`alone.sh`): 49.99, 0 gaps, 75 % (without HD 49.98, 0, 36 %). Six pictures at fixed frames from power-on, HD on, 4x, are
  the same byte for byte with the old and the new `hashed_texture_pack.cpp` (Mac mini M4).
- 0.2.0 by the player's path (BB8, Mac mini M4, 2026-12-28): public 0.1.0 set up, the 0.2.0 kit unzipped over it, the root
  program asks to rebuild, everything compiled again (only the bundled toolchain's Python object is older than the rebuild),
  old save state, memory cards and settings kept, HD switched on in the launcher, PLAY. Then `sound_job.sh` with
  `PLAYER_VIDEO=1` (4x, real device, volume 0, compile cache emptied), 30 minutes: 16 arcade fights, 49.78 to 50.06 pictures
  a second each minute, 4 sound gaps (a 5-minute run before had 2), memory 983 to 1,272 MB. An earlier run with 37 gaps at
  19 to 28 pictures a second came from a test that updated the folder without the root program, which left a mix of 0.1.0 and
  0.2.0 objects: not what a player gets.
- **Known limit, the gaps with HD** (same folder): at each gap the game shows two pictures 100 to 150 ms late, and macOS's log
  shows nothing from the machine (`stalls.py`). A 25-minute run with a temporary watchdog that wrote the main thread's stack
  when no picture had come for 45 ms: 31 such moments, 6 over 100 ms, 5 gaps; 97 of the 120 stacks are in flat triangles.
  With HD on every shape is also drawn on the CPU at native size (`s_hd_native_authority`, so that the replacement picture is
  never read back as video memory) and clears the HD tracker (`hd_invalidate_draw`). Which moment of the game draws so many
  is not identified. Without HD (same folder, switch off, program built again without the watchdog): 10 minutes, 6 fights,
  49.98 to 49.99 each minute, 0 sound gaps, memory 252 to 262 MB.
- **The correction (0.2.1)**, engine branch `hd-native-burst`: `raster_flat_triangle` and `raster_flat_rect` clip and mark a
  row dirty once instead of once per pixel (same pixels, `tests/test_sw_flat_fill.c`), and `hd_texture_pack_invalidate`
  uses fixed lists instead of two vectors. Same folder, watchdog and 25-minute run with the two files replaced (BB8, HD on):
  49.98 to 49.99 each minute, 0 sound gaps, 29 late moments over 45 ms, the longest 83 ms (before: 31, 6 over 100 ms, 5 gaps).
  Flat triangles are still where most late stacks are. The moment that drew
  so many was found in 0.3.0: the looped list below.
- **0.2.1 kit, by the player's path** (BB8, 2026-12-28; macOS kit of `a4090de5` made with `mac_kit.sh`, GitHub being out of
  Mac runners): public 0.2.0 set up, HD switched on and PLAY in the launcher, the 0.2.1 kit unzipped over it, the program asks
  to rebuild, 1 of 831 objects older than the rebuild (the toolchain's Python), old save state loads, cards, settings and the
  player's pack unchanged, HD still on, PLAY with the pack. Then 30 minutes (`sound_job.sh`, 4x, real device, volume 0, HD
  on): 17 arcade fights, 49.98 to 49.99 each minute, 0 sound gaps, memory 938 to 1,251 MB. The disc of the other pressing
  was not tried (none here).

## Widescreen 16:9 (2026-12-29)

- The mod `tekken-3.widescreen` only asks the engine for 16:9 (`mods/plugins/tekken3_widescreen.c`). What it needs sits in
  `game.toml`: `[widescreen] gte_game_mode` (without it nothing widens) and the lists of `[widescreen.cull]`. All of it is
  the identity at 4:3 (margin 0). OpenGL only. The fight's frame is 368x480, so the margin is about 61 pixels a side.
- The game leaves out whatever is off its own 368 pixels. Found from who writes the pieces of a fight's picture (a build with
  the debug rings, `wtrace` over the packets): the floors (`0x80049280`, `0x80049D00`: `sltiu SX,368`, unsigned, any corner),
  and the walls and far pictures (`0x8006CC80`, `0x8006CDD4`, `0x8006CF00`: a `bgez` chain on the left, `addi -368` then
  `bltz` on the right), with a box test at `0x8006E460`/`0x8006E464`. `auto_screen_x` finds none of them: it looks for a
  width of 320 paired with a height, so every address is listed.
- Tekken Force stays 4:3: its street is a 2D picture streamed into video memory only as wide as the game's screen, and the
  side margins showed other textures there. The mod closes the engine's side shutters while the mode word `0x80097F08` is 5
  (0 arcade, 3 time attack, 4 survival, 6 practice), found by comparing the RAM of a fight in each mode.
- To see a wide picture from a script: `screenshot_wide_hires` (`screenshot_hires` gives the 4:3 part only).

## The looped drawing list at the end of a round (0.3.0)

- At the end of a round, between the replay and the winner's pose, the list the game sends to the GPU links back to one of its
  own entries (64 or 128 black quads in the loop), for two pictures in a row. The engine walked it to its limit of 262,144
  entries and drew every turn: 60 to 85 ms a picture in 4:3 with HD textures, about 110 ms in 16:9 (the engine does more for
  each shape there). Mac mini M4, arcade at 4x, 16:9 and HD, 20 minutes alone: 11 sound gaps; the same in 4:3: none. Why the
  game's list loops is not known.
- Engine branch `looped-list-redraws` (on `dma.c`): the walk stops at the first entry seen again, charges the game the time
  and leaves the registers of the whole walk, and draws 64 turns (no blending mode changes a pixel after 31). From the same
  save state with the same buttons, 13 pictures around the loop are the same byte for byte with and without it.
- With it, 20 minutes alone (Mac mini M4, arcade at 4x, 16:9 and HD): no sound gap, 12 fights, 49.98 to 49.99 VBlanks a
  second, no unknown dispatch. Of the pictures taken each minute, 15 of 20 show a fight under way (the others: 2 versus
  screens, 2 replays, 1 "continue").

## Dithering (0.3.0)

`[video] dithering = "fine"`. Compared at 4x on the title menu, the mode list and a fight: the two menus are the same in the
three modes; on the arena, "on" (the console's own grid) draws a checkerboard of 4x4 blocks all over the sky and floor,
"fine" leaves a faint pattern at the internal resolution, "off" none. "fine" is what the launcher's "Best" preset sets. A
folder where the player saved the launcher's settings may keep "on" (not tried).

The 16:9 switch was also tried by a click in the launcher (`LNG_SCRIPT` on a Mac mini M4: Mods page, the box, PLAY): the
launcher wrote the mod as on, and the arcade fight filled a 960x540 picture with the bars where they were, no unknown
dispatch.

## Commands

Heavy jobs go one at a time through `tools/heavy_lock.sh`. Debug port 4384. The disc is read from `ISO/`, which git ignores.
Start one only if the one before ended with 0.

```bash
tools/heavy_lock.sh tekken3-gen tools/run/generate.sh
tools/heavy_lock.sh tekken3-build tools/run/build.sh
tools/heavy_lock.sh tekken3-route tools/run/run.sh build-release tools/run/route_first_fight.py
tools/heavy_lock.sh tekken3-route tools/run/run.sh build-release tools/run/route_options.py
```

The other scripts in `tools/run/` take the same form: `route_mode.py`, `route_card.py`, `route_save.py`, `route_measure.py`,
`soak.py <minutes>`, `film.py <folder>` (with `PSX_X_DEBUG_PAUSE=1`). `tools/run/kit.sh` makes the macOS kit here
(`compile`, `pack <folder>`, `setup <disc.cue>`), and `tools/run/sound_job.sh <built folder>` measures sound on a real device at
volume 0.
