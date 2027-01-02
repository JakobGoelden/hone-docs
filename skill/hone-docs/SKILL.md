---
name: hone-docs
description: Use whenever the user asks for hone-docs (dictation may write "Home Docs") or you make or restyle a PDF document (study notes, Zusammenfassung, handout, report, manifesto, exam cheat sheet / Hilfsblatt). Builds it with the lern-* LaTeX styles and the fixed graphic types of lern-grafik instead of an ad-hoc preamble or hand-made TikZ.
---

# Lerndokumente mit den lern-Vorlagen

Jedes neue oder umgebaute Lern-PDF nutzt die Vorlagen aus diesem Repo, nie eine eigene Präambel.
Installiert mit `install.sh`: `tex/` liegt dann im TEXMFHOME (`\usepackage{lern-…}` geht überall). Befehlsliste: `README.md` im Repo.

## Ablauf vor dem Bauen: vier Fragen in dieser Reihenfolge
1. **Stil**, 2. **Akzentfarbe**, 3. **Schnörkel** (nur dunkle Stile), 4. **Quelle mitgeben?** Alle in einem Popup, falls vorhanden. Was der Nutzer schon gesagt hat („in Print“, „mit Pink“), nicht noch einmal fragen.

## Welcher Stil? Fragen
Vor jedem neuen Lern-PDF (nicht bei Änderungen an einem bestehenden) den Nutzer fragen (Popup, falls vorhanden), passendster zuerst:
- **Modern** (Collegeblock bei Nacht, Helvetica): `\usepackage[druck]{lern-modern}\usepackage{lern-schlicht}`; hell: `[hell]{lern-schlicht}`
- **Luxe** (Nachtblau mit Messing, Palatino): `\usepackage[druck]{lern-luxe}\usepackage{lern-schlicht}`
- **Cozy** (Cremepapier im Lampenlicht, Palatino): `\usepackage[druck]{lern-cozy}\usepackage{lern-schlicht}`
- **Print** (zum Ausdrucken, farbsparend: weiße Seite, schwarzer Text, feine Linien statt Flächen, Farbe nur in Grafiken; Helvetica): `\usepackage{lern-print}\usepackage{lern-schlicht}`
- **Cheatsheet** (dicht, 2 Seiten, kein Titel, für Klausur-Hilfsblätter): `\usepackage{lern-cheatsheet}`
Print heißt auch „Basic“ oder „zum Drucken“. Nicht mit `lern-charakter` (Texturen) kombinieren.
Fasst das Popup nur vier Optionen: Modern, Luxe, Cozy, Print; bei Hilfsblättern Cheatsheet statt Cozy. Zum Ausdrucken Print zuerst.
Merkt sich der Nutzer einen Lieblingsstil (Memory, CLAUDE.md), den nehmen.

## Akzentfarbe: immer direkt nach dem Stil fragen
Zweite Frage im selben Popup: **„Welche Akzentfarbe?“** Optionen: **Standard** (Farbe des Stils; bei Print: schwarzer Text) (Empfohlen) · **Pink** · **Lila** · **Blau**. In der Frage dazuschreiben: „Andere über ‚Other‘: türkis, grün, orange, gold, rot oder ein Farbcode wie C2185B“.
- Einbauen: `[akzent=pink]{lern-schlicht}`; Namen `pink lila blau tuerkis gruen orange gold rot` oder 6 Stellen HTML ohne `#`. Mit anderen Optionen: `[hell,akzent=lila]`. Standard = Option weglassen.
- Farbwünsche in Worten („so ein Mint“) selbst in einen Farbcode übersetzen, nicht nachfragen.
- Die Farbe gilt überall: Nummern, Etiketten, Grafiken, Code, Buchseiten. Zu schwache Farben passt `lern-akzent` an die Seite an (Hinweis im Log; beim Zeigen dazusagen). Bei `rot` wird „Achtung“ orange.
- Cheatsheet: `[drei,akzent=lila]{lern-cheatsheet}` macht alle Kästen einfarbig; ohne Option behält jedes Thema seine Farbe.
- Farben nie im Dokument mit `\definecolor{ls-akzent}` überschreiben.

