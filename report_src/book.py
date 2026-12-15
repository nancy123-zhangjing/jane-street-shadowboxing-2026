from itertools import product
from pathlib import Path
import sys, math, os, io, contextlib, re
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image

root = Path.cwd()
dest = root / "output/pdf/Shadowboxing-review"
sys.path.insert(0, str(dest / "verify"))
from decode import *
from puzzle import *
from source.extra import blue, green, pink, nums, arrows, circles, squares
from check_grids import folded
import blind
from explorations.check_glyphs import measure

with contextlib.redirect_stdout(io.StringIO()):
    alts = list(blind.explore().keys())
assert set(alts[0]) == INK
fold = folded()
fn = Path("/System/Library/Fonts/Supplemental")
for nm, file in [
    ("R", "Arial.ttf"),
    ("B", "Arial Bold.ttf"),
    ("H", "Arial Black.ttf"),
    ("M", "Courier New Bold.ttf"),
    ("D", "DIN Alternate Bold.ttf"),
    ("I", "Georgia Italic.ttf"),
]:
    fm.registerFont(TTFont(nm, str(fn / file)))
for nm, n in [("C", 193), ("K", 385)]:
    fm.registerFont(
        TTFont(
            nm,
            str(Path("~/Library/Fonts/Sarasa-SuperTTC.ttc").expanduser()),
            subfontIndex=n,
        )
    )
W, H = 595.276, 841.89
L = 42
R = W - L
A = R - L
navy = "#112838"
teal = "#006C62"
ocean = "#225CA1"
dim = "#4D6474"
muted = "#667984"
rule = "#CBD5D9"
paper = "#FCFBF7"
white = "#FFFFFF"
gold = "#FFD065"
rust = "#AE421F"
warm = "#FFF0D3"
mint = "#E5F3EE"
ice = "#E7F0FA"
dark = "#10293A"
colors = {"B": "#346AA6", "G": "#13786A", "P": "#A73F62", "O": "#B05316"}
tints = {"B": "#B0CEF0", "G": "#99D9C5", "P": "#F1B7C9", "O": "#F8C28D"}
pales = {"B": "#E4EFF8", "G": "#E3F4ED", "P": "#FCE9F0", "O": "#FCECDC"}
official = "https://www.janestreet.com/puzzles/"
urls = {
    "B": "spiral-region-index",
    "G": "it-s-symmetric-2-index",
    "P": "choco-banana-index",
    "O": "shut-the-box-index",
}
titles = {
    "B": "Spiral Region",
    "G": "It’s Symmetric 2",
    "P": "Choco Banana",
    "O": "Shut the Box",
}
years = {"B": "2018.09", "G": "2021.07", "P": "2023.07", "O": "2025.11"}
C = Canvas(str(dest / "Shadowboxing.pdf"), pagesize=(W, H), pageCompression=1)
C.setTitle("Shadowboxing | 从四张解图到一句告别")
C.setSubject("Jane Street 2026 年 12 月谜题 · 独立解题报告与复核说明")
C.setAuthor("Shadowboxing Review")
C.setCreator("Shadowboxing Review")
C.setViewerPreference("DisplayDocTitle", "true")


def col(c):
    return HexColor(c)


def box(x, y, w, h, bg=None, stroke=None, sw=1, rad=0):
    if bg:
        C.setFillColor(col(bg))
    if stroke:
        C.setStrokeColor(col(stroke))
        C.setLineWidth(sw)
    if rad:
        C.roundRect(
            x, H - y - h, w, h, rad, stroke=int(bool(stroke)), fill=int(bool(bg))
        )
    else:
        C.rect(x, H - y - h, w, h, stroke=int(bool(stroke)), fill=int(bool(bg)))


def line(x, y, X, Y, c=rule, sw=0.7, dash=None):
    C.saveState()
    C.setStrokeColor(col(c))
    C.setLineWidth(sw)
    if dash:
        C.setDash(dash)
    C.line(x, H - y, X, H - Y)
    C.restoreState()


def dot(x, y, r, c, edge=None, sw=0.6):
    C.setFillColor(col(c))
    if edge:
        C.setStrokeColor(col(edge))
        C.setLineWidth(sw)
    C.circle(x, H - y, r, stroke=int(bool(edge)), fill=1)


def poly(pts, fill, ed=None, sw=0.6):
    p = C.beginPath()
    p.moveTo(pts[0][0], H - pts[0][1])
    for x, y in pts[1:]:
        p.lineTo(x, H - y)
    p.close()
    C.setFillColor(col(fill))
    if ed:
        C.setStrokeColor(col(ed))
        C.setLineWidth(sw)
    C.drawPath(p, stroke=int(bool(ed)), fill=1)


def arrow(x, y, X, Y, c=navy, sw=1, tip=4):
    a = math.atan2(Y - y, X - x)
    u, v = math.cos(a) * tip, math.sin(a) * tip
    line(x, y, X - u * 0.6, Y - v * 0.6, c, sw)
    poly(
        [
            (X, Y),
            (X - u - v * 0.51, Y - v + u * 0.51),
            (X - u + v * 0.51, Y - v - u * 0.51),
        ],
        c,
    )


def wid(s, size=10, f="C"):
    return fm.stringWidth(str(s), f, size)


def t(x, y, s, size=10, f="C", c=navy, align="l", url=None, maxw=None):
    s = str(s)
    w = wid(s, size, f)
    if maxw and w > maxw + 0.1:
        print("WIDTH", pg, s, round(w), maxw)
    if align == "c":
        x -= w / 2
    if align == "r":
        x -= w
    if x + w > W - 6 or x < 5:
        print("BOUND", pg, s, round(x), round(w))
    if any(ord(ch) not in fm.getFont(f).face.charToGlyph for ch in s):
        print(
            "MISSING",
            f,
            s,
            [ch for ch in s if ord(ch) not in fm.getFont(f).face.charToGlyph],
        )
    C.setFillColor(col(c))
    C.setFont(f, size)
    C.drawString(x, H - y, s)
    if url:
        p = (x, H - y - size * 0.33, x + w, H - y + size)
        if url.startswith("#"):
            C.linkAbsolute("", url[1:], p, thickness=0)
        else:
            C.linkURL(url, p, relative=0, thickness=0)


def mid(x, y, s, size=10, f="C", c=navy):
    t(
        x,
        y + size * (0.34 if f in ["B", "M", "R", "D", "H"] else 0.37),
        s,
        size,
        f,
        c,
        "c",
    )


def lines(s, w, size, f):
    parts = re.findall(r"[A-Za-z0-9][A-Za-z0-9_+./’'-]*|.", s)
    out = []
    cur = ""
    for u in parts:
        if wid(cur + u, size, f) > w and cur and u not in "。，！、；：）”》？〕]":
            if cur[-1] in "“（《":
                out.append(cur[:-1])
                cur = cur[-1] + u
            else:
                out.append(cur.rstrip())
                cur = u.lstrip()
        else:
            cur += u
    if cur:
        out.append(cur)
    return out


