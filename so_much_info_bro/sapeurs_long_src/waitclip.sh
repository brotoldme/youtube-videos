#!/bin/bash
# usage: waitclip.sh NN
cd /home/claude/work/sapeurs
for i in $(seq 1 40); do curl -s -f -o omni/s$1.mp4 https://raw.githubusercontent.com/brotoldme/youtube-videos/main/so_much_info_bro/_tests/omni_sapeurs_s$1.mp4 && [ -s omni/s$1.mp4 ] && { ffprobe -v error -show_entries format=duration -of csv=p=0 omni/s$1.mp4; exit 0; }; rm -f omni/s$1.mp4; sleep 6; done; echo MISSING
