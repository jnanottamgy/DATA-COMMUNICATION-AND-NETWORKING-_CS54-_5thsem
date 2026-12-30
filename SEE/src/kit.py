import re
"""Drawing and page helpers for the DCN study book."""
import math, html, json, os
from functools import lru_cache
from PIL import ImageFont

INK="#1F2937"; GREY="#667085"; LINE="#CDD4DE"; SOFT="#F4F6F9"; WHITE="#FFFFFF"
GOOD="#15803D"; GOODT="#E7F5EC"; BAD="#C0262D"; BADT="#FDECEC"; WARN="#B45309"; WARNT="#FFF4DC"

THEMES={
 0:dict(A="#1F2937",T="#EEF1F5",M="#A8B2C1"),
 1:dict(A="#1D4F91",T="#E9F0FA",M="#9DBBE0"),
 2:dict(A="#5B3A9E",T="#F0EBF9",M="#BBA8E0"),
 3:dict(A="#0B6B5F",T="#E4F3F0",M="#8CC7BD"),
 4:dict(A="#A0480B",T="#FBF0E6",M="#E2B288"),
 5:dict(A="#A3195B",T="#FBEAF2",M="#E2A2C2"),
}
class _C: pass
C=_C(); C.A=C.T=C.M=""; C.unit=0
def theme(u):
    C.unit=u; C.A,C.T,C.M=THEMES[u]["A"],THEMES[u]["T"],THEMES[u]["M"]
theme(0)

_F="/usr/share/fonts/opentype/inter/"
_FILES={400:_F+"Inter-Regular.otf",500:_F+"Inter-Medium.otf",600:_F+"Inter-SemiBold.otf",700:_F+"Inter-Bold.otf",800:_F+"Inter-Bold.otf"}
_MONO="/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-%s.ttf"
@lru_cache(None)
def _font(w,mono):
    return ImageFont.truetype(_MONO%("Bold" if w>=600 else "Regular") if mono else _FILES[w],100)
def tw(s,size=13,weight=400,mono=False):
    return _font(weight,mono).getlength(re.sub(r"[\^_]\{([^}]*)\}",r"\1",s))*size/100

def esc(s): return html.escape(s,quote=False)
def f(v): return ("%.2f"%v).rstrip("0").rstrip(".")

PROBLEMS=[]
def ss(t,size):
    """2^{K} -> raised K, T_{p} -> lowered p"""
    if "{" not in t: return t
    o="";back=0
    for p_ in re.split(r"([\^_]\{[^}]*\})",t):
        if not p_: continue
        if p_[0] in "^_" and p_[1:2]=="{":
            dy=(-size*.36 if p_[0]=="^" else size*.22); o+=f'<tspan dy="{f(back+dy)}" font-size="{f(size*.72)}">{p_[2:-1]}</tspan>'; back=-dy
        else: o+=f'<tspan dy="{f(back)}">{p_}</tspan>' if back else p_; back=0
    return o
