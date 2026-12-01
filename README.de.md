# German Jewish Bible Commentary

<table>
  <tr><td align="center"><img src="portraits/philippson.jpg" alt="Ludwig Philippson" height="140"><br>Ludwig Philippson</td><td align="center"><img src="portraits/herxheimer.jpg" alt="Salomon Herxheimer" height="140"><br>Salomon Herxheimer</td><td align="center"><img src="portraits/zunz.jpg" alt="Leopold Zunz" height="140"><br>Leopold Zunz</td><td align="center"><img src="portraits/mendelssohn.jpg" alt="Moses Mendelssohn" height="140"><br>Moses Mendelssohn</td></tr>
  <tr><td align="center"><img src="portraits/samson_raphael_hirsch.jpg" alt="Samson Raphael Hirsch" height="140"><br>Samson Raphael Hirsch</td><td align="center"><img src="portraits/julius_hirsch.jpg" alt="Julius Hirsch" height="140"><br>Julius Hirsch</td><td align="center"><img src="portraits/joseph_breuer.jpg" alt="Joseph Breuer" height="140"><br>Joseph Breuer</td><td align="center"><img src="portraits/raphael_breuer.jpg" alt="Raphael Breuer" height="140"><br>Raphael Breuer</td></tr>
  <tr><td align="center"><img src="portraits/wolf.jpg" alt="Benedikt Pinchas Wolf" height="140"><br>Benedikt Pinchas Wolf</td><td align="center"><img src="portraits/goldschmidt.jpg" alt="Lazarus Goldschmidt" height="140"><br>Lazarus Goldschmidt</td><td align="center"><img src="portraits/hoffmann.jpg" alt="David Zvi Hoffmann" height="140"><br>David Zvi Hoffmann</td><td align="center"><img src="portraits/bamberger.jpg" alt="Selig Pinchas Bamberger" height="140"><br>Selig Pinchas Bamberger</td></tr>
</table>

[English](README.md) · **Deutsch**