## Hintergrund-Schnörkel: dritte Frage, nur für dunkle Stile
Feine Höhenlinien im Akzentton über die ganze Seite. Frage: **„Schnörkel im Hintergrund?“** (dazuschreiben: „nur bei Modern dunkel und Luxe“), Optionen **An** · **Aus**. Empfehlung: An bei Dokumenten zum Zeigen (Handout, Bericht, Buch), Aus bei dichten Lernzetteln.
- An: `[schnoerkel]{lern-schlicht}`, kombinierbar: `[schnoerkel,akzent=lila]`. Bei Modern ersetzen sie das Karo. Aus = Option weglassen.
- Helle Seiten sind zum Drucken da und haben nie Schnörkel: bei Cozy, Print, Modern hell, Cheatsheet und `\SeiteHell` schaltet die Vorlage sie selbst ab. Steht so ein Stil schon fest, die Frage weglassen; kommt „An“ zusammen mit einem hellen Stil zurück, ignorieren.

## Quelle mitgeben? Immer am Anfang fragen
Vor jedem neuen PDF, zusammen mit der Stilfrage (dasselbe Popup, eigene Frage), auch wenn der Stil schon feststeht: **„Soll die Quelle (das Skript, aus dem das PDF entsteht) im PDF stecken? Dann können andere es leichter bearbeiten.“**
- **Ja, anhängen**: für PDFs, die an andere gehen und dort weiterbearbeitet werden.
- **Nein**: für fertige Fassungen, oder wenn die Quelle niemanden etwas angeht.

Bei Ja: `\lsQuelle` direkt nach `\begin{document}` hängt die `.tex`-Datei unsichtbar an; braucht der Bau mehr (ein Skript, das die `.tex` erzeugt, Bilder, `\input`-Dateien), kommt es dazu: `\lsQuelle[bau.py, bild.png]` (Dateinamen ohne Leerzeichen, im selben Ordner). Nicht die Vorlagen selbst anhängen, die stehen in diesem Repo.
- **Vor dem Anhängen die Quelle durchsehen:** Kommentare, Notizen, Namen, Pfade und Zugangsdaten sieht jeder Empfänger. Raus damit, oder nachfragen.
- Nach dem Bau prüfen: `pdfdetach -list DATEI.pdf` nennt jede Datei; im Log keine `lern-quelle Warning` (Datei fehlt).
- Beim Übergeben dazusagen, dass die Quelle drinsteckt und wie man sie herausholt: `pdfdetach -saveall DATEI.pdf` oder die Anhang-Leiste im PDF-Programm.
- Bei Änderungen an einem bestehenden PDF nicht neu fragen: die frühere Antwort gilt. Bekommt man ein PDF mit Quelle, diese auspacken und darin arbeiten, statt es nachzubauen.

## Gestaltung (Alignment zuerst)
- Eine Randachse: Abschnitts-/Schrittnummern und Etiketten (Merke, Achtung, Definition …) hängen links in der Randspalte, enden 3,5 mm vor der Textkante, auf der Grundlinie der ersten Zeile. Text hat genau eine linke Kante. Nach jedem Bau hineinzoomen (`pdftoppm -r 160`) und prüfen. Nach jedem Bau `python3 tex/pruefe_ausrichtung.py DATEI.pdf --log DATEI.log`: laufen lassen: prüft jede Zeile wortgenau gegen die gemeinsamen Achsen (NEAR = knapp daneben, MARGIN = Randnummer nicht bündig, RIGHT = über den rechten Rand); jede Meldung beheben, bei Vorlagenfehlern in der Vorlage. lern-schlicht schaltet den optischen Randausgleich (microtype protrusion) ab, Kanten sind geometrisch bündig. Grafiken und `\luecke` schreiben ihre Lage ins Log, der Prüfer nimmt Text in Grafiken aus und meldet Overfull-Boxen. Grafiken bis 3 % neben Satzspiegelbreite rasten exakt ein; Bloecke, Prozess, Mindmap, Zeitstrahl und Vergleich sind standardmäßig satzspiegelbreit. Eigene TikZ-Grafiken immer in `Fuellen` setzen.
- Etiketten kurz. Satzspiegel 14,5 cm; für Grafiken bis 17 cm `[breit]`.
- Wenig Fließtext, ein Schritt pro Zeile, Formeln statt Prosa, Beispiele nur wenn nötig.