class D:
    """A small SVG canvas. 1 unit = 1 CSS px on the page, so text sizes are real."""
    def __init__(s,w,h,name=""): s.w,s.h,s.o,s.name=w,h,[],name
    def raw(s,x): s.o.append(x); return s
    def rect(s,x,y,w,h,fill=WHITE,stroke=None,r=6,sw=1.4,dash=None):
        s.o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else "")+(f' stroke-dasharray="{dash}"' if dash else "")+"/>"); return s
    def circle(s,x,y,r,fill=WHITE,stroke=None,sw=1.6):
        s.o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else "")+"/>"); return s
    def text(s,x,y,t,size=13,weight=400,fill=INK,a="middle",mono=False,italic=False,rot=None,halo=False):
        """y is the vertical centre of the text"""
        ty=y+size*0.355
        st=f' transform="rotate({rot} {f(x)} {f(y)})"' if rot else ""
        fam="JetBrains Mono" if mono else "BookSans"
        hal=""
        if halo:
            ww,hh=tw(t,size,weight,mono)+8,size*1.16
            s.o.append(f'<rect x="{f(x-ww/2)}" y="{f(y-hh/2)}" width="{f(ww)}" height="{f(hh)}" fill="{WHITE}"{st}/>')
        s.o.append(f'<text x="{f(x)}" y="{f(ty)}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{a}"'+(' font-style="italic"' if italic else "")+hal+st+f'>{ss(esc(t),size)}</text>')
        return s
    def lines(s,x,y,t,size=13,weight=400,fill=INK,a="middle",lh=1.35,mono=False):
        """multi-line text centred vertically on y"""
        L=t.split("\n"); h=size*lh
        y0=y-(len(L)-1)*h/2
        for i,l in enumerate(L): s.text(x,y0+i*h,l,size,weight,fill,a,mono)
        return s
    def line(s,x1,y1,x2,y2,stroke=INK,sw=1.6,dash=None):
        s.o.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else "")+"/>"); return s
    def path(s,d,stroke=INK,sw=1.8,fill="none",dash=None):
        s.o.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else "")+"/>"); return s
    def head(s,x,y,ang,color,size=8):
        p=[]
        for d,k in ((0,0),(size*1.25,2.72),(size*1.25,-2.72)):
            p.append((x+d*math.cos(ang+k), y+d*math.sin(ang+k)))
        s.o.append('<polygon points="'+" ".join(f"{f(a)},{f(b)}" for a,b in p)+f'" fill="{color}"/>'); return s
    def arrow(s,x1,y1,x2,y2,color=None,sw=1.8,dash=None,head="end",size=8):
        color=color or C.A
        ang=math.atan2(y2-y1,x2-x1); k=size*0.9
        a1,b1,a2,b2=x1,y1,x2,y2
        if head in("end","both"): a2-=k*math.cos(ang); b2-=k*math.sin(ang)
        if head in("start","both"): a1+=k*math.cos(ang); b1+=k*math.sin(ang)
        s.line(a1,b1,a2,b2,color,sw,dash)
        if head in("end","both"): s.head(x2,y2,ang,color,size)
        if head in("start","both"): s.head(x1,y1,ang+math.pi,color,size)
        return s
    def poly(s,pts,color=None,sw=1.8,dash=None,head=True,size=8):
        """arrow along straight segments"""
        color=color or C.A
        for i in range(len(pts)-1):
            (x1,y1),(x2,y2)=pts[i],pts[i+1]
            if i==len(pts)-2 and head: s.arrow(x1,y1,x2,y2,color,sw,dash,size=size)
            else: s.line(x1,y1,x2,y2,color,sw,dash)
        return s
    def box(s,x,y,w,h,t="",fill=None,stroke=None,size=13,weight=600,color=INK,r=8,sw=1.4,sub=None,subsize=11.5,dash=None):
        s.rect(x,y,w,h,C.T if fill is None else fill,C.A if stroke is None else (stroke or None),r,sw,dash)
        if t:
            L=t.split("\n"); sl=sub.split("\n") if sub else []
            lh=size*1.3; lh2=subsize*1.32
            H=len(L)*lh+len(sl)*lh2; yy=y+h/2-H/2+lh/2
            for l in L:
                if tw(l,size,weight)>w-6: PROBLEMS.append(f"{s.name}: '{l}' is {tw(l,size,weight):.0f}px in a {w:.0f}px box")
                s.text(x+w/2,yy,l,size,weight,color); yy+=lh
            yy+=(lh2-lh)/2
            for l in sl:
                if tw(l,subsize)>w-4: PROBLEMS.append(f"{s.name}: '{l}' is {tw(l,subsize):.0f}px in a {w:.0f}px box")
                s.text(x+w/2,yy,l,subsize,400,GREY if color==INK else color); yy+=lh2
        return s
    def tag(s,x,y,t,fill=None,color=WHITE,size=11.5,weight=600,pad=7,a="middle",stroke=None):
        w=tw(t,size,weight)+2*pad; h=size*1.75
        x0=x-w/2 if a=="middle" else (x if a=="start" else x-w)
        s.rect(x0,y-h/2,w,h,fill or C.A,stroke,h/2,1.2); s.text(x0+w/2,y,t,size,weight,color); return s
    def dia(s,cx,cy,w,h,t,fill=WHITE,stroke=None,size=12.5,weight=600):
        p=[(cx,cy-h/2),(cx+w/2,cy),(cx,cy+h/2),(cx-w/2,cy)]
        s.o.append('<polygon points="'+" ".join(f"{f(a)},{f(b)}" for a,b in p)+f'" fill="{fill}" stroke="{stroke or C.A}" stroke-width="1.6" stroke-linejoin="round"/>')
        s.lines(cx,cy,t,size,weight,lh=1.25); return s
    def cross(s,x,y,r=6,color=BAD,sw=2.6):
        s.line(x-r,y-r,x+r,y+r,color,sw); s.line(x-r,y+r,x+r,y-r,color,sw); return s
    def pc(s,x,y,t,w=62,fill=None,stroke=None):
        """a small computer with a label below"""
        h=w*0.60
        s.rect(x-w/2,y-h/2,w,h,fill or WHITE,stroke or C.A,4,1.7)
        s.rect(x-w/2+5,y-h/2+5,w-10,h-10,C.T if not fill else WHITE,None,2)
        s.line(x-w*0.22,y+h/2+6,x+w*0.22,y+h/2+6,stroke or C.A,2.4); s.line(x,y+h/2,x,y+h/2+6,stroke or C.A,2.4)
        if t: s.lines(x,y+h/2+20+(t.count("\n")*7.5),t,12.5,600)
        return s
    def server(s,x,y,t,w=44,h=56):
        s.rect(x-w/2,y-h/2,w,h,WHITE,C.A,5,1.7)
        for i in range(3):
            yy=y-h/2+8+i*(h-16)/3; s.rect(x-w/2+6,yy,w-12,(h-16)/3-4,C.T,None,2); s.circle(x+w/2-12,yy+((h-16)/3-4)/2,2,C.A)
        if t: s.lines(x,y+h/2+13+(t.count("\n")*7.5),t,12.5,600)
        return s
    def router(s,x,y,t="Router",r=19):
        s.circle(x,y,r,C.T,C.A,1.8)
        k=r*0.52
        s.arrow(x-k,y-3.5,x+k,y-3.5,C.A,1.4,size=5); s.arrow(x+k,y+4.5,x-k,y+4.5,C.A,1.4,size=5)
        if t: s.text(x,y+r+13,t,12.5,600)
        return s
    def out(s,cap=None,cls=""):
        return (f'<figure class="fig {cls}"><svg width="{f(s.w)}" height="{f(s.h)}" viewBox="0 0 {f(s.w)} {f(s.h)}" data-name="{esc(s.name)}" xmlns="http://www.w3.org/2000/svg">'
                +"".join(s.o)+"</svg>"+(f"<figcaption>{cap}</figcaption>" if cap else "")+"</figure>")

