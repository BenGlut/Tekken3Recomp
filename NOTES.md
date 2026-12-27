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
- Sound, real device (MacBook Pro, Apple M1; the kit's program, `tools/run/sound_job.sh`, volume 0, 5 minutes of arcade fights): the device took
  300 s of sound in the 300 s, 0 gaps, 0 samples dropped, 49.98 to 49.99 pictures a second, memory 669 MB at most.
- Kit set up as a player on the Mac mini (generate, then rebuild): 2 min 14 s; the folder is 1.4 GB, `build-release` 286 MB.
- 30 minutes from the kit (Mac mini, `soak.py`, random moves): 17 arcade fights, up to stage 4; 49.96 to 49.99 pictures a
  second each minute, 0 sound gaps, 0 unknown dispatches, no GetlocP; 6,516 instructions interpreted of 44 billion. Memory went
  from 650 to 766 MB, more slowly at the end (15 MB in the last five minutes).
- Internal resolution: a new player gets 4x (the framework's default; `PLAYER_VIDEO=1` in `run.sh`). The routes and the first
  30 minutes above ran at the console's resolution.
- At 4x (kit, Mac mini): 30 minutes of arcade, 16 fights, up to stage 4, 49.97 to 49.99 pictures a second each minute, 0 sound
  gaps, 0 unknown dispatches, no GetlocP, memory 646 to 762 MB. A 30 s fight of the film: 1,500 VBlanks in 30.0 s = 49.99, 660 MB.
- Real sound device at 4x (MacBook Pro, Apple M1, volume 0, 5 minutes of arcade): 0 gaps, 0 samples dropped, about 60 s of sound
  taken each minute, 49.98 to 49.99 pictures a second, memory 688 MB at most.
- Pictures and film (`IR=4x`, `screenshot_hires`): 1472x1920, scaled to 4:3. No combing seen on moving limbs: each picture is
  one whole drawn frame. The film's fight replayed from its save state ends on the same picture byte for byte, and its sound
  is the same as the first take's, byte for byte.
- Level of the music (`tools/run/music.py`, `music_check.py`, 6 s of an arcade fight): the music streamed from TEKKEN3.XAS,
  decoded again by a second decoder, against what the game received: likeness 1.0000, gain 0.7422. The game sets the CD
  drive's own volume to 95 of 128 in the fight, which is that gain exactly (read in a saved state). The chip's output is within
  0.01 dB of voices + music at the game's volumes. Not compared with a recording of a console.
- Memory card (f33b5dde): ROUND TIME moved to 50 s, MEMORY CARD SAVE answered "SAVE OK!", the card holds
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

## Pictures on the disc (first inventory, for HD)

1. TEKKEN3.BNS is where nearly all of them are: 8,660 raw TIM headers.
2. Fighters (members 71 to 294, four per costume slot, 27 MB): 2,757 raw TIM, plus models.
3. Arenas (members 34 to 55): 4,648 raw TIM.
4. Portraits (members 12 to 33): 104 TIM packed with the game's own LZ code; none raw.
5. Members 1 to 3 (2 MB, no code): 944 raw TIM, content not identified.
6. Code members (menus, title, modes): 311 raw TIM; fonts and title art are probably there, not identified.
7. The program itself: 1 TIM header.
8. TEKKEN3.XAS: 22 MDEC films (21 at 256 wide, 1 at 320x240) and the streamed music.
9. Not looked at yet: pictures without a TIM header, and packed streams inside other members.
10. Only the engine's counter in the running game will say what is drawn without HD.

HD textures are not part of 0.1.0. They are planned for 0.2.0, with the tool shared with the other ports; this game then needs
only its own reader for this disc.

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
