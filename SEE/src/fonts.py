"""Inter (OTF) -> TrueType, so the fonts embed as real text in the PDF. Needs: pip install fonttools"""
import sys,os
from fontTools.ttLib import TTFont,newTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from concurrent.futures import ProcessPoolExecutor
SRC="/usr/share/fonts/opentype/inter/"; OUT=os.environ.get("BOOK_FONTS",os.path.dirname(os.path.abspath(__file__))+"/out/fonts")+"/"; os.makedirs(OUT,exist_ok=True)
def conv(n):
    f=TTFont(SRC+n+".otf"); order=f.getGlyphOrder(); gs=f.getGlyphSet(); g={}
    for k in order:
        t=TTGlyphPen(None); gs[k].draw(Cu2QuPen(t,1.0,reverse_direction=True)); g[k]=t.glyph()
    f["loca"]=newTable("loca"); gl=f["glyf"]=newTable("glyf"); gl.glyphOrder=order; gl.glyphs=g
    m=f["maxp"]; m.tableVersion=0x00010000
    for a,v in dict(maxZones=1,maxTwilightPoints=0,maxStorage=0,maxFunctionDefs=0,maxInstructionDefs=0,maxStackElements=0,maxSizeOfInstructions=0,maxComponentElements=0,maxPoints=0,maxContours=0,maxCompositePoints=0,maxCompositeContours=0,maxComponentDepth=0).items(): setattr(m,a,v)
    gl.compile(f)
    for k in g: f["hmtx"][k]=(f["hmtx"][k][0],getattr(g[k],"xMin",0) if g[k].numberOfContours else 0)
    m.recalc(f)
    p=f["post"]; p.formatType=2.0; p.extraNames=[]; p.mapping={}
    for t in("CFF ","VORG"): 
        if t in f: del f[t]
    f.sfntVersion="\000\001\000\000"; f.save(OUT+n+".ttf"); return n
N=["Inter-Regular","Inter-Italic","Inter-Medium","Inter-SemiBold","Inter-Bold","InterDisplay-Bold","InterDisplay-ExtraBold"]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: print(list(ex.map(conv,N)))