def para(x, y, s, w=A, size=10.7, lead=17.3, c=navy, f="C", limit=None):
    a = lines(s, w, size, f)
    if limit and len(a) > limit:
        print("LINES", pg, len(a), limit, s[:16])
    for i, q in enumerate(a):
        t(x, y + i * lead, q, size, f, c)
    return y + len(a) * lead


def label(x, y, s, c=teal):
    t(x, y, s, 12, "K", c)


def cap(x, y, s, w=A):
    return para(x, y, s, w, 9, 14, dim)


def head(n, section, title, sub):
    global pg
    pg = n
    box(0, 0, W, H, paper)
    C.bookmarkPage("p" + str(n))
    C.addOutlineEntry(title, "p" + str(n), level=0, closed=False)
    box(L, 29, 6, 6, teal)
    t(L + 12, 35, "SHADOWBOXING", 8.3, "H", navy, url="#p1")
    t(R, 35, section, 8.5, "B", teal, "r")
    line(L, 46, R, 46, navy, 0.85)
    t(L, 84, title, 23, "K", navy, maxw=A)
    para(L, 110, sub, A, 10.7, 16.7, dim, limit=2)
    line(L, 794, R, 794)
    t(L, 812, "JANE STREET    /    DEC 2026", 8.2, "B", dim)
    t(L + 149, 812, "独立解题报告     ·     供团队复核", 8.2, "C", dim)
    t(R, 813, f"{n:02d}    /    16", 10, "D", navy, "r")


def end():
    C.showPage()


def note(y, ttl, txt, h=80, accent=teal, bg=mint):
    box(L, y, A, h, bg)
    box(L, y, 3, h, accent)
    t(L + 14, y + 21, ttl, 11.4, "K", accent)
    bot = para(L + 14, y + 41, txt, A - 27, 10.25, 16, navy)
    if bot - 12 > y + h:
        print("NOTE OVER", pg, bot - 12 - y - h)


def imagefile(p, x, y, w, h):
    C.drawImage(
        str(p),
        x,
        H - y - h,
        width=w,
        height=h,
        preserveAspectRatio=True,
        anchor="c",
        mask="auto",
    )


def glyph(x, y, a, s, c=navy):
    if a == "—":
        box(x - 0.33 * s, y - 0.043 * s, 0.66 * s, 0.086 * s, c)
    elif a == "|":
        box(x - 0.043 * s, y - 0.33 * s, 0.086 * s, 0.66 * s, c)
    elif a == "■":
        box(x - 0.32 * s, y - 0.32 * s, 0.64 * s, 0.64 * s, c)
    elif a == "•":
        dot(x, y, s * 0.066, c)
    elif a == "-":
        box(x - s * 0.112, y + s * 0.05, 0.224 * s, s * 0.068, c)
    elif a == ",":
        t(x, y + 0.21 * s, ",", 0.52 * s, "B", c, "c")
    elif a == "P":
        box(x - s * 0.037, y + s * 0.13, s * 0.074, s * 0.074, c)
    elif a.isdigit():
        mid(x, y, a, s * (0.49 if len(a) == 2 else 0.57), "B", c)


def code(x, y, seq, s=10, c=teal, vertical=False):
    for i, ch in enumerate(seq):
        u = x + (0 if vertical else i * s)
        v = y + (i * s if vertical else 0)
        if ch == "-":
            box(u - s * 0.335, v - s * 0.096, s * 0.67, s * 0.192, c)
        else:
            dot(u, v, 0.123 * s, c)


def markgrid(x, y, u, mode="white", axis=False, mask=INK, em=(), outlines=True):
    sz = 11 * u
    cover = mode == "cover"
    box(x, y, sz, sz, "#14394A" if cover else white)
    for i, j in product(range(11), repeat=2):
        p = i, j
        key = ORIGIN[p][0] if p in ORIGIN else None
        X = x + j * u
        Y = y + i * u
        g = GRID_RAW[i][j]
        fill = None
        if mode == "raw":
            if p in NUMBERS:
                fill = warm
            if p in PUNCT_CELLS:
                fill = "#F8E1DB"
        elif mode == "slots":
            fill = pales[key] if key else warm
        elif mode == "mini":
            if p in mask:
                fill = navy
        else:
            if p in mask:
                fill = (
                    {"G": "#287669", "P": "#AA576C", "B": "#386694", "O": "#BF7538"}
                    if cover
                    else tints
                )[key]
            elif p in em and not cover:
                fill = warm
        if fill:
            box(X, Y, u, u, fill)
        if mode in ("slots", "mini"):
            continue
        if mode not in ("raw", "overlay") and p in mask:
            continue
        if p in PUNCT_CELLS or p in em:
            fc = gold if cover else rust
        elif cover:
            fc = white
        elif mode == "overlay" and p in mask and p not in NUMBERS:
            fc = colors[key]
        else:
            fc = navy
        glyph(X + 0.5 * u, Y + 0.5 * u, g, u, fc)
    for i in range(1, 11):
        gc = "#486171" if cover else ("#DCE3E5" if mode == "mini" else "#ABBDC5")
        line(x + i * u, y, x + i * u, y + sz, gc, 0.32)
        line(x, y + i * u, x + sz, y + i * u, gc, 0.32)
    gc = "#D4E6E4" if cover else navy
    if outlines:
        for a, b, r, s in [(5, 0, 5, 6), (6, 5, 6, 11), (0, 6, 6, 6), (5, 5, 11, 5)]:
            line(x + a * u, y + b * u, x + r * u, y + s * u, gc, u * 0.052)
    box(x, y, sz, sz, None, gc, max(0.5, u * 0.036))
    if axis:
        for k in range(11):
            mid(x + (k + 0.5) * u, y - 9, k + 1, 8, "D", dim)
            mid(x - 10, y + (k + 0.5) * u, k + 1, 8, "D", dim)
    if mode == "slots":
        for idx, (k, i, j, h, w) in enumerate(ROOMS):
            cx = x + (j + w / 2) * u
            cy = y + (i + h / 2) * u
            mid(cx, cy - 6, ["NW", "NE", "SW", "SE"][idx], 15, "D", colors[k])
            mid(cx, cy + 10, f"{h} × {w}", 10, "K", colors[k])
        glyph(x + 5.5 * u, y + 5.5 * u, "•", u)


facecol = {
    -1: "#97C2D6",
    1: "#DA9CB0",
    -2: "#9ACEAB",
    2: "#FFD484",
    -3: "#C4BDE3",
    3: "#ECA486",
}


def draw_mark(x, y, u, p, k, fc):
    if k == "O" and p in arrows:
        for d in arrows[p]:
            a, b = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}[d]
            arrow(x, y, x + 0.405 * u * a, y + 0.405 * u * b, fc, 0.06 * u, 0.22 * u)
    if k == "O" and p in circles:
        dot(x, y, u * 0.41, white, navy, 0.7)
        fc = navy
    if k == "O" and p in squares:
        box(x - u * 0.39, y - u * 0.39, u * 0.78, u * 0.78, white, navy, 0.7)
        fc = navy
    val = {"O": nums, "G": green, "P": pink, "B": {}}[k].get(p)
    if val:
        mid(x, y, val, u * (0.49 if val > 9 else 0.55), "B", fc)


