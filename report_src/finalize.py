from pathlib import Path
import sys, subprocess, zipfile, hashlib, re, shutil
from importlib.metadata import version
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
import pymupdf

d = Path("output/pdf/Shadowboxing-review").resolve()
sys.path.insert(0, str(d / "verify"))
from decode import GRID_RAW, ORIGIN, INK, white_lines, verify_white
from puzzle import NUMBERS

rows, cols, raw = verify_white()
zh = {"B": "蓝", "G": "绿", "P": "粉", "O": "橙"}
names = {
    "—": "长横杠",
    "|": "竖杠",
    "•": "圆点",
    "■": "方块",
    "-": "短横",
    ",": "逗号",
    "P": "低位句点",
    ".": "空白",
}


def key(p):
    if p not in ORIGIN:
        return "中心"
    k, i, j = ORIGIN[p]
    return f"{zh[k]} ({i + 1}, {j + 1})"


def signal(p, lines, v):
    i = p[1 if v else 0]
    num, sh, code, ch, pts = lines[i]
    if not code:
        return {"-": "连字符", ",": "逗号"}[ch]
    signal = "点" if code[pts.index(p)] == "." else "划"
    if v and num == 11:
        return f"{signal} → N / 合读 !"
    return f"{signal} → {ch}"


out = [
    "# 白格的 27 个标记如何重复使用",
    "",
    "[返回核验包](../README.md) · [第 13 页读数总图](../figures/readout.png)",
    "",
    "每个坐标按（行，列）记，从 1 开始。横读结果沿各行从左至右拼接，竖读结果沿各列从上至下拼接。末列同时标出机械读法和图形解释。第 10 行没有标记，另记一个空格。",
    "",
    "| 黄页坐标 | 对应解图位置 | 原符号 | 横读贡献 | 竖读贡献 |",
    "|---|---|---|---|---|",
]
n = 0
for i, row in enumerate(GRID_RAW):
    for j, a in enumerate(row):
        p = i, j
        if a == "." or p in INK:
            continue
        n += 1
        out.append(
            f"| ({i + 1}, {j + 1}) | {key(p)} | {names[a]} | {signal(p, rows, False)} | {signal(p, cols, True)} |"
        )
assert n == 27
out += [
    "",
    "## 被遮住的 26 个非空格",
    "",
    "下列 8 个数字用于定位，另有 18 个普通图形被遮住。它们不参加上表的读取。",
    "",
    "| 黄页坐标 | 对应解图位置 | 内容 |",
    "|---|---|---|",
]
for p in sorted(INK):
    i, j = p
    a = GRID_RAW[i][j]
    if a != ".":
        out.append(f"| ({i + 1}, {j + 1}) | {key(p)} | {names.get(a, a)} |")
assert len(out) == 8 + 27 + 7 + 26
(d / "evidence/cells.md").write_text("\n".join(out) + "\n")
(d / "evidence/versions.txt").write_text(
    "Python "
    + sys.version.split()[0]
    + "\n"
    + "\n".join(x + "==" + version(x) for x in ["ortools", "Pillow", "PyMuPDF"])
    + "\n"
)
p = d / "Shadowboxing.pdf"
q = pymupdf.open(str(p))
assert len(q) == len(q.get_toc()) == 16
for i, page in enumerate(q):
    assert "/Users/" not in page.get_text()
    for a in page.get_links():
        if "uri" in a:
            assert a["uri"].startswith("https://www.janestreet.com/")
        else:
            assert 0 <= a["page"] < 16
assert "GOOD-BYE, LEADERBOARD!" in q[12].get_text()
assert "四张解图" in q[0].get_text()


def plate(pair):
    pg, name = pair
    subprocess.check_call(
        [
            "pdftoppm",
            "-singlefile",
            "-f",
            str(pg),
            "-l",
            str(pg),
            "-scale-to",
            "2400",
            "-png",
            str(p),
            str(d / "figures" / name),
        ]
    )


with ThreadPoolExecutor(3) as ex:
    list(
        ex.map(
            plate,
            [
                (5, "folding"),
                (7, "assembly"),
                (8, "numbers"),
                (9, "projection"),
                (12, "punctuation"),
                (13, "readout"),
                (14, "alternatives"),
            ],
        )
    )
for f in d.rglob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", f.read_text()):
        if not link.startswith("https://"):
            assert (f.parent / link).is_file(), link


def files():
    for x in sorted(d.rglob("*")):
        if x.is_file() and not any(
            s.startswith(".") or s.startswith("__") for s in x.relative_to(d).parts
        ):
            yield x


items = [
    "%s  %s" % (hashlib.sha256(x.read_bytes()).hexdigest(), x.relative_to(d).as_posix())
    for x in files()
    if x.name != "SHA256SUMS.txt"
]
(d / "SHA256SUMS.txt").write_text("\n".join(items) + "\n")
zipfile_path = d.with_suffix(".zip")
with zipfile.ZipFile(
    zipfile_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=8
) as zipout:
    for x in files():
        zipout.write(x, x.relative_to(d.parent))
with TemporaryDirectory(prefix="shadow-review-") as tmp:
    with zipfile.ZipFile(zipfile_path) as f:
        assert not f.testzip()
        f.extractall(tmp)
    fresh = Path(tmp) / d.name
    for t in (fresh / "SHA256SUMS.txt").read_text().splitlines():
        sha, fn = t.split("  ", 1)
        assert sha == hashlib.sha256((fresh / fn).read_bytes()).hexdigest()
    print("Zip verified files", len(items) + 1, zipfile_path.stat().st_size, flush=True)
    subprocess.run(["/usr/bin/python3", "-B", "verify/run.py"], check=True, cwd=fresh)
    subprocess.run(
        [sys.executable, "-B", "verify/run.py", "--full"], check=True, cwd=fresh
    )
print("All tests passed on the extracted archive.")