# ------------------------------------------------------------------ sequence diagrams
class Seq:
    """two lifelines; text sits outside the lines so arrows stay clean"""
    def __init__(s,left,right,h,w=642,lx=205,rx=437,name="seq",top=34):
        s.d=D(w,h,name); s.lx,s.rx,s.h,s.top=lx,rx,h,top
        d=s.d
        for x,t in ((lx,left),(rx,right)):
            tt=max(tw(t,13,700)+22,84); d.rect(x-tt/2,2,tt,26,C.A,None,13); d.text(x,15,t,13,700,WHITE)
        d.line(lx,30,lx,h-4,C.M,2); d.line(rx,30,rx,h-4,C.M,2)
    def lt(s,y,t,color=INK,weight=400,size=12.5): s.d.lines(s.lx-14,y,t,size,weight,color,"end"); return s
    def rt(s,y,t,color=INK,weight=400,size=12.5): s.d.lines(s.rx+14,y,t,size,weight,color,"start"); return s
    def _lab(s,x1,y1,x2,y2,t,color,k=0.5):
        if not t: return
        mx,my=x1+(x2-x1)*k,y1+(y2-y1)*k
        ang=math.degrees(math.atan2(y2-y1,x2-x1)); 
        if ang>90: ang-=180
        if ang<-90: ang+=180
        r=math.radians(ang); ox,oy=math.sin(r)*10,-math.cos(r)*10
        if abs(ang)<5.5: s.d.text(mx,my-8.5-tw(t,12,600)/2*abs(math.tan(r)),t,12,600,color)   # nearly flat: level label, clear of the line
        else: s.d.text(mx+ox,my+oy,t,12,600,color,rot=round(ang,2),halo=True)
    def go(s,y,t="",l="",r="",sl=18,color=None,dash=None,k=0.5,lost=False,lw=400,rw=400):
        """left to right"""
        color=color or C.A
        if lost:
            xe=s.lx+(s.rx-s.lx)*0.56; ye=y+sl*0.56
            s.d.arrow(s.lx+3,y,xe,ye,BAD,1.8,dash); s.d.cross(xe+14,ye+3); s._lab(s.lx,y,xe,ye,t,BAD,0.5)
        else:
            s.d.arrow(s.lx+3,y,s.rx-3,y+sl,color,1.8,dash); s._lab(s.lx,y,s.rx,y+sl,t,color,k)
        if l: s.lt(y,l,weight=lw)
        if r: s.rt(y+sl,r,weight=rw)
        return s
    def back(s,y,t="",l="",r="",sl=18,color=GOOD,dash="6 4",k=0.5,lost=False,lw=400,rw=400):
        """right to left"""
        if lost:
            xe=s.rx-(s.rx-s.lx)*0.56; ye=y+sl*0.56
            s.d.arrow(s.rx-3,y,xe,ye,BAD,1.8,dash); s.d.cross(xe-14,ye+3); s._lab(s.rx,y,xe,ye,t,BAD,0.5)
        else:
            s.d.arrow(s.rx-3,y,s.lx+3,y+sl,color,1.8,dash); s._lab(s.rx,y,s.lx,y+sl,t,color,k)
        if r: s.rt(y,r,weight=rw)
        if l: s.lt(y+sl,l,weight=lw)
        return s
    def timer(s,y1,y2,t="TIMEOUT",x=None):
        x=x or s.lx-7
        s.d.line(x,y1,x,y2,WARN,3); s.d.line(x-5,y1,x+5,y1,WARN,2); s.d.line(x-5,y2,x+5,y2,WARN,2)
        if t:
            if y2-y1>tw(t,11.5,700)+16: s.d.text(x-13,(y1+y2)/2,t,11.5,700,WARN,rot=-90)
            else: s.d.tag(x-10,y2,t,WARN,WHITE,11.5,700,a="end")
        return s
    def band(s,y,t,fill=None,color=None):
        s.d.rect(6,y-12,s.d.w-12,24,fill or C.T,None,6); s.d.text(s.d.w/2,y,t,12.5,700,color or C.A); return s
    def out(s,cap=None): return s.d.out(cap)

