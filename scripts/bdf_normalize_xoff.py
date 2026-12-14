import sys


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    report_only = '--report-only' in sys.argv
    if len(args) < 1:
        raise SystemExit(__doc__)
    src = args[0]
    dst = args[1] if len(args) > 1 else None
    raw = open(src, 'rb').read().decode('latin-1')
    eol = '\r\n' if '\r\n' in raw else '\n'
    lines = raw.replace('\r\n', '\n').split('\n')
    if lines and lines[-1] == '':
        lines.pop()

    out, i, n = [], 0, len(lines)
    stats = {'pos': 0, 'neg_adv': 0, 'marks': 0}
    marks, negs = [], []
    maxw = 0
    while i < n:
        l = lines[i]
        if not l.startswith('STARTCHAR'):
            out.append(l); i += 1
            continue
        blk = []
        while not lines[i].startswith('ENDCHAR'):
            blk.append(lines[i]); i += 1
        blk.append(lines[i]); i += 1
        name = blk[0].split()[1]
        enc = sw = dw = bbx = None
        for k, b in enumerate(blk):
            t = b.split()
            if t[0] == 'ENCODING': enc = int(t[1])
            elif t[0] == 'SWIDTH': sw = (k, int(t[1]))
            elif t[0] == 'DWIDTH': dw = (k, int(t[1]))
            elif t[0] == 'BBX': bbx = (k, [int(v) for v in t[1:5]])
            elif t[0] == 'BITMAP': bm = k
        w, h, x, y = bbx[1]
        d = dw[1]
        rows = blk[bm + 1:-1]
        if x > 0:
            nw = w + x
            nhex = ((nw + 7) // 8) * 2
            new_rows = []
            for r in rows:
                bits = bin(int(r, 16))[2:].zfill(len(r) * 4)[:w] if r else '0' * w
                bits = ('0' * x + bits).ljust(nhex * 4, '0')
                new_rows.append('%0*X' % (nhex, int(bits, 2)))
            rows = new_rows
            w, x = nw, 0
            stats['pos'] += 1
        elif x < 0:
            if d > 0:
                newd = d - x
                if sw and d:
                    blk[sw[0]] = 'SWIDTH %d 0' % round(sw[1] * newd / d)
                d = newd
                negs.append((enc, name, x))
                stats['neg_adv'] += 1
            else:
                d = w
                blk[dw[0]] = 'DWIDTH %d 0' % d
                if sw:
                    blk[sw[0]] = 'SWIDTH %d 0' % (d * 49)     # approx.; the generator ignores SWIDTH
                marks.append((enc, name, x))
                stats['marks'] += 1
            x = 0
        blk[dw[0]] = 'DWIDTH %d 0' % d
        blk[bbx[0]] = 'BBX %d %d %d %d' % (w, h, x, y)
        blk[bm + 1:-1] = rows
        maxw = max(maxw, w)
        out.extend(blk)

    final = []
    for l in out:
        if l.startswith('FONTBOUNDINGBOX'):
            t = l.split()
            l = 'FONTBOUNDINGBOX %d %s 0 %s' % (maxw, t[2], t[4])
        final.append(l)

    print('x>0 -> blank columns prepended : %d glyphs' % stats['pos'])
    print('x<0, advance>0 -> advance += |x|: %d glyphs' % stats['neg_adv'])
    for e, nme, x in negs:
        print('     U+%04X %-24s moved right by %d px' % (e, nme, -x))
    print('x<0, advance=0 (overlay marks)  : %d glyphs, now drawn AFTER the base glyph, not on it' % stats['marks'])
    for e, nme, x in marks:
        print('     U+%04X %-24s was %d px left of the pen' % (e, nme, x))
    print('FONTBOUNDINGBOX x: width %d, offset 0' % maxw)
    if dst and not report_only:
        open(dst, 'wb').write((eol.join(final) + eol).encode('latin-1'))
        print('wrote', dst)


if __name__ == '__main__':
    main()
