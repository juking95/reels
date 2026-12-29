#!/bin/sh
# 사용: ./render.sh ep01.html --stills 1,2,3   또는  ./render.sh ep01.html work/raw.mp4
export VW=1920 VH=1080; cd "$(dirname "$0")"; mkdir -p work; PYTHONPATH=../studio python3 lrender.py "$@"