# ------------------------------------------------------------------ header boxes
def bitrows(rows,cap=None,w=642,rh=42,scale=(0,8,16,24,31),total=32,name="bits",note=None):
    lab=0; W=w-lab; h=22+rh*len(rows)+4
    d=D(w,h,name); u=W/total
    for b in scale:
        x=b*u if b<total-1 else W
        d.text(min(max(x,6),W-8) if b not in(0,total-1) else (6 if b==0 else W-8),8,str(b),11,500,GREY)
        if 0<b<total-1: d.line(b*u,16,b*u,21,LINE,1.2)
    y=22
    for r in rows:
        x=0
        for cell in r:
            t,b=cell[0],cell[1]; k=cell[2] if len(cell)>2 else ""
            fill={"h":C.T,"x":SOFT,"d":WARNT,"":WHITE}[k]
            bw=b*u
            d.rect(x+0.7,y+0.7,bw-1.4,rh-1.4,fill,C.A,3,1.3)
            nb=cell[3] if len(cell)>3 else (f"{b} bits" if b<=total else "")
            ts=13
            while tw(t,ts,600)>bw-6 and ts>9.5: ts-=0.5
            if tw(t,ts,600)>bw-4: PROBLEMS.append(f"{name}: '{t}' too wide")
            if nb: d.text(x+bw/2,y+rh/2-7.5,t,ts,600); d.text(x+bw/2,y+rh/2+9,nb,11,400,GREY)
            else: d.text(x+bw/2,y+rh/2,t,ts,600)
            x+=bw
        y+=rh
    return d.out(cap)

def frame(fields,cap=None,w=642,h=46,name="frame",top=None):
    """fields: (label, size text, relative width, kind)"""
    tot=sum(x[2] for x in fields); H=h+26
    d=D(w,H,name); x=0
    for t,sz,rw,*k in fields:
        bw=w*rw/tot; k=k[0] if k else ""
        fill={"h":C.T,"x":SOFT,"d":WARNT,"":WHITE}[k]
        d.rect(x+0.8,1,bw-1.6,h,fill,C.A,3,1.4)
        L=t.split("\n"); ts=12.5
        while max(tw(l,ts,600) for l in L)>bw-5 and ts>9: ts-=0.5
        if max(tw(l,ts,600) for l in L)>bw-3: PROBLEMS.append(f"{name}: '{t}' too wide ({bw:.0f})")
        d.lines(x+bw/2,1+h/2,t,ts,600,lh=1.2); 
        if sz: d.text(x+bw/2,h+14,sz,11,500,GREY)
        x+=bw
    return d.out(cap)

# ------------------------------------------------------------------ graphs
def graph(pos,edges,cap=None,w=420,h=230,start=None,tree=None,directed=False,name="graph",cost=None,r=17,cls=""):
    d=D(w,h,name)
    T=set(frozenset(e) for e in (tree or []))
    for e in edges:
        a,b,c=e[0],e[1],e[2]; off=e[3] if len(e)>3 else 0
        (x1,y1),(x2,y2)=pos[a],pos[b]; ang=math.atan2(y2-y1,x2-x1)
        on=frozenset((a,b)) in T
        col=C.A if (on or tree is None) else "#C3CAD5"; sw=3.4 if on else 1.8
        dash=None if (on or tree is None) else "5 5"
        X1,Y1=x1+r*math.cos(ang),y1+r*math.sin(ang); X2,Y2=x2-r*math.cos(ang),y2-r*math.sin(ang)
        if directed: d.arrow(X1,Y1,X2-2*math.cos(ang),Y2-2*math.sin(ang),col,sw if on else 1.6,dash,size=9)
        else: d.line(X1,Y1,X2,Y2,col,sw,dash)
        mx,my=(x1+x2)/2,(y1+y2)/2
        nx,ny=-math.sin(ang),math.cos(ang)
        k=0.5
        if len(e)>4: k=e[4]; mx,my=x1+(x2-x1)*k,y1+(y2-y1)*k
        o=off if off else 0
        d.circle(mx+nx*o,my+ny*o,10.5,WHITE); d.text(mx+nx*o,my+ny*o,str(c),13.5,700,INK if (on or tree is None) else GREY)
    for n,(x,y) in pos.items():
        s=n==start
        d.circle(x,y,r,C.A if s else C.T,C.A,2); d.text(x,y,n,14.5,700,WHITE if s else INK)
        if cost and n in cost:
            dx,dy=cost[n][1] if isinstance(cost[n],tuple) else (0,-r-12)
            v=cost[n][0] if isinstance(cost[n],tuple) else cost[n]
            d.tag(x+dx,y+dy,str(v),WARN,WHITE,11.5,700,6)
    return d.out(cap,cls)

# ------------------------------------------------------------------ line coding waveforms
def _segs(scheme,bits,start):
    """returns list of (x0,x1,level) in bit units; level in {1,0,-1}"""
    o=[]; lv=start; last=start
    for i,b in enumerate(bits):
        b=int(b)
        if scheme=="Unipolar NRZ": o.append((i,i+1,b))
        elif scheme=="Polar NRZ-L": o.append((i,i+1,-1 if b else 1))      # textbook drawing: 0 = +, 1 = -
        elif scheme=="NRZ-I":
            if b: lv=-lv
            o.append((i,i+1,lv))
        elif scheme=="Unipolar RZ": o+= [(i,i+.5,b),(i+.5,i+1,0)]
        elif scheme=="Polar RZ": o+= [(i,i+.5,1 if b else -1),(i+.5,i+1,0)]
        elif scheme=="Manchester": o+= [(i,i+.5,-1 if b else 1),(i+.5,i+1,1 if b else -1)]
        elif scheme=="Diff. Manchester":
            if not b: lv=-lv            # 0: change at the start
            o.append((i,i+.5,lv)); lv=-lv; o.append((i+.5,i+1,lv))   # always change in the middle
        elif scheme=="AMI":
            if b: last=-last; o.append((i,i+1,last))
            else: o.append((i,i+1,0))
        elif scheme=="Pseudoternary":
            if not b: last=-last; o.append((i,i+1,last))
            else: o.append((i,i+1,0))
        else: raise ValueError(scheme)
    return o
