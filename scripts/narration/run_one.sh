#!/bin/sh
V=/home/user/geog-370-geographic-information-science/videos
mkdir -p /tmp/nar/out
n=$1
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V/V370-$n.mp4)
python3 /tmp/nar/narrate.py V370-$n $d 2>/dev/null && /tmp/nar/mix.sh $V/V370-$n.mp4 /tmp/nar/voice$n.wav /tmp/nar/out/V370-$n.mp4
