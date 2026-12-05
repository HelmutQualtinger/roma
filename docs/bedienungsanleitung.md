# Bedienungsanleitung: Kolosseum 3D

Diese Anleitung beschreibt die Bedienung des 3D-Modells von Rom (`roma3d.html`): Navigation, Ansichten, Radfahrt, Nachtmodus, Screenshots und den Live-Ergometer-Modus.

---

## 1. Starten

**Online:** https://helmutqualtinger.github.io/roma/

**Lokal:** Die Datei `roma3d.html` im Browser öffnen. Ein Server oder Build-Schritt ist nicht nötig. Die Szene wird beim Start aufgebaut; bis dahin erscheint der Hinweis „Szene wird aufgebaut …“.

**Empfohlen:** Chrome, Edge, Safari oder Firefox mit aktivierter WebGL-Unterstützung. Auf schwächeren Geräten kann die Bildrate sinken. Das Programm passt dann die Auflösung automatisch an.

### Sprache

Die Oberfläche gibt es auf Deutsch, Englisch, Italienisch und Französisch. Umschalten über das Auswahlfeld rechts oben (🇩🇪 🇬🇧 🇮🇹 🇫🇷). Die Wahl wird gespeichert.

Beim ersten Aufruf richtet sich die Sprache nach dem Browser; ohne passende Sprache wird Deutsch verwendet. Über die Adresse lässt sich die Sprache direkt festlegen, z. B. `roma3d.html?lang=en`.

---

## 2. Navigation im Modell

| Aktion | Maus / Trackpad | Touch |
|---|---|---|
| Drehen (um den Mittelpunkt) | Linke Taste ziehen | Mit einem Finger ziehen |
| Verschieben | Rechte Taste ziehen | Mit zwei Fingern ziehen |
| Zoomen | Mausrad oder Trackpad-Geste | Zwei Finger zusammen- oder auseinanderziehen |
| Hinfliegen | Kurz auf einen Punkt klicken: Die Kamera fliegt dorthin und kommt mit jedem Klick näher (bis 80 m) | Kurz tippen |
| Google Earth öffnen | Rechtsklick ohne Ziehen (auch Ctrl-Klick): Ein kleines Fenster zeigt den Link zu ungefähr derselben Ansicht in Google Earth, auch während der Fahrt | — |

- Die Kamera lässt sich bis unter die Horizontale drehen, um in den Himmel zu schauen (nachts sichtbar: Sterne und Mond).
- Der Zoom ist begrenzt: näher als 25 m oder weiter als 5 km geht es nicht.
- Während der Radfahrt ist die freie Navigation gesperrt; die Kamera folgt dem Fahrer.

---

## 3. Schaltflächen und Auswahl

| Element | Funktion |
|---|---|
| **Orte …** (Auswahlliste) | Die Kamera fliegt zu einer Ansicht: *Google-Earth-Ansicht*, *Kolosseum nah*, *Piazza Venezia*, *Konstantinsbogen*, *Draufsicht* oder zu einer beschrifteten Sehenswürdigkeit. Während einer Radfahrt nicht verfügbar. |
| **Rundflug** | Die Kamera kreist automatisch um die Szene. Erneut klicken beendet den Rundflug. |
| **Beschriftung** | Beschriftungen von Sehenswürdigkeiten ein- und ausblenden. |
| **Route** | Die Routenlinie auf dem Boden ein- und ausblenden. |
| **Nacht** | Nachtmodus ein- und ausschalten (siehe Abschnitt 6). |
| **Radfahrt ▶** | Radfahrt starten (siehe Abschnitt 4). |
| **Musik ♪** | Hintergrundmusik in Endlosschleife: startet und pausiert „Eye of the Tiger“ (`data/eyeOfTheToger.mp3`, nur lokal vorhanden). Fehlt die Datei, zum Beispiel auf GitHub Pages, wählst du eine eigene Audiodatei; der Browser merkt sie sich. Shift-Klick wählt eine andere Datei. |
| **Rad 🚴 / Laufen 🏃** | Wechselt zwischen Radfahrer und Läufer. Im Läufermodus laufen auch „Last Round“ und „Pacemaker“ als Läufer, und die Geschwindigkeit folgt einer Laufphysik: dieselbe Leistung ergibt etwa ein Drittel der Radgeschwindigkeit (180 W bei 79 kg ≈ 8 km/h in der Ebene). Im Läufermodus ist überall vom Lauf statt vom Rad die Rede (Knöpfe, Kamera, Anzeige der Schrittfrequenz), das Gewichtsfeld zeigt das Gewicht des Läufers. Die Wahl bleibt gespeichert. |
| **Kamera: hinter Rad / Drohne** | Kameramodus der Radfahrt wechseln. |
| **Tempo** (Regler) | Abspielgeschwindigkeit der Radfahrt im Demo-Modus, von 1 bis 10. |
| **Screenshot 4K** | Bild mit 3840 × 2160 Pixeln speichern. |
| **Screenshot 8K** | Bild mit 7680 × 4320 Pixeln speichern. Das braucht viel Speicher und dauert länger. |

