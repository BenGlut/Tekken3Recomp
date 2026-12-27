# Tekken 3 (Europe (PAL)): notes

"Read" means read in the code or on the disc; nothing here was seen in a running game yet, unless it says so.

## Disc

- 3 tracks, 2 of them CD audio.
- Track 1: 632,530,416 bytes, MD5 f50622c42b3a579a16d140e587456c1c, SHA-1 d5ed4d66cd09fd2be5e67f8de33372d36137496f, CRC-32 7eb2ae00.
- Serial SCES-01237, volume TEKKEN3. Program SCES_012.37: load 0x80010000, entry 0x80079C58, size 0x126800.

## Code

To be studied: other code files (`tools/study/scan_code.py`), overlays and their load addresses, frame step, pads.

- Overlays known ahead go in `aot/overlays.json` (psxrecomp docs/AOT_SHARDING.md); the build takes it when it is there.
- When one loads below 0x80136800, the end of the program, `[runtime] overlay_region_floor` in `game.toml` has to be lowered to its address.

## Commands

Heavy jobs go one at a time through `tools/heavy_lock.sh`. Debug port 4384. The disc is read from `ISO/`, which git ignores.
Start one only if the one before ended with 0.

```bash
tools/heavy_lock.sh tekken3-gen tools/run/generate.sh
tools/heavy_lock.sh tekken3-build tools/run/build.sh
tools/heavy_lock.sh tekken3-first tools/run/run.sh build-release tools/run/first_run.py
```
