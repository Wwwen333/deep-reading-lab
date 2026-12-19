"""Compile validated lesson data and a reusable template to one offline HTML."""
import argparse, json
from pathlib import Path
from validate import load, span, ROOT

def build(paths, output, local=False):
    units=[load(p) for p in paths]
    if len({u["id"] for u in units})!=len(units): raise ValueError("Duplicate unit IDs")
    for u in units:
        if u["source"]["status"]=="local-textbook" and not local:
            raise ValueError("Local textbook data blocked in public build. Use --local for private teaching only.")
        texts={p["id"]:p["text"] for p in u["paragraphs"]}
        for t in u["tasks"]:
            if t["kind"]=="cloze":
                t["start"],t["end"]=span(texts[t["paragraph"]],t["anchor"],t["target"])
            elif t["kind"]=="evidence":
                for c in t["candidates"]:
                    c["start"],c["end"]=span(texts[c["paragraph"]],c["quote"],c["quote"])
            for mark in t.get("highlights",[]):
                mark["start"],mark["end"]=span(texts[mark["paragraph"]],mark["quote"],mark["quote"])
    payload=json.dumps(units,ensure_ascii=True).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
    template=(ROOT/"assets/reading-template.html").read_text(encoding="utf-8")
    if template.count("__LESSON_DATA__")!=1: raise ValueError("Missing/duplicate template placeholder")
    output=Path(output); output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(template.replace("__LESSON_DATA__",payload),encoding="utf-8")
    return output

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("units",nargs="+")
    parser.add_argument("--output",required=True)
    parser.add_argument("--local",action="store_true")
    a=parser.parse_args()
    try: print("Built:",build(a.units,a.output,a.local))
    except (ValueError,OSError) as e: parser.exit(1,str(e)+"\n")
