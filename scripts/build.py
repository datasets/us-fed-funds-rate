"""Build data/monthly.csv and data/recessions.csv from the frozen files in archive/.

Run from the repo root: python3 scripts/build.py
"""
import csv
import html
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
D = ROOT / "data"
MONTHS = {m: i for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July", "August",
     "September", "October", "November", "December"], 1)}


def fred(series):
    with open(A / f"{series}.csv") as f:
        r = csv.reader(f)
        next(r)
        return {d: v for d, v in r if v not in ("", ".")}


def recessions():
    t = (A / "nber.html").read_text()
    table = t[t.find("<table"):t.find("</table>")]
    out = []
    for row in re.findall(r"<tr.*?</tr>", table, flags=re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip()
                 for c in re.findall(r"<t[dh].*?</t[dh]>", row, flags=re.S)]
        m = [re.match(r"(\w+) (\d{4})", c) for c in cells[:2]]
        if len(cells) < 3 or not all(m) or m[0].group(1) not in MONTHS:
            continue
        peak, trough = (date(int(x.group(2)), MONTHS[x.group(1)], 1) for x in m)
        out.append(dict(peak=peak.isoformat(), trough=trough.isoformat(), contraction_months=int(cells[2])))
    return out


def main():
    ff, un, cpi = fred("FEDFUNDS"), fred("UNRATE"), fred("CPIAUCSL")
    recs = recessions()
    # NBER convention: a recession runs from the month after the peak to the trough
    in_rec = lambda d: any(r["peak"] < d <= r["trough"] for r in recs)
    rows = []
    for d in sorted(ff):
        y, m = int(d[:4]), d[5:7]
        prev = f"{y - 1}-{m}-01"
        infl = f"{(float(cpi[d]) / float(cpi[prev]) - 1) * 100:.1f}" if d in cpi and prev in cpi else ""
        rows.append(dict(date=d, fed_funds_rate=ff[d], unemployment_rate=un.get(d, ""),
                         cpi_inflation_pct=infl, recession=int(in_rec(d))))
    D.mkdir(exist_ok=True)
    for name, data in (("monthly.csv", rows), ("recessions.csv", recs)):
        with open(D / name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(data)
        print(name, len(data))


if __name__ == "__main__":
    main()
