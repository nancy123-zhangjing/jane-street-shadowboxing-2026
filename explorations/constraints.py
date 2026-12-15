"""Check what does and does not follow from the two Morse projections.
Runs without NumPy, including in the explorations directory.
"""
from collections import Counter
from itertools import combinations
from puzzle import GRID_RAW, SYMBOLS
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from decode import white_lines as read
from morse import marks, encode
from source.extra import green, pink, nums, arrows


def build(table, tall):
    return [''.join('.-'[s in ('|■' if tall else '—■')] for s in row if s in SYMBOLS)
            for row in table]


def can_read(code, line):
    return any(''.join(choice) == code for choice in combinations(line, len(code)))


def unsatisfied(code, lines):
    return not any(can_read(code, line) or can_read(code, line[::-1]) for line in lines)


def count_signals(s):
    return Counter(encode(s, '', ''))


def occupancy():
    sets = [('G', 13, set(green)), ('P', 12, set(pink)),
            ('O', 16, set(nums) | set(arrows)),
            ('Y', 11, {(r,c) for r,row in enumerate(GRID_RAW) for c,s in enumerate(row) if s != '.'})]
    for k,n,spots in sets:
        partners = {(n-1-i,n-1-j) for i,j in spots}
        print(k, len(spots & partners), '/', len(spots), 'positions paired by a half-turn')
        if k!='Y':
            assert spots == partners


if __name__ == '__main__':
    occupancy()
    across = build(GRID_RAW, False)
    down = build(zip(*GRID_RAW), True)
    for direction,lines in [('row',across),('column',down)]:
        print(direction, *lines)
        print('impossible in one line', ''.join(c for c,v in marks.items() if unsatisfied(v, lines)))
    assert unsatisfied(marks['Y'], down)
    assert all(unsatisfied(marks['0'], lines) for lines in [across,down])
    positions = [(row,code) for row,code in enumerate(across, 1)
                 if any(can_read(marks['Y'], ordered) for ordered in (code,code[::-1]))]
    print('All rows supporting Y', positions)
    assert positions == [(1,'--..-'),(7,'-.--')]
    prefix_cells = {p for row, _, _, _, cells in read() if row <= 9 for p in cells}
    remaining = build([[s if (i,j) not in prefix_cells else '' for j,s in enumerate(r)]
                       for i,r in enumerate(GRID_RAW)], False)
    assert unsatisfied(marks['Y'], remaining + down)
    print('After using the prefix, the available row signals are', remaining)
    prefix, suffix = 'GOOD BYE', 'THE NEW YEAR'
    bits = [Counter(''.join(s)) for s in [across,down]]
    print('All widths and heights', *bits)
    print('Prefix and hypothesized suffix require',
          sum((count_signals(prefix)+count_signals(suffix)).values()),'signals')
    for middle in ['TWENTY SIX HELLO TO', '2026 AND IN WITH', 'OLD YEAR START OFF',
                   'CALENDAR TIME TO START', 'MORSE SAY HELLO TO']:
        candidate = ' '.join([prefix, middle, suffix])
        assert count_signals(candidate) == bits[0]+bits[1]
        print('same totals:', candidate)