## Grafiken: immer `lern-grafik` (ohne Nachfrage)
Jedes Lern-PDF lädt nach `lern-schlicht` auch `\usepackage{lern-grafik}` und nutzt die festen Typen, statt TikZ neu zu bauen (einheitlich, spart Tokens). Optionen stehen oben in `tex/lern-grafik.sty`. Läuft in jedem Stil (Modern, Modern hell, Luxe, Cozy nehmen ihre Farben; im Cheatsheet neutrale Farben, Grafik bei Bedarf mit `\resizebox{\linewidth}{!}{…}` auf Spaltenbreite).
- Kreislauf (Zyklen, PDCA, NIST CSF): `\Kreislauf{Nabe}{Titel/Untertitel, …}`
- Stufen/Hierarchie (Risikoklassen): `\Pyramide[spitze=warn]{Titel/Untertitel/Kopf/Notiz, …}`; Schichten ohne Rangfolge (Gesetze, OSI): `form=schichten`
- Ablauf/Schritte: `\Prozess[hervor=<Nr.>]{Titel/Untertitel/{Punkt, Punkt}, …}` (bricht nach 6 um, Schrift nie kleiner als footnotesize)
- Begriff mit Teilen: `\Mindmap{Zentrum}{Titel/Kopf/{Punkte}, …}`
- Ja/Nein-Prüfung: `\Pruefschema{Frage/Norm/{Punkte}/Ergebnis/Ton/{Punkte}, …}{sonst}` (Ton warn|akzent|leer)
- Fristen/Daten: `\Zeitstrahl[hervor=<Nr.>]{Datum/Titel/{Punkte}, …}` (Linie in der Mitte, Einträge abwechselnd links/rechts; `form=senkrecht` = Daten an der Randachse)
- Farbrad (InfoSec Wheel, Teamfarben): `\Rad[hervor={1,3,5}]{Zentrum//{Zeile, Zeile}}{Titel/Kopf/{Zeile, Zeile}/HTML-Farbe, …}` (Segmente im Uhrzeigersinn ab oben; `hervor` lässt Segmente in gleicher Richtung weiter nach außen ragen, z. B. die Primärfarben).
- Raster aus Blöcken (Oberbegriff über gleichrangigen Teilen, freie Zeilen wie HTML-Rows): `\begin{Bloecke} \Reihe[hervor=1]{Titel/Kopf/{Punkte}} \Reihe[breiten={4,8}]{…, …} \end{Bloecke}` (12-Spalten-Raster, Kanten bündig; Kästen wachsen mit dem Text, nichts ragt über den Rand).
- Gegenüberstellung: `\Vergleich{Titel/Kopf/{Punkte}, …}{Merkmal/{Wert, Wert}, …}`; genau zwei Seiten: `form=gegenueber`
- Wiederkehrende Abläufe, die besser werden (Lernschleife, Vorhersage → Arbeit → Abgleich, Wochenrhythmus): `\Schleife[hervor=<Nr.>]{Titel/Kopf/{Punkte}, …}{Text am Rücklauf}` (Kästen in einer Reihe, Akzentpfeil unten zurück zum Anfang).
- Notiz- oder Logsystem an einem Beispiel zeigen: `\Notizseite[titel=Zeichen]{Kopf links/Kopf rechts}{Zeichen/Text, …}{Zeichen/Bedeutung, …}` (linierte Seite, Legende rechts; Text mit Komma in `{…}`).
- Stellung eines Teils in einem System (bekommt/gibt weiter): `\Drehscheibe{Mitte}{Quelle/Objekt, …}{Ziel/Objekt, …}`; die Objekte stehen auf den Pfeilen, eine Seite darf leer sein.
- Ein ganzes Framework (Schritte mit Ergebnis, Rücklauf, Grenze): `\Rahmenwerk[hervor=n]{Schritt/$\to$ Ergebnis/{Punkte}, …}{Rücklauf}{Grenze}`.
- Verlauf/Kurve (Vergessenskurve, Ertrag über Stunden): `\Graph[xachse=…, yachse=…, xmax=…, ymax=…, zone=a:b]{Stil/von:bis/Formel, …}{x/y/Text/Anker, …}`; Sprünge mit Stil `sprung`, nie eigene TikZ-Achsen.
- Kästen und Stichpunktblöcke brechen nicht mitten durch: sie rutschen als Ganzes auf die nächste Seite (automatisch, ab dem zweiten Lauf).
- Folienvorlagen: `\Folie{x,y}{Überschrift}{TikZ-Inhalt}{Unterschrift}` in einem `tikzpicture` (Folie 6,8 × 3,825 cm, zwei pro Reihe: x = 0 und 7.4), Gruppe in `Fuellen`.
- 2x2-Matrix (Risikomatrix, Vierfelder): `\Vierfeld[x={Achse}, y={Achse}]{Titel/Kopf/{Punkte}/Ton, …}` (oben links, oben rechts, unten links, unten rechts; Ton warn|akzent|leer; Felder einer Reihe gleich hoch).
- **Layout-Fehler immer in der Vorlage beheben, nie nur im Dokument:** Findet die Prüfung Überlauf, Überlappung oder Alignment-Fehler, wird `lern-grafik.sty`/`lern-schlicht.sty` so korrigiert (oder um eine Prüfung mit Warnung im Log erweitert), dass es nicht wieder passieren kann. `\Vergleich` warnt z. B., wenn eine Zeile mehr Werte als Spalten hat.
- **Pfeiltexte nie über Kästen (formal geprüft):** Beschriftete Pfeile in eigenen TikZ-Grafiken immer mit `\lgPfeil[Stil]{von}{nach}{Text}[above|below|left|right][Farbe]`; freie Beschriftungen benennen und mit `\lgPruefe{Knoten}{Kasten, Kasten}` prüfen. Nach dem Bauen `grep "lern-grafik Warning" *.log`: jede Warnung "überlappt" beheben (Lücke breiter, Text kürzen oder auf die andere Seite des Pfeils), nie stehen lassen.
- **Grafiken immer mittig, Pfeile sauber:** Jede Grafik wird automatisch gemessen und mittig gesetzt; zwei nebeneinander mit `\begin{Nebeneinander}[2]`. Pfeile in eigenen Grafiken mit Stil `lg pfeil` (2.5 pt Abstand zum Knotenrand), Ring-Pfeile als `(A) to[bend left=..] (B)`, sonst waagrecht/senkrecht oder eckig (`-|`, `|-`); `\lgGerade` warnt bei fast-geraden, schiefen Pfeilen; `\lgPruefe` warnt auch bei weniger als 1 mm Abstand.
- **Grafik füllt die Seite:** `\begin{Fuellen}[max] … \end{Fuellen}` macht eine Grafik so groß wie möglich, ohne einen Seitenumbruch mehr (misst den freien Platz beim Bauen, 3 pdflatex-Läufe; höchstens Satzspiegelbreite und Faktor max, Standard 1.6; `[max][min]`: verkleinert bis min, Standard 0.8, statt auf die nächste Seite zu rutschen).
- **Unsichtbarer Anhang:** `\lsAnhang[Beschreibung]{datei.md}` nach `\begin{document}` hängt z. B. maschinenlesbare KI-Regeln ans PDF (nicht auf der Seite); prüfen mit `pdfdetach -list`.
- **Keine Erklärtexte hinter Punkten** („Warum: …“ in grau): gehört nicht zum Stil. Auch keine grauen Zusätze neben Überschriften in Grafiken: Kopf-Feld leer lassen (`Titel//{…}`), nur für echte Verweise wie „Art. 5“.
- **Kein dichter Text:** mehr als 2 Zeilen am Stück in einem Kasten werden Stichpunkte (Begriff fett vorne, ein Gedanke pro Punkt). lern-schlicht warnt im Log mit „Dichter Absatz im Kasten“; nur bei klarem Grund (Zitat, Gesetzestext) stehen lassen.
- **Umbrüche in Abläufen sichtbar:** `\Prozess` zeichnet beim Umbruch eine gestrichelte Rücklauflinie zum Anfang der nächsten Reihe; `form=stationen` endet mit Pfeilspitze, an Reihenenden gestrichelt weiter.
- **Stichpunkte immer mitdenken:** Jeder Kasten = Überschrift im Kasten, darunter optional Stichpunkte im gestrichelten Rahmen (Style `lg punkte`). Normen und Kürzel, die man nicht auswendig weiß („Anhang III“), in Stichpunkten auflösen. Abstände wachsen mit dem Text. **Ein Baustein für alle:** Stichpunkte in Knoten immer über `\lgStichkasten{…}` (bzw. TikZ-Stil `lg punkte`), auch in eigenen TikZ-Grafiken; nie lose Stichpunkte ohne gestrichelten Kasten.
- Syntax: Felder trennt `/`, Listen `,`. Ein Wert mit Komma kommt in `{…}`, im Text nie `/` (`+` oder „oder“ nehmen).
- Passt kein Typ: einen neuen nach demselben Muster in `lern-grafik.sty` ergänzen (nur ls-* Farben, Stichpunkte mit `lg punkte`, Abstände messen statt schätzen), 2–3 Varianten als Bild zeigen und wählen lassen.