def board(x, y, size, k, crop=True, axes=True, face=False, overlay=None, clues=True):
    a = grids[k]
    n = len(a)
    u = size / n
    box(x, y, size, size, white)
    for i, j in product(range(n), repeat=2):
        p = i, j
        X = x + u * j
        Y = y + u * i
        fill = None
        if face:
            fill = facecol[fold[p][1]] if p in fold else "#EFF1EE"
        elif overlay is not None:
            fill = overlay.get(p, pales[k] if a[i][j] == "#" else white)
        elif a[i][j] == "#":
            fill = tints[k]
        if fill:
            box(X, Y, u, u, fill)
        if clues:
            draw_mark(X + 0.5 * u, Y + 0.5 * u, u, p, k, navy)
    for i in range(1, n):
        line(x + i * u, y, x + i * u, y + size, "#8DA2AE", 0.36)
        line(x, y + i * u, x + size, y + i * u, "#8DA2AE", 0.36)
    if k == "B":
        for i, j in product(range(n), repeat=2):
            X = x + j * u
            Y = y + i * u
            if i and blue[i][j] != blue[i - 1][j]:
                line(X, Y, X + u, Y, navy, 1.04)
            if j and blue[i][j] != blue[i][j - 1]:
                line(X, Y, X, Y + u, navy, 1.04)
    if axes:
        for i in range(n):
            mid(x - 9, y + (i + 0.5) * u, i + 1, 7.1, "D", dim)
            mid(x + (i + 0.5) * u, y - 8, i + 1, 7.1, "D", dim)
    box(x, y, size, size, None, navy, 0.95)
    if crop:
        _, r, c, h, w = next(z for z in ROOMS if z[0] == k)
        X = x + (0 if c else n - w) * u
        Y = y + (0 if r else n - h) * u
        box(X, Y, w * u, h * u, None, white, 3.5)
        box(X, Y, w * u, h * u, None, colors[k], 2.1)


def part(y, k, topic, description, computation, stat):
    main = colors[k]
    board(L + 14, y + 18, 222, k)
    x = L + 260
    w = R - x
    t(
        x,
        y + 15,
        years[k] + "    /    " + titles[k],
        11.4,
        "B",
        main,
        url=official + urls[k] + "/",
    )
    t(x, y + 44, topic, 15.1, "K", navy, maxw=w)
    b = para(x, y + 68, description, w, 10.5, 16.5, navy, limit=4)
    b = para(x, b + 9, computation, w, 10.2, 16.1, dim, limit=5)
    if b > y + 232:
        print("PART", k, b - y)
    local = {
        "B": "左上角的整个小区恰有 6 格，全部涂色。",
        "G": "例如 (1, 3) 右看 10 格，下看 3 格，乘积为 30。",
        "P": "例如 (1, 7) 标了 1，周围相邻格必须留白。",
        "O": "左上角向下 3 格就到盒面，向右则需 8 格。",
    }
    t(x, y + 198, local[k], 9.65, "K", main, maxw=w)
    box(x, y + 218, w, 25, pales[k])
    t(x + 8, y + 235, stat, 9.55, "K", main, maxw=w - 14)


def design_cover():
    global pg
    pg = 1
    C.bookmarkPage("p1")
    C.addOutlineEntry("Shadowboxing  /  解题与复核", "p1")
    box(0, 0, W, H, navy)
    t(L, 49, "JANE STREET     /     PUZZLES", 10, "B", gold)
    t(R, 49, "DECEMBER   2026", 10, "B", white, "r")
    line(L, 63, R, 63, "#56808B")
    t(L - 2, 133, "SHADOWBOXING", 49, "H", white, maxw=A + 3)
    t(L, 178, "四张解图，一句告别", 25, "K", gold)
    t(
        L,
        207,
        "从四张纸的内角，读出同一组符号在两个方向上的投影。",
        11.7,
        "C",
        "#D3E6E5",
    )
    x = L + 2
    y = 265
    u = 31.3
    markgrid(x, y, u, "cover", em={(7, 10)})
    for i, (_, _, sig, _, _) in enumerate(white_lines()):
        code(x + 11 * u + 14, y + (i + 0.5) * u, sig, 9, "#8CE1C7")
    for j, (_, _, sig, _, _) in enumerate(white_lines(True)):
        code(x + (j + 0.5) * u, y + 11 * u + 14, sig, 9, "#8BBDEA", True)
    x = 460
    for i, (no, txt, c) in enumerate(
        [
            (2, "题面线索", white),
            (3, "四张解图", white),
            (6, "裁切与定位", white),
            (9, "双向投影", white),
            (12, "标点辨析", white),
            (13, "整句复算", gold),
            (14, "反例与边界", white),
            (16, "运行核验", white),
        ]
    ):
        yy = 283 + i * 43
        t(x, yy, f"{no:02}", 10, "D", "#94B5BB", url=f"#p{no}")
        t(x + 23, yy, txt, 10.2, "K", c, url=f"#p{no}")
        line(x, yy + 12, R, yy + 12, "#385565", 0.55)
    line(L, 724, R, 724, "#56808B")
    t(L, 750, "独立解题报告   /   团队核验版", 12, "K", white)
    t(R, 750, "15  DEC  2026", 10, "D", gold, "r")
    t(L, 778, "含完整谜底。想先自行验证拼法，可先读到第 8 页。", 10, "C", "#BBD1D4")
    end()


design_cover()
head(
    2,
    "01    /    CLUES",
    "从便签上消失的三个字母",
    "照片里有四张彩边网格、一张黄边方格纸和两张便签。便签既提示了去哪里找规则，也给出了一种可以逐字验证的编码。",
)
imagefile(dest / "original/orig_shadowboxing.jpg", L, 149, A, A * 1061 / 1884)
cap(
    L,
    454,
    "图 01    原题照片。上排为蓝、绿，下排为粉、橙。右下角的黄页是另一个独立网格。",
)
label(L, 493, "先按英文语法补全，再把补出的字母反查成电码")
for i, (s, target, a, co) in enumerate(
    [
        ("puzzle...", "puzzles", "S", "..."),
        ("-here’s", "there’s", "T", "-"),
        ("phras.", "phrase", "E", "."),
    ]
):
    x = L + i * 174
    line(x, 508, x + 159, 508, rule)
    t(x, 532, s, 14, "B", navy)
    arrow(x + 72, 527, x + 90, 527, dim, 0.9, 4)
    t(x + 99, 532, target, 12, "R", teal)
    t(x, 559, a, 15, "H", teal)
    code(x + 34, 554, co, 16, teal)
