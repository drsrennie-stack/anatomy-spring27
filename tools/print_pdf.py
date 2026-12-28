#!/usr/bin/env python3
"""Print an HTML page to a tagged PDF that screen readers can use (PDF/UA-1).

  python3 tools/print_pdf.py page.html out.pdf [page.html out.pdf ...]

Chromium writes the tags (headings, lists, tables, alt text, reading order, bookmarks).
finish() then adds what Chromium leaves out:
  - decoration (rules, box outlines, fills) and the page footer are marked as decoration so they are not read aloud
  - a figure box around a picture is a plain group, so only the described picture counts as a figure
  - list items get the label and body tags the standard asks for
  - the title, language and PDF/UA label
Check the result with veraPDF, profile PDF/UA-1. Never merge or edit a finished PDF: that drops the tags.
Change the HTML and print it again.
Needs: node with playwright, python with pikepdf
"""
import json
import pathlib
import re
import subprocess
import sys

import pikepdf
from pikepdf import Array, Dictionary, Name, Operator, String

STANDARD = set("""Document Part Art Sect Div BlockQuote Caption TOC TOCI Index NonStruct Private P H H1 H2 H3 H4 H5 H6
L LI Lbl LBody Table TR TH TD THead TBody TFoot Span Quote Note Reference BibEntry Code Link Annot Ruby RB RT RP
Warichu WT WP Figure Formula Form""".split())
PATH = {"m", "l", "c", "v", "y", "re", "h"}
PAINT = {"f", "F", "f*", "S", "s", "B", "B*", "b", "b*"}
ENDPATH = PAINT | {"n"}
SHOW = {"Tj", "TJ", "'", '"'}


def mark_decoration(pdf, page):
    """Wrap every drawing that carries no tag in /Artifact. Returns the number of untagged text runs (should be 0)."""
    out, depth, path_at, loose, y = [], 0, None, 0, 0
    foot = float(page.mediabox[3]) / .75 - 40  # Chromium positions text in CSS pixels from the top of the page
    art = pikepdf.ContentStreamInstruction([Name.Artifact], Operator("BMC"))
    end = pikepdf.ContentStreamInstruction([], Operator("EMC"))
    for ins in pikepdf.parse_content_stream(page):
        op = str(ins.operator)
        if op in ("BMC", "BDC"):
            depth += 1
        elif op == "EMC":
            depth -= 1
        elif depth == 0:
            if op in PATH and path_at is None:
                path_at = len(out)
            if op in ("Do", "sh"):
                out += [art, ins, end]
                continue
            if op == "Tm":
                y = float(ins.operands[5])
            if op in SHOW:
                if y > foot:  # the footer from the @page margin boxes
                    out += [art, ins, end]
                    continue
                loose += 1
            if op in ENDPATH:
                if op in PAINT and path_at is not None:
                    out.insert(path_at, art)
                    out += [ins, end]
                    path_at = None
                    continue
                path_at = None
        out.append(ins)
    page.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))
    return loose


