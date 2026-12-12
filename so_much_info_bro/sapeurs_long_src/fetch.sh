#!/bin/bash
# usage: fetch.sh repo_path local_path [tries]
for i in $(seq 1 ${3:-40}); do curl -s -f -o "$2" "https://raw.githubusercontent.com/brotoldme/youtube-videos/main/$1" && [ -s "$2" ] && { echo OK $2; exit 0; }; rm -f "$2"; sleep 6; done; echo MISSING $1
