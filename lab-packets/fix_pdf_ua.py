"""Post-fix for the WeasyPrint lab packet PDFs so they pass veraPDF PDF/UA-1:
- a list item holding a nested list or text directly gets an LBody wrapper (rule 7.2-20)
- the QR code picture gets its alt text from the page's aria-label (rule 7.3-1)
Usage: python3 fix_pdf_ua.py packet.pdf "alt text for the QR code" """
import sys
import pikepdf
from pikepdf import Name, Array, Dictionary


def kids(e):
    k = e.get("/K")
    return [] if k is None else (list(k) if isinstance(k, Array) else [k])


def fix(path, qr_alt):
    pdf = pikepdf.open(path, allow_overwriting_input=True)
    nli = nfig = 0
    def walk(e, d=0):
        nonlocal nli, nfig
        if d > 80 or not isinstance(e, Dictionary): return
        s = e.get("/S")
        if s == "/Figure" and "/Alt" not in e and qr_alt:
            e.Alt = pikepdf.String(qr_alt); nfig += 1
        if s == "/LI":
            ks = kids(e)
            bad = [k for k in ks if not (isinstance(k, Dictionary) and k.get("/S") in ("/Lbl", "/LBody"))]
            if bad:
                keep = [k for k in ks if k not in bad]
                body = pdf.make_indirect(Dictionary(Type=Name.StructElem, S=Name.LBody, P=e, K=Array(bad)))
                for k in bad:
                    if isinstance(k, Dictionary) and k.get("/Type") == "/StructElem": k.P = body
                e.K = Array(keep + [body]); nli += 1
        for k in kids(e): walk(k, d + 1)
    walk(pdf.Root.StructTreeRoot)
    pdf.save(path)
    return nli, nfig


if __name__ == "__main__":
    print(fix(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