def finish(path, title, pictures=None, lang="en-US"):
    pdf = pikepdf.open(path, allow_overwriting_input=True)
    root = pdf.Root
    loose = sum(mark_decoration(pdf, p) for p in pdf.pages)
    if loose:
        print(f"  warning: {loose} text runs without a tag in {path}")
    tree = root.StructTreeRoot
    roles = tree.get("/RoleMap", Dictionary())
    noalt, alts = [], []

    def walk(el):
        if not isinstance(el, Dictionary):
            return False
        s = str(el.get("/S", ""))[1:]
        if s and s not in STANDARD:
            roles[f"/{s}"] = Name.H6 if re.fullmatch(r"H\d+", s) else Name.Span if s in ("Strong", "Em") else Name.Div
        k = el.get("/K")
        inner = [walk(c) for c in (list(k) if isinstance(k, Array) else [k] if k is not None else [])]
        described = any(inner)
        if s == "LI" and k is not None:  # a list item may hold only a label and a body
            kids = list(k) if isinstance(k, Array) else [k]
            is_part = [isinstance(c, Dictionary) and str(c.get("/S", "")) in ("/Lbl", "/LBody") for c in kids]
            rest = [c for c, part in zip(kids, is_part) if not part]
            if rest:
                body = pdf.make_indirect(Dictionary(Type=Name.StructElem, S=Name.LBody, P=el, K=Array(rest)))
                if "/Pg" in el:
                    body.Pg = el.Pg
                for c in rest:
                    if isinstance(c, Dictionary) and "/S" in c:
                        c.P = body
                el.K = Array([c for c, part in zip(kids, is_part) if part] + [body])
        if s == "Figure":
            if str(el.get("/Alt", "")).strip():
                alts.append(el)
                return True
            if described:  # a <figure> around a picture that has its own alt text
                el.S = Name.Div
            else:
                noalt.append(el)
        return described

    for c in (list(tree.K) if isinstance(tree.K, Array) else [tree.K]):
        walk(c)
    tree.RoleMap = pdf.make_indirect(roles)
    if noalt:
        print(f"  warning: {len(noalt)} pictures without alt text in {path}")
    if pictures is not None and len(alts) != pictures:
        print(f"  warning: the page has {pictures} described pictures, the PDF has {len(alts)}: {path}")
    root.Lang = String(lang)
    root.MarkInfo = Dictionary(Marked=True)
    vp = root.get("/ViewerPreferences", Dictionary())
    vp.DisplayDocTitle = True
    root.ViewerPreferences = vp
    for p in pdf.pages:
        if "/Annots" in p:
            p.Tabs = Name.S
            for a in p.Annots:
                if a.get("/Subtype") == Name.Link and "/Contents" not in a:
                    uri = a.get("/A", Dictionary()).get("/URI")
                    a.Contents = String(f"Link to {uri}" if uri else "Link within this document")
    pdf.docinfo["/Title"] = title
    pdf.docinfo["/Author"] = "Dr. Sharilyn Rennie"
    with pdf.open_metadata(set_pikepdf_as_editor=False) as m:
        m["dc:title"] = title
        m["dc:creator"] = ["Dr. Sharilyn Rennie"]
        m["dc:language"] = [lang]
        m["pdfuaid:part"] = "1"
    pdf.save(path)


PRINT = r"""
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }), p = await b.newPage(), a = process.argv.slice(1), t = [];
  for (let i = 0; i < a.length; i += 2) {
    await p.goto(a[i]);
    await p.emulateMedia({ media: 'print' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(800);
    // Chromium drops the tag and alt text of a picture that has a CSS filter, so draw the filter into the picture first.
    await p.evaluate(async () => {
      for (const im of document.querySelectorAll('img, svg image')) {
        const f = getComputedStyle(im).filter;
        if (f === 'none') continue;
        const svg = im.tagName !== 'IMG', src = svg ? im.href.baseVal : im.src, o = new Image();
        o.src = new URL(src, location.href).href;
        await o.decode();
        const c = document.createElement('canvas');
        c.width = o.naturalWidth; c.height = o.naturalHeight;
        const x = c.getContext('2d');
        x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height);
        x.filter = f; x.drawImage(o, 0, 0);
        const d = c.toDataURL('image/jpeg', 0.92);
        if (svg) im.setAttribute('href', d); else { im.src = d; await im.decode(); }
        im.style.filter = 'none';
      }
    });
    await p.pdf({ path: a[i + 1], format: 'Letter', preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
    t.push([await p.title(), await p.evaluate(() => [...document.querySelectorAll('img[alt], svg[role=img][aria-label]')]
      .filter(e => e.getClientRects().length && getComputedStyle(e).visibility === 'visible' && !e.closest('[aria-hidden=true]') && (e.alt || e.getAttribute('aria-label'))).length)]);
  }
  await b.close();
  console.log(JSON.stringify(t));
})();
"""


def main(args):
    pairs = list(zip(args[::2], args[1::2]))
    flat = [x for src, dst in pairs for x in (pathlib.Path(src).resolve().as_uri(), str(pathlib.Path(dst).resolve()))]
    titles = json.loads(subprocess.run(["node", "-e", PRINT, *flat], check=True, capture_output=True, text=True).stdout)
    for (_, dst), (title, pictures) in zip(pairs, titles):
        finish(dst, title, pictures)
        print(dst)


if __name__ == "__main__":
    main(sys.argv[1:])
