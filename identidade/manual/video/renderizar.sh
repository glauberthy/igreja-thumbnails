#!/usr/bin/env bash
# Renderiza a vinheta em MP4: um print do Chrome headless por quadro (30 quadros/s, 5 s) e o ffmpeg junta.
# Uso: video/renderizar.sh   (gera video/vinheta-16x9.mp4 e video/vinheta-9x16.mp4)
set -euo pipefail
cd "$(dirname "$0")"
FPS=30; DUR=5; N=$((FPS*DUR))
for fmt in h v; do
  if [ $fmt = h ]; then W=1920; H=1080; NOME=16x9; else W=1080; H=1920; NOME=9x16; fi
  Q=$(mktemp -d)
  seq 0 $((N-1)) | xargs -P 8 -I{} sh -c 't=$(python3 -c "print({}/'$FPS')"); google-chrome --headless=new --hide-scrollbars --virtual-time-budget=2000 --window-size='$W','$H' --screenshot='$Q'/q$(printf %04d {}).png "file://'$PWD'/vinheta.html?t=$t&f='$fmt'" >/dev/null 2>&1'
  ffmpeg -y -loglevel error -framerate $FPS -i "$Q/q%04d.png" -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart vinheta-$NOME.mp4
  echo "vinheta-$NOME.mp4: $(ls "$Q" | wc -l) quadros"
  rm -rf "$Q"
done
