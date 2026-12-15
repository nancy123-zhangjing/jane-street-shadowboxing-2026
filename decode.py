"""Reproduce the central overlay and the two Morse readings, using only Python 3."""

from morse import decode
from puzzle import grids, GRID_RAW, SYMBOLS, NUMBERS, PUNCT_CELLS

# Each tuple means (paper, first row on yellow, first col, height, width).
ROOMS = [('G', 0, 0, 6, 5), ('B', 0, 5, 5, 6),
         ('P', 6, 0, 5, 6), ('O', 5, 6, 6, 5)]
SIDE = 11
CENTER = (5,5)
DIRECTIONS = [(1,0), (0,1), (-1,0), (0,-1)]


def overlay():
    cells = {}
    for key, i, j, h, w in ROOMS:
        n = len(grids[key])
        src_i = 0 if i else n - h
        src_j = 0 if j else n - w
        for r in range(h):
            for c in range(w):
                assert (i+r, j+c) not in cells
                cells[i+r, j+c] = (key, src_i+r, src_j+c)
    assert len(cells) == 120 and CENTER not in cells
    return cells


ORIGIN = overlay()
INK = {p for p,(key,r,c) in ORIGIN.items() if grids[key][r][c] == '#'}


def product_clue(r,c):
    a = grids['G']
    result = 1
    for dr,dc in DIRECTIONS:
        u,v = r+dr,c+dc
        count = 0
        while 0 <= u < len(a) and 0 <= v < len(a) and a[u][v] == '#':
            count += 1
            u,v = u+dr, v+dc
        result *= max(1, count)
    return result


def area_clue(r,c):
    a = grids['P']
    seen = {(r,c)}
    stack = [(r,c)]
    while stack:
        i,j = stack.pop()
        for dr,dc in DIRECTIONS:
            u,v = i+dr,j+dc
            if (u,v) in seen or not (0 <= u < len(a) and 0 <= v < len(a)):
                continue
            if a[u][v] == a[r][c]:
                stack.append((u,v))
                seen.add((u,v))
    return len(seen)


def verify_clues():
    assert INK.issuperset(NUMBERS)
    assert INK.isdisjoint(PUNCT_CELLS)
    for p,n in NUMBERS.items():
        key,r,c = ORIGIN[p]
        if key == 'G':
            assert product_clue(r,c) == n
        elif key == 'P':
            assert area_clue(r,c) == n
    # The three blue numbers form a date, not green or pink clues.
    assert [NUMBERS[p] for p in [(4,5),(1,9),(0,10)]] == [9,1,8]


def ink_lines(vertical=False):
    long_shapes = '|■' if vertical else '—■'
    for line in range(SIDE):
        coords = [(k,line) if vertical else (line,k) for k in range(SIDE)]
        pts = [p for p in coords if p in INK and GRID_RAW[p[0]][p[1]] in SYMBOLS]
        glyphs = ''.join(GRID_RAW[i][j] for i,j in pts)
        code = ''.join('-' if c in long_shapes else '.' for c in glyphs)
        yield line+1, glyphs, code, decode.get(code, '_'), pts


def white_lines(vertical=False, ink=INK):
    """Both projections of the same 27 marks. Small punctuation has a short shadow."""
    long_shapes = '|■' if vertical else '—■'
    for line in range(SIDE):
        coords = [(k,line) if vertical else (line,k) for k in range(SIDE)]
        pts = [p for p in coords if p not in ink and GRID_RAW[p[0]][p[1]] != '.']
        glyphs = ''.join(GRID_RAW[i][j] for i,j in pts).replace('P','.')
        if not glyphs:
            code, char = '', ' '
        elif glyphs in ('-', ','):
            code, char = '', glyphs
        else:
            code = ''.join('-' if c in long_shapes else '.' for c in glyphs)
            char = decode.get(code, '?')
        yield line + 1, glyphs, code, char, pts


def verify_white():
    rows, cols = list(white_lines()), list(white_lines(True))
    expected = {(r,c) for r,row in enumerate(GRID_RAW) for c,s in enumerate(row)
                if s != '.' and (r,c) not in INK}
    assert len(expected) == 27
    for group in rows,cols:
        used = [p for line in group for p in line[-1]]
        assert len(used) == len(expected) and set(used) == expected
    assert sum(len(v[2]) for v in rows) == sum(len(v[2]) for v in cols[:-1]) == 25
    assert rows[10][2] == '.-..' and cols[2][2] == cols[9][2] == '-..'
    raw = ''.join(entry[3] for entry in rows+cols)
    assert raw == 'GOOD-BYE, LEADERBOARDN'
    assert cols[-1][1:3] == ('|.', '-.')
    return rows, cols, raw


if __name__ == '__main__':
    verify_clues()
    rows, cols, raw = verify_white()
    for group in rows, cols:
        print('WHITE   ' + ('ROWS' if group is rows else 'COLUMNS'))
        for i, shape, code, letter, points in group:
            print(f'{i:2}   {shape:5}   {code:5}   {letter!r}')
    print('Full mechanical reading:', raw)
    print('If the final vertical stroke and low period form a literal !:', raw[:-1] + '!')
    print('Additional check, colored marks only (numbers skipped):')
    for vertical in (False, True):
        data = list(ink_lines(vertical))
        print('columns' if vertical else 'rows', ''.join(x[3] for x in data))