def waves(bits,schemes,cap=None,w=642,start=1,rowh=56,amp=15,name="waves",starts=None,labw=128,maxbw=54):
    n=len(bits); bw=min((w-labw-16)/n,maxbw); W=w; H=30+rowh*len(schemes)+2
    d=D(W,H,name+bits); x0=labw+8
    for i in range(n+1): d.line(x0+i*bw,24,x0+i*bw,H-4,LINE,1.1,"3 4")
    for i,b in enumerate(bits): d.text(x0+(i+.5)*bw,11,b,15,700)
    for k,sc in enumerate(schemes):
        y=30+rowh*k+rowh/2
        st=(starts or {}).get(sc,start)
        d.text(labw-22,y,sc,12.5,600,a="end")
        d.line(x0-4,y,x0+n*bw+4,y,"#E3E7ED",1.2)
        if sc=="Unipolar NRZ" or sc=="Unipolar RZ": marks=((-amp,"+"),(0,"0"))
        elif sc in("NRZ-I","Polar NRZ-L","Manchester","Diff. Manchester"): marks=((-amp,"+"),(amp,"−"))
        else: marks=((-amp,"+"),(0,"0"),(amp,"−"))
        for dy,m in marks: d.text(x0-12,y+dy,m,11,600,GREY)
        S=_segs(sc,bits,st); p=""
        for j,(a,b,l) in enumerate(S):
            xa,xb,yy=x0+a*bw,x0+b*bw,y-l*amp
            p+=(f"M{f(xa)} {f(yy)}" if j==0 else f"L{f(xa)} {f(yy)}")+f"L{f(xb)} {f(yy)}"
        d.path(p,C.A,2.6)
    return d.out(cap)

# ------------------------------------------------------------------ CRC division
def crc_steps(data,gen,append=True):
    r=len(gen)-1; bits=data+("0"*r if append else ""); n=len(bits); k=len(gen)
    rows=[]; cur=bits[:k]; q=""
    for i in range(n-k+1):
        lead=cur[0]; q+=lead; sub=gen if lead=="1" else "0"*k
        res="".join(str(int(a)^int(b)) for a,b in zip(cur,sub))
        rows.append((i,cur,sub,res[1:]))
        nxt=bits[i+k] if i+k<n else ""
        cur=res[1:]+nxt
    return bits,q,rows,cur
def crc_rem(data,gen,append=True): return crc_steps(data,gen,append)[3]
def crc_svg(data,gen,append=True,title=None,cw=13,lh=16,notes=False,name="crc",w=None,skip0=True):
    bits,q,rows,rem=crc_steps(data,gen,append); k=len(gen); n=len(bits)
    left=k*cw+20; W=w or max(left+n*cw+(230 if notes else 14),(tw(title,12.5,700)+8) if title else 150)
    y0=(24 if title else 4)
    H=y0+lh*2+sum(2*lh+7 for _ in rows)+5
    d=D(W,H,f"{name}{data}/{gen}{append}")
    if title: d.text(2,9,title,12.5,700,C.A,"start")
    def put(col,y,s,fill=INK,wt=400):
        for i,ch in enumerate(s): d.text(left+(col+i)*cw+cw/2,y,ch,13.5,wt,fill,mono=True)
    y=y0+lh/2; put(k-1,y,q,GREY,400)
    y+=lh; d.line(left-3,y-lh/2+1,left+n*cw+2,y-lh/2+1,INK,1.4)
    d.path(f"M{f(left-3)} {f(y-lh/2+1)}Q{f(left+3)} {f(y)} {f(left-5)} {f(y+lh/2-1)}",INK,1.4)
    for i,ch in enumerate(gen): d.text(6+i*cw+cw/2,y,ch,13.5,700,C.A,mono=True)
    base=len(data) if append else n-(k-1)
    put(0,y,bits[:base],INK,700); put(base,y,bits[base:],WARN,700)
    for idx,(i,cur,sub,res) in enumerate(rows):
        y+=lh
        zero=sub[0]=="0"
        put(i,y,sub,GREY if zero else C.A,400)
        d.line(left+i*cw,y+lh/2+1,left+(i+k)*cw,y+lh/2+1,LINE if zero else INK,1.1)
        y+=lh+4
        nx=rows[idx+1][1] if idx+1<len(rows) else rem
        last=idx+1==len(rows)
        if last:
            d.rect(left+(i+1)*cw-3,y-lh/2-1,(k-1)*cw+6,lh+3,WARNT,WARN,4,1.4); put(i+1,y,rem,WARN,700)
            d.text(left+(i+k)*cw+9,y,"remainder",11.5,600,WARN,"start") if left+(i+k)*cw+9+60<W else None
        else: put(i+1,y,nx)
        y+=3
    return d.out()

