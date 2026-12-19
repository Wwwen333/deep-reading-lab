"""Structural and text-anchor checks; standard library only."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
MODULES = {"warmup","read","discourse","cloze","grammar","vocabulary","think"}
KINDS = {"choice","order","match","evidence","cloze","open"}
CATEGORIES = {"grammar","reference","vocabulary"}

def span(text, anchor, target):
    if not anchor or not target or text.count(anchor) != 1 or anchor.count(target) != 1:
        raise ValueError("anchor/target must occur exactly once")
    start = text.index(anchor) + anchor.index(target)
    # JavaScript string offsets use UTF-16 code units.
    a = len(text[:start].encode("utf-16-le")) // 2
    b = len(text[:start+len(target)].encode("utf-16-le")) // 2
    return a,b

def validate(d):
    errors=[]
    def need(cond,msg):
        if not cond: errors.append(msg)
    def string(v): return isinstance(v,str) and bool(v.strip())
    def strings(v,n=1): return isinstance(v,list) and len(v)>=n and all(string(x) for x in v) and len(set(v))==len(v)
    if not isinstance(d,dict): return ["Unit must be an object"]
    for k in ["id","title","unit","genre"]:
        need(string(d.get(k)),f"Missing/invalid {k}")
    need(isinstance(d.get("id"),str) and re.fullmatch(r"[a-z0-9-]+",d["id"]) is not None,"Invalid unit ID")
    need(type(d.get("revision")) is int and d["revision"]>=1,"Invalid revision")
    need(strings(d.get("objectives")),"Objectives must be unique nonempty strings")
    source=d.get("source")
    need(isinstance(source,dict) and source.get("status") in ["original","authorized","local-textbook"] and string(source.get("label")),"Invalid source status or label")
    paras={}
    if not isinstance(d.get("paragraphs"),list) or not d["paragraphs"]: errors.append("Missing paragraphs")
    else:
        for p in d["paragraphs"]:
            if not isinstance(p,dict) or not string(p.get("id")) or not string(p.get("text")):
                errors.append("Invalid paragraph"); continue
            need(p["id"] not in paras,"Duplicate paragraph "+p["id"])
            paras[p["id"]]=p["text"]
    ids=set(); gaps={}; covered=set()
    tasks=d.get("tasks")
    if not isinstance(tasks,list) or not tasks: return errors+["Missing tasks"]
    for t in tasks:
        if not isinstance(t,dict): errors.append("Invalid task"); continue
        i=t.get("id"); k=t.get("kind"); m=t.get("module")
        if not string(i): errors.append("Invalid task ID"); continue
        need(i not in ids,f"{i}: duplicate ID"); ids.add(i)
        if not isinstance(m,str) or m not in MODULES or not isinstance(k,str) or k not in KINDS:
            errors.append(f"{i}: invalid module or kind"); continue
        covered.add(m)
        for f in ["prompt","hint","explanation"]: need(string(t.get(f)),f"{i}: missing {f}")
        ev=t.get("evidence",[])
        need(isinstance(ev,list) and all(isinstance(x,str) and x in paras for x in ev),f"{i}: invalid evidence IDs")
        need((m=="cloze") == (k=="cloze"),f"{i}: cloze kind/module mismatch")
        if k=="choice":
            o=t.get("options"); need(strings(o,2) and t.get("answer") in o,f"{i}: invalid options/answer")
        elif k=="order":
            o=t.get("items"); a=t.get("answer")
            need(strings(o,2) and strings(a,2) and set(o)==set(a) and o!=a,f"{i}: order must be a scrambled permutation")
        elif k=="match":
            p=t.get("pairs"); ok=isinstance(p,list) and len(p)>=2 and all(isinstance(x,dict) and string(x.get("left")) and string(x.get("right")) for x in p)
            need(ok and strings([x["left"] for x in p],2) and strings([x["right"] for x in p],2),f"{i}: invalid one-to-one pairs")
        elif k=="evidence":
            cs=t.get("candidates"); ok=isinstance(cs,list) and len(cs)>=2 and all(isinstance(x,dict) and string(x.get("id")) and string(x.get("paragraph")) and string(x.get("quote")) for x in cs)
            if not ok: errors.append(f"{i}: invalid candidates"); continue
            need(strings([x["id"] for x in cs],2) and t.get("answer") in [x["id"] for x in cs],f"{i}: invalid candidate IDs/answer")
            ranges={}
            for c in cs:
                try:
                    a,b=span(paras[c["paragraph"]],c["quote"],c["quote"])
                    other=ranges.setdefault(c["paragraph"],[])
                    need(not any(a<y and b>x for x,y in other),f"{i}: overlapping evidence candidates")
                    other.append((a,b))
                except (KeyError,ValueError,TypeError): errors.append(f"{i}: evidence quote not unique")
        elif k=="cloze":
            need(t.get("category") in CATEGORIES,f"{i}: invalid category")
            a=t.get("answers"); target=t.get("target")
            need(strings(a) and target in a,f"{i}: original answer must be accepted")
            try:
                p=t["paragraph"]; lo,hi=span(paras[p],t["anchor"],target)
                other=gaps.setdefault(p,[])
                need(not any(lo<y and hi>x for x,y in other),f"{i}: overlapping cloze gaps")
                other.append((lo,hi))
            except (KeyError,ValueError,TypeError): errors.append(f"{i}: invalid cloze anchor")
        elif k=="open": need(strings(t.get("rubric")),f"{i}: missing rubric")
    need(list(paras)==[f"p{i+1}" for i in range(len(paras))],"Paragraph IDs must be sequential p1, p2, ...")
    p=d.get("presentation")
    if not isinstance(p,dict): return errors+["Missing presentation"]
    for f in ["brand","source","masthead"]: need(string(p.get(f)),f"Missing presentation {f}")
    minutes=p.get("minutes")
    need(isinstance(minutes,list) and len(minutes)==5 and all(type(n) is int and n>0 for n in minutes),"Five positive stage durations required")
    ss=p.get("stages")
    if not isinstance(ss,list) or len(ss)!=4: return errors+["Four authored stages required"]
    lookup={t["id"]:t for t in tasks if isinstance(t,dict) and string(t.get("id"))}
    seen=[]; cloze_slots=0
    allowed=[{"warmup"},{"read","discourse"},{"cloze","grammar","vocabulary"},{"think"}]
    for i,stage in enumerate(ss):
        if not isinstance(stage,list) or not stage: errors.append("Empty stage"); continue
        if i==3: need(len(stage)==2,"Apply requires two tasks")
        for slot in stage:
            if not isinstance(slot,dict) or not string(slot.get("label")) or not strings(slot.get("tasks")):
                errors.append("Invalid activity slot"); continue
            refs=slot["tasks"];seen.extend(refs)
            if any(x not in lookup for x in refs): errors.append("Unknown task in slot");continue
            ts=[lookup[x] for x in refs]
            need(all(t.get("module") in allowed[i] for t in ts),"Task placed in wrong stage")
            if all(t.get("kind")=="cloze" for t in ts):
                cloze_slots+=1
                need(i==2,"Cloze belongs in Language Focus")
            else: need(len(ts)==1 and ts[0].get("kind")!="cloze","Non-cloze slot must contain exactly one task")
            if i in (0,3): need(all(t.get("kind")=="open" for t in ts),"Predict/Apply must be open")
    need(len(seen)==len(set(seen)) and set(seen)==set(lookup),"Each task must occur in exactly one slot")
    need(cloze_slots==1,"Exactly one cloze slot required")
    for t in lookup.values():
        if t.get("kind")=="cloze": need(string(t.get("gapLabel")),t["id"]+": missing learner clue")
        if t.get("style")=="paragraph-choices":
            need(t.get("kind")=="match",t["id"]+": paragraph choices require match")
            for pair in t.get("pairs",[]):
                if not isinstance(pair,dict): continue
                opts=pair.get("options")
                pid=pair.get("paragraph")
                need(pid in paras and isinstance(opts,list) and len(opts)>=2 and all(isinstance(o,str) and o in paras.get(pid,"") for o in opts) and pair.get("right") in opts and len(set(opts))==len(opts),t["id"]+": choices must be unique verbatim sentences in their own paragraph")
                need(string(pair.get("rationale")),t["id"]+": missing rationale")
        if t.get("style")=="paragraphs":
            need(t.get("kind")=="match",t["id"]+": paragraph style requires match")
            pairs=t.get("pairs",[])
            if isinstance(pairs,list):
                defs=t.get("definitions")
                need(isinstance(defs,list) and len(defs)==len(pairs) and all(string(x) for x in defs),"One definition per structure part")
                groups=[]
                for pair in pairs:
                    if not isinstance(pair,dict):continue
                    nums=[int(x) for x in re.findall(r"\d+",str(pair.get("right","")))]
                    if len(nums)==2 and "-" in str(pair.get("right","")).replace("–","-"):
                        nums=list(range(nums[0],nums[1]+1))
                    need(bool(nums) and all(1<=n<=len(paras) for n in nums),"Invalid paragraph range")
                    groups+=nums
                need(sorted(groups)==list(range(1,len(paras)+1)),"Structure must cover each paragraph once")
        if "highlights" in t:
            marks=t["highlights"]; ranges={}
            need(t.get("kind") not in {"cloze","evidence"},t["id"]+": highlights must not conflict with gap or evidence controls")
            if not isinstance(marks,list) or not marks: errors.append(t["id"]+": invalid highlights")
            else:
                for mark in marks:
                    try:
                        pid=mark["paragraph"]; lo,hi=span(paras[pid],mark["quote"],mark["quote"])
                        prior=ranges.setdefault(pid,[])
                        need(not any(lo<y and hi>x for x,y in prior),t["id"]+": overlapping highlights")
                        prior.append((lo,hi))
                    except (KeyError,ValueError,TypeError): errors.append(t["id"]+": highlight anchor not unique")
        if "locate" in t: need(isinstance(t["locate"],list) and all(x in paras for x in t["locate"]),"Invalid locate paragraph")
    if d.get("id")=="yilin-b1-u4":
        st=[t for t in lookup.values() if t.get("style")=="paragraphs"]
        need(len(st)==1 and st[0].get("definitions")==["The lead provides the most important information.","The body provides more details about the event.","The tail offers some background information."] and st[0].get("pairs")==[{"left":"Lead","right":"Paragraph 1"},{"left":"Body","right":"Paragraphs 2–4"},{"left":"Tail","right":"Paragraphs 5–7"}],"U4 mandatory structure mismatch")
    return errors

def load(path):
    d=json.loads(Path(path).read_text(encoding="utf-8"))
    errors=validate(d)
    if errors: raise ValueError("\n".join(errors))
    return d

if __name__=="__main__":
    if len(sys.argv)<2: sys.exit("Usage: python scripts/validate.py unit.json")
    bad=False
    for path in sys.argv[1:]:
        try:
            d=load(path); print(f"PASS {path}: {len(d['paragraphs'])} paragraphs, {len(d['tasks'])} tasks")
        except (ValueError, OSError) as e: print(f"FAIL {path}: {e}"); bad=True
    sys.exit(int(bad))
