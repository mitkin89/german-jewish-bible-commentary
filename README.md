# German Jewish Bible Commentary

<table>
  <tr><td align="center"><img src="portraits/philippson.jpg" alt="Ludwig Philippson" height="140"><br>Ludwig Philippson</td><td align="center"><img src="portraits/herxheimer.jpg" alt="Salomon Herxheimer" height="140"><br>Salomon Herxheimer</td><td align="center"><img src="portraits/zunz.jpg" alt="Leopold Zunz" height="140"><br>Leopold Zunz</td><td align="center"><img src="portraits/mendelssohn.jpg" alt="Moses Mendelssohn" height="140"><br>Moses Mendelssohn</td></tr>
  <tr><td align="center"><img src="portraits/samson_raphael_hirsch.jpg" alt="Samson Raphael Hirsch" height="140"><br>Samson Raphael Hirsch</td><td align="center"><img src="portraits/julius_hirsch.jpg" alt="Julius Hirsch" height="140"><br>Julius Hirsch</td><td align="center"><img src="portraits/joseph_breuer.jpg" alt="Joseph Breuer" height="140"><br>Joseph Breuer</td><td align="center"><img src="portraits/raphael_breuer.jpg" alt="Raphael Breuer" height="140"><br>Raphael Breuer</td></tr>
  <tr><td align="center"><img src="portraits/wolf.jpg" alt="Benedikt Pinchas Wolf" height="140"><br>Benedikt Pinchas Wolf</td><td align="center"><img src="portraits/goldschmidt.jpg" alt="Lazarus Goldschmidt" height="140"><br>Lazarus Goldschmidt</td><td align="center"><img src="portraits/hoffmann.jpg" alt="David Zvi Hoffmann" height="140"><br>David Zvi Hoffmann</td><td align="center"><img src="portraits/bamberger.jpg" alt="Selig Pinchas Bamberger" height="140"><br>Selig Pinchas Bamberger</td></tr>
</table>

**English** · [Deutsch](README.de.md)