para(
    L,
    590,
    "三个异常位置都恰好用对应的莫尔斯码替掉一个字母。这个规律给出直接的检验标准：若黄页也使用点和划，就要能解释为什么它同时出现横杠、竖杠、方块和小圆点。".replace(
        "标准：若", "标准。若"
    ),
    A,
    10.8,
    17.5,
    navy,
)
label(L, 654, "再把题面提示变成可以检查的操作")
para(
    L,
    680,
    "“old ideas and new ones” 提醒我们在旧题中找规则，用今年的线索重新填图。“crop” 可以指裁切，黄页的粗线恰好围出了四块矩形和一个中心格。题名里的 shadow 则提示从不同方向看图形的长短。这些都是待检验的解释，后面用数字、标点和解码结果逐项判断。",
    A,
    10.7,
    17.4,
)
t(L, 771, "原始材料", 9.5, "K", teal)
t(
    L + 57,
    771,
    "original/orig_shadowboxing.jpg     +     original/dec-2026.pdf",
    9,
    "M",
    dim,
)
end()
head(
    3,
    "02    /    SOLVED GRIDS",
    "蓝图与绿图，先找对称中心",
    "用旧题的填格规则处理本月 PDF 的前两页。下图深色边框标出稍后要裁下的内角。纸面坐标以左上为起点，行向下、列向右，均从 1 开始。",
)
part(
    158,
    "B",
    "每个区域都要涂同样多的格子",
    "粗线分出 24 区。所有涂格须沿边连通，整体转过 90° 后不变。先选旋转中心，把互相旋转可达的格子绑在一起。一个格子若会转出边界，就只能留白。",
    "再让各区的涂格数等于同一个正整数。可覆盖全部区域的候选中心有 9 个。检查连通性后只剩 (9, 9)，每区 6 格，共 144 格。",
    "取左下角     行 13–17     列 1–6",
)
line(L, 431, R, 431)
part(
    462,
    "G",
    "数字等于四个方向的可见长度之积",
    "数字格必涂。向上、右、下、左数连续的涂格，遇白格或边界就停，不含自身。长度为零的方向乘 1。涂格整体还必须连通，并具有旋转或镜像对称性。",
    "25 个数字先排除会把题给格映出边界的变换。剩余 9 种里，只有绕 (7, 7.5) 旋转 180° 可行。中心落在两列之间，共涂 114 格。",
    "取右下角     行 8–13     列 9–13",
)
cap(
    L,
    752,
    "图 02    左侧的数字是本月线索。点击右侧英文题名可查旧题规则。此处只取涂色结果，旧题各自的最终数值不参与拼图。",
)
end()
head(
    4,
    "02    /    SOLVED GRIDS",
    "粉图与橙图，分别检查面积和折叠",
    "本月 PDF 第 3、4 页采用两种不同的局部线索。粉图要判断同色连通块的形状，橙图还要核实平面解能否无重叠地折成一个盒子。",
)
part(
    158,
    "P",
    "涂色块是矩形，白色块必须有缺口",
    "沿公共边连接同色格。每个数字都给出所在连通块的面积，数字格可能是任一颜色。面积为 1 的格子必涂，因为单格本身就是矩形，不能成为白色块。",
    "任一 2 × 2 小块恰有三格涂色，会造成凹角。先排除这种局部形状，再逐块检查外接矩形和实际面积。30 个线索全部吻合，唯一解涂了 68 格。",
    "取右上角     行 1–5     列 7–12",
)
line(L, 431, R, 431)
part(
    462,
    "O",
    "留下能完整包住长方体的部分",
    "数字格保留，数字统计含自身的 3 × 3 邻域内有多少格保留。箭头格剪去，箭头标出同行同列最近的保留格方向，等距时全部标出。",
    "保留区必须沿边连通，剪走的每一块都要通到边界。随后检查折叠、圆点和方框的位置。图中 112 格正好组成一个 4 × 4 × 5 的盒面。",
    "取左上角     行 1–6     列 1–5",
)
cap(
    L,
    752,
    "图 03    橙色表示留作盒面的区域，白色表示剪去的区域。小圆圈和方框是题目原有标记，折叠检查见下一页。",
)
end()
head(
    5,
    "03    /    FOLDING",
    "平面上的两格，折后可能紧挨着",
    "沿橙图相邻的保留格行走，同时记录格心位置和朝向。走到盒棱时，下一格转入相邻面。若同一格从两条路径得到不同朝向，或两格占据同一位置，就排除该放置。",
)
label(L, 166, "展开图按折后所在面着色")
label(351, 166, "六面按相同坐标方向铺平")
board(L + 13, 207, 251, "O", crop=False, face=True)


def drawface(normal, x, y, u):
    axis = abs(normal) - 1
    a, b = [i for i in range(3) if i != axis]
    w, h = [4, 4, 5][a], [4, 4, 5][b]
    t(
        x + w * u / 2,
        y - 6,
        ("−" if normal < 0 else "+") + "XYZ"[axis],
        9,
        "K",
        navy,
        "c",
    )
    for p, (pos, n, *_) in fold.items():
        if n != normal:
            continue
        X = x + pos[a] * u / 2
        Y = y + pos[b] * u / 2
        box(X - u / 2, Y - u / 2, u, u, facecol[n], white, 0.6)
        draw_mark(X, Y, u, p, "O", navy)
    box(x, y, w * u, h * u, None, navy, 0.75)


for idx in range(3):
    for side in (0, 1):
        drawface(
            (idx + 1) * (1 if side else -1), 357 + side * 112, 197 + idx * 101, 14.8
        )
cap(
    L,
    495,
    "图 04    相对两面采用相同的坐标轴，便于逐格比对。右图每对圆圈都落在左右两块的相同位置。",
)
line(L, 518, R, 518)
label(L, 546, "从 892 个起点缩小到 1 个完整解")
para(
    L,
    572,
    "平面约束先固定 256 格中的 236 格。按最少与最多保留格数，盒子表面积介于 109 和 117 之间。枚举满足面积范围的整数边长，并固定起始格的面和朝向，剩下 892 个起始放置。",
)
para(
    L,
    624,
    "最大的必涂连通块有 65 格。先折这部分，只有 7 个放置不冲突。再补完其余格子，检查整图连通、剪去部分通边、面上无重叠、圆圈正对和方框同面相邻，最后只剩一种。",
)
note(
    678,
    "可以手算的一对方框",
    "原图 (5, 8) 和 (7, 2) 上都写着 5。折好后，它们在左上蓝色的 −X 面上上下相邻。两块 4 × 4 端面加四块 4 × 5 侧面，表面积为 2 × 16 + 4 × 20 = 112。",
    91,
)
end()
head(
    6,
    "04    /    ASSEMBLY",
    "四张纸怎样围住中心点",
    "把黄页粗线当作纸张的接缝。四块矩形各占 30 格，正中剩下一格，恰好能容下圆点。先假定纸张保持正面朝上、文字朝正，取各纸靠近中心的那个角。",
)
markgrid(56, 165, 19.7, "raw", True)
markgrid(328, 165, 19.7, "slots", True)
arrow(284, 273, 305, 273, teal, 1.4, 6)
cap(
    L,
    405,
    "图 05    黄底标出八个数字，浅红底标出三处小标点。右图中的尺寸按行数 × 列数记录。",
)
label(L, 439, "不预设英文答案，先检查数字和标点的相对位置")
para(
    L,
    465,
    "将四张纸分配给左上、右上、左下、右下四个位置，共有 24 种排法。假设数字要落在涂色格，小标点要露在白格。第一条留下 4 种，其中 3 种会遮住右下角的句点，只剩下表这一种。",
    A,
    10.5,
    17,
)