# ------------------------------------------------------------------ plots
class Plot:
    def __init__(s,w,h,xr,yr,name="plot",l=46,r=14,t=12,b=34):
        s.d=D(w,h,name); s.xr,s.yr=xr,yr; s.l,s.r,s.t,s.b=l,r,t,b; s.w,s.h=w,h
    def X(s,v): return s.l+(v-s.xr[0])/(s.xr[1]-s.xr[0])*(s.w-s.l-s.r)
    def Y(s,v): return s.h-s.b-(v-s.yr[0])/(s.yr[1]-s.yr[0])*(s.h-s.t-s.b)
    def axes(s,xl,yl,xt=(),yt=(),grid=True):
        d=s.d
        for v in yt:
            if grid: d.line(s.l,s.Y(v),s.w-s.r,s.Y(v),"#E8ECF1",1)
            d.text(s.l-8,s.Y(v),str(v),11.5,500,GREY,"end")
        for v in xt: d.text(s.X(v),s.h-s.b+13,str(v),11.5,500,GREY)
        d.arrow(s.l,s.h-s.b,s.w-s.r+6,s.h-s.b,INK,1.5,size=7); d.arrow(s.l,s.h-s.b,s.l,s.t-8,INK,1.5,size=7)
        d.text((s.l+s.w-s.r)/2,s.h-7,xl,12,600); d.text(11,(s.t+s.h-s.b)/2,yl,12,600,rot=-90)
        return s
    def pl(s,pts,color=None,sw=2.6,dash=None):
        s.d.path("M"+"L".join(f"{f(s.X(a))} {f(s.Y(b))}" for a,b in pts),color or C.A,sw,dash=dash); return s

# ------------------------------------------------------------------ page parts
TOPICS=[]
META=json.load(open(os.path.join(os.path.dirname(__file__),"counts.json")))
def level(n): return ("MUST DO","l1") if n>=10 else (("IMPORTANT","l2") if n>=6 else (("GOOD TO KNOW","l3") if n>=3 else ("QUICK READ","l4")))
def meter(n,cse,w=10,g=3.2):
    d=D(24*(w+g),w+2,"meter")
    for i in range(24):
        x=i*(w+g)+1
        if i<cse: d.rect(x,1,w,w,C.A,None,2)
        elif i<n: d.rect(x,1,w,w,C.M,None,2)
        else: d.rect(x+.5,1.5,w-1,w-1,WHITE,LINE,2,1)
    return f'<svg class="meter" width="{f(d.w)}" height="{f(d.h)}" viewBox="0 0 {f(d.w)} {f(d.h)}">'+"".join(d.o)+"</svg>"
def topic(tid,title,marks,cls=""):
    m=META[tid]; lv,lc=level(m["n"])
    TOPICS.append(dict(id=tid,title=title,marks=marks,n=m["n"],cse=m["cse"],last=m["last"],lv=lv,lc=lc))
    a=f't{tid.replace(".","-")}'
    pl="paper" if m["n"]==1 else "papers"
    return (f'<section class="topic {cls}" id="{a}"><header class="th"><div class="thl"><span class="tn">{tid}</span><span class="lv {lc}">{lv}</span></div>'
            f'<h2>{title}</h2><div class="facts">{meter(m["n"],m["cse"])}<p><b>Asked in {m["n"]} of 24 papers</b> ({m["cse"]} of them CSE) <i>·</i> usually <b>{marks} marks</b> <i>·</i> last seen {m["last"]}</p></div></header>')
def end(): return "</section>"
def idea(body,label="The idea"): return f'<div class="idea"><div class="lb">{label}</div>{body}</div>'
def q(title,n,marks,ask):
    t="1 paper" if n==1 else f"{n} papers"
    return f'<div class="q"><div class="qh"><h3>{title}</h3><span class="qn">asked in {t} · {marks} marks</span></div><p class="ask">“{ask}”</p></div>'
def ans(body,label="Write this in the exam"): return f'<div class="ans"><div class="lb">{label}</div>{body}</div>'
def mem(body,label="Remember it"): return f'<div class="mem"><div class="lb">{label}</div>{body}</div>'
def trap(body,label="Don’t lose marks here"): return f'<div class="trap"><div class="lb">{label}</div>{body}</div>'
def sub(t): return f'<div class="sub">{t}</div>'
def num(title,n,marks,ask):
    t=("worked example" if n==0 else ("asked in 1 paper" if n==1 else f"asked in {n} papers"))+(f" · {marks} marks" if marks else "")
    return f'<div class="q nq"><div class="qh"><h3><span class="nt">Numerical</span>{title}</h3><span class="qn">{t}</span></div><p class="ask">“{ask}”</p></div>'
def fm(*lines,where=None):
    return '<div class="bw"><div class="fm">'+"".join(f"<div>{l}</div>" for l in lines)+(f'<p class="wh">{where}</p>' if where else "")+"</div></div>"
