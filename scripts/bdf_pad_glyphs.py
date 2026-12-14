import argparse
import sys


def read_lines(path):
    with open(path, "r", encoding="utf-8", errors="surrogateescape", newline=None) as f:
        return f.read().split("\n")


def scan(lines):
    fbb = None
    min_y = None
    for ln in lines:
        parts = ln.split()
        if not parts:
            continue
        if parts[0] == "FONTBOUNDINGBOX" and len(parts) >= 5:
            fbb = [int(p) for p in parts[1:5]]
        elif parts[0] == "BBX" and len(parts) >= 5:
            y = int(parts[4])
            if min_y is None or y < min_y:
                min_y = y
    return fbb, min_y


def pad_glyph(glyph, min_y, target_h, stats):
    bbx_i = bm_i = None
    for i, ln in enumerate(glyph):
        p = ln.split()
        if not p:
            continue
        if p[0] == "BBX":
            bbx_i = i
        elif p[0] == "BITMAP":
            bm_i = i
            break
    if bbx_i is None or bm_i is None:
        return glyph

    name = glyph[0].split(None, 1)[1] if len(glyph[0].split(None, 1)) > 1 else "?"
    w, h, x, y = (int(v) for v in glyph[bbx_i].split()[1:5])
    if w == 0:
        stats["skipped"] += 1
        return glyph

    rows = glyph[bm_i + 1:-1]            # everything between BITMAP and ENDCHAR
    rows = [r for r in rows if r.strip() != ""]
    row_hex = len(rows[0].strip()) if rows else ((w + 7) // 8) * 2
    blank = "0" * row_hex

    bottom_pad = y - min_y
    top_pad = (min_y + target_h) - (y + h)
    if top_pad < 0:
        print(f"warning: glyph {name} exceeds cell top by {-top_pad} row(s); "
              f"not trimmed", file=sys.stderr)
        top_pad = 0
        stats["overflow"] += 1

    if bottom_pad == 0 and top_pad == 0:
        stats["unchanged"] += 1
        return glyph

    new_rows = [blank] * top_pad + [r.strip() for r in rows] + [blank] * bottom_pad
    new_h = h + top_pad + bottom_pad

    out = list(glyph[:bm_i + 1]) + new_rows + [glyph[-1]]
    out[bbx_i] = f"BBX {w} {new_h} {x} {min_y}"
    stats["padded"] += 1
    return out


def process(lines, font_height=None, update_fbb=True):
    fbb, min_y = scan(lines)
    if min_y is None:
        raise SystemExit("error: no BBX entries found")
    if font_height is None:
        if fbb is None:
            raise SystemExit("error: no FONTBOUNDINGBOX; pass --font-height")
        font_height = fbb[1]

    descent_extra = -min_y if min_y < 0 else 0
    target_h = font_height + descent_extra
    cell_y = min(min_y, 0) if min_y > 0 else min_y

    print(f"font height      : {font_height}")
    print(f"smallest BBX y   : {min_y}")
    print(f"target BBX height: {target_h}  (bottom y = {cell_y})")

    stats = {"padded": 0, "unchanged": 0, "skipped": 0, "overflow": 0}
    out = []
    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        tok = ln.split(None, 1)[0] if ln.strip() else ""
        if tok == "STARTCHAR":
            j = i
            while j < n and lines[j].split(None, 1)[:1] != ["ENDCHAR"]:
                j += 1
            glyph = lines[i:j + 1]
            out.extend(pad_glyph(glyph, cell_y, target_h, stats))
            i = j + 1
            continue
        if tok == "FONTBOUNDINGBOX" and update_fbb and fbb is not None:
            out.append(f"FONTBOUNDINGBOX {fbb[0]} {target_h} {fbb[2]} {cell_y}")
        else:
            out.append(ln)
        i += 1

    print(f"glyphs padded={stats['padded']} unchanged={stats['unchanged']} "
          f"skipped(w=0)={stats['skipped']} overflow={stats['overflow']}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("output", nargs="?")
    ap.add_argument("--font-height", type=int,
                    help="font height to use (default: FONTBOUNDINGBOX height)")
    ap.add_argument("--keep-fbb", action="store_true",
                    help="do not update FONTBOUNDINGBOX")
    ap.add_argument("--dry-run", action="store_true",
                    help="only report, write nothing")
    a = ap.parse_args()

    out = process(read_lines(a.input), a.font_height, not a.keep_fbb)
    if a.dry_run:
        return
    if not a.output:
        ap.error("output file required unless --dry-run")
    with open(a.output, "w", encoding="utf-8", errors="surrogateescape", newline="\n") as f:
        f.write("\n".join(out))
    print(f"written: {a.output}")


if __name__ == "__main__":
    main()