def table(y, widths, heads, rows, step=28, sz=10):
    assert abs(sum(widths) - A) < 1
    box(L, y, A, 25, navy)
    for j, h in enumerate(heads):
        t(L + sum(widths[:j]) + 8, y + 16.5, h, 9.4, "K", white, maxw=widths[j] - 13)
    for i, row in enumerate(rows):
        yy = y + 25 + i * step
        if i % 2 == 0:
            box(L, yy, A, step, "#EFF3F2")
        for j, s in enumerate(row):
            c = navy if not j else dim
            if isinstance(s, tuple):
                s, c = s
            t(
                L + sum(widths[:j]) + 8,
                yy + step / 2 + 3.7,
                s,
                sz,
                "K" if j == 0 else "C",
                c,
                maxw=widths[j] - 11,
            )
        line(L, yy + step, R, yy + step, rule, 0.48)


table(
    521,
    [94, 134, 122, A - 350],
    ["黄页位置", "纸张和所取内角", "原图行 / 列", "放到黄页的行 / 列"],
    [
        [("左上  NW", colors["G"]), "绿纸  ·  右下", "8–13  /  9–13", "1–6  /  1–5"],
        [("右上  NE", colors["B"]), "蓝纸  ·  左下", "13–17  /  1–6", "1–5  /  6–11"],
        [("左下  SW", colors["P"]), "粉纸  ·  右上", "1–5  /  7–12", "7–11  /  1–6"],
        [("右下  SE", colors["O"]), "橙纸  ·  左上", "1–6  /  1–5", "6–11  /  7–11"],
    ],
    step=27,
)
note(
    682,
    "原朝向是一个假设",
    "从右上开始逆时针读，恰好按 2018、2021、2023、2025 排列，符合便签里的时间提示。若允许各纸翻面和旋转，颜色条件仍会留下多个候选，详见第 14 页。",
    88,
)
end()
head(
    7,
    "04    /    ASSEMBLY",
    "把黄页放回四张完整解图",
    "将四张解图的格子缩放到同样大小，把第 6 页选出的内角围在一起。下图保留了所有纸张的完整边界。金框标出黄页覆盖范围，只有框内的涂色状态参与解码。",
)


def assembly():
    u = 14.15
    x = W / 2 - 15 * u
    y = 158
    # Outer extents from actual source-relative offsets are 30 columns x 33 rows.
    for k, r, j, h, w in ROOMS:
        n = len(grids[k])
        sr = 0 if r else n - h
        sc = 0 if j else n - w
        xo = x + (8 + j - sc) * u
        yo = y + (12 + r - sr) * u
        for a, b in product(range(n), repeat=2):
            X = xo + b * u
            Y = yo + a * u
            if grids[k][a][b] == "#":
                box(X, Y, u, u, tints[k])
            else:
                box(X, Y, u, u, white)
        for i in range(1, n):
            line(xo + i * u, yo, xo + i * u, yo + n * u, "#A6B6B9", 0.35)
            line(xo, yo + i * u, xo + n * u, yo + i * u, "#A6B6B9", 0.35)
        box(xo, yo, n * u, n * u, None, navy, 1)
    ox = x + 8 * u
    oy = y + 12 * u
    markgrid(ox, oy, u, "overlay")
    box(ox - 1, oy - 1, 11 * u + 2, 11 * u + 2, None, "#CA7800", 2.4)
    box(ox - 2.5, oy - 2.5, 11 * u + 5, 11 * u + 5, None, gold, 0.75)
    for i, (cx, cy, s, k) in enumerate(
        [
            (x, y + 15, "绿  /  13 × 13", "G"),
            (x + 30 * u, y - 8, "蓝  /  17 × 17", "B"),
            (x, y + 32 * u, "粉  /  12 × 12", "P"),
            (x + 30 * u, y + 34.25 * u, "橙  /  16 × 16", "O"),
        ]
    ):
        t(cx, cy, s, 10, "K", colors[k], "r" if i % 2 else "l")


assembly()
cap(
    L,
    674,
    "图 06    金框内暂时保留了所有符号。四个内角依次占 6 × 5、5 × 6、5 × 6 和 6 × 5 格，中心那一格归黄页。",
)
note(
    695,
    "用一个格子校准位置",
    "黄页左上角 (1, 1) 正对绿色解图的 (8, 9)。沿同一行向右走四格，黄页上的 7 便落在绿色解图 (8, 13)。再向右跨过粗线，就到了蓝色解图 (13, 1)。",
    80,
)
end()
head(
    8,
    "04    /    ASSEMBLY",
    "五个数字能回到原图验算",
    "定位之后，还可以反过来问一个更严格的问题。黄页的数字落进原图后，是否满足那张纸的规则？关键是先回到整张解图，计数结束后才能裁切。",
)
go = {(i, 12): tints["G"] for i in range(9)}
go.update({(12, j): tints["G"] for j in range(1, 12)})
po = {(i, 11): "#F5A17D" for i in range(7)}
po.update({(i, 7): "#BAAAD7" for i in range(1, 4)})
po.update({(i, j): tints["P"] for i in range(4, 8) for j in range(2, 7)})
board(57, 171, 211, "G", overlay=go, clues=False)
board(337, 171, 211, "P", overlay=po, clues=False)
for a, x, nn in [("G", 57, 13), ("P", 337, 12)]:
    for pos, n in NUMBERS.items():
        k, i, j = ORIGIN[pos]
        if k != a:
            continue
        u = 211 / nn
        cx = x + (j + 0.5) * u
        cy = 171 + (i + 0.5) * u
        dot(cx, cy, u * 0.45, navy)
        mid(cx, cy, n, u * 0.49, "B", white)
