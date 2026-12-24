#!/usr/bin/env python3
"""One word for the Wi-Fi, plus a short note.

Draft word was "Glacial" with a thinking-pages note: clear but
generic. Revised to a nostalgia punch: one hyphenated word that
dates the speed, then a note turning frozen video calls into art.
"""
import os, sys
ENTRY = 'Dial-up\nNote: my video calls are now oil paintings.'
def audit(text):
    checks=[]
    lines=text.split("\n")
    checks.append(("length <=180", len(text)<=180))
    checks.append(("first line one word", len(lines[0].split())==1))
    note=lines[1].replace("Note:","").strip() if len(lines)>1 else ""
    checks.append(("note <=8 words", 1<=len(note.split())<=8))
    checks.append(("note <=100 chars", len(note)<=100))
    return checks
def main(argv):
    if "--selftest" in argv:
        failed=[n for n,ok in audit(ENTRY) if not ok]
        for n,ok in audit(ENTRY): print(f"{'ok' if ok else 'FAIL'} {n}")
        print(f"chars={len(ENTRY)}")
        print("selftest failed: "+", ".join(failed) if failed else "selftest passed")
        return 1 if failed else 0
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
    p=os.path.join(out,"entry.txt")
    open(p,"w",encoding="utf-8",newline="\n").write(ENTRY+"\n"); print(p); return 0
if __name__=="__main__": raise SystemExit(main(sys.argv[1:]))
