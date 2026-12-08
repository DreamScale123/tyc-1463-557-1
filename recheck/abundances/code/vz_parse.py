"""Parse a VizieR asu-tsv multi-table response and list tables that have data rows."""
import sys


def parse(txt):
    tabs = []
    cur = None
    state = 0  # 0 = in meta, 1 = expect units, 2 = expect dashes, 3 = data
    for ln in txt.splitlines():
        if ln.startswith("#Name:"):
            cur = {"name": ln.split(":", 1)[1].strip(), "title": "", "hdr": None, "rows": []}
            tabs.append(cur); state = 0; continue
        if cur is None:
            continue
        if ln.startswith("#Title:"):
            cur["title"] = ln.split(":", 1)[1].strip(); continue
        if ln.startswith("#"):
            continue
        if not ln.strip():
            if state == 3:
                state = 4
            continue
        if state == 0 and cur["hdr"] is None:
            cur["hdr"] = ln.split("\t"); state = 1; continue
        if state == 1:
            state = 2; continue
        if state == 2:
            state = 3; continue
        if state == 3:
            v = ln.split("\t")
            cur["rows"].append(dict(zip(cur["hdr"], [x.strip() for x in v])))
    return tabs


if __name__ == "__main__":
    txt = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    for t in parse(txt):
        if t["rows"]:
            print(f'{t["name"]}\t{len(t["rows"])}\t{t["title"][:90]}')
