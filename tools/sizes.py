#!/usr/bin/env python3
"""Veranda Write's sizes after a link: main RAM used (from the map: the
end of BSS against the C stack at $8400, or below its size in labels.txt
beside the map: the test build's, W75) and each overlay's bytes (at
most 8191).

    sizes.py <cw.map> <cw.bin> <overlay numbers...>

Copyright (c) 2026 Marcin Spoczynski. MIT licence (see LICENSE)."""
import os
import re
import sys


def main():
    mp, binp, ovl = sys.argv[1], sys.argv[2], sys.argv[3:]
    text = open(mp).read()
    m = re.search(r'^BSS\s+([0-9A-F]{6})\s+([0-9A-F]{6})', text, re.M)
    end = int(m.group(2), 16) + 1 if m else 0
    stack = 0x400
    lab = os.path.join(os.path.dirname(mp), 'labels.txt')
    if os.path.exists(lab):
        m = re.search(r'^al ([0-9A-F]{6}) \.__STACKSIZE__$', open(lab).read(), re.M)
        if m:
            stack = int(m.group(1), 16)
    top = 0x8800 - stack
    print('main RAM: $0801-$%04X (%d bytes), %d bytes free below the C stack ($%04X)'
          % (end - 1, end - 0x801, top - end, top))
    bad = end > top
    for n in ovl:
        s = os.path.getsize('%s.%s' % (binp, n))
        m = re.search(r'^OVL%sBSS\s+[0-9A-F]{6}\s+[0-9A-F]{6}\s+([0-9A-F]{6})' % n, text, re.M)
        b = int(m.group(1), 16) if m else 0
        print('overlay %s: %d bytes and %d of variables (%d free)' % (n, s, b, 8191 - s - b))
        bad |= s + b > 8191
    if bad:
        sys.exit('sizes: too big')


main()
