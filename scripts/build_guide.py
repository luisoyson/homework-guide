#!/usr/bin/env python3
"""Build a step-through homework guide: one self-contained HTML file.

    python3 build_guide.py guide.md --root <folder with the source files> --out guide.html

guide.md format (full reference: ../references/format.md):

    #! title: EE101A HW8, step by step          page title (optional)
    #! refs: notes/*.md lecture08.txt           files listed in the "references" pane (under the narration) (optional)
    #! solutions: official | generated          badge on the solution pane (optional)
    #! diagram: solution | narration            where @diagram is pinned: above the solution sheet
                                                (default) or above the narration

    === p1 | Problem 1 · CS gain | solution=solutions/p1.md | files=p1/calc.py | sub=One-line subtitle
    ---                                         starts a beat (one press of the right arrow)
    @sol FILE "text" [#n] [+N | .. "text2"]     highlight in the top pane (tab = file name; .md files render
                                                as formatted documents and the matching block lights up)
    @code ...                                   same as @sol
    @ref PATH "text" [#n] [+N | .. "text2"]     open a reference file (path under --root) and highlight lines
    @mark "a" "b"                               colour these substrings in highlighted lines and narration
    @answer $A_v = -g_m R_D = -12$ V/V          result box in the header (sticky within the section)
    @diagram path "caption"                     pin a diagram at the top of the narration pane; it stays
                                                until the next @diagram (or "@diagram none") in the section
    @fig path "caption"                         embed an image inside this beat's text
    @set TAB path                               swap a tab's file mid-section (shown as a diff)
    anything else                               narration: `code`, **bold**, *italic*, $math$, $$display$$,
                                                "- " / "1. " lists, "| a | b |" tables, "### " headings,
                                                4-space indent = preformatted block

The build stops with an error if a quoted "text" is not in its file, so the guide never points at a line
that does not exist. Design adapted from the EE271 Part 3 explainer.
"""
import argparse, base64, difflib, hashlib, html, json, mimetypes, re, shlex, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "template.html"

blobs, diffs, errors = {}, {}, []
doc_keys = set()   # blobs of .md files: rendered as documents, not code
ROOT = Path(".")   # set in main(): image paths in markdown are relative to it
imgs = {}          # image hash -> data: URI (each image stored once however often it is shown)


def image(p):
    raw = Path(p).read_bytes()
    key = hashlib.sha1(raw).hexdigest()[:10]
    if key not in imgs:
        mime = mimetypes.guess_type(Path(p).name)[0] or ("image/svg+xml" if Path(p).suffix == ".svg" else "image/png")
        imgs[key] = f"data:{mime};base64," + base64.b64encode(raw).decode()
    return key


def blob(text):
    text = text.replace("\r\n", "\n").rstrip("\n")
    key = hashlib.sha1(text.encode()).hexdigest()[:10]
    blobs[key] = text
    return key


def read(path):
    return Path(path).read_text(errors="replace")


def load(p):
    key = blob(read(p))
    if Path(p).suffix.lower() in (".md", ".markdown"):
        doc_keys.add(key)
    return key


def add_diff(a, b):
    if a is None or a == b or f"{a}>{b}" in diffs:
        return
    sm = difflib.SequenceMatcher(None, blobs[a].split("\n"), blobs[b].split("\n"), autojunk=False)
    diffs[f"{a}>{b}"] = [[t, i1, i2, j1, j2] for t, i1, i2, j1, j2 in sm.get_opcodes()]


def expand(root, spec, where):
    """'a.py dir/*.sv, b.txt' -> list of (relative posix path, Path)."""
    out = []
    for tok in [t for t in re.split(r"[,\s]+", spec) if t]:
        hits = sorted(p for p in root.glob(tok) if p.is_file()) if any(c in tok for c in "*?[") else \
            ([root / tok] if (root / tok).is_file() else [])
        if not hits:
            errors.append(f"{where}: no such file {tok!r} under {root}")
        out += [(p.relative_to(root).as_posix(), p) for p in hits]
    return out


# ---------------------------------------------------------------- narration markup
def inline(s, marks):
    keep = []

    def stash(h):
        keep.append(h)
        return f"\x01{len(keep) - 1}\x02"

    def code(m):
        t = m.group(1)
        cls = next((f' class="m{i % 4}"' for i, k in enumerate(marks) if k in t), "")
        return stash(f"<code{cls}>{html.escape(t, quote=False)}</code>")

    s = re.sub(r"`([^`]+)`", code, s)
    s = re.sub(r"\$\$(.+?)\$\$", lambda m: stash(f'<span class="tex d">{html.escape(m.group(1), quote=False)}</span>'), s)
    s = re.sub(r"(?<![\\$\w])\$([^$\n]+?)\$(?![$\d])",
               lambda m: stash(f'<span class="tex">{html.escape(m.group(1), quote=False)}</span>'), s)
    s = html.escape(s, quote=False).replace("\\$", "$")
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<i>\1</i>", s)
    return re.sub(r"\x01(\d+)\x02", lambda m: keep[int(m.group(1))], s)


