# Font Sources & Build Utilities (`sources/`)

This directory contains the editable FontForge source file and post-export build utilities for **deVera1593-Woodcut**.

## Contents

- `deVera1593-Woodcut.sfd` — Master FontForge Spline Font Database source file containing all glyph outlines, metrics, and OpenType layout rules.
- `fix_htmx.py` — Post-export Python script that patches horizontal metrics (`hmtx` and `hhea`) in compiled `.otf` binaries.

---

## Building from Source (FontForge)

1. Open `deVera1593-Woodcut.sfd` in **FontForge**.
2. Go to **File > Generate Fonts...**
3. Export your desired formats:
   - **TrueType (`.ttf`):** Select *TrueType*, click **Options**, ensure *OpenType* is checked, and generate.
   - **OpenType CFF (`.otf`):** Select *OpenType (CFF)*, click **Options**, ensure *OpenType* is checked, and generate.
4. **Important (`.otf` only):** After exporting `deVera1593-Woodcut.otf`, you must run `fix_htmx.py` before running QA checks or distributing the font (see instructions below).

---

## `fix_htmx.py` — Post-Export OTF Horizontal Metrics Fix

*(Note: While the script is named `fix_htmx.py`, it patches the OpenType **`hmtx`** [Horizontal Metrics] and **`hhea`** [Horizontal Header] tables.)*

### Rationale (Root Cause in FontForge)

When FontForge generates a CFF-based OpenType font (`.otf`), it automatically reorders all **unencoded glyphs**—such as the Baybayin/Tagalog required ligatures (`kudlit3_u.rlig`, `tuldok2_e.rlig`, `tuldok2_o.rlig`, `tuldok3_e.rlig`, `tuldok3_o.rlig`, etc.)—to the very end of the binary glyph order, regardless of where they appear in the FontForge GUI window.

Because the last **8** glyphs in `deVera1593-Woodcut.otf` are zero-width (`0`) ligatures, FontForge sees 8 consecutive trailing glyphs with an identical advance width and automatically applies a TrueType file-size optimization: it stores that `0` width only once and compresses `hhea.numberOfHMetrics` down from **`228` to `221`**.

While this "repeat last width" optimization is valid for TrueType (`.ttf`) fonts, **the OpenType specification forbids it for CFF (`.otf`) fonts**. Every glyph in a CFF `.otf` file must have an explicit, uncompressed width entry in `hmtx` so that `numberOfHMetrics` matches `maxp.numGlyphs` and the `CFF` CharStrings count (`228`). Without this patch, `fontspector` fails validation with:

```text
FAIL: Does the number of glyphs in the hmtx table match the maxp and cff table?
OpenType fonts that include CFF data must set numberOfHMetrics equal to the number
of glyphs in the font and therefore cannot use the "repeat last width" optimization
normally available within the 'hmtx' table.

FAIL mismatch-number-of-glyphs-hmtx-cff
Mismatch in number of glyphs between the "hmtx" table and the "cff" table.
```

### Diagnostic Verification (Inspecting Internal Table Counts)

If you modify glyph counts or add new `.rlig` ligatures in the future, you can inspect the raw internal table counts directly using `fontTools`:

```bash
python3 -c "
from fontTools.ttLib import TTFont

f = TTFont('deVera1593-Woodcut.otf')
cff = f['CFF '].cff.topDictIndex[0]

print('maxp numGlyphs:       ', f['maxp'].numGlyphs)
print('hhea numberOfHMetrics:', f['hhea'].numberOfHMetrics)
print('hmtx metrics count:   ', len(f['hmtx'].metrics))
print('CFF charStrings count:', len(cff.CharStrings))
print('Last 5 glyphs & widths:', [(g, f['hmtx'].metrics[g][0]) for g in f.getGlyphOrder()[-5:]])
"
```

On an unpatched FontForge export, this outputs:

```text
maxp numGlyphs:        228
hhea numberOfHMetrics: 221
hmtx metrics count:    228
CFF charStrings count: 228
Last 5 glyphs & widths: [('kudlit3_u.rlig', 0), ('tuldok2_e.rlig', 0), ('tuldok2_o.rlig', 0),
                         ('tuldok3_e.rlig', 0), ('tuldok3_o.rlig', 0)]
```

*(Note: If `CFF charStrings count` ever differs from `maxp numGlyphs` and `hmtx metrics count`, you can check which glyphs were skipped or duplicated during CFF export by comparing `set(f['hmtx'].metrics.keys())` against `set(f['CFF '].cff.topDictIndex[0].CharStrings.keys())`.)*

### How `fix_htmx.py` Works

1. **Reads all metrics:** Opens `deVera1593-Woodcut.otf` and loads the exact advance width and left sidebearing (LSB) for every glyph into memory.
2. **Rebuilds `hmtx` uncompressed:** Packs every glyph's width and sidebearing into raw 4-byte binary pairs (`uint16` width, `int16` LSB) without collapsing trailing zero-width ligatures.
3. **Updates `hhea`:** Sets `numberOfHMetrics` equal to the total number of glyphs (`228`).
4. **Locks raw binary tables:** Replaces `hmtx` and `hhea` with raw binary table objects so `fontTools` does not re-apply width compression when saving.
5. **Saves & verifies:** Writes the patched `.otf` file back to disk, recalculates internal table checksums, and prints verification metrics to the terminal.

### Usage

Run this script **after every `.otf` export** from FontForge:

1. **Prerequisites:** Ensure Python 3 and `fontTools` are installed (on Ubuntu/Debian, install via `pipx` or `apt` rather than global `pip`):

   ```bash
   pipx install fonttools
   ```

   *(Alternatively, on Ubuntu you can install the system package with `sudo apt install python3-fonttools`.)*

2. Copy `fix_htmx.py` into the same folder as your exported `deVera1593-Woodcut.otf` file.

3. Open a terminal, navigate to that directory, and execute the script:

   ```bash
   cd /path/to/otf/folder
   python3 fix_htmx.py
   ```

4. Verify the terminal output confirms all 228 entries were written uncompressed:

   ```text
   Saved numberOfHMetrics: 228
   hmtx byte length: 912 (expected: 912 )
   hmtx entries loaded: 228
   ```

---

## Understanding the `fontspector` Report & Glossary

| Term | Plain-English Meaning |
| :--- | :--- |
| **Advance Width** | The total horizontal space a glyph occupies—including white space on both sides—before the next character begins. |
| **Left Sidebearing (LSB)** | The horizontal distance from the glyph's origin (`x = 0`) to the leftmost edge of its drawn artwork. |
| **Unencoded Glyph** | A glyph without a direct Unicode codepoint (such as `.rlig` ligatures) that is accessed only through OpenType substitution rules (`GSUB`). |
| **`hmtx` Table** | *Horizontal Metrics* — the lookup table storing each glyph's advance width and left sidebearing (4 bytes per glyph). |
| **`hhea` Table** | *Horizontal Header* — stores global horizontal layout metrics (ascender, descender, line gap) and `numberOfHMetrics`. |
| **`maxp` Table** | *Maximum Profile* — stores memory requirements and the total number of glyphs (`numGlyphs`) in the font. |
| **`CFF` Table** | *Compact Font Format* — stores PostScript-flavored cubic Bézier vector outlines used inside `.otf` fonts (as opposed to quadratic TrueType curves in `.ttf` fonts). |
| **`numberOfHMetrics`** | A counter inside the `hhea` table telling the text engine how many full `(width + LSB)` entries exist in `hmtx`. |
| **"Repeat last width" optimization** | A space-saving technique where trailing glyphs sharing the same advance width omit their width value in `hmtx` and store only their LSB, inheriting the last listed width. Allowed in `.ttf`, prohibited in `.otf`. |
| **Checksum** | A 32-bit mathematical fingerprint stored in the font directory so operating systems can verify a table has not been corrupted. |