German Jewish translations, commentaries and German interlinear word alignments from [Safran](https://github.com/mitkin89/Safran), collected and editorially prepared by **Igor Mendel Itkin**. Full texts, original illustrations, source metadata and correction records are preserved.

**265 text files · 148 work titles · 59 inherited edition titles · 75,585 aligned verse rows · 1,027,683 word groups.**

The scope is **German Bible translations, Bible commentaries and their interlinear alignments**. The selection contains 264 public Safran text files plus one explicitly requested Sefaria supplement: **Rashi on Genesis**, Selig Bamberger's 1922 German translation, edited by Igor Itkin. All five Torah books of Rashi are included. The available Hertz commentaries cover **Exodus, Numbers and Deuteronomy**.

Talmud, Mishnah, Midrash, Mishneh Torah and historical works are outside this repository's main text selection.

## Contents

| Component | Contents |
| --- | --- |
| `texts/` | 265 German text files; 141,003 nonempty segments; original nested structures and HTML |
| `interlinear/` | 120 series/book files in nine German alignment series |
| `base/` | Hebrew OSHB/Westminster word sequences for the 39 aligned biblical books |
| Embedded illustrations | All 507 original image occurrences retained inside text JSON |
| `portraits/` | 12 portraits and source matching metadata |
| `references/` | 150 existing TSV reference files; not the full texts of linked works |
| `outlines/` | 39 existing outlines |
| `editorial/` | Audit reports, recorded corrections, source checks and retained-reading decisions |
| `source-tools/` | Archived upstream alignment scripts, sources and review notes |

The nine alignment series are **Zunz, Breuer, Philippson, Herxheimer, Goldschmidt, Hirsch, Julius Hirsch, Wolf and Mendelssohn**. Transliteration/phonetic series and private editions are excluded. The main text inventory is [catalog.json](catalog.json); the edition summary is [docs/EDITIONS.md](docs/EDITIONS.md).

The separately sourced Raschi/Bamberger edition is documented in [sources/sefaria/manifest.json](sources/sefaria/manifest.json). Its inherited `language` is `en`; Sefaria explicitly records its actual language as `de`.

## Using the data

Text JSON keeps the inherited `title`, `versionTitle`, source metadata and `text` structure. Depending on the work, `text` is a nested list or a dictionary of named parts containing lists. Empty reference slots remain meaningful. The source sometimes labels German text as `English` or `en`; the catalog records its actual language as `text_language: "de"` without silently rewriting inherited fields.

Interlinear data connects German word groups to **1-based positions** in the corresponding Hebrew word list. The reference `1:1` means chapter 1, verse 1. For example, the beginning of Zunz, Genesis 1:1 is:

```json
[[[1], "Im Anfang"], [[2], "schuf"], [[3], "Gott"]]
```

An empty index list means that a German group has no assigned Hebrew word. Several indices may belong to one German group; word order need not match. `translation_id` points to the exact edition in the catalog; `base_file` identifies the Hebrew words. These are editorial word alignments, not claims that every group has the same grammatical structure in both languages. Inherited review notes remain available in `source-tools/interlinear/`.

Source correction reports use upstream file paths and references. Match their `source_file` or `source` to a catalog entry's `source` to find its exported `file`.

## Editorial review and limits

The upstream technical audit covered all 419 public German files, a broader corpus than this repository. Its reports remain archived without claiming that every mentioned work is included here. Clear OCR errors, malformed formatting and misassigned comments were corrected. Mixed Philippson blocks and selected chapter boundaries were reconstructed or relocated; Herxheimer's Psalms 45–53 were checked against printed pages 61–73. All illustrations were retained. The four supplied Philippson correction files retain all 27 original illustration/caption blocks.

This is **not a complete manual line-by-line collation of every text against print**, and not a critical edition. Historical spelling is retained. Ambiguous readings and intentional repetition are not silently removed. See [the review documentation](editorial/README.md) and [recorded decisions](editorial/reports/german-review-decisions.json).

## Reproducibility

The Safran portion is pinned to commit [`e4f755c`](https://github.com/mitkin89/Safran/commit/e4f755c629c9cb6ee380d350359d413b9f8942ab), source subdirectory `app/`. [manifest.json](manifest.json) records SHA-256 hashes of all source inputs and all 854 exported files.

Validate a standalone checkout using Python 3.9 or newer, without Safran or network access:

```sh
python3 scripts/validate.py
```

Refresh from a clean, committed Safran checkout:

```sh
python3 scripts/sync_safran.py /path/to/Safran
python3 scripts/validate.py
```

The Safran export accepts only tracked public source files and rejects modified source inputs. The separately identified Sefaria supplement is preserved byte-for-byte under `sources/sefaria/`, with its URL, retrieval date, live edition metadata and SHA-256 hash in `sources/sefaria/manifest.json`. The validator checks hashes, text structure, source editions, all 507 embedded images, all 75,585 aligned verse rows and every Hebrew word index. Archived upstream scripts under `editorial/` and `source-tools/` retain their Safran directory assumptions; use `scripts/validate.py` for this standalone repository.

## Rights and citation

Original notices are preserved: 58 files are marked Public Domain, 3 `unknown`, and 204 have no source license field. New editorial preparation and documentation are CC BY 4.0; scripts are MIT. These terms do not replace underlying source-specific rights. See [LICENSE.md](LICENSE.md).

Use [CITATION.cff](CITATION.cff) and cite the commit or released version used. Credit the original translators and editions as well as the collection editor. The first release is version **1.0.0**. Archived release: [10.5281/zenodo.24532254](https://doi.org/10.5281/zenodo.24532254).


## Changes in 1.1.1 (2026-12-01)

- Zenodo metadata (`.zenodo.json`) now gives the correct version; content unchanged from 1.1.0.

## Changes in 1.1.0 (2026-12-01)

- Synchronize the Safran-derived files and source references with commit e4f755c, including older citation spellings, Mishnah references without an M prefix, folio/column citations and Midrash forms.
- Retain the documented edition selection, source-specific rights, reference structure and unresolved editorial limitations. Standalone validation passes.
