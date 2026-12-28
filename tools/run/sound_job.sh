#!/bin/bash
# sound_job.sh <built folder> [minutes]: does a real sound device keep up with the game? In silence: volume 0 in the built folder's
# settings.toml, proved first on the test device (the host line shows nothing audible), then a soak through the real device.
# It measures sound: start it alone (the shared alone.sh), on a computer with a sound output.
cd "$(dirname "$0")/../.."; B="$1"; T="$B/settings.toml"; [ -e "$T" ] && cp "$T" "$T.keep"
trap 'rm -f "$T"; [ -e "$T.keep" ] && mv "$T.keep" "$T"' EXIT; printf '[audio]\nvolume = 0\n' > "$T"
mkdir -p logs; echo "== test device, volume 0"; tools/run/run.sh "$B" tools/run/route_first_fight.py > logs/sound-silent.txt 2>&1; grep "sound host line" logs/sound-silent.txt
grep -q "film sound host line: .*audible 0, gaps" logs/sound-silent.txt || { echo "the sound is not silent, or nothing was measured: stop"; exit 1; }
rm -rf "$B/cache"; echo "compile cache emptied: a first play (rule C70)"
echo "== real device, volume 0"; REAL_SOUND=1 tools/run/run.sh "$B" tools/run/soak.py "${2:-5}" > logs/sound-real.txt 2>&1; R=$?
grep -E "SOAK|FAILED|sound:" logs/sound-real.txt | cut -c1-220; grep -i "audio" logs/game.log | grep -v "overflow\|audiodiag" | head -5; exit $R
