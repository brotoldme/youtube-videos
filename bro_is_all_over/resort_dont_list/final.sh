#!/bin/bash
# usage: final.sh tag out.mp4
tag=$1;out=$2
I=$(ffmpeg -hide_banner -nostats -i araw_$tag.wav -af ebur128=peak=true -f null - 2>&1 | grep -A3 "Integrated loudness" | grep "I:" | awk '{print $2}')
g=$(python3 -c "print(round(-14-($I),2))")
echo "measured $I gain $g"
for it in 1 2 3; do
 ffmpeg -loglevel error -y -i v_$tag.mp4 -i araw_$tag.wav -filter_complex "[1:a]volume=${g}dB,alimiter=limit=0.79:attack=5:release=60:level=disabled,apad=pad_dur=1[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest $out
 r=$(ffmpeg -hide_banner -nostats -i $out -af ebur128=peak=true -f null - 2>&1 | tail -12)
 J=$(echo "$r" | grep "I:" | awk '{print $2}');TP=$(echo "$r" | grep "Peak:" | awk '{print $2}')
 echo "iter $it I=$J TP=$TP"
 d=$(python3 -c "print(round(-14-($J),2))")
 ok=$(python3 -c "print(1 if abs($d)<=0.25 else 0)")
 [ "$ok" = 1 ] && break
 g=$(python3 -c "print(round($g+$d,2))")
done
