"""Chrome prints @page margin-box text (running footers, page numbers) with no tag.
PDF/UA wants it marked as a pagination artifact. Wrap every untagged text object (BT..ET at depth 0)."""
import pikepdf
from pikepdf import Name, Operator


def mark_footers(path):
    pdf = pikepdf.open(path, allow_overwriting_input=True)
    n = 0
    for page in pdf.pages:
        out, depth, bt = [], 0, None
        for ins in pikepdf.parse_content_stream(page):
            op = str(ins.operator)
            if op in ("BMC", "BDC"): depth += 1
            elif op == "EMC": depth -= 1
            if op == "BT" and depth == 0:
                bt = len(out)
            out.append(ins)
            if op == "ET" and bt is not None:
                seg = out[bt:]
                if any(str(i.operator) in ("Tj", "TJ", "'", '"') for i in seg):
                    out[bt:] = ([pikepdf.ContentStreamInstruction([Name.Artifact, pikepdf.Dictionary(Type=Name.Pagination)], Operator("BDC"))]
                                + seg + [pikepdf.ContentStreamInstruction([], Operator("EMC"))]); n += 1
                bt = None
        page.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))
    pdf.save(path)
    return n
