#!/bin/sh
# usage: mix.sh in.mp4 voice.wav out.mp4
ffmpeg -nostdin -v error -y -i "$1" -i "$2" -filter_complex "[1:a]aresample=48000,pan=stereo|c0=c0|c1=c0,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,asplit=2[v][sc];[0:a][sc]sidechaincompress=threshold=0.025:ratio=5:attack=15:release=450:knee=3[duck];[duck][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.93:level=disabled[out]" -map 0:v -map "[out]" -c:v copy -c:a aac -b:a 128k -movflags +faststart "$3" < /dev/null
