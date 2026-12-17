# guide.md format

One file of narration. The builder reads the real source files and checks that every
quoted anchor exists, so a guide can never point at a line that isn't there.

## Global lines (optional, anywhere)

```
#! title: EE101A HW8, step by step      <title> of the page
#! refs: notes/*.md handout.txt         files always listed in the "references" pane (under the narration)
#! solutions: official                  badge on the solution pane: official | generated
#! diagram: solution                    where @diagram is pinned: solution (default, above the solution
                                        sheet, highlighted step right under it) | narration
#! any other text                       a comment, ignored
```

## Sections

```
=== id | Title shown in the header | solution=solutions/p1.md | files=p1/amp.sp checks/p1.py | sub=One-line subtitle
```

- `id`: short, no spaces (`p1`, `p2b`). Used in the URL (`guide.html#p1.3` opens step 3 of p1).
- `solution=`: the solution file(s), shown as the first tab(s) of the top-left pane.
  `files=`: more tabs (code, netlists, check scripts). Both take space/comma-separated paths or
  globs under `--root`; the tab name is the file name. With neither, the top pane is hidden; if
  there are no refs either, the narration fills the page.
- **`.md` files render as formatted documents** (headings, math, lists, tables, and single line
  breaks kept) in both panes. An anchor highlights the whole **block** containing the matched
  line: a paragraph (lines up to a blank line), a `$$` equation, a heading, a list or a table. So
  write solutions with one step per paragraph. Other files show as numbered, syntax-coloured lines.
- When a tab's file differs from the previous section's file of the same name, the tab gets a
  green dot and the change animates in (useful for "version 1 → version 2" of the same code).

## Beats

`---` starts a beat, one press of the right arrow. Everything until the next `---` or `===` is
that beat. (So never use `---` as a horizontal rule inside the narration.)

## Directives (inside a beat, one per line)

| Directive | Effect |
|---|---|
| `@sol FILE "text"` | open tab FILE, highlight the first line containing `text` (the whole block for a `.md` file). `@code` and `@file` are the same directive |
| `@sol FILE "text" #2` | ...the 2nd line containing it |
| `@sol FILE "text" +3` | ...that line and the 3 after it |
| `@sol FILE "text" .. "end"` | ...from that line to the next line containing `end` |
| `@sol FILE` | just switch to the tab |
| `@ref PATH "text" ...` | same anchors, in the references pane (PATH relative to `--root`) |
| `@mark "a" "b"` | colour these substrings in the highlighted lines and in `code` spans of the narration (4 colours, cycling) |
| `@answer TEXT` | show TEXT (inline markup + `$math$`) in the "Result" box in the header; stays until the section ends or another `@answer` |
| `@diagram path "caption"` | pin a diagram above the solution sheet (the highlighted `@sol` step scrolls to sit right under it). With `#! diagram: narration`, it's pinned above the narration instead, with the step's maths copied under it. It stays for the following beats until the next `@diagram` (or `@diagram none`) and resets at each new section. **Use one on almost every beat**; see `diagrams.md` |
| `@fig path "caption"` | an image inside this beat's text only |
| `@set TAB path` | replace a tab's file from this beat on, animated as a diff |

Anchor text is matched against the raw file, so for math use a plain-text part of the line
(a step label like `"Saturation check"` is the most robust). `@mark` colours plain text, not
rendered math. Several `@sol` lines for the same file in one beat add more highlighted ranges. The code and
reference panes keep their last position on beats that don't mention them.

## Narration markup

- Paragraphs: separated by blank lines
- `` `code` ``, `**bold**`, `*italic*`
- `$inline math$`, `$$display math$$` on one line, or a block:
  ```
  $$
  A_v = -g_m (R_D \parallel r_o)
  $$
  ```
  Rendered with KaTeX (needs internet when the page is opened; offline it shows the raw TeX).
  Write `\$` for a literal dollar sign.
- `- item` bullets, `1. item` numbered lists (2-space indented lines continue an item)
- `| a | b |` tables (the first row is the header; `|---|---|` rows are skipped)
- `+> text` lines: a step **added** to an official solution where it skipped or was vague. It
  renders in a dashed box labelled "Added step · not on the original sheet". Consecutive `+>`
  lines form one box, which can hold math, `$$` equations and lists.
- `> text` lines: a note (for example, `> Note: the official answer seems to drop the minus sign`)
- `# ` to `#### ` headings
- `![caption](path)` on its own line: an image (in solution/notes files and in narration)
- 4-space indent: a preformatted block (good for worked arithmetic)

## Build

```
python3 <skill>/scripts/build_guide.py guide.md --root <folder> --out guide.html
```

`--root` defaults to guide.md's folder and `--out` to `guide.html` next to it. The output is
one self-contained HTML file (data and images are inlined). The builder exits non-zero and
lists every bad anchor, missing file or unknown directive. Fix them all and rebuild.
