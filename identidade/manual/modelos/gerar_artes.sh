#!/usr/bin/env bash
# Gera as artes de exemplo em PNG a partir de modelos/arte.html.
# Horários tirados do site atual (card "Atividades" e seção de transmissões), em 02/12/2026.
set -euo pipefail; cd "$(dirname "$0")"
gera(){ # nome formato cat titulo dia hora extra
  local H=1350; [ "$2" = story ] && H=1920
  local url="file://$PWD/arte.html?f=$2&cat=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$3")&titulo=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$4")&dia=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$5")&hora=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$6")&extra=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$7")"
  google-chrome --headless=new --hide-scrollbars --virtual-time-budget=3000 --window-size=1080,$H --screenshot="$1.png" "$url" >/dev/null 2>&1
  echo "$1.png"
}
gera culto-celebracao post  "CULTO"   "Culto de Celebração" "Domingo"       "10h · 18h" "Transmissão ao vivo no YouTube"
gera culto-oracao     post  "AO VIVO" "Culto de Oração"     "Quarta-feira"  "19h"       "Também no YouTube: youtube.com/@pibipsep"
gera ebd              post  "EBD"     "Escola Bíblica Dominical" "Domingo"  "9h"        "Classes para todas as idades"
gera culto-celebracao-story story "CULTO" "Culto de Celebração" "Domingo"   "10h · 18h" "Transmissão ao vivo no YouTube"
