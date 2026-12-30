"""python3 fonts.py            once: makes the TrueType fonts in out/fonts
python3 build.py             builds the whole book into out/
python3 build.py first       builds the short edition
python3 build.py final       builds Final 35
python3 build.py u1 u2 ...   builds only the named parts"""
import sys,os,re,subprocess,importlib,time
import kit
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get("BOOK_OUT",HERE+"/out"); os.makedirs(OUT,exist_ok=True)
ORDER=["front","u1","u2","u3","u4","u5","back"]
def main():
    global ORDER; ED={"first":("DCN_Study_These_First","Study These First"),"final35":("DCN_Final_35","Final 35")}.get("final35" if sys.argv[1:]==["final"] else "".join(sys.argv[1:]))
    if ED: ORDER=["final35" if sys.argv[1]=="final" else "first"]
    want=(ORDER if ED else [a for a in sys.argv[1:] if a in ORDER]) or [m for m in ORDER if os.path.exists(f"{HERE}/{m}.py")]
    name=ED[0] if ED else ("part_"+"_".join(want) if sys.argv[1:] else "DCN_SEE_Study_Book")
    parts={}
    for m in sorted(want,key=lambda x:(x in("front","back"),ORDER.index(x))): parts[m]=importlib.import_module(m).html()   # units first: front needs the topic list
    body="".join(parts[m] for m in ORDER if m in parts)
    css=open(f"{HERE}/style.css").read().replace("FONTDIR","file://"+os.environ.get("BOOK_FONTS",HERE+"/out/fonts"))
    if ED: css=css.replace("DCN from Zero",ED[1])
    def page(nums):
        b=re.sub(r"\[\[p:([\w-]+)\]\]",lambda m:str(nums.get(m.group(1),"")),body)
        return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{ED[1] if ED else 'DCN from Zero'}: CS54 SEE</title><style>{css}</style></head><body>{b}</body></html>'
    h,pdf=f"{OUT}/{name}.html",f"{OUT}/{name}.pdf"
    def go(nums,qa=None):
        open(h,"w").write(page(nums)); r=subprocess.run(["node",f"{HERE}/render.mjs",h,pdf]+([qa] if qa else []),capture_output=True,text=True); print(r.stdout.strip()); 
        if r.returncode: print(r.stderr[-3000:]); sys.exit(1)
    t=time.time(); go({},f"{OUT}/{name}.qa.txt")
    from pypdf import PdfReader
    rd=PdfReader(pdf); nums={}
    for k,v in rd.named_destinations.items(): nums[k.lstrip("/")]=rd.get_destination_page_number(v)+1
    if "[[p:" in body: go(nums)
    if kit.PROBLEMS: print("text wider than its box:",*sorted(set(kit.PROBLEMS)),sep="\n  - ")
    print(f"{pdf}: {len(PdfReader(pdf).pages)} pages, {os.path.getsize(pdf)//1024} KB, {time.time()-t:.0f}s, destinations {len(nums)}")
main()