def work(*lines): return '<div class="bw"><div class="work">'+"".join(f'<div>{l}</div>' if l else '<div class="gap"></div>' for l in lines)+"</div></div>"
def res(t): return f'<div class="bw"><p class="res"><span>Answer</span>{t}</p></div>'
def tbl(head,rows,cls="",widths=None):
    cg="<colgroup>"+"".join(f'<col style="width:{w}%">' for w in widths)+"</colgroup>" if widths else ""
    h="<thead><tr>"+"".join(f"<th>{x}</th>" for x in head)+"</tr></thead>" if head else ""
    return f'<div class="bw tw{" kp" if len(rows)<=(7 if "tight" in cls else 5) else ""}"><table class="{cls}">{cg}{h}<tbody>'+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in rows)+"</tbody></table></div>"
def ol(*x,cls=""): return f'<ol class="{cls}">'+"".join(f"<li>{i}</li>" for i in x)+"</ol>"
def ul(*x,cls=""): return f'<ul class="{cls}">'+"".join(f"<li>{i}</li>" for i in x)+"</ul>"
def p(t,cls=""):
    if re.sub(r"<[^>]+>","",t).strip().endswith(":") or re.fullmatch(r"<b>[^<]*</b>",t.strip()): cls=(cls+" li").strip()      # stays with what it introduces
    return f'<p class="{cls}">{t}</p>'
def cols(*c,cls=""): return f'<div class="cols {cls}">'+"".join(f"<div>{x}</div>" for x in c)+"</div>"
def code(t): return f'<div class="bw"><pre class="code">{t}</pre></div>'
def keep(*x): return '<div class="keep">'+"".join(x)+"</div>"

def opener(u,title,lead,safe,hit,tot,extra=""):
    ts=[t for t in TOPICS if t["id"].startswith(f"{u}.")]
    A=sorted([t for t in ts if t["id"] in safe],key=lambda t:-t["n"]); B=sorted([t for t in ts if t["id"] not in safe],key=lambda t:-t["n"])
    def rows(L): return "".join(f'<tr><td class="bx">☐</td><td><a href="#t{t["id"].replace(".","-")}"><b>{t["id"]}</b>&ensp;{t["title"]}</a></td><td><span class="lv {t["lc"]}">{t["lv"]}</span></td><td class="ct">{t["n"]} paper{"s" if t["n"]>1 else ""}</td><td class="pg">[[p:t{t["id"].replace(".","-")}]]</td></tr>' for t in L)
    return (f'<section class="uo" id="unit{u}"><div class="un">UNIT {u}</div><h1>{title}</h1><div class="lead">{lead}</div>{extra}'
            f'<div class="sub big">Study these {len(A)} first</div><p>In past end-sem papers, knowing only these {len(A)} topics would have let you write one complete 20-mark question in <b>{hit} of the {tot}</b> choices.</p>'
            f'<table class="plan plain"><tbody>{rows(A)}</tbody></table><div class="sub big">Then these</div><table class="plan plain"><tbody>{rows(B)}</tbody></table></section>')
def quick(title,rows,intro=""): 
    return f'<section class="topic quick"><header class="th"><h2>{title}</h2></header>{intro}'+tbl(["Question","Answer"],rows,"qa",[56,44])+"</section>"
def onepage(title,body): return f'<section class="topic quick"><header class="th"><h2>{title}</h2></header>{body}</section>'
def prep(title,body,aid): return f'<section class="topic prep" id="{aid}"><header class="th"><div class="thl"><span class="tn">Before you start</span></div><h2>{title}</h2></header>{body}</section>'
class Mini:
    """small sequence diagram drawn on a shared canvas"""
    def __init__(s,d,x0,title,l,r,h,lx=95,rx=215,top=26,names=("Sender","Receiver")):
        s.d,s.l,s.r=d,x0+lx,x0+rx; m=(s.l+s.r)/2
        if title: d.text(m,9,title,13.5,700)
        for x,t in((s.l,names[0]),(s.r,names[1])): d.tag(x,top+10,t,C.A,WHITE,11)
        d.line(s.l,top+22,s.l,h,C.M,2); d.line(s.r,top+22,s.r,h,C.M,2)
    def lt(s,y,t,c=INK,w=400): s.d.lines(s.l-9,y,t,11.5,w,c,"end",1.25); return s
    def rt(s,y,t,c=INK,w=400): s.d.lines(s.r+9,y,t,11.5,w,c,"start",1.25); return s
    def go(s,y,l="",r="",sl=14,lost=False,lab="",c=None,rc=INK,k=.5):
        c=c or C.A
        if lost: xe=s.l+(s.r-s.l)*.52; s.d.arrow(s.l+2,y,xe,y+sl*.52,BAD,1.7,size=7); s.d.cross(xe+11,y+sl*.52+2,5)
        else: s.d.arrow(s.l+2,y,s.r-2,y+sl,c,1.7,size=7)
        if lab: s.d.text(s.l+(s.r-s.l)*k,y+sl*k-7.5-tw(lab,11,600)/2*sl/(s.r-s.l),lab,11,600,BAD if lost else c)
        if l: s.lt(y,l)
        if r: s.rt(y+sl,r,rc)
        return s
    def back(s,y,l="",r="",sl=14,lost=False,lab="",c=GOOD,rc=INK,k=.5,dash="5 4"):
        if lost: xe=s.r-(s.r-s.l)*.52; s.d.arrow(s.r-2,y,xe,y+sl*.52,BAD,1.7,dash,size=7); s.d.cross(xe-11,y+sl*.52+2,5)
        else: s.d.arrow(s.r-2,y,s.l+2,y+sl,c,1.7,dash,size=7)
        if lab: s.d.text(s.r-(s.r-s.l)*k,y+sl*k-7.5-tw(lab,11,600)/2*sl/(s.r-s.l),lab,11,600,BAD if lost else c)
        if r: s.rt(y,r,rc)
        if l: s.lt(y+sl,l)
        return s
    def timer(s,y1,y2,t="timeout",dx=-5):
        x=s.l+dx; s.d.line(x,y1,x,y2,WARN,2.6); s.d.line(x-4,y1,x+4,y1,WARN,2); s.d.line(x-4,y2,x+4,y2,WARN,2)
        if t:
            if y2-y1>tw(t,11,700)+8: s.d.text(x-11,(y1+y2)/2,t,11,700,WARN,rot=-90)
            else: s.d.lines(x-7,(y1+y2)/2,t,11,700,WARN,"end")
        return s

