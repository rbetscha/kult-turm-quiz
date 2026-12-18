# Kult-Turm Quiz

Software für den Quizabend im Kult-Turm. Damit erfasst du Teams, Fragen und Punkte und steuerst die ganze Show auf dem Beamer: von der Begrüssung über die Fragen und die Zwischenstände bis zur Siegerehrung mit Pokalen.

**App öffnen:** https://rbetscha.github.io/kult-turm-quiz/

## Die vier Bereiche

| Bereich | Wofür |
|---|---|
| **Teams & Punkte** | Teamnamen und Punkte pro Runde, mit Vorschau der Rangliste |
| **Fragen** | Fragen und Antworten pro Runde. Optional mit Rundenname, Auswahlantworten (A–D), Bild und Notiz für dich |
| **Show** | Steuerung des Beamers: aktuelle und nächste Folie, Antwort für dich, Punkteingabe, Timer, Pause |
| **Einstellungen & Archiv** | Titel, Runden, Fragen pro Runde, Begrüssungstext, Module ein/aus, frühere Abende |

## Fragen-Modul ein- oder ausschalten

Unter **Einstellungen** gibt es zwei Schalter:
- **«Fragen am Beamer zeigen»:** Aus heisst, du liest die Fragen vor. Die Show zeigt dann nur den Rundenstart, «Antworten abgeben», den Zwischenstand und das Finale. Der Bereich «Fragen» verschwindet.
- **«Auflösung nach jeder Runde zeigen»:** Nach der Abgabe gehst du die Fragen mit den richtigen Antworten nochmals durch. Bei Auswahlantworten wird die richtige farbig markiert.

## Ablauf der Show

Begrüssung → **pro Runde:** Rundenstart → Fragen 1–8 → «Antworten abgeben» → Auflösung 1–8 → Zwischenstand → **Finale:** Rangliste ab Platz 4 → Bronze → Silber → Gold mit Konfetti.

Bei Gleichstand teilen sich die Teams den Platz. Ein Podestplatz, den es dadurch nicht gibt, wird übersprungen.

## Vorbereitung zuhause

1. Öffne die App, wähle «Fragen» und erfasse die Fragen. Du kannst sie auch aus Excel einfügen: Spalten Frage, Antwort und optional Notiz markieren, kopieren und unter «Aus Excel oder Tabelle einfügen» einfügen.
2. Klicke auf **«Fragen speichern»**. Die Datei nimmst du mit, z. B. per Mail oder auf einem USB-Stick.

## Am Abend

1. Laptop an den Beamer anschliessen und die App öffnen.
2. Die Abend-Datei des letzten Hosts laden, falls du eine hast. Darin sind die Teams. Mit **«Laden»** oben rechts öffnest du sie.
3. Wähle «Einstellungen» → **«Abend abschliessen & neuen starten»** und trag den Titel ein.
4. Lade deine Fragen-Datei, entweder mit «Laden» oder unter «Fragen» → «Fragen laden». Teams und Punkte bleiben dabei erhalten.
5. Bildschirm einrichten:
   - **Erweitert** (empfohlen): Klicke auf **«Beamer öffnen»**, zieh das neue Fenster auf den Beamer und doppelklicke dort für Vollbild. Auf dem Laptop siehst du die Moderatoren-Ansicht mit Antworten und der nächsten Folie.
   - **Gespiegelt**: Wähle im Bereich «Show» **«Vollbild hier»**. Die Antworten hast du dann auf Papier.
6. Steuerung: **→ / Leertaste** weiter, **←** zurück, **P** Pause, **T** Timer. Ein Presenter-Clicker funktioniert auch.
7. Punkte trägst du direkt im Bereich «Show» ein, er zeigt immer die aktuelle Runde. Danach mit «Weiter» den Zwischenstand zeigen.
8. Am Schluss klickst du auf **«Abend speichern»** und gibst die Datei dem nächsten Host.

## Wo die Daten gespeichert sind

Alles wird automatisch im Browser dieses Laptops gespeichert, auch Bilder, und überlebt einen Neustart. Andere Geräte sehen es nicht, darum gibst du den Stand als Datei weiter:
- **Abend-Datei:** alles (Teams, Punkte, Fragen)
- **Fragen-Datei:** nur die Fragen

Das **Archiv** zeigt die früheren Abende auf diesem Laptop.

## Technisches

Die App besteht aus einer einzigen Datei, `index.html`. Sie braucht keinen Server und kein Login, und es werden keine Daten ins Internet übertragen. Das Beamer-Fenster ist dieselbe Seite mit `#beamer` und wird über die Browser-Fenster synchronisiert.
