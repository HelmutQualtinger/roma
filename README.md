# Kolosseum 3D

🇩🇪 Deutsch · [🇬🇧 English](#english)

Ein Three.js-Modell der Innenstadt von Rom auf einer einzigen Seite: ein Ausschnitt von 3 × 3 km rund um das Kolosseum, erstellt aus OpenStreetMap-Daten und SRTM-Geländedaten. Es enthält ein prozedural erzeugtes Kolosseum und Vittoriano sowie eine animierte Radfahrt von der Piazza Venezia am Circo Massimo entlang zum Kolosseum, um das Kolosseum herum, die Via Cavour hinauf zum Bahnhof Termini und über die Piazza della Repubblica und die Via Nazionale zurück. Die Route ist als Neonlinie auf dem Boden eingezeichnet. Eine Anzeige zeigt dabei Steigung, Geschwindigkeit, Leistung und Höhe.

![Übersicht des Modells](docs/ge.png)

![Radfahrt mit Anzeige](docs/ride.png)

## Starten

Online: **https://helmutqualtinger.github.io/roma/** (z. B. `?lang=en`, `#ride`, `?night`)

Lokal:

```
open roma3d.html
```

Ein Server oder Build-Schritt ist nicht nötig. Three.js r0.165 wird von jsDelivr geladen, die Szenendaten stehen in `scene.js`.

## Ansichten und Bedienung

Die Schaltflächen oben bieten:

| Schaltfläche | Funktion |
|---|---|
| Orte … (Auswahlliste) | Kamera fliegt zu einer Ansicht (Google-Earth-Ansicht, Kolosseum nah, Piazza Venezia, Konstantinsbogen, Draufsicht) oder zu einer beschrifteten Sehenswürdigkeit |
| Rundflug | Kreisflug um die Szene |
| Beschriftung | Beschriftungen ein- und ausblenden |
| Radfahrt ▶ | Radfahrt starten |
| Route | Routenlinie ein- und ausblenden |
| Nacht | Nachtmodus mit Sternenhimmel, Mond, Straßenlaternen, beleuchteten Fenstern und angestrahlten Monumenten |
| Kamera | Kameramodus der Radfahrt wechseln |
| Tempo | Abspielgeschwindigkeit der Radfahrt |
| Screenshot 4K / 8K | Bild in hoher Auflösung speichern |
| 🇩🇪 🇬🇧 🇮🇹 🇫🇷 | Sprache der Oberfläche |

Die Kamera lässt sich bis unter die Horizontale drehen, um in den Himmel zu schauen (nachts Sterne und Mond).

Ein URL-Hash öffnet eine Ansicht direkt: `#ge`, `#close`, `#venezia`, `#arco`, `#top`. `?t=<Sekunden>#ride` startet die Radfahrt und spult sie um die angegebene Zeit vor. `?night` schaltet den Nachtmodus ein, `?info` gibt Draw Calls und Dreiecke in der Browser-Konsole aus.

## Daten neu erzeugen

Eingaben sind ein Overpass-Export (`data/osm.json`) und Terrarium-Höhenkacheln (`data/tiles/`). Die Schritte müssen in dieser Reihenfolge laufen, weil jeder `data/scene.json` und `scene.js` neu schreibt:

```
cd data && python3 process.py && python3 route.py osm.json scene.json ../scene.js && python3 terrain.py
```

`terrain.py` benötigt numpy und Pillow.

| Skript | Ergebnis |
|---|---|
| `process.py` | Gebäude, Straßen und Flächennutzung, projiziert in lokale Meter um das Kolosseum |
| `route.py` | Radroute per Dijkstra über das OSM-Straßennetz, bevorzugt Fahrbahnen |
| `terrain.py` | Höhenmodell ohne Gebäude, mit eingearbeiteten Straßenhöhen |

## Datenquellen

- Kartendaten © [OpenStreetMap](https://www.openstreetmap.org/copyright)-Mitwirkende, ODbL
- Höhendaten: SRTM über [Terrarium-Kacheln](https://registry.opendata.aws/terrain-tiles/)


---

# Colosseum 3D <a id="english"></a>

[🇩🇪 Deutsch](#kolosseum-3d) · 🇬🇧 English

A single-page Three.js model of central Rome: a 3 × 3 km area around the Colosseum, built from OpenStreetMap data and SRTM terrain. It contains a procedurally generated Colosseum and Vittoriano, and an animated bike ride from Piazza Venezia along the Circus Maximus to the Colosseum, round the Colosseum, up Via Cavour to Termini station and back via Piazza della Repubblica and Via Nazionale. The route is drawn on the ground as a neon line. A display shows gradient, speed, power and altitude during the ride.

![Overview of the model](docs/ge.png)

![Bike ride with display](docs/ride.png)

## Getting started

Online: **https://helmutqualtinger.github.io/roma/** (e.g. `?lang=en`, `#ride`, `?night`)

Locally:

```
open roma3d.html
```

No server or build step is needed. Three.js r0.165 is loaded from jsDelivr, and the scene data is in `scene.js`.

## Views and controls

The buttons at the top offer:

| Button | Function |
|---|---|
| Places … (drop-down) | Flies the camera to a view (Google Earth view, Colosseum close-up, Piazza Venezia, Arch of Constantine, top view) or to a labelled landmark |
| Fly-around | Circles the scene |
| Labels | Show or hide the labels |
| Bike ride ▶ | Start the bike ride |
| Route | Show or hide the route line |
| Night | Night mode with starry sky, moon, street lamps, lit windows and floodlit monuments |
| Camera | Switch the camera mode of the ride |
| Speed | Playback speed of the ride |
| Screenshot 4K / 8K | Save a high-resolution image |
| 🇩🇪 🇬🇧 🇮🇹 🇫🇷 | Interface language |

The camera can be tilted below the horizontal to look at the sky (stars and moon at night).

A URL hash opens a view directly: `#ge`, `#close`, `#venezia`, `#arco`, `#top`. `?t=<seconds>#ride` starts the ride and fast-forwards it by that many seconds. `?night` switches on night mode, `?info` prints draw calls and triangles to the browser console.

## Regenerating the data

The inputs are an Overpass export (`data/osm.json`) and Terrarium elevation tiles (`data/tiles/`). The steps must run in this order, because each one rewrites `data/scene.json` and `scene.js`:

```
cd data && python3 process.py && python3 route.py osm.json scene.json ../scene.js && python3 terrain.py
```

`terrain.py` needs numpy and Pillow.

| Script | Result |
|---|---|
| `process.py` | Buildings, roads and land use, projected to local metres around the Colosseum |
| `route.py` | Bike route by Dijkstra over the OSM street network, preferring carriageways |
| `terrain.py` | Elevation model without buildings, with street heights burned in |

## Data sources

- Map data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, ODbL
- Elevation data: SRTM via [Terrarium tiles](https://registry.opendata.aws/terrain-tiles/)
