#!/usr/bin/env python3
"""Đo nhịp câu của abstract và introduction từ bản HTML trên arXiv.

    python3 scripts/measure.py              # vẽ lại biểu đồ và bảng từ data/metrics.json
    python3 scripts/measure.py 2503.11651   # tải và đo một (hoặc nhiều) paper, rồi vẽ lại

Chỉ lưu số đo (số từ mỗi câu), không lưu nội dung paper. Chỉ dùng thư viện chuẩn.
"""
import html
import json
import re
import statistics
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "metrics.json"
PAPERS = ROOT / "data" / "papers.json"
SNIPPETS = ROOT / "snippets"
SHORT, LONG = 12, 35  # ngưỡng câu ngắn / câu dài, tính theo số từ
CITE = "[C]"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-opening-anatomy"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "ignore")


def to_text(s):
    s = re.sub(r'(?s)<span[^>]*class="ltx_note[ "].*?</span></span></span>', "", s)
    s = re.sub(r"(?s)<cite.*?</cite>", f" {CITE} ", s)
    # Mỗi công thức được tính là một từ.
    s = re.sub(r"(?s)<math.*?</math>", " MATH ", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"[(\[]\s*\[C\]\s*[)\]]", CITE, s)
    return re.sub(r"\s+([.,;:)])", r"\1", s).strip()


def split_sentences(t):
    t = re.sub(r"\b(e\.g|i\.e|et al|Fig|Figs|Tab|Sec|Secs|Sect|Sects|Eq|cf|vs)\.", r"\1§", t)
    parts = re.split(r"(?<=[.?!”’])\s+(?=(?!\[C\])[A-Z“‘(\[])", t)
    # Chỉ tách sau ngoặc kép đóng nếu trong ngoặc đã có dấu kết câu.
    out = []
    for p in parts:
        if out and re.search(r"[^.?!][”’]$", out[-1]):
            out[-1] += " " + p
        else:
            out.append(p)
    return [p.replace("§", ".") for p in out if p.strip()]


def n_words(s):
    # Bỏ cả khoảng trắng trước trích dẫn, để dấu câu đứng sau không bị đếm thành một từ.
    return len(re.sub(r"\s*" + re.escape(CITE), "", s).split())


def parse(arxiv_id, abs_html, full_html):
    m = re.search(r'(?s)<blockquote class="abstract[^>]*>(.*?)</blockquote>', abs_html)
    abstract = [s for s in split_sentences(to_text(m.group(1)).replace("Abstract:", "").strip())
                if "https URL" not in s]
    sec = re.search(r'(?s)<section[^>]*id="S1"[^>]*>.*?(?=<section[^>]*id="S2")', full_html).group(0)
    sec = re.sub(r"(?s)<figure.*?</figure>", " ", sec)
    paras = []
    for p in re.findall(r'(?s)<p[^>]*class="ltx_p"[^>]*>(.*?)</p>', sec):
        t = to_text(p)
        if len(t.split()) > 3:
            paras.append(split_sentences(t))
    return {"abstract": [n_words(s) for s in abstract],
            "intro": [[n_words(s) for s in p] for p in paras]}


def summary(m):
    s = [n for p in m["intro"] for n in p]
    return {"abs_words": sum(m["abstract"]), "abs_sents": len(m["abstract"]),
            "words": sum(s), "paras": len(m["intro"]), "sents": len(s),
            "mean": statistics.mean(s),
            "short": 100 * sum(n <= SHORT for n in s) / len(s),
            "long": 100 * sum(n >= LONG for n in s) / len(s)}


def rhythm_svg(m, label):
    bar, gap, para_gap, height, scale = 9, 3, 14, 120, 2.0
    x, bars, marks = 4, [], []
    for i, p in enumerate(m["intro"], 1):
        start = x
        for n in p:
            h = max(3, min(n, 58) * scale)
            kind = "short" if n <= SHORT else "long" if n >= LONG else "mid"
            bars.append(f'<rect class="r-{kind}" x="{x}" y="{height - h:.0f}" width="{bar}" '
                        f'height="{h:.0f}" rx="2"><title>Đoạn {i}: {n} từ</title></rect>')
            x += bar + gap
        marks.append(f'<text class="r-label" x="{(start + x - gap) / 2:.0f}" y="{height + 15}" '
                     f'text-anchor="middle">{i}</text>')
        x += para_gap
    w = x - para_gap + 4
    return (f'<div class="rhythm"><svg viewBox="0 0 {w} {height + 20}" width="{w}" role="img" '
            f'aria-label="{html.escape(label)}">{"".join(bars)}{"".join(marks)}</svg></div>\n')


def render(data):
    papers = json.loads(PAPERS.read_text())
    rows = ["| Paper | Abstract (từ / câu) | Intro (từ) | Đoạn | Từ mỗi câu | Câu ngắn ≤12 | Câu dài ≥35 |",
            "|---|--:|--:|--:|--:|--:|--:|"]
    for p in papers:
        m = data[p["arxiv"]]
        s = summary(m)
        (SNIPPETS / f'{p["slug"]}.html').write_text(
            rhythm_svg(m, f'Nhịp câu phần introduction của {p["short"]}'))
        rows.append(f'| [{p["short"]}](../papers/{p["slug"]}.md) | {s["abs_words"]} / {s["abs_sents"]} | '
                    f'{s["words"]} | {s["paras"]} | {s["mean"]:.0f} | {s["short"]:.0f}% | {s["long"]:.0f}% |')
    (SNIPPETS / "table.md").write_text("\n".join(rows) + "\n")


def main():
    data = json.loads(DATA.read_text()) if DATA.exists() else {}
    for i in sys.argv[1:]:
        data[i] = parse(i, fetch(f"https://arxiv.org/abs/{i}"), fetch(f"https://arxiv.org/html/{i}"))
        print(i, {k: round(v, 1) for k, v in summary(data[i]).items()})
    if sys.argv[1:]:
        DATA.write_text(json.dumps(data, indent=1).replace("\n    ", " ").replace("\n   ", " ") + "\n")
    render(data)


if __name__ == "__main__":
    main()
