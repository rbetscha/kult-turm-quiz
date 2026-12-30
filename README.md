# Kult-Turm Quiz

Software für den Quizabend im Kult-Turm. Damit erfasst du Teams, Fragen und Punkte und steuerst die ganze Show auf dem Beamer: von der Begrüssung über die Fragen und die Zwischenstände bis zur Siegerehrung mit Pokalen.

**App öffnen:** https://rbetscha.github.io/kult-turm-quiz/

## Die fünf Bereiche

| Bereich | Wofür |
|---|---|
| **Teams & Punkte** | Teamnamen und Punkte pro Runde, mit Vorschau der Rangliste |
| **Fragen** | Fragen und Antworten pro Runde. Optional mit Bild, Audio, Auswahlantworten (A–D) und Notiz für dich, dazu die Stechfrage(n). Import aus Word |
| **Show** | Steuerung des Beamers: aktuelle und nächste Folie, Antwort für dich, Punkteingabe, Audio-Player, Timer |
| **Einstellungen & Archiv** | Titel, Runden, Fragen pro Runde, Begrüssungstext, Module ein/aus, frühere Abende |
| **Anleitung** | Diese Anleitung, direkt in der App |

## Fragen-Modul ein- oder ausschalten

Unter **Einstellungen** gibt es zwei Schalter:
- **«Fragen am Beamer zeigen»:** Aus heisst, du liest die Fragen vor. Die Show zeigt dann nur den Rundenstart, «Antworten abgeben», den Zwischenstand und das Finale. Im Bereich «Fragen» bleibt dann nur die Stechfrage.
- **«Auflösung nach jeder Runde zeigen»:** Nach der Abgabe gehst du die Fragen nochmals durch. Der Beamer zeigt jede Frage zusammen mit der richtigen Antwort, bei Auswahlantworten wird die richtige farbig markiert. Ausgeschaltet gibt es keine Auflösung am Beamer, und du liest die Antworten nur vor.

## Ablauf der Show

Begrüssung (mit Intro-Musik) → **pro Runde:** Rundenstart → Fragen 1–8 → **Übersicht** aller Fragen der Runde → Auflösung 1–8 → Zwischenstand → (**Stechfrage**, nur bei Gleichstand) → **Finale:** Rangliste ab Platz 4 → Bronze → Silber → Gold mit Konfetti → **Schlussstand** mit allen Teams und den Punkten pro Runde.

Die **Übersicht** zeigt am Ende jeder Runde alle Fragen als Kacheln: Text, Bild oder Musikstück. Die Teams können so ihre Antworten nochmals prüfen, bevor sie die Blätter abgeben. In Musikrunden kannst du auf dem Laptop jedes Stück mit ▶ 1, ▶ 2 … nochmals abspielen. Ist «Fragen am Beamer zeigen» ausgeschaltet, steht dort stattdessen «Ende Runde – Antwortblätter abgeben».

## Intro-Musik

Die Kult-Turm Quiz-Night hat ein eigenes, spannendes Orchester-Intro (15 Sekunden). Auf der Begrüssungsfolie erscheint im Bereich «Show» der Player «Intro-Musik»: mit **A** oder ▶ starten. Der Beamer zeigt dazu eine kleine Equalizer-Animation. Schaltest du weiter, wird die Musik sanft ausgeblendet. Unter «Einstellungen» lässt sie sich mit «Intro-Musik auf der Begrüssung» ausschalten.

## Timer (optional)

Unter «Einstellungen» schaltest du **«Timer verwenden»** ein und legst die Dauer fest (Standard: 10 Minuten). Ohne diesen Haken erscheint nirgends ein Timer.

- Im Bereich «Show» erscheint dann der Kasten **«Timer»**: mit **«Start»** oder der Taste **T** starten und anhalten. Erst nach dem Start ist der Countdown auch auf dem Beamer sichtbar.
- Mit **«−1 Min.» / «+1 Min.»** passt du die Zeit jederzeit an, auch während der Timer läuft. Das ändert nur diesen einen Countdown, nicht die Dauer in den Einstellungen.
- Der Timer läuft vom Rundenstart über alle Fragen bis zur Übersicht weiter, auch wenn du weiterschaltest. In der nächsten Runde beginnt er wieder mit der vollen Zeit. Er lässt sich auch beim Zwischenstand starten, zum Beispiel für eine Pause.
- In der letzten Minute wird er gelb. Am Schluss steht «Zeit ist um!», und auf dem Laptop ertönt ein Gong. Die Show schaltet nicht automatisch weiter.

## Bilder- und Musikrunden

