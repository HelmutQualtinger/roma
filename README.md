# Kolosseum 3D

🇩🇪 Deutsch · [🇬🇧 English](#english)

Ein Three.js-Modell der Innenstadt von Rom auf einer einzigen Seite: ein Ausschnitt von 6,8 × 4 km, vom Petersdom im Westen über Termini bis zum Campus der Sapienza im Osten und im Norden bis zur Porta del Popolo, erstellt aus OpenStreetMap-Daten und SRTM-Geländedaten und zentriert auf das Kolosseum. Die Oberfläche gibt es auf Deutsch, Englisch, Italienisch und Französisch.

![Übersicht des Modells](docs/ge.png)

![Radfahrt mit Anzeige](docs/ride.png)

[![Video: Nachtfahrt in 10-fachem Tempo (YouTube)](https://img.youtube.com/vi/14uotHtgsno/maxresdefault.jpg)](https://www.youtube.com/watch?v=14uotHtgsno)

## Inhalt

**Prozedural modellierte Bauwerke** (alles andere sind OSM-Gebäude): Kolosseum, Vittoriano, Pantheon, Trevi-Brunnen, Forum Romanum (Triumphbögen des Septimius Severus und des Titus, Saturntempel, Phokassäule), Palazzo Venezia mit dem Balkon, Botteghe Oscure 4 mit wehender roter Fahne, Spanische Treppe mit Trinità dei Monti, Piazza del Popolo, Santa Maria Maggiore, Petersdom mit Kolonnaden und Engelsburg sowie die Città Universitaria (Propyläen, Rettorato, Minerva). Nachts werden sie angestrahlt.

**Die Radfahrt** (Radfahrer oder Läufer, jeweils als Gladiator, dazu ein Löwe) führt auf einer Runde von 18,7 km vom Vittoriano die Via del Corso hinauf zum Pantheon, zum Trevi-Brunnen, zur Spanischen Treppe, einmal um die Piazza del Popolo, am Petersplatz und an der Engelsburg vorbei, durch den Konstantinsbogen und um das Kolosseum, über die Piazza della Repubblica zur Sapienza und über Termini und die Via dei Fori Imperiali zurück. Die Route ist als Neonlinie auf den Boden gezeichnet. Eine Anzeige zeigt Steigung, Geschwindigkeit, Leistung und Höhe, dazu Höhenprofil, Karte und eine Rangliste gegen den Pacemaker und die letzte Runde (Geist).

**Lebendige Szene:** Verkehr (Autos, Vespas, Busse), ein Raddampfer auf dem Tiber mit Klappbrücken, Feuerwerk und Laser-Show nachts, Regenbögen tagsüber, wechselnde Beleuchtung in den Fenstern, Musik je nach Ansicht.

**Live-Ergometer:** Mit dem Ergometer-Server (`~/Ergometer`) fährt die gemessene Leistung die Radfahrt und der Widerstand folgt der Steigung. Ohne Server läuft der Modus als Demo.

## Starten

Online: **https://helmutqualtinger.github.io/roma/** (z. B. `?lang=en`, `#ride`, `?night`)

Lokal:

```
open roma3d.html
```

Ein Server oder Build-Schritt ist nicht nötig. Three.js r0.165 wird von jsDelivr geladen, die Szenendaten stehen in `scene.js`.

## Bedienung

Zwei verschiebbare Fenster: Einstellungen (Schaltflächen) und Status (Werte der Radfahrt). Beide lassen sich über die Kopfzeile verschieben und minimieren. Rechtsklick öffnet die Ansicht in Google Earth, ein Klick fliegt zum angeklickten Punkt.

| Schaltfläche | Funktion |
|---|---|
| Orte … | Kamera fliegt zu einer Ansicht oder zu einer beschrifteten Sehenswürdigkeit |
| Rundflug | Kreisflug um die Szene |
| Beschriftung | Beschriftungen ein- und ausblenden |
| Rad / Laufen | Radfahrer oder Läufer |
| Radfahrt ▶ | Radfahrt starten (Runde um Runde) |
| Live-Ergometer | Radfahrt mit gemessener Leistung |
| Route | Routenlinie ein- und ausblenden |
| Nacht | Nachtmodus mit Sternenhimmel, Mond, Laternen, Fenstern und angestrahlten Monumenten |
| Fischauge | Weitwinkelverzerrung ein- und ausschalten |
| Tour ▶ | Automatische Tour |
| Musik ♪ | Hintergrundmusik (Shift-Klick: eigene Datei) |
| Kamera | Hinter dem Rad oder Drohne |
| Tempo | Zeitraffer der Radfahrt (1 bis 10) |
| Screenshot 4K / 8K | Bild in hoher Auflösung speichern |
| 🇩🇪 🇬🇧 🇮🇹 🇫🇷 | Sprache der Oberfläche |

Ein URL-Hash öffnet eine Ansicht direkt, zum Beispiel `#ge`, `#close`, `#top`, `#venezia`, `#arco`, `#forum`, `#spagna`, `#popolo`, `#maggiore`, `#sapienza`, `#balkon`, `#botteghe`, `#laser`, `#fireworks`. Parameter: `?lang=de|en|it|fr`, `?night`, `?run`, `?drone`, `?live`, `?notraffic`, `?nofisheye`, `?t=<Sekunden>#ride` (Radfahrt vorspulen) und `?info` (Draw Calls und Ladezeiten in der Konsole).

## Live-Ergometer verbinden

Die Seite spricht nicht selbst mit dem Ergometer, sondern mit dem Ergometer-Server aus [github.com/HelmutQualtinger/Ergometer](https://github.com/HelmutQualtinger/Ergometer). Er verbindet sich per Bluetooth LE mit dem Christopeit AX 4000 und liefert Leistung, Trittfrequenz und Widerstand an die Seite.

1. Server einmalig einrichten (braucht einen Mac mit Bluetooth und [uv](https://docs.astral.sh/uv/)):

   ```
   brew install uv
   git clone https://github.com/HelmutQualtinger/Ergometer.git ~/Ergometer
   cd ~/Ergometer && uv run ergometer.py --scan
   ```

   Vorher ein paar Umdrehungen treten, damit das Ergometer aufwacht. Beim ersten Mal erlaubt man dem Terminal die Bluetooth-Nutzung.

2. Server mit der Seite zusammen starten (hier liegt das Projekt in `~/roma`):

   ```
   cd ~/Ergometer
   uv run ergometer.py --panel --site ~/roma
   ```

3. Die Seite **über den Server** öffnen, nicht als Datei und nicht von GitHub Pages: `http://127.0.0.1:8050/site/roma3d.html` (mit `?live` startet der Modus sofort).
4. **Live-Ergometer** anklicken und treten. Das Rennen beginnt mit dem ersten Pedaltritt. Die gemessene Leistung treibt den Radfahrer, die Pedale drehen mit der echten Trittfrequenz, und der Widerstand folgt der Steigung der Strecke (Stufen 7 bis 15). Das Gewicht (Fahrer und Rad) stellt man im Feld **Gewicht** ein. **Pause** und **Speichern ⤓** (Fahrt als CSV) stehen daneben.

Ist der Server nicht erreichbar, erscheint ein rotes Banner, und der Modus läuft als Demo mit simuliertem Fahrer. Ab dem ersten Pedaltritt schaltet er auf Live um.

## Daten neu erzeugen

Eingaben sind ein Overpass-Export (`data/osm.json`), die Tiber-Linien (`data/water.json`) und Terrarium-Höhenkacheln (`data/tiles/`). Die Schritte müssen in dieser Reihenfolge laufen, weil jeder `data/scene.json` und `scene.js` neu schreibt:

```
cd data && python3 process.py && python3 route.py osm.json scene.json ../scene.js && python3 terrain.py
```

`terrain.py` benötigt numpy und Pillow.

| Skript | Ergebnis |
|---|---|
| `process.py` | Gebäude, Straßen, Flüsse und Flächennutzung, projiziert in lokale Meter um das Kolosseum |
| `route.py` | Radroute per Dijkstra über das OSM-Straßennetz, bevorzugt Fahrbahnen; öffnet Gebäude, durch die die Route führt |
| `terrain.py` | Höhenmodell ohne Gebäude, mit eingearbeiteten Straßenhöhen, Tiberbett, Platzebenen und Rampen |

Eine ausführliche Beschreibung der Architektur steht in `CLAUDE.md`.

## Datenquellen

- Kartendaten © [OpenStreetMap](https://www.openstreetmap.org/copyright)-Mitwirkende, ODbL
- Höhendaten: SRTM über [Terrarium-Kacheln](https://registry.opendata.aws/terrain-tiles/)
- Proportionen und Details der Bauwerke nach Fotos von Wikimedia Commons (geschätzt, nicht vermessen)


---

# Colosseum 3D <a id="english"></a>

[🇩🇪 Deutsch](#kolosseum-3d) · 🇬🇧 English

A single-page Three.js model of central Rome: a 6.8 × 4 km area from St Peter's in the west past Termini to the Sapienza campus in the east and north to Porta del Popolo, centred on the Colosseum and built from OpenStreetMap data and SRTM terrain. The interface is available in German, English, Italian and French.

![Overview of the model](docs/ge.png)

![Bike ride with display](docs/ride.png)

[![Video: night ride at 10× speed (YouTube)](https://img.youtube.com/vi/14uotHtgsno/maxresdefault.jpg)](https://www.youtube.com/watch?v=14uotHtgsno)

## What is in it

**Procedurally modelled landmarks** (everything else is OSM buildings): the Colosseum, the Vittoriano, the Pantheon, the Trevi Fountain, the Roman Forum (arches of Septimius Severus and Titus, Temple of Saturn, Column of Phocas), Palazzo Venezia with its balcony, Botteghe Oscure 4 with a waving red flag, the Spanish Steps with Trinità dei Monti, Piazza del Popolo, Santa Maria Maggiore, St Peter's with its colonnades and Castel Sant'Angelo, and the Città Universitaria (propylaea, Rettorato, Minerva). They are floodlit at night.

**The ride** (cyclist or runner, each as a gladiator, with a lion) is an 18.7 km loop from the Vittoriano up Via del Corso to the Pantheon, the Trevi Fountain, the Spanish Steps, once round Piazza del Popolo, past St Peter's Square and Castel Sant'Angelo, through the Arch of Constantine and round the Colosseum, via Piazza della Repubblica to La Sapienza and back past Termini and along Via dei Fori Imperiali. The route is drawn on the ground as a neon line. A display shows gradient, speed, power and altitude, plus an elevation profile, a map and a ranking against the pacemaker and the last lap (ghost).

**A living scene:** traffic (cars, Vespas, buses), a paddle steamer on the Tiber with bascule bridges, fireworks and a laser show at night, rainbows by day, windows that switch on and off, and music that depends on the view.

**Live ergometer:** with the ergometer server (`~/Ergometer`) the measured power drives the ride and the resistance follows the gradient. Without the server the mode runs as a demo.

## Getting started

Online: **https://helmutqualtinger.github.io/roma/** (e.g. `?lang=en`, `#ride`, `?night`)

Locally:

```
open roma3d.html
```

No server or build step is needed. Three.js r0.165 is loaded from jsDelivr, and the scene data is in `scene.js`.

## Controls

Two floating windows: settings (buttons) and status (ride values). Both can be dragged and minimised by their header. A right click opens the view in Google Earth, a click flies to the clicked point.

| Button | Function |
|---|---|
| Places … | Flies the camera to a view or to a labelled landmark |
| Fly-around | Circles the scene |
| Labels | Show or hide the labels |
| Bike / Run | Cyclist or runner |
| Bike ride ▶ | Start the ride (lap after lap) |
| Live ergometer | Ride with measured power |
| Route | Show or hide the route line |
| Night | Night mode with starry sky, moon, lamps, windows and floodlit monuments |
| Fisheye | Switch the wide-angle distortion on or off |
| Tour ▶ | Automatic tour |
| Music ♪ | Background music (Shift-click: your own file) |
| Camera | Behind the bike, or drone |
| Speed | Time-lapse of the ride (1 to 10) |
| Screenshot 4K / 8K | Save a high-resolution image |
| 🇩🇪 🇬🇧 🇮🇹 🇫🇷 | Interface language |

A URL hash opens a view directly, for example `#ge`, `#close`, `#top`, `#venezia`, `#arco`, `#forum`, `#spagna`, `#popolo`, `#maggiore`, `#sapienza`, `#balkon`, `#botteghe`, `#laser`, `#fireworks`. Parameters: `?lang=de|en|it|fr`, `?night`, `?run`, `?drone`, `?live`, `?notraffic`, `?nofisheye`, `?t=<seconds>#ride` (fast-forward the ride) and `?info` (draw calls and load times in the console).

## Connecting the live ergometer

The page does not talk to the ergometer itself, but to the ergometer server from [github.com/HelmutQualtinger/Ergometer](https://github.com/HelmutQualtinger/Ergometer). It connects to the Christopeit AX 4000 over Bluetooth LE and passes power, cadence and resistance to the page.

1. Set the server up once (needs a Mac with Bluetooth and [uv](https://docs.astral.sh/uv/)):

   ```
   brew install uv
   git clone https://github.com/HelmutQualtinger/Ergometer.git ~/Ergometer
   cd ~/Ergometer && uv run ergometer.py --scan
   ```

   Pedal a few turns first so that the ergometer wakes up. The first time, allow the terminal to use Bluetooth.

2. Start the server together with the page (here the project is in `~/roma`):

   ```
   cd ~/Ergometer
   uv run ergometer.py --panel --site ~/roma
   ```

3. Open the page **through the server**, not as a file and not from GitHub Pages: `http://127.0.0.1:8050/site/roma3d.html` (with `?live` the mode starts at once).
4. Click **Live ergometer** and pedal. The race starts with the first pedal stroke. The measured power drives the rider, the pedals turn with the real cadence, and the resistance follows the gradient of the route (levels 7 to 15). Set the weight (rider and bike) in the **Weight** field. **Pause** and **Save ⤓** (the ride as CSV) are next to it.

If the server cannot be reached, a red banner appears and the mode runs as a demo with a simulated rider. It switches to live at the first pedal stroke.

## Regenerating the data

The inputs are an Overpass export (`data/osm.json`), the Tiber centre lines (`data/water.json`) and Terrarium elevation tiles (`data/tiles/`). The steps must run in this order, because each one rewrites `data/scene.json` and `scene.js`:

```
cd data && python3 process.py && python3 route.py osm.json scene.json ../scene.js && python3 terrain.py
```

`terrain.py` needs numpy and Pillow.

| Script | Result |
|---|---|
| `process.py` | Buildings, roads, rivers and land use, projected to local metres around the Colosseum |
| `route.py` | Bike route by Dijkstra over the OSM street network, preferring carriageways; cuts open buildings the route runs through |
| `terrain.py` | Elevation model without buildings, with street heights, the Tiber bed, level squares and ramps burned in |

A detailed description of the architecture is in `CLAUDE.md`.

## Data sources

- Map data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, ODbL
- Elevation data: SRTM via [Terrarium tiles](https://registry.opendata.aws/terrain-tiles/)
- Proportions and details of the landmarks follow Wikimedia Commons photos (estimated, not surveyed)
