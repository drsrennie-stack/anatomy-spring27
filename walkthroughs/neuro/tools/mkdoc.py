import script, json
out={}
for vi,v in enumerate(script.VIDEOS,1):
    B=script.beats(v); md=[f"## Video {vi}: {v[1]}",""]
    w=sum(len(" ".join(b["say"]).split()) for b in B)
    md.append(f"About {round(w/140+sum(b['pause'] for b in B)/60)} minutes.")
    md.append("")
    last=None
    for b in B:
        if b["slide"].replace(" (answer)","")!=last:
            fr=b["frame"]; t = fr[2] if fr[0]=="photo" else (fr[1] if fr[0]=="cards" else "Title card")
            hdr = b["slide"] if b["slide"].startswith(("Fill-in","Title","Whiteboard")) else f"{b['slide']}: {t}"
            md.append(""); md.append(f"**{hdr.replace(' (answer)','')}**"); md.append("")
            last=b["slide"].replace(" (answer)","")
            b_slide=last
        md.append(f"- [{b['id']}] "+" ".join(b["say"]))
        last=b["slide"].replace(" (answer)","")
    out[vi]="\n".join(md)
json.dump(out,open('/tmp/docmd.json','w'))
for k,vv in out.items(): print(k,len(vv))