- Jede Frage kann ein **Bild** und/oder ein **Audio** haben (Bild: JPG/PNG/GIF/WebP, Audio: MP3/M4A/WAV/OGG).
- Eine Frage **nur mit Bild** (ohne Fragetext) zeigt das Bild gross auf der ganzen Folie.
- Auf der Frage-Folie erscheint jedes Foto ganz und in seinem eigenen Format (Hoch- oder Querformat), mit abgerundeten Ecken. In der Übersicht stehen die Fotos als gleich grosse Kacheln mit etwas Abstand. Die Ränder können dort leicht abgeschnitten sein.
- Eine Frage **nur mit Audio** zeigt «Musikstück 3» mit einer Equalizer-Animation, die sich bewegt, solange die Musik läuft.
- **Mehrere Bilder/Audios hochladen:** Alle Dateien einer Runde auf einmal wählen. Sie werden nach Dateiname sortiert und den Fragen 1, 2, 3 … zugeordnet. Tipp: Dateien so benennen: `01_…`, `02_…`.
- Die Musik spielt auf dem Laptop. Im Bereich «Show» erscheint dafür ein Player, oder du drückst **A**. Der Ton kommt aus dem Laptop bzw. der angeschlossenen Anlage.

## Stechfrage

Unter «Fragen» → «Stechfrage» erfasst du eine oder mehrere Schätzfragen mit einer Zahl als Antwort («+ Schätzfrage»). Gibt es nach der ersten Schätzfrage wieder Gleichstand, wählst du in der Show die nächste aus. Die Show zeigt sie **nur einmal, nach der letzten Runde**, und nur, wenn dann Teams auf den Plätzen 1–3 punktgleich sind (sobald die Punkte der letzten Runde für alle Teams eingetragen sind). Sonst geht es direkt zur Siegerehrung. Du trägst die Schätzungen der betroffenen Teams im Bereich «Show» ein. Die Auflösung zeigt, wer wie weit daneben liegt. Die punktgleichen Teams erhalten **gestaffelte Zusatzpunkte**: wer am weitesten weg ist +0.1, das nächste Team +0.2 usw., wer am nächsten liegt am meisten. So ist auch bei Gleichstand vieler Teams (z. B. alle gleich) die ganze Rangliste entschieden. Gleich weit weg gibt gleich viel, ohne Schätzung gibt es nichts. Der Bonus bleibt immer unter einem Punkt und ändert so nie die Reihenfolge zu Teams mit mehr Punkten. Er erscheint auf der Auflösung, auf dem Podest und im Schlussstand (goldenes Balkenstück, «inkl. +0.3»).

Wenn es danach immer noch unentschieden ist, teilen sich die Teams den Platz. Ein Podestplatz, den es dadurch nicht gibt, wird übersprungen.

## Fragen aus Word übernehmen

Unter «Fragen» findest du oben den Kasten **«Fragen übernehmen»**. Dort sind beide Wege an einem Ort: **«Word-Datei importieren»** für alle Runden auf einmal und **«Aus Excel oder Tabelle einfügen»** für eine Runde, die du daneben auswählst.

«Word-Datei importieren» (oder oben «Laden» → «Datei wählen») liest die App ein Word-Dokument (.docx) ein. Sie erkennt:

- Überschriften wie **«Runde 1»**, «Runde 5 - Spezialrunde»
- Zeilen mit **«Frage:»** und **«Antwort:»**, als eigene Absätze oder im selben Absatz
- einen Abschnitt **«Schätzfragen»** oder «Stechfrage» für die Stechfrage
- Bilder im Dokument, die zur jeweiligen Frage kommen

Hat eine Runde keine «Frage:»-Zeilen (z. B. eine Verkostung), werden die Zeilen als Antworten übernommen. Vor dem Übernehmen zeigt die App, was sie erkannt hat. Teams und Punkte bleiben dabei erhalten. Alte .doc-Dateien zuerst in Word als .docx speichern. Kontrolliere nach dem Import kurz die Runden.

## Online-Speicher (Supabase)

Ganze Abende lassen sich online speichern. So haben alle Hosts eine gemeinsame Bibliothek und können frühere Abende und Fragen wiederverwenden. Bilder und Musik werden mitgespeichert.

**Benutzen:** Oben auf **«Speichern»** → Name eingeben → **«Online speichern»**. Gibt es den Namen schon, fragt die App, ob sie überschreiben soll. Mit **«Laden»** siehst du die Liste aller online gespeicherten Abende mit Datum und wer gespeichert hat. ✕ löscht einen Eintrag für alle. Beim ersten Mal meldest du dich mit dem gemeinsamen Host-Login an, danach bleibt der Laptop angemeldet. Ältere Einträge mit «nur Fragen» ersetzen beim Laden nur die Fragen.

**Einrichten:** nicht nötig. Der Online-Speicher ist für das Kult-Turm-Quiz bereits eingerichtet. Du brauchst nur das gemeinsame Host-Login.

Hinweis: Kostenlose Supabase-Projekte werden nach einer Woche ohne Nutzung pausiert. Meldet die App «Keine Verbindung zum Online-Speicher», muss die verantwortliche Person das Projekt im Supabase-Dashboard mit einem Klick wieder starten. Die gespeicherten Abende bleiben erhalten.

## Speichern und Laden

Oben rechts gibt es nur zwei Knöpfe. Gespeichert und geladen wird immer **der ganze Abend**: Teams, Punkte, Fragen, Bilder und Musik.