def table_html(rows, marks):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    if not cells:
        return ""
    head = "".join(f"<th>{inline(c, marks)}</th>" for c in cells[0])
    body = "".join("<tr>" + "".join(f"<td>{inline(c, marks)}</td>" for c in r) + "</tr>" for r in cells[1:])
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def markup(lines, marks, br=False):
    """br=True keeps single line breaks inside a paragraph (documents: one step per line)."""
    out, buf = [], []
    kind = None

    def flush():
        nonlocal kind
        if buf:
            if kind == "added":
                out.append('<div class="added"><span class="addlbl">Added step · not on the original sheet</span>'
                           + markup(buf[:], marks, br) + "</div>")
            elif kind == "quote":
                out.append('<blockquote>' + markup(buf[:], marks, br) + "</blockquote>")
            elif kind == "p":
                out.append("<p>" + ("<br>".join(inline(x, marks) for x in buf) if br else inline(" ".join(buf), marks)) + "</p>")
            elif kind == "pre":
                out.append("<pre>" + html.escape("\n".join(buf), quote=False) + "</pre>")
            elif kind in ("ul", "ol"):
                out.append(f"<{kind}>" + "".join(f"<li>{inline(x, marks)}</li>" for x in buf) + f"</{kind}>")
            elif kind == "math":
                out.append('<div class="tex d">' + html.escape("\n".join(buf), quote=False) + "</div>")
            elif kind == "table":
                out.append(table_html(buf, marks))
        buf.clear()
        kind = None

    def start(k):
        nonlocal kind
        if kind != k:
            flush()
            kind = k

    for ln in lines:
        if kind != "math" and ln.startswith("+>"):     # "+> ..." lines: a step added to the original sheet
            start("added")
            buf.append(ln[3:] if ln.startswith("+> ") else ln[2:])
            continue
        if kind != "math" and ln.startswith(">"):      # "> ..." lines: a note
            start("quote")
            buf.append(ln[2:] if ln.startswith("> ") else ln[1:])
            continue
        if kind == "math":
            if ln.strip() == "$$":
                flush()
            else:
                buf.append(ln)
            continue
        if not ln.strip():
            flush()
        elif ln.strip() == "$$":
            flush()
            kind = "math"
        elif re.fullmatch(r"\s*!\[([^\]]*)\]\(([^)]+)\)\s*", ln):
            flush()
            cap, path = re.fullmatch(r"\s*!\[([^\]]*)\]\(([^)]+)\)\s*", ln).groups()
            p = ROOT / path.strip()
            if not p.is_file():
                errors.append(f"image not found: {path!r}")
                continue
            out.append(f'<figure><img data-img="{image(p)}" alt=""><figcaption>{inline(cap, marks)}</figcaption></figure>')
        elif re.match(r"#{1,4} ", ln):
            flush()
            lvl = len(ln.split(" ", 1)[0])
            out.append(f"<h{lvl + 1}>" + inline(ln[lvl + 1:].strip(), marks) + f"</h{lvl + 1}>")
        elif ln.startswith("    "):
            start("pre")
            buf.append(ln[4:])
        elif ln.startswith("- "):
            start("ul")
            buf.append(ln[2:])
        elif re.match(r"\d+\. ", ln):
            start("ol")
            buf.append(ln.split(" ", 1)[1])
        elif ln.lstrip().startswith("|"):
            start("table")
            buf.append(ln)
        elif kind in ("ul", "ol") and ln.startswith("  "):
            buf[-1] += " " + ln.strip()
        else:
            start("p")
            buf.append(ln.strip())
    flush()
    return "".join(out)


def md_blocks(text):
    """Split a markdown document into blocks with their line ranges, so a beat that anchors on a
    line highlights the whole step (paragraph, list, table, display equation) that contains it."""
    lines, blocks, i = text.split("\n"), [], 0
    n = len(lines)
    while i < n:
        if not lines[i].strip():
            i += 1
            continue
        s = i
        if lines[i].strip() == "$$":
            i += 1
            while i < n and lines[i].strip() != "$$":
                i += 1
            i += 1
        elif re.match(r"#{1,4} ", lines[i]) or lines[i].lstrip().startswith("!["):
            i += 1
        else:
            i += 1
            while i < n and lines[i].strip() and lines[i].strip() != "$$" and not re.match(r"#{1,4} ", lines[i]):
                i += 1
        e = min(i, n) - 1
        blocks.append({"s": s, "e": e, "html": markup(lines[s:e + 1], [], br=True)})
    return blocks


