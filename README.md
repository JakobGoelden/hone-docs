# hone-docs

Ruhige LaTeX-Vorlagen für Dokumente aller Art (Lernzettel, Handouts, Berichte, Manifeste) und ein [Claude Code](https://claude.com/claude-code)-Skill, der sie automatisch benutzt. Teil des Arbeitsablaufs **Hone**.
*Calm LaTeX templates for any document (study notes, handouts, reports, manifestos), plus a Claude Code skill that uses them. Part of the Hone workflow (German UI).*

- **Vier Looks, dieselben Befehle:** Modern (Collegeblock), Luxe (Nachtblau/Messing), Cozy (Cremepapier), Print (weiß, farbsparend), plus `lern-cheatsheet` für dichte Hilfsblätter.
- **Akzentfarbe wählbar:** acht Farben oder ein eigener Farbcode, mit einer Option.
- **Typografie nach Regeln:** eine Randachse für Nummern und Etiketten, ~75 Zeichen pro Zeile, feste Typo-Skala, Farbe nur mit Bedeutung.
- **Sechzehn Grafiktypen** (`lern-grafik`): Kreislauf, Pyramide, Prozess, Mindmap, Prüfschema, Zeitstrahl, Vergleich, Blöcke (Raster), Farbrad, Vierfeld (2x2-Matrix), Schleife (Ablauf mit Rücklauf), Notizseite (Notizsystem mit Legende), Folie (Folienskizze), Drehscheibe (was ein Teil bekommt und weitergibt), Rahmenwerk (ein ganzes Framework mit Grenze), Graph (Kurven aus Formeln).
- **Lange Dokumente** (`lern-buch`): Kapitelseiten mit klickbarem Mini-Inhalt, helle und dunkle Seiten, Verweise mit Seitenzahl, Druckblätter. Beispiel: `beispiele/beispiel-buch.pdf`.
- **Code** (`lern-code`): Codeblöcke mit Zeilennummern, zwei Sprachen nebeneinander, farbiger Code im Text. Beispiel: `beispiele/beispiel-code.pdf`.
- **Charakter** (`lern-charakter`): optionale Texturen (z. B. Höhenlinien) und Textblöcke für alle Listen. Lernpsychologisch begründet (Dual Coding, wenige Elemente pro Grafik), Stichpunkte optional, Abstände wachsen mit dem Text.

Beispiele: [`beispiele/`](beispiele) (u. a. `beispiel-grafik.pdf` mit allen Grafiktypen).

## Grafiktypen

| | |
| --- | --- |
| **Kreislauf** ![Kreislauf](beispiele/grafiken/1-kreislauf.png) | **Pyramide** ![Pyramide](beispiele/grafiken/2-pyramide.png) |
| **Prozess** ![Prozess](beispiele/grafiken/3-prozess.png) | **Mindmap** ![Mindmap](beispiele/grafiken/4-mindmap.png) |
| **Prüfschema** ![Prüfschema](beispiele/grafiken/5-pruefschema.png) | **Zeitstrahl** ![Zeitstrahl](beispiele/grafiken/6-zeitstrahl.png) |
| **Vergleich** ![Vergleich](beispiele/grafiken/7-vergleich.png) | **Vergleich, zwei Seiten** ![Vergleich zwei](beispiele/grafiken/7b-vergleich-zwei.png) |

Dieselben Grafiken in Cozy, Modern und Modern hell (die Farben kommen aus dem Stil):

![Stile](beispiele/grafiken/stile.png)

## Akzentfarben
```latex
\usepackage[druck]{lern-modern}\usepackage[akzent=pink]{lern-schlicht}     % Name
\usepackage[druck]{lern-luxe}\usepackage[akzent=C2185B]{lern-schlicht}     % eigener HTML-Wert ohne #
```
Namen: `pink lila blau tuerkis gruen orange gold rot`; ohne Option gilt die Standardfarbe des Stils. Zu schwache eigene Farben werden an die Seite angepasst (Hinweis im Log). Im Cheatsheet: `\usepackage[drei,akzent=lila]{lern-cheatsheet}`.

![Akzentfarben](beispiele/grafiken/akzente.png)

## Hintergrund-Schnörkel (Höhenlinien)
`\usepackage[schnoerkel]{lern-schlicht}` legt feine Höhenlinien im Akzentton hinter die Seite; ohne die Option sind sie aus. Nur auf dunklen Seiten (Modern dunkel, Luxe):
auf hellen (Cozy, Print, `hell`, `\SeiteHell` in `lern-buch`) bleiben sie immer weg. Bei Modern ersetzen sie das Karo. Kombinierbar: `[schnoerkel,akzent=lila]`.

## Print: farbsparend drucken
`\usepackage{lern-print}\usepackage{lern-schlicht}`: weiße Seite ohne Muster, schwarzer Text, feine Linien statt Farbflächen, Farbe nur in Grafiken, bei „Achtung“ und in Code. Beispiel: [`beispiele/beispiel-print.pdf`](beispiele/beispiel-print.pdf).

## Installation
```bash
git clone https://github.com/JakobGoelden/hone-docs.git
cd hone-docs && ./install.sh
```
`install.sh` verlinkt `tex/` ins TEXMFHOME und `skill/hone-docs` nach `~/.claude/skills/` (vorhandenes wird vorher gesichert; Ziele über `TEXZIEL`/`SKILLZIEL` änderbar).
Braucht pdflatex mit TikZ, `mathpazo`/Helvetica (z. B. `texlive-latex-extra texlive-pictures texlive-fonts-recommended`). lualatex wird nicht unterstützt.

## Benutzen
```latex
\documentclass{article}
\usepackage[druck]{lern-luxe}\usepackage{lern-schlicht}\usepackage{lern-grafik}
\begin{document}
\Kopf{Titel}{Fach}{Untertitel}
\begin{block}{Erster Abschnitt}
\Prozess[hervor=2]{Auftrag//, Audit/vor Ort/{Interviews, Stichproben}, Zertifikat/3 Jahre/}
\end{block}
\end{document}
```
Zweimal `pdflatex`. Alle Befehle: Kommentar oben in `tex/lern-grafik.sty` und `tex/beispiel-*.tex`; Startdatei `tex/neues-dokument.tex`.

| Grafik | Befehl |
| --- | --- |
| Kreislauf | `\Kreislauf{Nabe}{Titel/Untertitel, …}` |
| Pyramide / Schichten | `\Pyramide[spitze=warn]{Titel/Untertitel/Kopf/Notiz, …}`, `form=schichten` |
| Prozess | `\Prozess[hervor=n]{Titel/Untertitel/{Punkte}, …}` |
| Mindmap | `\Mindmap{Zentrum}{Titel/Kopf/{Punkte}, …}` |
| Prüfschema | `\Pruefschema{Frage/Norm/{Punkte}/Ergebnis/Ton/{Punkte}, …}{sonst}` |
| Zeitstrahl | `\Zeitstrahl[hervor=n]{Datum/Titel/{Punkte}, …}` |
| Vergleich | `\Vergleich{Titel/Kopf/{Punkte}, …}{Merkmal/{Werte}, …}`, `form=gegenueber` |
| Blöcke | `\begin{Bloecke} \Reihe[hervor=1]{Titel/Kopf/{Punkte}} \Reihe[breiten={4,8}]{…, …} \end{Bloecke}` (12-Spalten-Raster, Kanten bündig) |
| Farbrad | `\Rad[hervor={1,3,5}]{Zentrum//{Zeilen}}{Titel/Kopf/{Zeilen}/Farbe, …}` (Segmente ragen einzeln heraus) |
| Vierfeld | `\Vierfeld[x={…}, y={…}]{Titel/Kopf/{Punkte}/Ton, …}` (2x2-Matrix, z. B. Risikomatrix) |
| Pfeil mit Text | `\lgPfeil[Stil]{von}{nach}{Text}[Lage][Farbe]` (warnt beim Bauen, wenn Text einen Kasten überlappt) |
| Stichpunktkasten | `\lgStichkasten{Inhalt}` (gestrichelt, in jedem Grafiktyp gleich) |

Felder trennt `/`, Listen `,`: ein Wert mit Komma kommt in `{…}`.

## Quelle im PDF mitgeben
`\lsQuelle` direkt nach `\begin{document}` hängt die `.tex`-Datei unsichtbar ans PDF, `\lsQuelle[bau.py, bild.png]` auch das Bau-Skript und Bilder. Wer das PDF bekommt, holt sie mit `pdfdetach -saveall DATEI.pdf` (oder über die Anhang-Leiste im PDF-Programm) heraus und kann es mit diesen Vorlagen weiterbearbeiten. Der Skill fragt vor jedem neuen PDF, ob du das willst. Kommentare und Namen in der Quelle sind dann für alle Empfänger sichtbar.

## Lizenz
GPL-3.0-or-later (Copyleft), siehe [LICENSE](LICENSE): Änderungen an Vorlagen und Skill bleiben offen. Dokumente, die du damit baust, gehören dir und fallen nicht unter die Lizenz.

## Mitmachen

Beiträge gern als Pull Request auf einem eigenen Branch, siehe [CONTRIBUTING.md](CONTRIBUTING.md).