# ------------------------------------------------------------------ shortest paths, solved in code
INF=float("inf")
def adj(edges,directed=False):
    G={}
    for e in edges:
        a,b,c=e[:3]; G.setdefault(a,{})[b]=c; G.setdefault(b,{})
        if not directed: G[b][a]=c
    return G
def dijkstra(edges,src,directed=False):
    """rows: (picked node, tree so far, {node:(dist,via)})"""
    G=adj(edges,directed); N=sorted(G); D={n:(INF,"") for n in N}; D[src]=(0,"")
    for y,c in G[src].items(): D[y]=(c,src)
    T=[src]; rows=[(src,list(T),dict(D))]
    while len(T)<len(N):
        w=min((n for n in N if n not in T),key=lambda n:(D[n][0],n)); T.append(w)
        for x,c in G[w].items():
            if x not in T and D[w][0]+c<D[x][0]: D[x]=(D[w][0]+c,w)
        rows.append((w,list(T),dict(D)))
    return rows
def spath(D,src,n):
    o=[n]
    while o[0]!=src: o.insert(0,D[o[0]][1])
    return o
def dtree(D,src): return [(v,n) for n,(c,v) in D.items() if n!=src and v]
def dij_tbl(edges,src,directed=False,steps=True):
    R=dijkstra(edges,src,directed); N=[n for n in sorted(R[0][2]) if n!=src]; o=""
    prev=None
    for i,(w,T,D) in enumerate(R):
        t="".join(f"{'' if k==0 else ', '}{'<b>'+x+'</b>' if x==w else x}" for k,x in enumerate(T)); r=f"<td>{i}</td><td class='tr'>{t}</td>"
        nxt=R[i+1][0] if i+1<len(R) else None
        for n in N:
            c,v=D[n]; s="∞" if c==INF else f"{c}, {v}"
            k="done" if n in T else ("pick" if n==nxt else ("chg" if prev and prev[n]!=D[n] else ""))
            r+=f"<td class='{k}'>{s}</td>"
        o+=f"<tr>{r}</tr>"; prev=D
    return f'<div class="bw"><table class="dj"><thead><tr><th>Step</th><th>Tree so far</th>'+"".join(f"<th>D({n})</th>" for n in N)+f"</tr></thead><tbody>{o}</tbody></table></div>"
def path_tbl(edges,src,directed=False):
    D=dijkstra(edges,src,directed)[-1][2]
    return tbl(["To","Cost","Path","Next hop"],[[n,f"<b>{D[n][0]}</b>"," → ".join(spath(D,src,n)),spath(D,src,n)[1]] for n in sorted(D) if n!=src],"tight",[16,18,42,24])
def gmini(d,x0,y0,k,pos,edges,T,TE,new,title,r=10.5):
    P={n:(x0+x*k,y0+y*k) for n,(x,y) in pos.items()}; S=set(frozenset(e) for e in TE)
    for e in edges:
        a,b,c=e[:3]; (x1,y1),(x2,y2)=P[a],P[b]; on=frozenset((a,b)) in S
        d.line(x1,y1,x2,y2,C.A if on else "#CBD2DC",3 if on else 1.3)
        mx,my=(x1+x2)/2,(y1+y2)/2; d.circle(mx,my,7,WHITE); d.text(mx,my,str(c),10.5,700 if on else 500,INK if on else GREY)
    for n,(x,y) in P.items():
        f_=WARN if n==new else (C.A if n in T else WHITE); d.circle(x,y,r,f_,WARN if n==new else (C.A if n in T else "#AEB8C6"),1.6); d.text(x,y,n,11.5,700,WHITE if n in T or n==new else GREY)
    d.text(x0+4,y0-16,title,12,700,INK,"start")
