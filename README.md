# deVera1593 Woodcut

[![Latest Release](https://img.shields.io/github/v/release/rcantada/deVera1593_woodcut?label=Download%20Font&color=brightgreen)](https://github.com/rcantada/deVera1593_woodcut/releases/latest)
[![License: OFL 1.1](https://img.shields.io/badge/License-OFL%201.1-blue.svg)](OFL.txt)

**deVera1593 Woodcut** is an open-source, woodcut-style digital typeface based on the 1593 *Doctrina Christiana en lengua española y tagala*—the first book printed in the Philippines. It includes glyphs for both the **Latin Blackletter Rotunda** and **Baybayin** scripts, supporting traditional 16th-century orthography alongside a historically grounded modernized Baybayin extension (`B17+` / `B17atbp`).

![deVera1593-Woodcut FontForge compact glyph overview](deVera1593-woodcut.png)

---

## Repository Structure

```text
deVera1593-Woodcut/
├── AUTHORS.txt
├── CONTRIBUTORS.txt
├── OFL-FAQ.txt
├── OFL.txt
├── README.md
├── docs/
│   ├── PUA-mapping.md
│   ├── qa/
│   │   ├── otf-fontspector-report.html
│   │   └── ttf-fontspector-report.html
│   ├── scans/
│   │   ├── doctrina1593-baybayin.png
│   │   ├── doctrina1593-latin-kernel-lowercase.png
│   │   └── doctrina1593-latin-kernel-uppercase.png
│   └── specimens/
│       ├── html/
│       │   ├── deVera1593-Woodcut.otf
│       │   ├── doctrina_1593_diplomatic_edition_PUA_B17atbp.html
│       │   └── doctrina_1593_diplomatic_edition_TGL_U1700_B17.html
│       ├── latex/
│       │   ├── B17-example.pdf
│       │   ├── B17-example.tex
│       │   ├── B17atbp-example.pdf
│       │   ├── B17atbp-example.tex
│       │   ├── README.md
│       │   ├── deVera1593-Woodcut.otf
│       │   └── deVera1593.sty
│       └── pdf/
│           ├── doctrina_1593_diplomatic_edition_PUA_B17atbp.pdf
│           └── doctrina_1593_diplomatic_edition_TGL_U1700_B17.pdf
├── fonts/
│   ├── otf/
│   │   └── deVera1593-Woodcut.otf
│   └── ttf/
│       └── deVera1593-Woodcut.ttf
└── sources/
    ├── README.md
    ├── deVera1593-Woodcut.sfd
    └── fix_htmx.py
```

---

## Historical Background & Etymology

* **Named After Juan de Vera:** The typeface is named after Juan de Vera, widely regarded as the first typographer in the Philippines and traditionally credited with printing the 1593 *Doctrina Christiana* (Wolf, 1947, p. 39). While historical attribution remains uncertain, the font honors his foundational role in Philippine print history.
* **Project Lineage:** This typeface is a ground-up rebuild and expansion of an earlier GPL-licensed Baybayin font shared in [October 2009](https://ugnay.blogspot.com/2009/10/maliit-na-kontribusyon-sa-kilusan-ng.html). Unlike the 2009 release—which covered only the standard Unicode Tagalog block (`U+1700–U+171F`) and is no longer available online—**deVera1593 Woodcut** is built completely from scratch under the **SIL Open Font License (OFL) v1.1** (`OFL.txt`).

---

## Supported Encodings, Specimens & Input

1. **`B17` (Standard Unicode Tagalog):** Maps standard historical Baybayin characters to the official Unicode Tagalog block (`U+1700–U+171F`).
2. **`B17+` (`B17atbp` — Modernized Baybayin):** Implements a self-contained **100% Private Use Area (PUA) encoding** (`U+E000–U+E03E`) for both base characters and combining marks. See [`docs/PUA-mapping.md`](docs/PUA-mapping.md) for the complete codepoint specification.

### Specimens & LaTeX Package
* **Diplomatic Editions:** Side-by-side HTML and PDF diplomatic editions of the 1593 *Doctrina Christiana* are available in `docs/specimens/html/` and `docs/specimens/pdf/`:
  * **B17 (Standard Unicode Tagalog):** [Live HTML Preview](https://rcantada.github.io/deVera1593_woodcut/docs/specimens/html/doctrina_1593_diplomatic_edition_B17.html) | [PDF Edition](docs/specimens/pdf/doctrina_1593_diplomatic_edition_TGL_U1700_B17.pdf)
  * **B17atbp (Modernized PUA):** [Live HTML Preview](https://rcantada.github.io/deVera1593_woodcut/docs/specimens/html/doctrina_1593_diplomatic_edition_PUA_B17atbp.html) | [PDF Edition](docs/specimens/pdf/doctrina_1593_diplomatic_edition_PUA_B17atbp.pdf)
* **LaTeX Support:** A ready-to-use style file (`docs/specimens/latex/deVera1593.sty`) and compilable `.tex` examples are included for typesetting with XeLaTeX/LuaLaTeX (see [`docs/specimens/latex/README.md`](docs/specimens/latex/README.md)).

### Linux / Ubuntu Keyboard Pairing
On Ubuntu Linux, this font can be paired directly with the custom **[tgl-baybayin-xkb](https://github.com/rcantada/tgl-baybayin-xkb)** X Keyboard Extension (XKB) layout variants for seamless typing in both `B17` and `B17+`.

---

## Installation

Download the compiled binaries from `fonts/otf/deVera1593-Woodcut.otf` or `fonts/ttf/deVera1593-Woodcut.ttf`:

* **Linux (Ubuntu / Debian):** Copy the `.otf` or `.ttf` file to `~/.local/share/fonts/` (single user) or `/usr/local/share/fonts/` (system-wide), then refresh the font cache with `fc-cache -fv`.
* **macOS:** Double-click the font file and click **Install Font** in Font Book.
* **Windows:** Right-click the font file and select **Install** (or **Install for all users**).

---

## Modernization & Paleographic Design Rationale

Rather than inventing arbitrary strokes or relying on diacritic dots (*nukta*), **deVera1593 Woodcut** extends Baybayin for modern Philippine languages and loanwords using historical paleography and established Southeast Asian script modernization principles.

### 1. Viramas (Vowel Killers)
Both the **López cross-virama** (*krus-kudlit*) and the **Postma Hanunóo *pamudpod*** are supported:
* **Typographic Convention:** Use the *pamudpod* at the end of a consonant-final word—where its vertical stroke naturally acts as a visual syllable/word segmenter—and use the *krus-virama* mid-word so as not to interrupt horizontal eye movement during reading.
* **Disambiguation:** A distinct cross glyph variant is used for the virama to clearly distinguish it from the *u/o* *kudlit*.

### 2. Vowel Sign Doubling & Tripling
* Implemented via OpenType `rlig` (Required Ligatures) rather than mark-to-mark (`GPOS`) positioning so that doubled and tripled vowel marks remain optically centered over the base glyph.
* Supports up to **three** stacked vowel signs—the maximum number that cleanly fits the horizontal width of a Baybayin character.

### 3. Kawi-Derived Extensions
Because **Kawi** was used in the Laguna Copperplate Inscription (900 CE) and represents the ancestral script tradition of the Tagalog region, select glyphs from [Noto Sans Kawi](https://fonts.google.com/noto/specimen/Noto+Sans+Kawi?preview.script=Kawi&preview.lang=kaw_Kawi) are adapted into a matching woodcut aesthetic:
* **Independent Vowels `E` and `U`:** Adopted from Kawi because traditional Baybayin independent vowels represent *I/E* (`ᜁ`) and *U/O* (`ᜂ`) ambiguously.
* **Extended Consonants:** Unaspirated **Cha**, **Ja**, **Sha**, and **Nya**.

### 4. Variant Repurposing (Sundanese Modernization Principle)
For modern consonant sounds not present in Kawi, this font explicitly rejects the use of *nukta* or adding small ticks/strokes to existing letters (e.g., Lopez, 2025, p. 68), as small attachments reduce character disambiguation and legibility. Instead, it follows the **Aksara Sunda Baku** modernization framework (Balai Bahasa Provinsi Jawa Barat, 2021, p. 13), in which low-frequency historical glyph variants are reactivated and assigned to modern loanword phonemes:

* **Sambal / Archaic `Ra` (`ᜟ`):** Supported in its historical form.
* **Modern `Ra`:** Rejects modern invented forms (e.g., Nordenx in de los Santos, 2014, p. 25; Brennan, 2019). Instead, it revives a **1660 historical variant of `Da/Ra` (`ᜇ`)** attested in archival signatures (Miller, 2012, p. 33; Santamaria, 2012, p. 120), featuring a lower tail stroke termed a *culebrilla* by Alberto Santamaria (p. 131).
* **`Fa`:** Derived from an archival variant of **`Pa` (`ᜉ`)** featuring an upright right stroke intersected by a horizontal crossbar (Miller, 2012, p. 24; de Castro, 1930, p. 67).
* **`Va`:** Derived from a **1619 Taal variant of `Wa` (`ᜏ`)** with a sharp bottom stroke (Miller, 2012, p. 36). `Wa` serves as the paleographic base because early Spanish orthography transcribed `ᜏ` interchangeably with *va* and *ua* (e.g., *dalava* for *dalawa*, *tavo* for *tawo*).
* **`Za`:** Derived from a **1593 variant of `Sa` (`ᜐ`)** found directly in the *Doctrina Christiana* (folio 45, line 8 of `docs/specimens/pdf/`) and attested in 1599 Pangasinan documents (Miller, 2012, p. 26).

### 5. Reduplication Sign (Kawi *Dwi* `𑽒` vs. Bugis *Pallawa*)
* **Why Bugis *Pallawa* (`᨞`) is Excluded:** Prior proposals to adopt the Bugis/Lontara *pallawa* as a root-word reduplicator (e.g., Nordenx in de los Santos, 2014, p. 27) lack paleographic authority. Primary sources and the Unicode Standard (Section 17.2.1) confirm that `U+1A1E` (*pallawa*) functions strictly as a punctuation mark (*danda*) equivalent to a comma or period, whereas reduplication in Buginese/Javanese uses the *pangrangkep* (`ꧏ`) derived from the Arabic-Indic digit two (`٢`).
* **Kawi Numeral Two (`𑽒`):** Following the Southeast Asian *angka dua* tradition—but using **Kawi digit two (`U+11F52`, *dwi*)** rather than Arabic-Indic—reduplication is written using `𑽒` bounded by two single *dandas* (`| ... 𑽒 |`) to explicitly delimit the leftward lookback scope (whether a single syllable or an entire root word), analogous to informal modern shorthand like *paru²* (*paruparo*) or *tuloy²* (*tuloy-tuloy*).

---

## Font Metrics & Technical Specifications

### Metadata
* **Font Name:** `deVera1593-Woodcut`
* **Family Name:** `deVera1593`
* **Full Name:** `deVera1593 Woodcut`
* **Weight / Style:** Regular (`400`)
* **Version:** `001.000`

### Vertical Metrics (`2048` UPM)

| Metric | Font Units | Relative to Em |
| :--- | :--- | :--- |
| **Units Per Em (UPM)** | `2048` | `1.000` |
| **Ascent** | `1373` | `0.670` |
| **Capital Height** | `1187` | `0.580` |
| **X-Height** | `732` | `0.357` |
| **Baseline** | `0` | `0.000` |
| **Descent** | `-675` | `-0.330` |

* **X-Height to Cap-Height Ratio:** `0.617` (`732 / 1187`)
* **Recommended CSS `font-size-adjust`:** `0.357`

### Source, Build & QA Details
* **Source Format:** [FontForge](https://fontforge.org) Spline Font Database (`sources/deVera1593-Woodcut.sfd`)
* **Curve Type:** TrueType quadratic splines (`2048` UPM)
* **Output Formats:** OpenType (`fonts/otf/deVera1593-Woodcut.otf`) and TrueType (`fonts/ttf/deVera1593-Woodcut.ttf`)
* **Character Set:** Latin Blackletter Rotunda & Baybayin (`U+1700–U+171F` + PUA `U+E000–U+E03E`)
* **OpenType Features:** `rlig` (Required Ligatures for centered double/triple *kudlit* stacking)
* **Quality Assurance:** Fontspector QA reports for both `.otf` and `.ttf` builds are archived in `docs/qa/`.

---

## Production Pipeline

1. **Glyph Extraction:** Source letterforms were selected from high-resolution scans (`docs/scans/`) of the 1593 *Doctrina Christiana en lengua española y tagala* held by the [Library of Congress](https://www.loc.gov/item/48031307/?loclr=blogint).
2. **Vector Tracing:** Bitmaps were manually traced into vector outlines in [Inkscape](https://inkscape.org) using the built-in SVG Font Editor.
3. **Font Compilation:** The Inkscape SVG font template was imported into [FontForge](https://fontforge.org) (`sources/deVera1593-Woodcut.sfd`) and post-processed to pass font validation checks.
4. **Binary Generation:** Exported as `.otf` and `.ttf` font binaries into `fonts/otf/` and `fonts/ttf/`.
5. **Metrics Patching:** A custom Python script (`sources/fix_htmx.py`) is run on the compiled `.otf` binary to patch the OpenType `hmtx` (Horizontal Metrics) and `hhea` (Horizontal Header) tables. See [`sources/README.md`](sources/README.md) for technical details.

---

## License

This Font Software is licensed under the **SIL Open Font License, Version 1.1**. See [`OFL.txt`](OFL.txt) and [`OFL-FAQ.txt`](OFL-FAQ.txt) for full terms and conditions.

---

## References

* Balai Bahasa Provinsi Jawa Barat [West Java Provincial Language Center]. (2021). *Modul: Membaca dan menulis aksara Sunda* [Module: Reading and writing Sundanese script]. https://sirungbasa.kemendikdasmen.go.id/modul/BA_aksara.pdf ￼
* Brennan, F. R. (2019, July 9). *The Baybayin "ra"—ᜍ: Its origins and a plea for its formal recognition* (Unicode Document L2/19-258R). https://www.unicode.org/L2/L2019/19258r-baybayin-ra.pdf
* de Castro, P. A. (1930). *Ortografía y reglas de la lengua Tagalog acomodadas a sus propios caracteres*. Librería General de Victoriano Suárez.
* de los Santos, N. (2014). *Saving endangered Philippine native scripts in a modern digital world through typography, technology, and standardization*.
* Lessing J. Rosenwald Collection. (1593). *Doctrina Christiana en lengua española y tagala*. En Manila: Impressa con licencia en S. Gabriel de la orden de S. Domingo. Library of Congress. https://www.loc.gov/item/48031307/
* Lopez, J. B. (2025). *Pinagyamang baybáyin: Gabay sa episyente, modernisado, at estandardisadong pagsulat*. Komisyon sa Wikang Filipino.
* Miller, C. (2012). *Filipino cultural heritage in the UST archives: Baybayin script in 17th century land deeds*.
* Santamaria, A. (2012, January–April). El "Baybayin" en el Archivo de Santo Tomás (Algo de Paleografía Tagala). *Philippiniana Sacra*, *XLVII*(139), 103–144.
* The Unicode Consortium. (2026). Chapter 17: Southeast Asia-II — Indonesia and the Philippines (Section 17.2.1: Buginese Punctuation). In *The Unicode Standard, Version 18.0 — Core Specification*. https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-17/
* Wolf, E., 2nd. (1947). *Doctrina Christiana: The First Book Printed in the Philippines*. The Library of Congress.