## Code: `lern-code` (immer, wenn Code vorkommt)
`\usepackage{lern-code}` nach `lern-schlicht`. Jeder Befehl, Name oder Wert im Fließtext steht in `\code{…}` (farbiges Kästchen). Blöcke: `\begin{codeblock}[Go]{go} … \end{codeblock}`, `\CodeDatei[Go]{go}{datei.go}`, `\PyGo{datei}` (Python und Go nebeneinander, höchstens etwa 34 bzw. 45 Zeichen pro Zeile). Sprachen `go`, `python`, `text`; weitere mit `\lstdefinelanguage`. Zeilennummern sind Standard. Codebeispiele vor dem Zeigen wirklich ausführen.

## Lange Dokumente (Buch, Playbook, Handbuch): `lern-buch`
Ab etwa 30 Seiten oder mit Kapiteln: zuletzt `\usepackage{lern-buch}` laden (Beispiel `beispiel-buch.tex`, dreimal bauen). Bausteine: `\Kapitel[Etikett]{Nr}{Titel}{These}{Zitat}{Wer}` (ganzseitige Kapitelseite mit klickbarem Mini-Inhalt), `\Teil`, `\Kern` (+ `\label`), `\Verweis{label}{Name}` (Name mit Seitenzahl), `\Inhalt`, `\SeiteHell`/`\SeiteDunkel` (Nachschlageteile und Quellen hell), `\Blatt{Nr}{Titel}{Untertitel}` + `\BlattKopf` (Druckblätter, je eine Seite, nur Stichpunkte; nach dem Bau prüfen, dass jede Folgeseite mit dem nächsten Blatt beginnt). Namen anpassbar (`\lbKapitelName`, `\lbMiniName`, `\lbBlattName`, `\lbUmbruchVor{Anwendung}`). Nach dem Bau Seiten mit weniger als 40 Wörtern suchen: ein Einstiegskasten (Grafik + Liste) direkt nach dem ersten `\Teil` kann den Kapitelanfang auf die nächste Seite schieben; dann den Kasten vor den ersten `\Teil` setzen.
Neue, dauerhaft nützliche Bausteine eines Projekts (Seitenarten, Grafiken, Kapitelseiten) gehören in die Vorlagen, nicht in die Präambel des Projekts: dort einbauen, dokumentieren, Beispiel bauen, committen, öffentlich spiegeln.

