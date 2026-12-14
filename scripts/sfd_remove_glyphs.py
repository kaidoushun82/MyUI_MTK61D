import argparse
import fnmatch
import re
import sys

NAME_RE = re.compile(r'^(?:uni|u)([0-9A-Fa-f]{4,6})$')
LOOKUP_RE = re.compile(r'^(\w+):\s+("(?:[^"\\]|\\.)*")\s*(.*?)(\r?\n?)$', re.S)
KERN_RE = re.compile(r'(\d+)\s+(-?\d+)\s*("(?:[^"\\]|\\.)*")?\s*(\{[^}]*\})?')


def parse_ranges(spec):
    ranges = []
    for tok in re.split(r'[,\s;]+', spec.strip()):
        if not tok:
            continue
        tok = tok.upper().replace('U+', '')
        try:
            if '-' in tok:
                a, b = tok.split('-', 1)
                lo, hi = int(a, 16), int(b, 16)
            else:
                lo = hi = int(tok, 16)
        except ValueError:
            sys.exit(f"error: bad range/codepoint '{tok}'")
        if lo > hi:
            lo, hi = hi, lo
        ranges.append((lo, hi))
    return ranges


def in_ranges(cp, ranges):
    return any(lo <= cp <= hi for lo, hi in ranges)


class Glyph:
    __slots__ = ("name", "uni", "alts", "gid", "lines", "keep", "newgid", "refs")

    def __init__(self, lines):
        self.lines = lines
        self.name = lines[0].split(':', 1)[1].strip()
        self.uni = -1
        self.alts = []
        self.gid = -1
        self.refs = []
        self.keep = False
        self.newgid = -1
        for ln in lines[1:]:
            if ln.startswith("Encoding:"):
                f = ln.split()
                self.uni = int(f[2])
                self.gid = int(f[3])
            elif ln.startswith("AltUni2:"):
                for tok in ln.split()[1:]:
                    try:
                        v = int(tok.split('.')[0], 16)
                        self.alts.append(v)
                    except ValueError:
                        pass
            elif ln.startswith("Refer:"):
                self.refs.append(int(ln.split()[1]))