- **«Speichern»:** Name eingeben, dann **«Online speichern»** (für alle Hosts) oder **«Als Datei»** (z. B. für einen USB-Stick).
- **«Laden»:** einen online gespeicherten Abend wählen oder **«Datei wählen …»** (Abend-Datei, ältere Fragen-Datei oder Word-Dokument).

Vor dem Laden wird der aktuelle Abend im Archiv auf diesem Laptop abgelegt.

## Vorbereitung zuhause

1. Unter «Einstellungen» → **«Abend abschliessen & neuen starten»**, falls noch ein alter Abend offen ist (Teams bleiben, Punkte und Fragen werden leer). Titel eintragen.
2. Unter «Fragen» die Fragen erfassen oder dein Word-Dokument importieren. Du kannst sie auch aus Excel einfügen: Spalten Frage, Antwort und optional Notiz markieren, kopieren, im Kasten «Fragen übernehmen» unter «Aus Excel oder Tabelle einfügen» einfügen, die Runde wählen und «Übernehmen» klicken.
3. Oben auf **«Speichern»** → **«Online speichern»**.

## Am Abend

1. Laptop an den Beamer anschliessen und die App öffnen.
2. Oben auf **«Laden»** und deinen vorbereiteten Abend öffnen.
3. Unter «Teams & Punkte» die Teams dieses Abends prüfen oder eintragen.
4. Bildschirm einrichten:
   - **Erweitert** (empfohlen): Klicke auf **«Beamer öffnen»**, zieh das neue Fenster auf den Beamer und doppelklicke dort für Vollbild. Auf dem Laptop siehst du die Moderatoren-Ansicht mit Antworten und der nächsten Folie.
   - **Gespiegelt**: Wähle im Bereich «Show» **«Vollbild hier»**. Die Antworten hast du dann auf Papier.
5. Steuerung: **→ / Leertaste** weiter, **←** zurück, **A** Audio abspielen/stoppen, **T** Timer starten/anhalten (falls eingeschaltet). Ein Presenter-Clicker funktioniert auch.
6. Punkte trägst du direkt im Bereich «Show» ein, er zeigt immer die aktuelle Runde. Danach mit «Weiter» den Zwischenstand zeigen.
7. Am Schluss oben auf **«Speichern»** → **«Online speichern»**. Dann hat auch der nächste Host die Teams.

## Wo die Daten gespeichert sind

Alles wird automatisch im Browser dieses Laptops gespeichert, auch Bilder und Musik, und überlebt einen Neustart. Andere Geräte sehen das nicht. Damit andere Hosts den Abend haben, speicherst du ihn mit «Speichern» online oder als Datei. In einer Datei stecken auch Bilder und Musik, eine Musikrunde kann sie darum einige MB gross machen.

Das **Archiv** («Einstellungen & Archiv») zeigt die früheren Abende auf diesem Laptop.

## Technisches

Die App besteht aus einer einzigen Datei, `index.html`, dazu die Intro-Musik `intro.mp3` (erstellt mit Suno, Pro-Abo). Sie braucht keinen Server und kein Login. Daten werden nur ins Internet übertragen, wenn du den Online-Speicher (Supabase) benutzt. Das Beamer-Fenster ist dieselbe Seite mit `#beamer` und wird über die Browser-Fenster synchronisiert.

### Online-Speicher neu einrichten (nur falls nötig)

Das ist bereits erledigt. Es braucht dies nur, wenn ein neues Supabase-Projekt angelegt werden muss (ca. 10 Minuten, kostenlos):

1. Auf [supabase.com](https://supabase.com) ein Konto anlegen und ein **neues Projekt** erstellen: Name z. B. «kult-turm-quiz», ein Datenbank-Passwort wählen (gut aufbewahren), Region in Europa.
2. Im Projekt **«SQL Editor»** öffnen, den Inhalt von [`supabase/setup.sql`](https://github.com/rbetscha/kult-turm-quiz/blob/main/supabase/setup.sql) einfügen und **«Run»** klicken. Das legt die Tabelle und den geschützten Speicher für Bilder und Musik an.
3. Unter **«Authentication»** die Einstellung «Allow new users to sign up» **ausschalten**. So kann sich niemand Fremdes ein Konto anlegen.
4. Unter **«Authentication» → «Users» → «Add user»** das gemeinsame Host-Login anlegen (E-Mail und Passwort, «Auto Confirm User» an). Dieses Login erhalten die Hosts.
5. Unter **«Project Settings» → «API Keys»** (bzw. «Data API») die **Projekt-URL** und den **öffentlichen Schlüssel** (anon / publishable) kopieren.
6. Beide Werte als `SB_DEFAULT` in `index.html` eintragen. Alternativ lassen sie sich pro Laptop unter **«Einstellungen» → «Online-Speicher»** eintragen.

Der öffentliche Schlüssel darf in der App stehen. Geschützt sind die Daten durch das Login: Ohne Anmeldung kann niemand Abende lesen, ändern oder löschen. Das aktuelle Projekt liegt in der Region Zürich.