cap(L, 404, "绿图    加深的格子是两处数字的视线范围。", 249)
cap(322, 404, "粉图    橙、粉两块跨越裁切线，紫块完整保留。", 230)
table(
    436,
    [85, 98, 90, A - 273],
    ["黄页坐标", "原图坐标", "读到的数", "完整解图上的验算"],
    [
        [("(1, 5)", teal), "绿 (8, 13)", "7", "上 7、下 1，左右为 0。积为 7 × 1。"],
        [("(6, 1)", teal), "绿 (13, 9)", "21", "左 7、右 3，上下为 0。积为 7 × 3。"],
        [
            ("(7, 6)", colors["P"]),
            "粉 (1, 12)",
            "7",
            "第 1–7 行，第 12 列。面积为 7 × 1。",
        ],
        [
            ("(10, 2)", colors["P"]),
            "粉 (4, 8)",
            "3",
            "第 2–4 行，第 8 列。面积为 3 × 1。",
        ],
        [
            ("(11, 1)", colors["P"]),
            "粉 (5, 7)",
            "20",
            "第 5–8 行，第 3–7 列。面积为 4 × 5。",
        ],
    ],
    29,
    9.95,
)
note(
    634,
    "另外三个数字能说明什么？",
    "在蓝区，从靠近中心的位置沿对角线向右上读，依次是 9、1、8。它们可读作 9/18，即 2018 年 9 月，与蓝题时间吻合。蓝题本身没有数字规则，因此这层解释比表中的五次验算弱。",
    89,
    rust,
    warm,
)
cap(
    L,
    753,
    "图 07    深色圆标是从黄页映回去的数字。面积为 20 的粉色矩形在裁片内只露出 (5, 7) 这一格，另外 19 格在框外。",
)
end()
head(
    9,
    "05    /    TWO PROJECTIONS",
    "一格符号，可以同时贡献两个信号",
    "用四块裁片遮去涂色处。黄页的 121 格有 57 格被遮住，64 格露出。只看露出的部分，可见 24 个普通图形和 3 个小标点。这 27 个标记要沿两个方向各读一次。",
)
markgrid(56, 176, 25, "white", True, em={(4, 9), (8, 2), (10, 10)})
x = 358
label(x, 179, "同一符号的两种投影")
for i, ss in enumerate(["形状", "看宽度", "看高度"]):
    mid(x + 19 + i * 69, 211, ss, 9.4, "K", dim)
for i, (sym, h, v) in enumerate(
    [("—", "-", "."), ("|", ".", "-"), ("■", "-", "-"), ("•", ".", ".")]
):
    y = 249 + i * 48
    line(x, y - 24, R, y - 24)
    glyph(x + 19, y, sym, 27)
    for j, (cd, c) in enumerate([(h, teal), (v, ocean)]):
        xx = x + 88 + 69 * j
        code(xx - 10, y, cd, 16, c)
        mid(xx + 9, y, "点" if cd == "." else "划", 10, "K", c)
line(x, 417, R, 417)
cap(x, 441, "横读看宽度，竖读看高度。", R - x)
cap(
    L,
    478,
    "图 08    彩色格已遮去原符号，白格仍保留原位。中心圆点计入第 6 行，也计入第 6 列。",
)
label(L, 516, "拿第 1 行和第 1 列试读")
for y, seq, ds, res, c, txt in [
    (550, "——|", "--.", "G", teal, "横读时，两条横杠都很宽，竖杠却很窄。"),
    (602, "—", ".", "E", ocean, "竖读时，左上角那条横杠高度很小，变成一个点。"),
]:
    for i, ch in enumerate(seq):
        glyph(L + 16 + 33 * i, y, ch, 29)
    arrow(146, y, 165, y, c, 1, 5)
    code(183, y, ds, 17, c)
    arrow(232, y, 250, y, c, 1, 5)
    mid(268, y, res, 17, "H", c)
    para(293, y + 3, txt, R - 293, 10.1, 15, navy)
note(
    657,
    "小标点何时读成一个点？",
    "当一行只剩短横或逗号，就保留这个标点。整行没有标记时留一个空格。若小标点和其他符号一起组成电码，它的短投影就提供一个点。末列另有图形读法，第 12 页单独验证。",
    105,
)
end()


def readings(vert):
    cc = ocean if vert else teal
    bg = ice if vert else mint
    if not vert:
        head(
            10,
            "06    /    ROWS",
            "横读 11 行，末行多出了一个 L",
            "按行从上往下，每行从左往右。下表列号对应第 9 页白格图。图形横向宽度长记为划，短记为点。标点与空行也占一个字符位置。",
        )
    else:
        head(
            11,
            "06    /    COLUMNS",
            "竖读同一批白格，补全后半句",
            "回到第 9 页那张图。按列从左往右，每列从上往下。这次看高度，横杠变成点，竖杠变成划。为保留审查线索，末列先完全按莫尔斯码译出。",
        )
    y = 151
    hh = 35
    st = 37.65
    xs = [L + 22, L + 99, L + 228, L + 368, L + 478]
    box(L, y, A, hh, cc)
    for j, s in enumerate(
        [
            "列" if vert else "行",
            "所在行号" if vert else "所在列号",
            "原符号（按读序）",
            "莫尔斯码",
            "结果",
        ]
    ):
        mid(xs[j], y + 17.3, s, 9.6, "K", white)
    for num, g, co, a, pts in white_lines(vert):
        z = y + hh + (num - 1) * st
        m = z + st / 2
        special = num in ([3, 10, 11] if vert else [5, 9, 10, 11])
        if special:
            box(L, z, A, st, warm if num == 11 and vert else bg)
        elif num % 2 == 1:
            box(L, z, A, st, "#F1F3F1")
        mid(xs[0], m, f"{num:02d}", 10.4, "D", dim)
        mid(
            xs[1],
            m,
            ", ".join(str(p[0 if vert else 1] + 1) for p in pts) or "—",
            10,
            "K",
            navy,
        )
        if not pts:
            mid(xs[2], m, "无标记", 9.7, "C", dim)
        for j, (u, v) in enumerate(pts):
            sym = GRID_RAW[u][v]
            glyph(
                xs[2] + (j - (len(pts) - 1) / 2) * 28,
                m,
                sym,
                27,
                rust if (u, v) in PUNCT_CELLS else navy,
            )
        if co:
            code(xs[3] - (len(co) - 1) * 9, m, co, 18, cc)
        else:
            mid(xs[3], m, "空行" if a == " " else "按原样读", 9.4, "C", cc)
        if a == " ":
            mid(xs[4], m, "空格", 10.3, "K", cc)
        else:
            mid(xs[4], m, a, 16, "H", rust if vert and num == 11 else cc)
        line(L, z + st, R, z + st, rule, 0.46)
    y = 646
    t(L, y, "逐列结果" if vert else "逐行结果", 10.6, "K", dim)
    raw = "".join(a for _, _, _, a, _ in white_lines(vert))
    for i, a in enumerate(raw):
        x = 141 + i * 36.6
        box(x, y - 23, 32, 33, cc if not (vert and i == 10) else rust)
        if a != " ":
            mid(x + 16, y - 7, a, 16, "H", white)
        else:
            line(x + 10, y - 1, x + 22, y - 1, white, 1.2)
    if vert:
        note(
            673,
            "第 3 列和第 10 列的 D 都依赖标点",
            "逗号给第 3 列补上最后一个点，短横给第 10 列提供中间的点。拿掉它们，两列都会从“划点点”变成“划点”，由 D 变成 N。把上页末尾的 L 接到这页前十列，就读到了 LEADERBOARD。",
            100,
            ocean,
            ice,
        )
    else:
        note(
            673,
            "第 11 行的句点决定了 L",
            "第 2、5、7 列依次是竖杠、横杠、竖杠，按宽度给出“点划点”，只能读成 R。再计入第 11 列的低位句点，电码就变为“点划点点”，得到 L。这个 L 是第二个词的开头。",
            100,
        )
    end()


readings(False)
readings(True)
head(
    12,
    "07    /    PUNCTUATION",
    "最后一列是 N，还是感叹号？",
    "照表逐个译码，末列是 N。把竖杠和它正下方的低位句点看作一个整体，则更像直接画出的感叹号。",
)