## Verzeichnis (immer, ungefragt)
Jedes Lern-PDF bekommt ein Abkürzungs- und Fachwortverzeichnis, standardmäßig **am Ende** (vorne nur auf Wunsch): `\begin{Verzeichnis} \Eintrag{Kürzel}{Bedeutung} … \end{Verzeichnis}`, alphabetisch, Kürzel in der Randspalte. Jede Abkürzung und jedes Fachwort im Text ist ein Klick-Link dorthin: `\abk{DSGVO}` bzw. `\abk[Kürzel]{angezeigter Text}` (nicht innerhalb von Befehlsnamen oder Optionen). Bei vielen Begriffen die Links per Skript setzen und danach bauen und prüfen. Ins Verzeichnis gehören nicht nur Kürzel, sondern **alle Fachwörter des Themas** (Zero Trust, Containment, Auftragsverarbeiter …) und bei Gesetzen ein zweites `Verzeichnis` „Normen“ (`\renewcommand{\VerzeichnisHinweis}{nach Nummer}`); verlinkt wird jedes Vorkommen, auch in Grafiken und Beugungsformen, nur Überschriften nicht.

## Aufbau
`\Kopf{Titel}{Fach}{Untertitel}`, je Thema `\begin{block}[Hinweis]{Titel} … \end{block}`; darin `karte`, `definition{Begriff}`, `merke`, `falle`, `beispiel`, `extra`, `schritt[Label]`, `\Formel{}`, `\luecke{n}`, `\kachel{Label}{Inhalt}`, `tabelle{spec}` + `\tkopf` + `\tk{}`. Startdatei: `tex/neues-dokument.tex`.

## Bauen und prüfen
1. pdflatex **zweimal** (Hintergrund braucht remember picture).
2. Jede Seite rendern (`pdftoppm -r 80`) und selbst ansehen: nichts abgeschnitten oder überlappend, keine Überschrift allein am Seitenende, keine leeren Halbseiten. Iterieren, erst dann zeigen.
3. Das fertige PDF dem Nutzer schicken bzw. öffnen.