# ---------------------------------------------------------------- anchors
def find_lines(text, args, where):
    """args: "text" [#n] [+N | .. "text2"]  ->  [start, end] (0-based, inclusive)"""
    lines = text.split("\n")
    pat, rest = args[0], args[1:]
    nth = 1
    if rest and re.fullmatch(r"#\d+", rest[0]):
        nth, rest = int(rest[0][1:]), rest[1:]
    hits = [i for i, l in enumerate(lines) if pat in l]
    if len(hits) < nth:
        errors.append(f"{where}: text not found ({nth}): {pat!r}")
        return [0, 0]
    s = e = hits[nth - 1]
    if rest and re.fullmatch(r"\+\d+", rest[0]):
        e = min(len(lines) - 1, s + int(rest[0][1:]))
    elif len(rest) >= 2 and rest[0] == "..":
        nxt = [i for i in range(s + 1, len(lines)) if rest[1] in lines[i]]
        if not nxt:
            errors.append(f"{where}: range end not found: {rest[1]!r}")
        else:
            e = nxt[0]
    return [s, e]


def parse(src, root):
    meta = {"title": "Guide", "solutions": "", "diagram": "solution"}
    refs = {}
    versions, ver, beat = [], None, None
    sticky = {"code": None, "ref": None, "answer": None, "diagram": None, "step": None}
    last_files = None

    def add_ref(rel, p):
        if rel not in refs:
            refs[rel] = load(p)

    def close_beat():
        nonlocal beat
        if beat is None:
            return
        beat["html"] = markup(beat.pop("lines"), beat["marks"])
        for k in ("code", "ref"):
            if beat[k]:
                beat[k]["fresh"] = True
                sticky[k] = beat[k]
            elif sticky[k]:
                beat[k] = {**sticky[k], "fresh": False}
        if beat["step"]:
            sticky["step"] = beat["step"]
        beat["step"] = sticky["step"]
        for k in ("answer", "diagram"):
            if beat[k] is not None:
                sticky[k] = beat[k] or None
            beat[k] = sticky[k]
        ver["beats"].append(beat)
        beat = None

    for n, raw in enumerate(read(src).splitlines(), 1):
        where = f"{src.name}:{n}"
        if raw.startswith("#!"):
            m = re.match(r"#!\s*(\w+)\s*:\s*(.*)", raw)
            if m and m.group(1) == "title":
                meta["title"] = m.group(2).strip()
            elif m and m.group(1) == "diagram":
                meta["diagram"] = m.group(2).strip().lower()
            elif m and m.group(1) == "solutions":
                meta["solutions"] = m.group(2).strip().lower()
            elif m and m.group(1) == "refs":
                for rel, p in expand(root, m.group(2), where):
                    add_ref(rel, p)
            continue
        if raw.startswith("==="):
            close_beat()
            parts = [p.strip() for p in raw[3:].split("|")]
            kv = {}
            for p in parts[2:]:
                if "=" not in p:
                    errors.append(f"{where}: expected key=value, got {p!r}")
                    continue
                k, v = p.split("=", 1)
                kv[k.strip()] = v.strip()
            found = expand(root, kv.get("solution", kv.get("sol", "")), where) + expand(root, kv.get("files", ""), where)
            names = [Path(r).name for r, _ in found]
            files = {}
            for (rel, p), nm in zip(found, names):
                files[nm if names.count(nm) == 1 else rel] = load(p)
            prev = {k: (last_files or {}).get(k) for k in files}
            for k in files:
                add_diff(prev[k], files[k])
            ver = {"id": re.sub(r"[^\w-]", "-", parts[0]) or f"s{len(versions)}",
                   "title": parts[1] if len(parts) > 1 else parts[0], "sub": kv.get("sub", ""),
                   "label": kv.get("label", ""),
                   "fstates": [{"files": files, "prev": prev}], "beats": []}
            versions.append(ver)
            if files:
                last_files = dict(files)
            sticky["answer"] = sticky["diagram"] = sticky["step"] = None
            if sticky["code"]:
                sticky["code"] = {**sticky["code"], "hl": []}
            continue
        if raw.startswith("---"):
            close_beat()
            if ver is None:
                errors.append(f"{where}: a beat (---) before the first section (===)")
                continue
            beat = {"lines": [], "marks": [], "code": None, "ref": None, "answer": None, "diagram": None, "step": None,
                    "fs": len(ver["fstates"]) - 1}
            continue
        if beat is None:
            continue
        if raw.startswith("@answer"):
            beat["answer"] = inline(raw[len("@answer"):].strip(), [])
            continue
        if raw.startswith("@"):
            try:
                a = shlex.split(raw)
            except ValueError as e:
                errors.append(f"{where}: {e}")
                continue
            cmd, a = a[0], a[1:]
            cur = ver["fstates"][beat["fs"]]
            if cmd in ("@code", "@sol", "@file"):
                if not a or a[0] not in cur["files"]:
                    errors.append(f"{where}: no such tab {a[0] if a else ''!r} (tabs: {', '.join(cur['files']) or 'none'})")
                    continue
                hl = find_lines(blobs[cur["files"][a[0]]], a[1:], where) if len(a) > 1 else None
                if hl and cur["files"][a[0]] in doc_keys:   # a solution step: shown under the diagram
                    if beat["step"] and beat["step"]["file"] == a[0]:
                        beat["step"]["hl"].append(hl)
                    else:
                        beat["step"] = {"file": a[0], "hl": [hl]}
                if beat["code"] and beat["code"]["file"] == a[0]:
                    if hl:
                        beat["code"]["hl"].append(hl)
                else:
                    beat["code"] = {"file": a[0], "hl": [hl] if hl else []}
            elif cmd == "@ref":
                found = expand(root, a[0], where) if a else []
                if not found:
                    continue
                rel, p = found[0]
                add_ref(rel, p)
                hl = find_lines(blobs[refs[rel]], a[1:], where) if len(a) > 1 else None
                if beat["ref"] and beat["ref"]["path"] == rel:
                    if hl:
                        beat["ref"]["hl"].append(hl)
                else:
                    beat["ref"] = {"path": rel, "hl": [hl] if hl else []}
            elif cmd == "@mark":
                beat["marks"] += a
            elif cmd in ("@fig", "@diagram"):
                if cmd == "@diagram" and a and a[0] == "none":
                    beat["diagram"] = False
                    continue
                p = root / a[0] if a else None
                if not p or not p.is_file():
                    errors.append(f"{where}: no such image {a[0] if a else ''!r}")
                    continue
                item = {"img": image(p), "cap": inline(a[1], []) if len(a) > 1 else ""}
                if cmd == "@diagram":
                    beat["diagram"] = item
                else:
                    beat.setdefault("figs", []).append(item)
            elif cmd == "@set":
                if len(a) < 2 or a[0] not in cur["files"]:
                    errors.append(f"{where}: @set needs an existing tab and a path")
                    continue
                found = expand(root, a[1], where)
                if not found:
                    continue
                files, prev = dict(cur["files"]), dict(cur["prev"])
                prev[a[0]] = files[a[0]]
                files[a[0]] = load(found[0][1])
                add_diff(prev[a[0]], files[a[0]])
                ver["fstates"].append({"files": files, "prev": prev})
                beat["fs"] = len(ver["fstates"]) - 1
                if sticky["code"] and sticky["code"]["file"] == a[0]:
                    sticky["code"] = {**sticky["code"], "hl": []}
                last_files = dict(files)
            else:
                errors.append(f"{where}: unknown directive {cmd}")
            continue
        beat["lines"].append(raw)
    close_beat()
    for v in versions:
        if not v["beats"]:
            errors.append(f"section {v['id']!r} has no beats (add a --- line)")
    return meta, versions, refs


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("guide", type=Path, help="the guide.md narration file")
    ap.add_argument("--root", type=Path, default=None, help="folder the file paths are relative to (default: guide's folder)")
    ap.add_argument("--out", type=Path, default=None, help="output HTML (default: guide.html next to guide.md)")
    args = ap.parse_args()
    global ROOT
    root = ROOT = (args.root or args.guide.parent).resolve()
    out = args.out or args.guide.with_suffix(".html")
    meta, versions, refs = parse(args.guide, root)
    if not versions:
        errors.append("no sections: start one with a line like '=== p1 | Problem 1 | files=... | sub=...'")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    docs = {k: md_blocks(blobs[k]) for k in doc_keys}
    data = {"title": meta["title"], "solutions": meta["solutions"], "diagramIn": meta["diagram"], "versions": versions, "refs": refs,
            "blobs": blobs, "diffs": diffs, "docs": docs, "imgs": imgs}
    js = "window.DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";"
    page = read(TEMPLATE).replace("__TITLE__", html.escape(meta["title"])).replace("/*__DATA__*/", js)
    out.write_text(page)
    nb = sum(len(v["beats"]) for v in versions)
    nd = sum(1 for v in versions for b in v["beats"] if b["diagram"])
    print(f"{out}: {len(versions)} sections, {nb} beats ({nd} with a diagram), {len(refs)} reference files, "
          f"{len(imgs)} images, {out.stat().st_size / 1e3:.0f} KB")
    bare = [v["id"] for v in versions if not any(b["diagram"] or b.get("figs") for b in v["beats"])]
    if bare:
        print(f"note: no diagram in section(s) {', '.join(bare)}. Add one unless the problem truly has nothing to draw.")


if __name__ == "__main__":
    main()