def pixelrow(x, y, u, r, j, raw=True):
    source = Image.open(dest / "verify/source/p5_img-000.png").convert("L")
    cx = 96 + 95 * (j - 1)
    cy = 96 + 95 * (r - 1)
    box(x, y, u, u, white, rule, 0.55)
    for b in range(-37, 38):
        for a in range(-37, 38):
            if source.getpixel((cx + a, cy + b)) < 128:
                box(
                    x + u * (0.5 + (a - 0.5) / 95),
                    y + u * (0.5 + (b - 0.5) / 95),
                    u / 95 + 0.05,
                    u / 95 + 0.05,
                    navy,
                )
    if raw:
        line(x, y + u / 2, x + u, y + u / 2, rust, 0.5, [2, 2])
        line(x + u / 2, y, x + u / 2, y + u, rust, 0.5, [2, 2])


for rr in range(8, 12):
    pixelrow(63, 163 + (rr - 8) * 52, 52, rr, 11, False)
for rr in [8, 9, 10, 11]:
    mid(50, 163 + (rr - 7.5) * 52, rr, 8, "D", dim)
line(89, 209, 89, 348, rust, 0.55, [2, 2])
for i, (rr, j, desc) in enumerate([(6, 6, "圆点"), (11, 11, "右下句点")]):
    x = 163 + 204 * i
    pixelrow(x, 176, 150, rr, j)
    mid(x + 75, 158, f"{desc}   ({rr}, {j})", 10.5, "K", teal if not i else rust)
    w, h, xx, off = measure(rr, j)
    mid(x + 75, 350, f"{w} × {h} px", 13, "D", navy)
    mid(x + 75, 369, "居中" if not i else "下移 15.5 px", 9.6, "K", dim)
cap(
    L,
    403,
    "图 09    左侧为末列的后四格。右侧按原像素描出两种点，虚线标出格心。每格宽约 95 像素。",
)
line(L, 425, R, 425)
label(L, 454, "机械译码与图形判读分开记录")
for i, (s, a, txt, cc) in enumerate(
    [
        (
            "N",
            "机械译码",
            "第 8 行的竖杠给出划，第 11 行的句点给出点，合起来是 N。照此读，句尾会变成 LEADERBOARDN。",
            ocean,
        ),
        (
            "!",
            "图形判读",
            "竖杠和句点的横坐标分别为 1045.5 和 1046，中心相差半个像素。末点比普通点小且明显偏低，形状和句法都支持感叹号。",
            rust,
        ),
    ]
):
    y = 493 + i * 83
    mid(L + 22, y + 10, s, 30, "H", cc)
    t(L + 58, y, a, 11.2, "K", cc)
    para(L + 58, y + 21, txt, A - 62, 10.5, 16.5)
note(
    653,
    "证据边界",
    "图形解释更自然，但它引入了末列按外形读的约定。低位小点本身无法证明命题人的意图。这里把感叹号作为推荐答案的一部分，同时保留 N 的机械结果，供复核者独立裁决。",
    98,
    rust,
    warm,
)
cap(
    L,
    772,
    "测量方法    对原 PDF 第 5 页内嵌图按灰度小于 128 取前景，在每格中心 79 × 79 像素范围内量外接框。",
)
end()
head(
    13,
    "08    /    RESULT",
    "把两次读数拼在一起",
    "先读右侧的绿色结果，再读底部的蓝色结果。第 11 行的 L 和第 1 列的 E 跨过换向处，正好接出第二个词的开头。棕色标出要特别核对的符号。",
)
xx = 59
yy = 172
u = 31.7
markgrid(xx, yy, u, "white", True, em={(4, 9), (8, 2), (10, 10), (7, 10)})
for i, (_, _, seq, a, _) in enumerate(white_lines()):
    y = yy + (i + 0.5) * u
    if seq:
        code(432, y, seq, 14, teal)
    else:
        mid(451, y, "空行" if a == " " else "标点", 8.8, "K", dim)
    if a == " ":
        mid(527, y, "空格", 9, "K", teal)
    else:
        mid(527, y, a, 15, "H", teal)
for i, (_, _, seq, a, _) in enumerate(white_lines(True)):
    x = xx + (i + 0.5) * u
    cc = rust if i == 10 else ocean
    code(x, 538, seq, 12, cc, True)
    mid(x, 597, a, 14, "H", cc)
    mid(x, 615, i + 1, 8, "D", dim)
t(430, 541, "行   宽度", 10.5, "K", teal)
arrow(490, 537, 530, 537, teal, 1.3, 5)
t(430, 567, "列   高度", 10.5, "K", ocean)
arrow(525, 553, 525, 574, ocean, 1.3, 5)
t(430, 597, "末列外形像  !", 10.2, "K", rust)
box(L, 643, A, 91, navy)
t(L + 15, 665, "推荐读法    /    18 个字母，加 3 个标点和 1 个空格", 9.6, "K", gold)
t(W / 2, 711, "GOOD-BYE, LEADERBOARD!", 26, "H", white, "c", maxw=A - 24)
cap(
    L,
    760,
    "图 10    按推荐读法，每个方向都用到全部 27 个标记，其中 25 个用于字母，2 个用于标点。空格来自第 10 行。",
)
end()
head(
    14,
    "09    /    COUNTERCHECKS",
    "如果允许每张纸独立翻转呢？",
    "为了检查答案对摆法的依赖，仍取与中心相邻的四个角，但允许纸张重新分配，每张还可选择四种旋转角度和是否镜像。筛选阶段不使用任何目标字母。",
)
xs = [L + 47, L + 178, L + 312, L + 454]
for i, (num, ss) in enumerate(
    [
        ("98,304", "全部放置"),
        ("224", "数字与标点通过"),
        ("56", "不同遮盖图"),
        ("3", "五个数值吻合"),
    ]
):
    mid(xs[i], 175, num, 24, "D", teal if i == 3 else navy)
    mid(xs[i], 201, ss, 9.6, "K", dim)
    if i < 3:
        arrow(xs[i] + 46, 174, xs[i + 1] - 44, 174, teal, 1, 5)
para(
    L,
    239,
    "总数为 24 × 8⁴。先要求 8 个数字全遮、3 个标点全露，再按 121 格的遮盖情况去重。对每个候选，把落在绿纸和粉纸的数字按各自规则验算，最多吻合 5 个数。达到这个值的三张图如下。",
    A,
    10.5,
    17.3,
)
for i, (m, title, descr) in enumerate(
    zip(
        alts,
        ["A    保持原朝向", "B    橙纸上下翻转", "C    蓝橙互换，蓝纸镜像"],
        ["57 格涂色", "65 格涂色", "64 格涂色"],
    )
):
    x = L + 76 + 179 * i
    mid(x, 311, title, 10, "K", teal if not i else navy)
    markgrid(x - 63.25, 330, 11.5, "mini", mask=m, outlines=False)
    mid(x, 477, descr, 9.3, "C", dim)
    for j, vert in enumerate([False, True]):
        raw = "".join(q[3] for q in white_lines(vert, m))
        mid(x, 500 + j * 19, raw, 12.3, "M", teal if j == 0 else ocean)