def main():
    ap = argparse.ArgumentParser(description="Remove unneeded glyphs from an SFD font.")
    ap.add_argument("sfd")
    ap.add_argument("keep", help='hex ranges/codepoints to keep, e.g. "0020-00ff,0398,2026"')
    ap.add_argument("-o", "--output", help="output file (default: <input>.pruned.sfd)")
    ap.add_argument("--keep-names", default="", help="comma separated glyph-name patterns to keep (fnmatch)")
    ap.add_argument("--drop-notdef", action="store_true", help="do not force-keep .notdef")
    ap.add_argument("--no-name-match", action="store_true", help="ignore uniXXXX names for glyphs without Unicode")
    ap.add_argument("--no-refer-closure", action="store_true", help="do not keep components of kept composites")
    ap.add_argument("--dry-run", action="store_true", help="only report, write nothing")
    args = ap.parse_args()

    ranges = parse_ranges(args.keep)
    name_pats = [p for p in re.split(r'[,\s]+', args.keep_names) if p]

    with open(args.sfd, encoding="utf-8", errors="surrogateescape", newline="") as f:
        lines = f.readlines()

    first = next((i for i, l in enumerate(lines) if l.startswith("StartChar:")), None)
    end = next((i for i in range(len(lines) - 1, -1, -1) if lines[i].startswith("EndChars")), None)
    if first is None or end is None:
        sys.exit("error: not SFD file, no StartChar and EndChars entries")

    head, body, tail = lines[:first], lines[first:end], lines[end:]

    glyphs, cur = [], None
    for ln in body:
        if ln.startswith("StartChar:"):
            cur = [ln]
            glyphs.append(cur)
        else:
            cur.append(ln)
    glyphs = [Glyph(b) for b in glyphs]
    by_gid = {g.gid: g for g in glyphs}

    # ---- decide what to keep -----------------------------------------------
    for g in glyphs:
        if g.name == ".notdef" and not args.drop_notdef:
            g.keep = True
        elif g.uni >= 0 and in_ranges(g.uni, ranges):
            g.keep = True
        elif any(in_ranges(a, ranges) for a in g.alts):
            g.keep = True
        elif g.uni < 0 and not args.no_name_match:
            m = NAME_RE.match(g.name)
            if m and in_ranges(int(m.group(1), 16), ranges):
                g.keep = True
        if not g.keep and any(fnmatch.fnmatchcase(g.name, p) for p in name_pats):
            g.keep = True

    direct = sum(g.keep for g in glyphs)

    if not args.no_refer_closure:
        changed = True
        while changed:
            changed = False
            for g in glyphs:
                if g.keep:
                    for r in g.refs:
                        t = by_gid.get(r)
                        if t and not t.keep:
                            t.keep = True
                            changed = True
    kept = [g for g in glyphs if g.keep]
    removed = [g for g in glyphs if not g.keep]
    kept.sort(key=lambda g: g.gid)
    for n, g in enumerate(kept):
        g.newgid = n
    gid_map = {g.gid: g.newgid for g in kept}
    kept_names = {g.name for g in kept}

    print(f"glyphs: {len(glyphs)} total, {len(kept)} kept "
          f"({direct} by spec, {len(kept) - direct} as components), {len(removed)} removed")
    if args.dry_run:
        for g in removed[:50]:
            print(f"  - {g.name} (U+{g.uni:04X})" if g.uni >= 0 else f"  - {g.name}")
        if len(removed) > 50:
            print(f"  ... and {len(removed) - 50} more")
        return

    dropped_lookups = 0
    dropped_kerns = 0

    def fix_kerns(m):
        nonlocal dropped_kerns
        old = int(m.group(1))
        if old not in gid_map:
            dropped_kerns += 1
            return ""
        out = f"{gid_map[old]} {m.group(2)}"
        if m.group(3):
            out += f" {m.group(3)}"
        if m.group(4):
            out += f" {m.group(4)}"
        return out + " "

    out_body = []
    for g in kept:
        for ln in g.lines:
            if ln.startswith("Encoding:"):
                f = ln.split()
                eol = ln[len(ln.rstrip("\r\n")):]
                ln = f"Encoding: {f[1]} {f[2]} {g.newgid}{eol}"
            elif ln.startswith("Refer:"):
                f = ln.split(None, 2)
                old = int(f[1])
                if old not in gid_map:        # only with --no-refer-closure
                    continue
                ln = f"Refer: {gid_map[old]} {f[2]}"
            elif ln.startswith("Kerns2:"):
                eol = ln[len(ln.rstrip("\r\n")):]
                body_txt = ln[len("Kerns2:"):].rstrip("\r\n")
                new = KERN_RE.sub(fix_kerns, body_txt).strip()
                if not new:
                    continue
                ln = f"Kerns2: {new}{eol}"
            else:
                m = LOOKUP_RE.match(ln)
                if m and m.group(1) in ("Substitution2", "Alternate2", "Multiple2", "Ligature2", "PairPos2"):
                    rest = m.group(3).split()
                    if m.group(1) == "PairPos2":
                        names = rest[:1]
                    else:
                        names = rest
                    if any(n not in kept_names for n in names):
                        dropped_lookups += 1
                        continue
            out_body.append(ln)

    new_head = []
    for ln in head:
        if ln.startswith("BeginChars:"):
            f = ln.split()
            eol = ln[len(ln.rstrip("\r\n")):]
            ln = f"BeginChars: {f[1]} {len(kept)}{eol}"
        new_head.append(ln)

    new_tail, skipping = [], False
    for ln in tail:
        if ln.startswith("BDFChar:"):
            f = ln.split(None, 2)
            old = int(f[1])
            if old in gid_map:
                skipping = False
                ln = f"BDFChar: {gid_map[old]} {f[2]}"
            else:
                skipping = True
                continue
        elif skipping:
            if ln.startswith("EndBitmapFont") or ln.startswith("BDFFont:"):
                skipping = False
            else:
                continue
        new_tail.append(ln)

    out = args.output or (args.sfd[:-4] if args.sfd.lower().endswith(".sfd") else args.sfd) + ".pruned.sfd"
    with open(out, "w", encoding="utf-8", errors="surrogateescape", newline="") as f:
        f.writelines(new_head + out_body + new_tail)

    print(f"wrote {out}")
    if dropped_lookups:
        print(f"dropped {dropped_lookups} GSUB/GPOS lines pointing at removed glyphs")
    if dropped_kerns:
        print(f"dropped {dropped_kerns} kerning pairs pointing at removed glyphs")


if __name__ == "__main__":
    main()