Jüdische deutsche Übersetzungen, Kommentare und deutsche Interlinear-Wortzuordnungen aus [Safran](https://github.com/mitkin89/Safran), zusammengestellt und redaktionell bearbeitet von **Igor Mendel Itkin**. Volltexte, Abbildungen, Quellenmetadaten und Korrekturprotokolle bleiben erhalten.

**265 Textdateien · 148 Werktitel · 59 überlieferte Ausgabentitel · 75.585 zugeordnete Verszeilen · 1.027.683 Wortgruppen.**

Die Auswahl umfasst **deutsche Bibelübersetzungen, Bibelkommentare und ihre Interlinear-Zuordnungen**: 264 öffentliche Safran-Textdateien und die ausdrücklich ergänzte Sefaria-Ausgabe **Raschi zu Bereschit/Genesis**, deutsch von Selig Bamberger (1922), bearbeitet von Igor Itkin. Raschi ist damit zu allen fünf Torabüchern enthalten. Die vorhandenen Hertz-Kommentare behandeln **Exodus, Numeri und Deuteronomium**.

Talmud, Mischna, Midraschim, Mischne Tora und historische Werke gehören nicht zur Haupttextauswahl dieses Repositories.

## Inhalt

| Bereich | Inhalt |
| --- | --- |
| `texts/` | 265 deutsche Textdateien mit 141.003 nichtleeren Abschnitten; ursprüngliche Strukturen und HTML |
| `interlinear/` | 120 Buch-/Reihendateien in neun deutschen Interlinear-Reihen |
| `base/` | Hebräische OSHB-/Westminster-Wortfolgen für die 39 zugeordneten biblischen Bücher |
| Eingebettete Abbildungen | Alle 507 ursprünglichen Bildvorkommen in den Text-JSON-Dateien |
| `portraits/` | 12 unveränderte Porträts mit Zuordnungsmetadaten |
| `references/` | 150 vorhandene TSV-Verweisdateien; keine Volltexte der verlinkten Werke |
| `outlines/` | 39 vorhandene Gliederungen |
| `editorial/` | Prüfberichte, Korrekturen, Quellenabgleiche und begründete Beibehaltungen |
| `source-tools/` | Archivierte Interlinear-Skripte, Zuordnungsquellen und Prüfnotizen |

Die neun Reihen sind **Zunz, Breuer, Philippson, Herxheimer, Goldschmidt, Hirsch, Julius Hirsch, Wolf und Mendelssohn**. Umschrift-/Phonetik-Reihen und private Ausgaben sind ausgeschlossen. Jede Textdatei steht in [catalog.json](catalog.json); eine Übersicht der Ausgabentitel bietet [docs/EDITIONS.md](docs/EDITIONS.md).

Die ergänzte Raschi-/Bamberger-Fassung ist in [sources/sefaria/manifest.json](sources/sefaria/manifest.json) dokumentiert. Das überlieferte Sprachfeld lautet `en`; Sefaria verzeichnet ausdrücklich die tatsächliche Sprache `de`.

## Daten verwenden

Die Textdateien behalten `title`, `versionTitle`, Quellenmetadaten und die ursprüngliche `text`-Struktur. Je nach Werk besteht `text` aus verschachtelten Listen oder benannten Werkteilen mit Listen. Leere Referenzpositionen bleiben erhalten. Überlieferte Sprachfelder wie `English` oder `en` werden nicht stillschweigend verändert; der Katalog nennt die tatsächliche Textsprache `de`.

Interlinear-Gruppen verbinden deutsche Wörter mit **ab 1 gezählten Positionen** in der hebräischen Wortliste. `1:1` bezeichnet Kapitel 1, Vers 1. Zunz, Genesis 1:1 beginnt beispielsweise so:

```json
[[[1], "Im Anfang"], [[2], "schuf"], [[3], "Gott"]]
```

Eine leere Indexliste bedeutet: Dieser deutschen Gruppe ist kein hebräisches Wort zugeordnet. Mehrere Positionen können zu einer deutschen Gruppe gehören; die Wortfolge muss nicht übereinstimmen. `translation_id` verweist auf die genaue Ausgabe im Katalog, `base_file` auf die hebräische Wortfolge. Die Zuordnung behauptet keine durchgehende grammatische Gleichheit beider Sprachen. Überlieferte Prüfnotizen stehen unter `source-tools/interlinear/`.

Die Korrekturberichte verwenden Safran-Dateipfade und Referenzen. Ihr `source_file` beziehungsweise `source` entspricht dem Feld `source` eines Katalogeintrags; dessen `file` nennt die exportierte Datei.

## Prüfung und Grenzen

Der archivierte technische Safran-Prüflauf umfasst alle 419 öffentlichen deutschen Textdateien und damit mehr Werke als dieses Repository. Die Berichte bleiben unverändert erhalten; nicht jedes darin erwähnte Werk ist Teil dieser Auswahl. Eindeutige OCR-Fehler, beschädigte Formatierung und falsch zugeordnete Kommentare wurden korrigiert. Vermischte Philippson-Blöcke und bestimmte Kapitelwechsel wurden rekonstruiert oder neu zugeordnet; Herxheimers Psalmen 45–53 wurden anhand der Druckseiten 61–73 abgeglichen. Alle Abbildungen bleiben erhalten, darunter die 27 vollständigen ursprünglichen Bild-/Beschriftungsblöcke der vier gelieferten Philippson-Korrekturdateien.

Dies ist **kein vollständiges manuelles Korrektorat jedes Satzes gegen seine Druckvorlage** und keine kritische Ausgabe. Historische Rechtschreibung bleibt erhalten. Unsichere Lesarten und echte Wiederholungen werden nicht stillschweigend entfernt. Siehe [Prüfdokumentation](editorial/README.md) und [begründete Entscheidungen](editorial/reports/german-review-decisions.json).

## Nachvollziehbarkeit

Der Safran-Anteil beruht auf Commit [`e4f755c`](https://github.com/mitkin89/Safran/commit/e4f755c629c9cb6ee380d350359d413b9f8942ab), Unterordner `app/`. [manifest.json](manifest.json) enthält SHA-256-Prüfsummen aller Quelleingaben und aller 854 exportierten Dateien.

Eine eigenständige Kopie lässt sich mit Python ab Version 3.9 prüfen; Safran und Netzwerkzugriff sind dafür nicht erforderlich:

```sh
python3 scripts/validate.py
```

Aus einem sauberen, committeten Safran-Stand aktualisieren:

```sh
python3 scripts/sync_safran.py /pfad/zu/Safran
python3 scripts/validate.py
```

Der Safran-Export akzeptiert ausschließlich getrackte öffentliche Quellen und weist veränderte Quelleingaben zurück. Die gesonderte Sefaria-Ergänzung bleibt unter `sources/sefaria/` bytegetreu erhalten; `sources/sefaria/manifest.json` enthält URL, Abrufdatum, Editionsmetadaten und SHA-256-Prüfsumme. Die Validierung prüft Prüfsummen, Textstrukturen, Ausgabenzuordnungen, sämtliche 507 eingebetteten Bilder, alle 75.585 zugeordneten Verszeilen und jeden hebräischen Wortindex. Die archivierten Skripte unter `editorial/` und `source-tools/` erwarten die ursprüngliche Safran-Ordnerstruktur; für dieses eigenständige Repository dient `scripts/validate.py`.

## Rechte und Zitation

Die ursprünglichen Angaben bleiben erhalten: 58 Textdateien sind als Public Domain gekennzeichnet, 3 als `unknown`; bei 204 fehlt ein Lizenzfeld. Neue redaktionelle Aufbereitung und Dokumentation stehen unter CC BY 4.0, Skripte unter MIT. Diese Angaben ersetzen keine bestehenden Rechte an den Quellen. Einzelheiten stehen in [LICENSE.md](LICENSE.md).

Bitte [CITATION.cff](CITATION.cff) verwenden und den benutzten Commit oder die veröffentlichte Version nennen. Neben dem Herausgeber der Sammlung sind die ursprünglichen Übersetzer und Ausgaben zu würdigen. Die erste Veröffentlichung ist Version **1.0.0**. Archivierte Version: [10.5281/zenodo.24532254](https://doi.org/10.5281/zenodo.24532254).


## Änderungen in 1.1.1 (2026-12-01)

- Zenodo-Metadaten (`.zenodo.json`) mit richtiger Versionsangabe; Inhalt wie 1.1.0.

## Änderungen in 1.1.0 (2026-12-01)

- Quellenverweise mit Safran e4f755c synchronisiert: ältere Zitationsschreibungen, Mischna ohne vorangestelltes M sowie Blatt-/Spalten- und Midraschangaben.
- Archivierte Interlinear-Werkzeuge und Quellendokumentation aktualisiert; vorhandene Mitwirkendenporträts eingebunden.
- Standalone-Prüfung bestanden: 265 Texte, 507 eingebettete Abbildungen, 75.585 ausgerichtete Verse und 1.027.683 Wortgruppen; 854 exportierte Dateien geprüft.