cap(
    L,
    546,
    "图 11    绿字为横读，蓝字为竖读。三张图都保留机械译码。B 也有 GOOD 和 LEADER 片段，局部成词不足以定案。",
)
line(L, 566, R, 566)
label(L, 595, "再用完整前半句和后半句分别检查")
para(
    L,
    620,
    "在 56 张图里，仅要求前 9 行读出“GOOD-BYE,”，只命中 A。另一次只要求第 11 行和前 10 列读出 LEADERBOARD，也只命中 A。两次都没有使用末列。这属于已知候选词后的交叉检查，不能当作独立的概率证明。",
    A,
    10.5,
    16.8,
)
note(
    689,
    "一条容易误判的分支",
    "若改读涂色格里的普通图形，略去数字并从右到左逐列看高度，会出现 RTATHENEW。虽然中间有 THE NEW，却没有完整、统一的句子，不能据此补写一条消息。",
    86,
    rust,
    warm,
)
end()
head(
    15,
    "10    /    TECHNICAL NOTES",
    "怎样区分找到一解和只有一解",
    "直接验算已知网格只能保证它符合规则。要检查是否还有别的填法，需要让求解器从空白网格出发，用线索排除不合格的候选，再检查所有剩余解。",
)
label(L, 163, "先把格子写成变量，再检查整张图")
para(
    L,
    189,
    "每个格子只有涂色和留白两种状态。约束求解器 CP-SAT 先处理能在局部表达的规则，例如相等、求和与允许的长度组合。连通性、形状和空间冲突可以等到出现具体网格时再检查。",
    A,
    10.55,
    17.1,
)
line(L, 245, R, 245)
for idx, (k, nm, memo) in enumerate(
    [
        (
            "B",
            "旋转轨道与连通性",
            "蓝图同一旋转轨道共用状态。若某组涂格和外部涂格不连通，至少需要改变一端的状态，或在这组的邻边上涂出一个出口。把这个必要条件加回模型，再求下一张。",
        ),
        (
            "G",
            "对称与四向长度",
            "绿图的每条视线用一个整数表示，前面连续涂色，紧接的第一格要么是白格，要么已到边界。只允许乘积符合题给数字的四元组。四分之一转对称也会满足半转约束。",
        ),
        (
            "P",
            "局部矩形与整块面积",
            "粉图逐个枚举包含线索格、且面积匹配的涂色矩形。白色连通块则用沿边可达性来核验。最终遍历两色的每个连通块，用实际格数和外接矩形面积判断形状。",
        ),
        (
            "O",
            "从平面到盒面",
            "橙图固定一个必涂格作为起点，枚举可能的盒体与起点位置。每次跨过棱都更新局部坐标轴。出现重叠时，可排除让两条冲突路径同时存在的候选。",
        ),
    ]
):
    y = 271 + idx * 96
    cc = colors[k]
    box(L, y - 14, 29, 29, pales[k])
    mid(L + 14.5, y, k, 14, "H", cc)
    t(L + 43, y, nm, 11.7, "K", cc)
    t(
        R,
        y,
        {
            "B": "verify_symmetry.py",
            "G": "verify_symmetry.py",
            "P": "verify_pink.py",
            "O": "verify_orange.py",
        }[k],
        9,
        "M",
        dim,
        "r",
    )
    para(L + 43, y + 23, memo, A - 43, 10.4, 16.1, navy, limit=3)
    if idx < 3:
        line(L + 43, y + 71, R, y + 71)
note(
    666,
    "停止条件与适用范围",
    "每找到一个完整合法解就排除这个解，继续搜索，直至没有候选。四图都只找到一个符合所用规则的填法。这个结论受转录、对称类型、整格折叠和连通规则约束，既不排除其他解谜机制，也不决定最后的标点。",
    104,
)
end()
head(
    16,
    "11    /    REPRODUCIBILITY",
    "怎样独立复核这份解答",
    "从解压后的文件夹运行下列命令。快速检查只用 Python 标准库，会验算四张解图和折盒，枚举摆法，并逐行逐列解码。完整检查再读取原 PDF、测量图形、重新求解四张网格。",
)


def commands(y, cmds):
    box(L, y, A, 21 + 18 * len(cmds), navy)
    for i, s in enumerate(cmds):
        t(L + 13, y + 20 + i * 18, s, 10, "M", white, maxw=A - 21)


label(L, 162, "01    先验拼法，再比对读数")
commands(178, ["python3 -B verify/blind.py", "python3 -B verify/run.py"])
para(
    L,
    260,
    "第一条命令只使用填图、数字和标点位置，不载入莫尔斯表。第二条命令的预期结果为 5 checks passed。要看每个字母，单独运行 verify/decode.py。",
    A,
    10.5,
    17.1,
)
label(L, 326, "02    复核原始输入和解图唯一性")
commands(
    342,
    [
        "python3.12 -m venv .venv",
        ".venv/bin/python -m pip install -r verify/requirements.txt",
        ".venv/bin/python -B verify/run.py --full",
    ],
)
para(
    L,
    443,
    "上面是 macOS 和 Linux 的写法。完整模式预期为 10 checks passed。四张初始填图来自 Antigravity，重新求解时只用题面线索建立约束，得到候选后才与填图比较。唯一性限于报告列出的规则和方格折叠模型。",
    A,
    10.4,
    16.4,
)
line(L, 504, R, 504)
label(L, 532, "03    核验重点与来源")
for i, (ttl, tx) in enumerate(
    [
        (
            "输入",
            "先对照原图与第 3–4 页。区界、数字、箭头和方圆标记的核对结果见 check_source.txt。",
        ),
        (
            "定位",
            "从第 6 页起只用数字和标点选纸。第 14 页列出放宽方向限制后最值得比较的三个候选。",
        ),
        (
            "译码",
            "分别复算第 11 行、第 3 列和第 10 列，再独立判断末列。报告未获主办方确认。",
        ),
    ]
):
    y = 561 + i * 34
    t(L, y, ttl, 10.4, "K", teal)
    para(L + 44, y, tx, A - 44, 9.7, 14.7)
line(L, 660, R, 660)
t(L, 687, "原题与历史规则    /    点击下列题名打开 Jane Street 官网", 10.2, "K", navy)
for i, (title, link) in enumerate(
    [
        (
            "Shadowboxing · 当月 PDF",
            "https://www.janestreet.com/static/pdfs/puzzles/dec-2026.pdf",
        ),
        ("Jane Street · 历史题库", official + "archive/"),
    ]
    + [(years[k] + "   " + titles[k], official + urls[k] + "/") for k in "BGPO"]
):
    t(L + int(i % 2) * 266, 710 + i // 2 * 20, title, 9.6, "K", teal, url=link)
cap(
    L,
    775,
    "复核材料中的日志放在 evidence 目录。题面与照片归 Jane Street 所有。本报告仅讨论解题结果，不推断榜单政策。",
)
end()
C.save()