### Direktaufruf von Ansichten

Über die Adresse öffnet sich eine Ansicht direkt:

| Adresse | Ansicht |
|---|---|
| `roma3d.html#ge` | Google-Earth-Ansicht (Standard) |
| `roma3d.html#close` | Kolosseum nah |
| `roma3d.html#venezia` | Piazza Venezia |
| `roma3d.html#arco` | Konstantinsbogen |
| `roma3d.html#top` | Draufsicht |

### Weitere Adressoptionen

| Option | Wirkung |
|---|---|
| `?night` | Startet im Nachtmodus. |
| `?lang=de\|en\|it\|fr` | Setzt die Sprache. |
| `#ride` | Startet direkt die Radfahrt. |
| `?t=<Sekunden>#ride` | Startet die Radfahrt und spult die angegebene Zeit vor, z. B. `?t=60#ride`. |
| `?drone` | Startet die Radfahrt mit der Drohnenkamera. |
| `?live` | Startet direkt im Live-Ergometer-Modus (siehe Abschnitt 5). |
| `?info` | Schreibt Angaben zur Grafiklast (Draw Calls, Dreiecke) in die Browser-Konsole. |
| `?notraffic` | Schaltet den Straßenverkehr ab. |

---

### Straßenverkehr

Im Umkreis von 400 m um die Bildmitte (in der Radfahrt um den Blickpunkt beim Fahrer) herrscht mäßiger Verkehr: Kleinwagen, Limousinen, Geländewagen, Taxis, Lieferwagen, Vespas, rote Linienbusse und ab und zu ein oranger Gelenkbus der ATAC, nachts mit Scheinwerfern. Alle fahren rechts, beachten Einbahnstraßen und halten Abstand; an Kreuzungen gibt es keine Vorfahrtsregeln. Auf der Strecke der Radfahrt wird gefahren, wo die Straße breit genug ist: vom Fahrer aus gesehen in gleicher Richtung rechts von der Linie, im Gegenverkehr links davon. Die Fahrzeuge lassen Platz für Fahrer, Löwe, Last Round und Pacemaker und queren die Strecke nicht. Näher als 100 m an der Kamera erscheint und verschwindet kein Fahrzeug; nur bei einem Wechsel der Ansicht (etwa beim Start der Radfahrt) ist die neue Umgebung sofort belebt. `roma3d.html?notraffic` schaltet den Verkehr ab.

## 4. Radfahrt

Die Radfahrt (17,3 km) beginnt vor dem Vittoriano und führt über die Via del Corso und die Via del Pantheon frontal auf die Vorhalle des Pantheons zu, dann über die Engelsburg und die Via della Conciliazione quer über den Petersplatz, die Tiberinsel, durch den mittleren Durchgang des Konstantinsbogens und dicht um das Kolosseum, zum Trevi-Brunnen, dann über die Via Nazionale einmal rund um den Brunnen auf der Piazza della Repubblica, entlang der Via Marsala zur Universität La Sapienza (durch die Propyläen und um das Wasserbecken vor dem Rektorat), zurück zum Bahnhof Termini und über die Via Cavour und die Via dei Fori Imperiali direkt am Vittoriano vorbei zurück zum Start. Die Route ist als Neonlinie am Boden markiert. Die Fahrt geht Runde um Runde weiter, bis sie gestoppt wird.

### Starten und Stoppen

- **Radfahrt ▶** klicken, um zu starten. Die Schaltfläche zeigt dann **Radfahrt ❚❚**.
- Erneut klicken, um die Fahrt anzuhalten. Die Schaltfläche zeigt wieder **Radfahrt ▶**, und ein weiterer Klick setzt die Fahrt fort.
- Beim Stoppen kehrt die Kamera zur Übersichtsansicht zurück und die freie Navigation ist wieder aktiv.

