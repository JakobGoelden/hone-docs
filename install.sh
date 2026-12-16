#!/bin/bash
# Installiert die Lernvorlagen (LaTeX) und den Claude-Code-Skill "lerndokument".
# Nichts wird überschrieben, ohne vorher eine Sicherung anzulegen.
set -e
HIER=$(cd "$(dirname "$0")" && pwd)
TEXZIEL=${TEXZIEL:-$(kpsewhich -var-value TEXMFHOME 2>/dev/null || echo "$HOME/texmf")/tex/latex/lernvorlagen}
SKILLZIEL=${SKILLZIEL:-$HOME/.claude/skills/lerndokument}
sichern() { [ -e "$1" ] && [ ! -L "$1" ] && mv "$1" "$1.bak-$(date +%Y%m%d%H%M%S)" && echo "Sicherung: $1.bak-…"; true; }
mkdir -p "$(dirname "$TEXZIEL")" "$(dirname "$SKILLZIEL")"
sichern "$TEXZIEL"; ln -sfn "$HIER/tex" "$TEXZIEL"; echo "LaTeX-Vorlagen: $TEXZIEL -> $HIER/tex"
sichern "$SKILLZIEL"; ln -sfn "$HIER/skill/lerndokument" "$SKILLZIEL"; echo "Skill: $SKILLZIEL -> $HIER/skill/lerndokument"
command -v pdflatex >/dev/null || echo "Hinweis: pdflatex fehlt (z. B. texlive-latex-extra, texlive-pictures, texlive-fonts-recommended)."
echo "Fertig. Test: cd tex && pdflatex beispiel-grafik.tex (zweimal)"
