#!/bin/bash
# pruefe_layout.sh DATEI.tex  -- baut ein lern-cheatsheet-Hilfsblatt und meldet:
#   Seitenzahl, Overfull-Boxen, Kastenhöhen (BXH) und wie viel Platz unten in jeder Spalte frei ist.
# Braucht \Spaltenende vor jedem \columnbreak (bzw. \Spalte) und blatt-Umgebungen.
# Unterer Rand in pt über RAND_PT (Standard 8.5 = 3 mm), Spaltenzahl über SPALTEN (Standard 3).
# Ohne \\Spalte fließen die Spalten; dann wird nur die letzte Spalte jeder Seite gemeldet.
set -e
F=${1:?Aufruf: pruefe_layout.sh DATEI.tex}
cd "$(dirname "$F")"; B=$(basename "$F" .tex)
pdflatex -interaction=nonstopmode "$B.tex" >/dev/null || true
if grep -aE -A3 "^! " "$B.log"; then exit 1; fi
echo "Seiten: $(pdfinfo "$B.pdf" | awk '/Pages/{print $2}')  Overfull: $(grep -ac 'Overfull \\hbox' "$B.log")"
[ -n "$ZEIGE_BXH" ] && grep -a "^BXH" "$B.log"
H=$(pdfinfo "$B.pdf" | awk '/Page size/{print $5; exit}')
W=$(pdfinfo "$B.pdf" | awk '/Page size/{print $3; exit}')
pdftotext -bbox "$B.pdf" - | RAND=${RAND_PT:-8.5} H=$H W=$W SP=${SPALTEN:-3} python3 -c '
import sys,re,os
H=float(os.environ["H"]); bottom=H-float(os.environ["RAND"])
W=float(os.environ["W"]); sp=int(os.environ["SP"])
for m in re.finditer(r"xMin=\"([\d.]+)\" yMin=\"([\d.]+)\" xMax=\"[\d.]+\" yMax=\"[\d.]+\">ENDCOL(\d+)-\d+",sys.stdin.read()):
    col=min(sp,int(float(m.group(1))/(W/sp))+1); free=bottom-float(m.group(2))
    print(" Seite %s Spalte %d: frei %6.1f pt%s"%(m.group(3),col,free,"  UEBERLAUF" if free<0 else ("  (Platz!)" if free>25 else "")))
'