### Anzeigen während der Fahrt

Oben rechts erscheinen diese Werte und ein Höhenprofil der Strecke:

- **Steigung** in Prozent
- **Geschwindigkeit** in km/h
- **Leistung** in Watt
- **Höhe** in Metern über dem Meer
- **Last Round:** Zeitabstand zum roten Geist, der ab der zweiten Runde die vorige Runde nachfährt
- **Pacemaker:** Zeitabstand zum blauen Pacemaker, der mit der Leistung aus dem Feld **Pacemaker** fährt
- **Reihenfolge:** Unter dem Minikärtchen steht, sobald das Rennen läuft, eine kleine Tabelle aller Fahrer (Du, Pacemaker, Last Round), nach zurückgelegter Strecke sortiert. Für jeden steht die Leistung in Watt und als Anteil der FTP (200 W) – bei dir der Wert der letzten rund 3 Sekunden, beim Pacemaker seine eingestellte Leistung, bei „Last Round“ der Mittelwert der vorigen Runde –, dazu Zeit- und Streckenabstand zu dir (+ = vor dir, − = hinter dir).

Die Laufschrift unten zeigt Runde, Position in der Runde und die Zeit der letzten Runde.

Der gelbe Punkt im Höhenprofil zeigt die aktuelle Position auf der Strecke.

### Kamera

- **Kamera: hinter Rad**: Die Kamera folgt dem Fahrer dicht von hinten. Ein Löwe läuft etwa 3,5 bis 4,5 m hinter dem Fahrer mit.
- **Kamera: Drohne**: Die Drohne kreist um Fahrer und Löwen; eine Umrundung dauert 36 Sekunden.

Der Wechsel zwischen beiden Modi ist fließend.

### Demo-Modus

Ohne angeschlossenen Ergometer fährt ein simulierter Fahrer die Strecke. Die Geschwindigkeit legt der Regler **Tempo** fest. Dieser Modus ist die Standardfahrt.

---

## 5. Live-Ergometer (optional)

Der Live-Modus misst die echte Trittleistung an einem angeschlossenen Ergometer und steuert dessen Widerstand nach der Steigung der Strecke.

### Voraussetzungen

