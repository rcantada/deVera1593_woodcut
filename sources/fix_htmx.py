import struct
from fontTools.ttLib import TTFont, newTable

font_path = "deVera1593-Woodcut.otf"
f = TTFont(font_path)

# 1. Read all 228 metrics into memory
metrics = f["hmtx"].metrics
glyph_order = f.getGlyphOrder()
num_glyphs = len(glyph_order)

# 2. Build uncompressed hmtx binary data (4 bytes per glyph: uint16 width, int16 lsb)
raw_hmtx = b"".join(struct.pack(">Hh", *metrics[g]) for g in glyph_order)

# 3. Compile hhea with numberOfHMetrics = 228 BEFORE replacing hmtx
f["hhea"].numberOfHMetrics = num_glyphs
raw_hhea = f["hhea"].compile(f)

# 4. Lock both tables as raw binary so fontTools won't re-compress them on save
for tag, raw_bytes in [("hmtx", raw_hmtx), ("hhea", raw_hhea)]:
    tbl = newTable(tag)
    tbl.decompile = lambda data, ttFont: None
    tbl.compile = lambda ttFont, b=raw_bytes: b
    f[tag] = tbl

# 5. Save (updates file offsets and checksums cleanly)
f.save(font_path)

# 6. Verify on disk
check = TTFont(font_path)
print("Saved numberOfHMetrics:", check["hhea"].numberOfHMetrics)
print("hmtx byte length:", len(check.reader["hmtx"]), "(expected:", num_glyphs * 4, ")")
print("hmtx entries loaded:", len(check["hmtx"].metrics))
