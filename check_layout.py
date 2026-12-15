"""Finite check of inner-corner overlays. No answer letters enter the mask construction."""
from itertools import permutations, product
from collections import Counter
from decode import ROOMS, INK, verify_clues, white_lines
from puzzle import grids, GRID_RAW, NUMBERS, PUNCT_CELLS


def options(key, room):
    _,r,c,h,w = room
    original = grids[key]
    for flip in (False,True):
        rows = [row[::-1] if flip else row for row in original]
        for angle in range(4):
            sub = rows[:h] if r else rows[-h:]
            cells = set()
            for i,line in enumerate(sub):
                for j,s in enumerate(line[:w] if c else line[-w:]):
                    if s == '#':
                        cells.add((i+r,j+c))
            yield (key,flip,90*angle), frozenset(cells)
            rows = list(zip(*rows[::-1]))


def matches(ink,down=False):
    return ''.join(ch for _,_,_,ch,_ in white_lines(down,ink))


def check():
    verify_clues()
    printed = frozenset((i,j) for i,row in enumerate(GRID_RAW)
                        for j,s in enumerate(row) if s != '.')
    codes = printed - NUMBERS.keys()
    n = 0
    seen = set()
    good,board,consistent,all_good = set(),set(),set(),set()
    raw_matches = Counter()
    for order in permutations(grids):
        for items in product(*(options(k,room) for k,room in zip(order,ROOMS))):
            n += 1
            ink = frozenset().union(*(cells for _,cells in items))
            seen.add(ink & codes)
            if not ink.issuperset(NUMBERS) or not ink.isdisjoint(PUNCT_CELLS):
                continue
            consistent.add(ink)
            row = matches(ink)
            col = matches(ink, True)
            if row.startswith('GOOD-BYE,'):
                good.add(ink)
            if row.endswith('L') and col.startswith('EADERBOARD'):
                board.add(ink)
            if (row+col).startswith('GOOD-BYE, LEADERBOARD'):
                all_good.add(ink)
                raw_matches[''.join(order)]+=1
    print('Assignments including equivalent rotations:',n)
    print('Distinct masks on the 45 non-numeral marks:',len(seen))
    print('Distinct 11x11 masks with 8 numbers on ink and punctuation in white:',len(consistent))
    print('Of these, GOOD-BYE, on the rows:',len(good))
    print('Of these, LEADERBOARD across the turn:',len(board))
    print('Of these, both:',len(all_good))
    print('Raw hits by order of the papers:',dict(raw_matches))
    assert n==24*8**4 and all_good=={frozenset(INK)}


if __name__=='__main__':
    check()