- Ein Mac mit Bluetooth, wenige Meter vom Ergometer entfernt. Das Handy oder der Browser verbindet sich nicht selbst mit dem Ergometer; das übernimmt der Mac.
- Ein Ergometer mit Bluetooth Low Energy. Erprobt ist der Christopeit AX 4000, der sich als FitShow-Modul meldet (Name wie `FS-1837D8`). Andere Geräte mit dem Fitness-Standard FTMS werden ebenfalls gesucht, sind aber nicht erprobt; die Zuordnung der Widerstandsstufen 7 bis 15 ist auf den AX 4000 abgestimmt.
- Das Programm [Ergometer](https://github.com/HelmutQualtinger/Ergometer) und [uv](https://docs.astral.sh/uv/).

Ein Bluetooth-Pairing in den Systemeinstellungen ist nicht nötig und nicht sinnvoll: Das Programm sucht das Gerät selbst.

### Einmalig einrichten

1. uv installieren, falls es fehlt: `brew install uv`
2. Programm holen: `git clone https://github.com/HelmutQualtinger/Ergometer.git ~/Ergometer`
3. Das Ergometer wecken (ein paar Umdrehungen treten) und prüfen, ob der Mac es sieht:

   ```
   cd ~/Ergometer
   uv run ergometer.py --scan
   ```

   Die Liste zeigt Adresse, Signalstärke und Name; Fitnessgeräte sind mit `[fitness machine]` markiert.
4. Beim ersten Mal fragt macOS, ob das Terminal Bluetooth verwenden darf. **Erlauben.** Wurde die Frage abgelehnt: Systemeinstellungen → Datenschutz & Sicherheit → Bluetooth.

### Verbinden und starten

1. Andere Apps auf Handy, Tablet oder Computer vom Ergometer trennen (z. B. Kinomap, Rouvy). Es nimmt nur **eine** Bluetooth-Verbindung gleichzeitig an.
2. Das Ergometer wecken (ein paar Umdrehungen treten).
3. Den Server im Projektordner `~/Ergometer` starten:

   ```
   uv run ergometer.py --panel --site ~/roma
   ```

   Er sucht das Ergometer, verbindet sich und meldet „Connected to …“. Findet er es nicht, sucht er alle 30 Sekunden erneut; er muss dafür nicht neu gestartet werden.
4. Im Browser auf demselben Mac öffnen:

   ```
   http://127.0.0.1:8050/site/roma3d.html
   ```

   Mit `…/roma3d.html?live` startet der Live-Modus sofort.

Beenden mit `Ctrl+C`; eine laufende Aufzeichnung wird dabei gespeichert. Es kann nur ein Server laufen (sonst „Address already in use“).

Wird nicht das richtige Gerät gefunden, lässt es sich festlegen:

| Option | Wirkung |
|---|---|
| `--name TEXT` | Sucht ein Gerät, dessen Name `TEXT` enthält, z. B. `--name FS-1837`. |
| `--address ID` | Verbindet mit genau diesem Gerät (auf dem Mac eine UUID aus `--scan`). |
| `--timeout S` | Suchdauer in Sekunden (Standard 10). |
| `--port N` | Anderer Port; die Adresse im Browser ändert sich entsprechend. |

Auf GitHub Pages, einem anderen Webserver oder direkt über `file://` läuft die Seite im Demo-Modus; ein rotes Band über der Statuszeile meldet „Ergometer-Server nicht erreichbar“.

### Bedienung

1. **Live-Ergometer** klicken. Der Modus startet einen Lauf auf dem Server, damit die Fahrt protokolliert wird.
2. Das **Gewicht** (Standard 88 kg) eintragen. Es wird gespeichert und fließt in die Physik der Fahrt ein.
3. Das Rennen beginnt mit dem ersten Tritt. Vorher wartet der Fahrer an der Startlinie.
4. Der Widerstand des Ergometers passt sich der Steigung der nächsten 100 m an. Die Anzeige **Widerstand** zeigt die aktuelle Stufe (7 bis 15).
5. **Pause ❚❚** oder die Leertaste (außerhalb von Eingabefeldern) hält das Rennen an und setzt den Widerstand auf die niedrigste Stufe.
6. **Speichern ⤓** lädt die Fahrt seit dem Rennstart als CSV-Datei (`roma-ride-<Startzeit>.csv`) herunter. Die Datei enthält pro Sekunde Zeit, Runde, Strecke, Tempo, Leistung, Trittfrequenz, Widerstand, Puls, Steigung, Höhe, Position sowie die Abstände zu den Vergleichsfahrern.

### Vergleichsfahrer

- **Geist (rot):** Ab der zweiten Runde fährt die vorherige Runde des Fahrers als durchscheinende rote Figur nebenher. **Last Round** zeigt den Zeitunterschied. Auch die normale Radfahrt fährt Runde um Runde, der Geist erscheint dort ebenfalls ab der zweiten Runde.
- **Pacemaker (blau):** Eine Figur fährt mit konstanter Leistung, die im Feld **Pacemaker** (Standard 150 W) eingestellt wird, auch in der normalen Radfahrt. Die Anzeige **Pacemaker** zeigt den Zeitunterschied in beide Richtungen. Zu jeder neuen Runde wird der Pacemaker wieder auf die Position des Fahrers gesetzt.

### Zusatzanzeigen im Live-Modus

- **Trittfrequenz** in U/min
- **Runde**: aktuelle Runde und Rundenzeit

### Wenn der Ergometer fehlt

Solange keine Verbindung besteht, zeigt ein rotes Band über der Statuszeile den Grund: „Ergometer-Server nicht erreichbar“, „Ergometer nicht verbunden“ oder „keine Daten vom Ergometer“ (nach 3 Sekunden ohne Messwerte). Es verschwindet mit dem ersten Messwert. Ist kein Ergometer verbunden, nach 30 Sekunden ohne Messwerte oder bei abgebrochener Verbindung wechselt die Anzeige in den Demo-Modus. Der erste Tritt mit Messwert schaltet automatisch wieder auf Live.

---

## 6. Nachtmodus

**Nacht** schaltet Himmel, Licht und Beleuchtung um:

- Sternenhimmel mit Mond
- beleuchtete Fenster und Schaufenster; einzelne Fenster gehen nach und nach an und aus
- Straßenlaternen mit Lichtkegeln
- angestrahltes Kolosseum, Vittoriano, Pantheon, Trevi-Brunnen, Spanische Treppe mit Trinità dei Monti, Piazza del Popolo, Santa Maria Maggiore und die Città Universitaria der Sapienza
- Lasershow über dem Kolosseum (Ansicht `roma3d.html?night#laser`). Dazu spielt sphärische Weltraummusik, die die Seite selbst erzeugt (ohne Internet und ohne Datei); die Akkorde wechseln mit den Figuren der Laser. Sie startet erst nach einem ersten Klick in die Seite; **Musik** schaltet sie aus und ein
- Feuerwerk über der Universität La Sapienza (Ansicht `roma3d.html?night#fireworks`; auch während der Radfahrt am Campus zu sehen). Dazu spielt `data/fireworks.mp3` (von pixabay.com). Fehlt die Datei, spielt Händels *Feuerwerksmusik* (Orgelaufnahme von Paul Ayres, CC0, von Wikimedia Commons; Internetverbindung nötig). Sie startet erst nach einem ersten Klick in die Seite; **Musik** schaltet sie aus und ein

Am Tag steht dafür je ein Regenbogen über der Universität La Sapienza (Ansicht `roma3d.html#rainbow`) und über dem Kolosseum (`roma3d.html#laser`).

**Hymne am Vittoriano:** Ist das Vittoriano im Bild (bis 700 m, freie Sicht), spielt die italienische Nationalhymne *Fratelli d'Italia* (U.S. Navy Band, gemeinfrei, von Wikimedia Commons; Internetverbindung nötig), bei Tag und Nacht. Sie startet erst nach einem ersten Klick in die Seite; **Musik** schaltet sie aus und ein. Näher als 150 m am Balkon des Palazzo Venezia hat dessen Musik Vorrang.

**Musik der Orte:** Am Balkon des Palazzo Venezia, beim Feuerwerk, bei der Lasershow und am Vittoriano spielt jeweils ein eigenes Stück. Endet es, weil der Ort nicht mehr im Bild ist, läuft die vorher gewählte Musik (**Musik ♪**) an derselben Stelle weiter; lief vorher nichts, bleibt es still.

Die Radfahrt funktioniert im Nachtmodus wie am Tag. Ein Scheinwerfer an der Kamera leuchtet dabei den Radfahrer und den Löwen an.

---

## 7. Screenshots

- **Screenshot 4K** und **Screenshot 8K** rendern die aktuelle Ansicht in hoher Auflösung und laden sie als Bilddatei herunter.
- Für eine gute Aufnahme vorher die gewünschte Ansicht, Beschriftung und Tageszeit einstellen.

---

## 8. Tipps und Fehlerbehebung

| Problem | Abhilfe |
|---|---|
| Die Szene bleibt bei „Szene wird aufgebaut …“ hängen | Seite neu laden. Der Browser braucht WebGL; ein Test ist unter https://get.webgl.org möglich. |
| Die Bildrate ist niedrig | Die Ansicht „Kolosseum nah“ oder den Nachtmodus ausschalten. Die Auflösung passt sich automatisch an. |
| Die Radfahrt startet nicht oder hängt | Die Fahrt mit **Radfahrt** stoppen und neu starten. |
| Der Live-Modus läuft als Demo | Prüfen, ob der Ergometer-Server läuft und die Seite über `http://127.0.0.1:8050/site/roma3d.html` geöffnet wurde. |
| „Ergometer nicht verbunden“ oder „Ergometer not found“ | Ein paar Umdrehungen treten, andere Apps vom Ergometer trennen, Bluetooth am Mac einschalten, Abstand verringern; mit `--scan` prüfen, ob das Gerät erscheint. |
| `--scan` findet nichts | In den Systemeinstellungen unter Datenschutz & Sicherheit → Bluetooth dem Terminal den Zugriff erlauben. |
| Verbunden, aber die Werte stehen still | Das Ergometer ist eingeschlafen. Server beenden, treten und neu starten. |
| Die Schrift ist nicht in der richtigen Sprache | Im Auswahlfeld die Sprache wechseln oder `?lang=` in der Adresse setzen. |

---

## 9. Quellen

Kartendaten © [OpenStreetMap](https://www.openstreetmap.org/copyright)-Mitwirkende, ODbL. Three.js r0.165 wird von jsDelivr geladen.
