from kit import *
from u4 import d_nav
import random
W=642
lg=lambda x:math.log2(x); db=lambda x:10*math.log10(x); un=lambda d:10**(d/10)
# ============================================================ numbers, computed and compared with the hand-worked answers
near=lambda a,b,t=0.002: abs(a-b)<=t*abs(b)
assert near(3000*lg(3163),34881) and near(3400*lg(1+un(25)),28252) and near(2**(3600/3400)-1,1.083) and near(20e3*lg(10001),265.8e3) and near(200e3*lg(1+un(4)),362.4e3) and near(1e6*lg(101),6.658e6) and near(4e6*lg(1001),39.87e6) and near(2e6*lg(1+un(36)),23.92e6)
assert near(db(400),26.02) and near(db(2**25-1),75.3) and near(4000*lg(1+(10/.005)**2),87726) and near(2**1.5-1,1.828) and near(db(2**1.5-1),2.62) and near(2**(265/40),98.7) and near(2*un(-1.5),1.416) and near(db(63),17.99)
assert 100*24*80*8/60==25600 and near(2e8/25600,7812.5) and near(2500/2e8+10e-6,22.5e-6) and near(12e6/2.4e8,.05) and near(2500*8/1e9,2e-5) and 5e6*8/1e6==40 and near(16e6/56e3,285.7) and near(1+.01+10*3e-6,1.01003)
SMP=[7.5,19.7,11.0,-5.5,-11.3,-6.0]; CODE=[int((v+20)//5) for v in SMP]; QN=[c-4+.5 for c in CODE]; ER=[round(q-v/5,2) for q,v in zip(QN,SMP)]
assert CODE==[5,7,6,2,1,2] and ER==[0,-.44,.3,-.4,-.24,-.3] and near(6.02*10+1.76,61.96)
rev=lambda h:" ".join(f"{int(x,16):08b}"[::-1] for x in h.split(":"))
assert rev("47:20:1B:2E:08:EE")=="11100010 00000100 11011000 01110100 00010000 01110111"

# ============================================================ drawing helpers
def wave(d,fn,x0,x1,yc,amp,col=None,sw=2.4,n=None,dash=None):
    n=n or int((x1-x0)/1.6); d.path("M"+"L".join(f"{x0+(x1-x0)*i/n:.1f} {yc-amp*fn(i/n):.1f}" for i in range(n+1)),col or C.A,sw,"none",dash); return d
S=lambda k,ph=0:(lambda t:math.sin(2*math.pi*k*t+ph))
def ell(d,cx,cy,rx,ry,fill,st,dash=None): d.o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" fill-opacity="0.55" stroke="{st}" stroke-width="1.6"'+(f' stroke-dasharray="{dash}"' if dash else "")+"/>")
def st_(d,x,y,t,on=False,r=16): d.circle(x,y,r,C.A if on else WHITE,C.A,2); d.text(x,y,t,13.5,700,WHITE if on else INK)
def ap(d,x,y,t="AP"): d.box(x-20,y-14,40,28,t,WARN,None,12.5,700,WHITE,r=6)

# ============================================================ diagrams
def d_eth():
    d=D(W,136,"ethernet frame"); F=[("Preamble",82,"7",SOFT),("SFD",48,"1",SOFT),("Destination\naddress",94,"6",C.T),("Source\naddress",94,"6",C.T),("Type",54,"2",C.T),("Data and padding",186,"46 to 1500",WHITE),("CRC",84,"4",WARNT)]
    x=0; d.text(0,9,"Size in bytes",11.5,500,GREY,"start")
    for t,w_,b,f_ in F: d.rect(x+.8,38,w_-1.6,50,f_,C.A,3,1.4); d.lines(x+w_/2,63,t,12.5,600,lh=1.2); d.text(x+w_/2,28,b,13,700,C.A); x+=w_
    d.path("M2 98L2 105L128 105L128 98",GREY,1.6); d.text(65,121,"added by physical layer",11.5,500,GREY); d.path("M132 98L132 105L640 105L640 98",C.A,1.8); d.text(386,121,"the frame itself: 64 to 1518 bytes",12.5,700,C.A); return d.out("Ethernet frame")
def d_lsb():
    d=D(W,96,"lsb"); d.text(0,34,"First byte 47 =",13.5,700,a="start")
    for i,c in enumerate("01000111"): d.box(116+i*38,17,34,34,c,WARN if i==7 else C.T,WARN if i==7 else C.A,15,700,WHITE if i==7 else INK)
    d.arrow(116+7*38+17,76,116+7*38+17,54,WARN,2); d.text(116+7*38+17,87,"look only at this last bit",12.5,700,WARN); d.lines(436,34,"0 = unicast (one receiver)\n1 = multicast (a group)",13,600,INK,"start"); return d.out()
def d_keep():
    d=D(W,132,"who keeps")
    for k,(t,s_,on) in enumerate((("Unicast","only C keeps it","C"),("Multicast","the group keeps it","BC"),("Broadcast","everyone keeps it","BCD"))):
        x0=k*218; d.text(x0+103,10,t,13.5,700); d.line(x0+4,88,x0+202,88,INK,4)
        for i,n in enumerate("ABCD"): x=x0+28+i*50; d.line(x,88,x,64,INK,1.6); d.box(x-19,32,38,32,n,C.A if n=="A" else (GOOD if n in on else WHITE),C.A if n=="A" else (GOOD if n in on else LINE),13.5,700,WHITE if n=="A" or n in on else GREY)
        d.text(x0+103,110,s_,12,600,GOOD)
    return d.out("A sends. The signal reaches everyone in all three cases. What differs is who keeps the frame.")
def d_impl():
    d=D(W,190,"standard ethernet"); 
    for k,(t,s_,m) in enumerate((("10Base5","thick coaxial","500 m"),("10Base2","thin coaxial","185 m"),("10Base-T","twisted pair (UTP)","100 m"),("10Base-F","optical fibre","2000 m"))):
        x0=k*162; c=x0+76; d.text(c,10,t,14,700); d.text(c,28,s_,11.5,500,GREY)
        if k==0:
            d.line(x0+4,140,x0+148,140,INK,8); d.box(c-26,126,52,28,"Tap",WARN,None,11.5,700,WHITE,r=4); d.line(c,126,c,86,C.A,2.4); d.box(c-32,50,64,36,"Station",C.T,C.A,12)
        elif k==1:
            d.line(x0+4,120,x0+148,120,INK,3.4)
            for q_ in (-44,44): d.line(c+q_,120,c+q_,90,C.A,2.4); d.box(c+q_-31,54,62,36,"Station",C.T,C.A,11.5); d.circle(c+q_,120,5,WARN)
        else:
            col=C.A if k==2 else GOOD
            for q_ in (-48,0,48): d.line(c-2,126,c+q_-3,88,col,1.7); d.line(c+3,126,c+q_+3,88,col,1.7); d.box(c+q_-22,56,44,32,"PC",C.T,C.A,12)
            d.box(c-34,126,68,30,"Hub",C.A,None,13,700,WHITE)
        d.text(c,177,f"up to {m}",12.5,700,WARN)
        if k: d.line(x0-8,4,x0-8,184,"#E6EAF0",1.2)
    return d.out("Four standard Ethernet implementations. All run at 10 Mbps and use Manchester encoding.")
def d_bss():
    d=D(W,206,"bss ess")
    d.text(84,10,"Ad hoc BSS",13.5,700); ell(d,84,104,80,70,C.T,C.A,"6 4")
    for x,y in((52,80),(116,80),(52,130),(116,130)): st_(d,x,y,"",True,9)
    d.text(84,192,"no access point",12,500,GREY); d.text(402,10,"Extended service set (ESS)",13.5,700)
    for cx,n in((278,1),(526,2)):
        ell(d,cx,124,102,60,C.T,C.A,"6 4"); ap(d,cx,98,f"AP{n}")
        for q_ in(-58,-20,20,58): st_(d,cx+q_,142,"",True,8); d.line(cx+q_*.35,113,cx+q_,133,C.M,1.4)
        d.line(cx,84,cx,46,INK,2)
        d.text(cx,197,f"BSS {n} (infrastructure)",12,500,GREY)
    d.line(200,46,604,46,INK,5); d.text(402,33,"distribution system, such as Ethernet",12,600); d.line(176,6,176,200,"#E6EAF0",1.2); return d.out("The building blocks of Wi-Fi. A BSS is one group. An ESS is two or more BSSs joined together.")
def d_mac():
    d=D(W,196,"802.11 mac"); d.box(120,2,400,32,"LLC sublayer (IEEE 802.1)",SOFT,GREY,12.5)
    d.box(120,78,282,36,"PCF: point coordination function",C.A,None,13.5,700,WHITE,r=4); d.box(120,115,400,36,"DCF: distributed coordination function (CSMA/CA)",C.T,C.A,13.5,700,r=4); d.box(120,160,400,32,"Physical layer (radio)",SOFT,GREY,12.5)
    d.arrow(206,76,206,37,C.A,2); d.text(214,57,"contention-free service",12,600,C.A,"start"); d.arrow(462,113,462,37,WARN,2); d.lines(470,66,"contention\nservice",12,600,WARN,"start")
    d.path("M108 78L100 78L100 151L108 151",GREY,1.6); d.lines(52,115,"MAC\nsublayer",13,700); return d.out("The two MAC sublayers of IEEE 802.11")
def d_pcf():
    d=D(W,186,"pcf"); d.text(321,10,"one repetition interval",13,700); d.arrow(236,10,2,10,INK,1.4,size=7); d.arrow(406,10,640,10,INK,1.4,size=7)
    d.box(1,26,430,34,"Contention-free period: PCF",C.A,None,13.5,700,WHITE,r=4); d.box(433,26,208,34,"Contention period: DCF",C.T,C.A,13.5,700,r=4)
    x=1
    for t,w_,f_,s_ in(("PIFS",44,SOFT,GREY),("Beacon",62,WARNT,WARN),("Poll A",60,C.T,C.A),("A: ACK\n+ data",66,GOODT,GOOD),("Poll B",60,C.T,C.A),("B: ACK\n+ data",66,GOODT,GOOD),("CF end",60,WARNT,WARN)): d.box(x,82,w_,40,t,f_,s_,11.5,600,r=3); x+=w_+2
    d.box(433,82,208,40,"everyone competes with CSMA/CA",WHITE,C.A,11.5,600,r=3); d.text(216,140,"the AP calls the stations one by one",12,600,C.A); d.text(537,140,"the AP does not control",12,500,GREY)
    d.box(108,152,321,28,"all other stations: NAV, stay silent",SOFT,GREY,12,600,r=4,dash="5 4"); return d.out("Example of a repetition interval")
def d_ifs():
    d=D(W,92,"ifs"); 
    for i,(t,w_,s_) in enumerate((("SIFS",70,"shortest: CTS, data after CTS, ACK"),("PIFS",120,"middle: the AP starts PCF"),("DIFS",176,"longest: ordinary stations (DCF)"))): y=16+i*30; d.box(2,y-11,w_,22,t,[GOOD,C.A,WARN][i],None,12,700,WHITE,r=4); d.text(196,y,s_,12.5,500,a="start")
    return d.out("A shorter wait means higher priority")
def d_wfr(): return frame([("FC","2",.8,"d"),("D","2",.6,"h"),("Address 1","6",1.35,"h"),("Address 2","6",1.35,"h"),("Address 3","6",1.35,"h"),("SC","2",.65,"h"),("Address 4","6",1.35,"h"),("Frame body","0 to 2312",1.8,""),("FCS","4",.8,"d")],"802.11 frame, sizes in bytes. FC = frame control, D = duration (used for NAV), SC = sequence control",name="wifi frame",h=42)
def d_cases():
    d=D(W,274,"four cases")
    def pan(k,n,t,dr):
        x0,y0=(k%2)*326,(k//2)*140; d.rect(x0+1,y0+1,314,128,WHITE,LINE,10,1.4); d.text(x0+14,y0+18,f"Case {n}: {t}",13,700,a="start"); dr(x0,y0)
    def c1(x,y): st_(d,x+80,y+74,"A",True); st_(d,x+236,y+74,"B"); d.arrow(x+98,y+74,x+218,y+74,sw=2.4); d.text(x+158,y+112,"To DS = 0, From DS = 0",12,600,WARN)
    def c2(x,y): ap(d,x+80,y+74); st_(d,x+236,y+74,"B"); d.arrow(x+102,y+74,x+218,y+74,sw=2.4); d.line(x+80,y+46,x+80,y+60,INK,2); d.line(x+30,y+46,x+130,y+46,INK,4); d.text(x+158,y+112,"To DS = 0, From DS = 1",12,600,WARN)
    def c3(x,y): st_(d,x+80,y+74,"A",True); ap(d,x+236,y+74); d.arrow(x+98,y+74,x+214,y+74,sw=2.4); d.line(x+236,y+46,x+236,y+60,INK,2); d.line(x+186,y+46,x+286,y+46,INK,4); d.text(x+158,y+112,"To DS = 1, From DS = 0",12,600,WARN)
    def c4(x,y): ap(d,x+100,y+74,"AP1"); ap(d,x+216,y+74,"AP2"); d.arrow(x+122,y+74,x+194,y+74,sw=2.4); st_(d,x+38,y+74,"A",False,13); st_(d,x+278,y+74,"B",False,13); d.line(x+52,y+74,x+79,y+74,C.M,1.6,"3 3"); d.line(x+237,y+74,x+264,y+74,C.M,1.6,"3 3"); d.text(x+158,y+112,"To DS = 1, From DS = 1",12,600,WARN)
    pan(0,1,"station to station",c1); pan(1,2,"AP to station",c2); pan(2,3,"station to AP",c3); pan(3,4,"AP to AP, by radio",c4); return d.out("DS = distribution system. The thick line is a wired DS.")
def d_two():
    d=D(W,136,"two bss"); 
    for cx,t in((130,"BSS1"),(512,"BSS2")): ell(d,cx,62,122,50,C.T,C.A,"6 4"); d.text(cx,127,t,13,700)
    st_(d,56,62,"A",True); ap(d,200,62,"AP1"); ap(d,442,62,"AP2"); st_(d,586,62,"C",True)
    for a,b,n in((74,178,1),(222,420,2),(464,568,3)): d.arrow(a,62,b,62,sw=2.6); d.circle((a+b)/2,43,11,WARN); d.text((a+b)/2,43,str(n),12.5,700,WHITE)
    d.text(321,80,"distribution system",12,500,GREY); return d.out("Three transmissions from A to C")
def d_hidden():
    d=D(W,190,"hidden station"); ell(d,236,94,170,72,C.T,C.A); ell(d,406,94,170,72,WARNT,WARN); st_(d,150,96,"B",True); st_(d,321,96,"A"); st_(d,492,96,"C",True)
    d.arrow(169,96,302,96,C.A,2.6); d.arrow(473,96,340,96,WARN,2.6); d.text(321,62,"collision here",12.5,700,BAD); d.cross(321,130,7); d.text(110,12,"range of B",12.5,700,C.A); d.text(532,12,"range of C",12.5,700,WARN); d.text(321,180,"B and C cannot hear each other. Only A hears both.",12.5,500,GREY); return d.out("The hidden station problem")
def d_hsol():
    d=D(W,214,"hidden solution"); X=[(110,"B"),(321,"A"),(532,"C")]
    for x,t in X: d.tag(x,13,t,C.A,WHITE,13,700,14); d.line(x,26,x,208,C.M,2)
    d.arrow(112,46,319,56,C.A,2); d.text(215,40,"RTS",12.5,700,C.A); d.arrow(319,78,112,88,GOOD,2); d.text(215,72,"CTS",12.5,700,GOOD); d.arrow(323,78,530,88,GOOD,2); d.text(427,72,"CTS, C hears this one",12.5,700,GOOD)
    d.arrow(112,112,319,124,C.A,2); d.text(215,106,"Data",12.5,700,C.A); d.arrow(319,160,112,170,GOOD,2); d.text(215,154,"ACK",12.5,700,GOOD); d.rect(474,96,116,82,SOFT,GREY,6,1.4,"5 4"); d.lines(532,137,"C sets NAV\nand waits",13,700); d.text(532,196,"now C may try",12,600,GOOD,halo=True); return d.out("RTS and CTS solve the hidden station problem")
def d_exposed():
    d=D(W,190,"exposed station"); ell(d,238,94,158,72,C.T,C.A); ell(d,377,94,174,72,WARNT,WARN); st_(d,106,96,"B"); st_(d,238,96,"A",True); st_(d,372,96,"C",True); st_(d,530,96,"D")
    d.arrow(219,96,125,96,C.A,2.6); d.text(172,80,"sending",12,600,C.A); d.line(391,96,506,96,GREY,2.2,"6 5"); d.cross(450,96,7); d.text(462,72,"could send, but waits",12,700,BAD); d.text(120,12,"range of A",12.5,700,C.A); d.text(526,12,"range of C",12.5,700,WARN); d.text(321,180,"C hears A, so it stays silent. But C to D would not disturb A to B at all.",12.5,500,GREY); return d.out("The exposed station problem")
def d_sig():
    d=D(W,136,"signals"); 
    for k,t in enumerate(("Analog","Digital, 2 levels","Digital, 4 levels")):
        x0=k*218; d.text(x0+103,9,t,13.5,700); d.arrow(x0+8,118,x0+8,24,GREY,1.2,size=6); d.arrow(x0+8,72,x0+204,72,GREY,1.2,size=6)
        if k==0: wave(d,S(2),x0+8,x0+194,72,36)
        else:
            L=[1,-1,1,1,-1,1] if k==1 else [1,.33,-.33,1,-1,.33]; w_=31; p_=""
            for i,v in enumerate(L): p_+=("M" if i==0 else "L")+f"{x0+8+i*w_} {72-v*34}L{x0+8+(i+1)*w_} {72-v*34}"
            d.path(p_,C.A,2.6)
            for i,v in enumerate(L): d.text(x0+8+(i+.5)*w_,128,("1" if v>0 else "0") if k==1 else {1:"11",.33:"10",-.33:"01",-1:"00"}[v],12,700,C.A)
    return d.out("More levels carry more bits in each step: 2 levels carry 1 bit, 4 levels carry 2 bits")
def d_att():
    d=D(W,118,"attenuation"); wave(d,S(3),4,150,58,34); d.line(156,58,206,58,LINE,1.6); wave(d,S(3),212,358,58,13); d.poly([(362,58),(394,58)],GREY,1.6); d.o.append(f'<polygon points="398,30 398,86 446,58" fill="{WARN}"/>'); d.line(446,58,480,58,GREY,1.6); wave(d,S(3),486,634,58,34)
    for x,t in((77,"1  sent: strong"),(285,"2  after the cable: weak"),(420,"amplifier"),(560,"3  strong again")): d.text(x,109,t,12.5,600)
    return d.out("Attenuation: the signal loses energy on the way")
def d_dist():
    d=D(W,176,"distortion"); 
    for x0,ph,t in((0,0,"Sent: parts start together"),(336,1.9,"Received: parts arrive at different times")):
        d.text(x0+150,9,t,13,700); wave(d,S(2),x0+24,x0+280,36,13,C.M,2); wave(d,lambda t:math.sin(2*math.pi*6*t+ph),x0+24,x0+280,72,9,WARN,2); d.line(x0+18,92,x0+286,92,LINE,1.2); wave(d,lambda t:math.sin(4*math.pi*t)+.62*math.sin(12*math.pi*t+ph),x0+24,x0+280,126,20,C.A,2.8); d.text(x0+12,54,"+",15,700,GREY); d.text(x0+12,126,"=",15,700,GREY)
    d.arrow(292,126,340,126,INK,2); d.text(321,168,"Same two parts, but a different shape in total",12.5,500,GREY); return d.out("Distortion: the signal changes its shape")
def d_noise():
    random.seed(4); N=[random.uniform(-1,1) for _ in range(200)]; ns=lambda t:N[min(int(t*199),199)]
    d=D(W,104,"noise"); wave(d,S(3),4,176,46,30); d.text(200,46,"+",20,700,GREY); wave(d,lambda t:ns(t),224,396,46,13,BAD,1.6,150); d.text(420,46,"=",20,700,GREY); wave(d,lambda t:math.sin(6*math.pi*t)+.42*ns(t),444,634,46,30,C.A,2,150)
    for x,t in((90,"signal"),(310,"noise"),(539,"what arrives")): d.text(x,95,t,12.5,600)
    return d.out("Noise: unwanted signals mix with ours")
def d_road():
    d=D(W,112,"nyquist shannon")
    for x,t,f_,s_,c in((2,"Nyquist","bit rate = 2 × B × log_{2} L","a perfect road, no noise",C.A),(332,"Shannon","capacity = B × log_{2} (1 + SNR)","a real road with noise",WARN)): d.box(x,2,308,106,"",C.T if c==C.A else WARNT,c,r=12); d.text(x+154,26,t,16,700,c); d.text(x+154,56,f_,14.5,700); d.text(x+154,86,s_,12.5,500,GREY)
    return d.out()
def d_lat():
    d=D(W,206,"latency"); d.tag(200,13,"Sender",C.A,WHITE,12.5,700); d.tag(450,13,"Receiver",C.A,WHITE,12.5,700); d.line(200,27,200,200,C.M,2); d.line(450,27,450,200,C.M,2)
    d.path("M200 44L450 88L450 178L200 134Z",C.A,1.8,C.T); d.text(325,111,"message on the way",13,600)
    d.path("M188 44L180 44L180 134L188 134",WARN,2); d.lines(170,89,"transmission time\n= size ÷ bandwidth",12.5,700,WARN,"end"); d.path("M462 44L470 44L470 88L462 88",GOOD,2); d.line(200,44,466,44,GOOD,1.2,"4 4"); d.lines(480,66,"propagation time\n= distance ÷ speed",12.5,700,GOOD,"start")
    d.text(192,160,"last bit leaves",11.5,500,GREY,"end"); d.text(460,186,"last bit arrives",11.5,500,GREY,"start"); d.text(192,33,"first bit leaves",11.5,500,GREY,"end"); return d.out("Time runs downwards. Transmission = pushing the message out. Propagation = travelling the road.")
def d_pipe():
    d=D(W,176,"pipe")
    for y,n,t,h_ in((34,1,"1 bps × 5 s = 5 bits",26),(110,4,"4 bps × 5 s = 20 bits",52)):
        d.text(0,y+h_/2-8,t.split(" = ")[0],13,700,a="start"); d.text(0,y+h_/2+10,"= "+t.split(" = ")[1],13,700,C.A,"start")
        for s_ in range(5):
            for r in range(n): d.rect(150+s_*96,y+r*h_/n,94,h_/n-1.4,C.T,C.A,2,1.1)
            d.text(197+s_*96,y+h_/2-.6,"1 bit" if n==1 else "4 bits",12.5,700,C.A,halo=n>1)
    for s_ in range(5): d.text(197+s_*96,20,f"second {5-s_}",11.5,500,GREY)
    d.text(390,88,"length of the pipe = delay = 5 s",12.5,600); return d.out("After 5 seconds the link is full. The bandwidth-delay product is the number of bits inside it.")
def d_rules():
    R=[("Unipolar NRZ","0 = zero","1 = plus",[0,0],[1,1]),("Polar NRZ-L","0 = plus","1 = minus",[1,1],[-1,-1]),("NRZ-I","0 = no change","1 = change at the start",None,None),("Polar RZ","0 = minus, then zero","1 = plus, then zero",[-1,0],[1,0]),("Manchester","0 = high to low","1 = low to high",[1,-1],[-1,1]),("Diff. Manchester","0 = change at start and middle","1 = change in the middle only",None,None),("AMI (bipolar)","0 = zero","1 = plus, minus, plus, in turn",[0,0],None),("Pseudoternary","0 = plus, minus, plus, in turn","1 = zero",None,[0,0])]
    d=D(W,8+len(R)*41+22,"line code rules"); d.text(150,10,"bit 0",13,700,C.A); d.text(402,10,"bit 1",13,700,C.A)
    def mini(x,y,L,bf=None):
        d.line(x-4,y,x+40,y,"#D8DEE7",1.1); p_=f"M{x} {y-L[0]*11}" if bf is None else f"M{x-12} {y-bf*11}L{x} {y-bf*11}L{x} {y-L[0]*11}"
        for i,v in enumerate(L): p_+=f"L{x+i*36/len(L)} {y-v*11}L{x+(i+1)*36/len(L)} {y-v*11}"
        d.path(p_,C.A,2.6)
    for i,(n,a,b,za,zb) in enumerate(R):
        y=42+i*41; d.text(0,y,n,12.5,700,a="start"); d.line(0,y+20,642,y+20,"#EDF0F4",1)
        if za: mini(132,y,za)
        if zb: mini(384,y,zb)
        if n=="NRZ-I": mini(132,y,[1,1],1); mini(384,y,[-1,-1],1)
        if n[:4]=="Diff": mini(132,y,[-1,1],1); mini(384,y,[1,-1],1)
        if n[:3]=="AMI": mini(384,y,[1,1])
        if n[:3]=="Pse": mini(132,y,[1,1])
        d.text(182,y,a,12,500,GREY,"start"); d.text(434,y,b,12,500,GREY,"start")
    return d.out("The rule for each scheme. For NRZ-I and Diff. Manchester the level before the bit is plus.")
def d_sampl():
    d=D(W,228,"pcm steps"); fn=lambda t:.95*math.sin(2*math.pi*t*.95+.35); lv=[-.875,-.625,-.375,-.125,.125,.375,.625,.875]
    T=[i/7 for i in range(8)]; cap=["1  Sampling","2  Quantizing","3  Encoding"]; sb=["measure at fixed times","round to the nearest level","write each level in binary"]
    for k in range(3):
        x0=k*218; d.text(x0+102,9,cap[k],14,700); d.text(x0+102,27,sb[k],11.5,400,GREY); yc=118; am=68
        d.arrow(x0+6,192,x0+6,42,GREY,1.2,size=6)
        if k<2: d.arrow(x0+6,yc,x0+206,yc,GREY,1.2,size=6)
        if k>=1:
            for l in lv: d.line(x0+6,yc-l*am,x0+200,yc-l*am,"#DDE3EB",1)
        if k<2: wave(d,fn,x0+14,x0+194,yc,am,C.M,1.8,dash="4 3" if k else None)
        for t in T:
            x=(x0+14+180*t) if k<2 else (x0+23+171*t); v=fn(t); q=min(lv,key=lambda l:abs(l-v))
            if k==0: d.line(x,yc,x,yc-v*am,C.A,3); d.circle(x,yc-v*am,3.6,C.A)
            if k==1: d.line(x,yc,x,yc-q*am,C.A,3); d.circle(x,yc-q*am,3.6,WARN)
            if k==2: d.circle(x,yc-q*am,4,WARN); d.text(x,yc-q*am-11 if q>-.8 else yc-q*am-11,f"{lv.index(q):03b}",10.5,700,INK,mono=True)
        if k==2:
            for l in lv: d.text(x0+0,yc-l*am,f"{lv.index(l)}",10,500,GREY,"end")
    d.text(321,213,"Digital data: "+" ".join(f"{lv.index(min(lv,key=lambda l:abs(l-fn(t)))):03b}" for t in T),13,700,C.A); return d.out("The three steps of PCM")
def d_pcmenc():
    d=D(W,150,"pcm encoder"); d.text(0,9,"PCM encoder",13,700,C.A,"start"); wave(d,S(1.5),2,66,44,15); d.text(34,76,"analog",11.5,500,GREY)
    for i,t in enumerate(("Sampling","Quantizing","Encoding")): x=106+i*146; d.arrow(x-32,44,x-3,44); d.box(x,24,112,40,t,C.A,None,13.5,700,WHITE)
    d.arrow(512,44,540,44); d.text(592,44,"11 ... 1100",13,700,mono=True); d.text(592,76,"digital",11.5,500,GREY)
    d.text(0,96,"PCM decoder",13,700,C.A,"start"); d.text(48,126,"11 ... 1100",13,700,mono=True)
    d.arrow(100,126,126,126,GOOD); d.box(130,107,230,38,"Make samples and connect them",GOODT,GOOD,12.5,700); d.arrow(364,126,390,126,GOOD); d.box(394,107,140,38,"Low-pass filter",GOODT,GOOD,12.5,700); d.arrow(538,126,562,126,GOOD); wave(d,S(1.5),570,638,126,15,GOOD); return d.out()
def d_dm():
    d=D(W,196,"delta modulation"); fn=lambda t:math.sin(2*math.pi*t*.62-.35); x0,x1=50,620; n=18; dl=.24; yc=88; am=58; v=fn(0)-.1; st=[]; b=[]
    for i in range(n):
        t=(i+.0)/n; up=fn(t)>v; v+=dl if up else -dl; st.append(v); b.append("1" if up else "0")
    sx=(x1-x0)/n; wave(d,fn,x0,x1,yc,am,C.M,2.4); p_=""
    for i,v in enumerate(st): p_+=("M" if i==0 else "L")+f"{x0+i*sx:.1f} {yc-v*am:.1f}L{x0+(i+1)*sx:.1f} {yc-v*am:.1f}"
    d.path(p_,C.A,2.4)
    for i,c in enumerate(b): d.text(x0+(i+.5)*sx,176,c,13,700,C.A if c=="1" else GREY,mono=True)
    d.text(30,176,"bits",12,600,GREY,"end"); d.text(560,30,"signal",12,600,GREY); d.text(150,34,"staircase",12,700,C.A); return d.out("Delta modulation: 1 = go one step up, 0 = go one step down")
def d_shift():
    d=D(W,320,"ask fsk psk"); bits="10110"; x0=112; bw=104
    for i in range(6): d.line(x0+i*bw,26,x0+i*bw,316,LINE,1.1,"3 4")
    for i,c in enumerate(bits): d.text(x0+(i+.5)*bw,12,c,16,700)
    p_=""
    for i,c in enumerate(bits): v=1 if c=="1" else -1; p_+=("M" if i==0 else "L")+f"{x0+i*bw} {56-v*16}L{x0+(i+1)*bw} {56-v*16}"
    d.path(p_,INK,2.2); d.text(96,56,"Data",13,700,a="end")
    for y,t,s_ in((124,"ASK","height changes"),(200,"FSK","speed changes"),(276,"PSK","start changes")):
        d.text(96,y-8,t,15,700,C.A,"end"); d.text(96,y+11,s_,11.5,400,GREY,"end")
        for i,c in enumerate(bits):
            a,b=x0+i*bw,x0+(i+1)*bw
            if t=="ASK": wave(d,S(4),a,b,y,28 if c=="1" else 0,C.A)
            if t=="FSK": wave(d,S(6 if c=="1" else 3),a,b,y,26,C.A)
            if t=="PSK": wave(d,S(4,0 if c=="1" else math.pi),a,b,y,26,C.A)
    return d.out("The same bits 10110 sent in three ways. In PSK, 0 starts by going down instead of up.")
def d_qam():
    d=D(W,176,"constellation"); 
    for k,(t,P,s_) in enumerate((("ASK (2 heights)",[(0,0),(1,0)],"1 bit per point"),("BPSK (2 phases)",[(-1,0),(1,0)],"1 bit per point"),("QPSK (4 phases)",[(-.7,-.7),(-.7,.7),(.7,-.7),(.7,.7)],"2 bits per point"),("16-QAM (both)",[(a,b) for a in(-1,-.33,.33,1) for b in(-1,-.33,.33,1)],"4 bits per point"))):
        cx=80+k*161; d.text(cx,10,t,13,700); d.line(cx-60,86,cx+60,86,LINE,1.4); d.line(cx,26,cx,146,LINE,1.4)
        for a,b in P: d.circle(cx+a*46,86-b*46,5.5,C.A)
        d.text(cx,164,s_,12,600,GREY)
    return d.out("Constellation diagrams. Each dot is one kind of signal element. More dots mean more bits per element.")
def d_amfm():
    d=D(W,330,"am fm pm"); x0,x1=126,634; m=lambda t:math.sin(2*math.pi*2*t)
    R=[("Message","for example, voice"),("Carrier","a fast, steady wave"),("AM","height follows the message"),("FM","speed follows the message"),("PM","speed follows its change")]
    for i,(t,s_) in enumerate(R):
        y=30+i*66; L={"AM":"height follows\nthe message","FM":"speed follows\nthe message","PM":"speed follows its\nrate of change"}.get(t,s_.replace(", ",",\n")); d.text(112,y-16,t,14.5,700,C.A if i>1 else INK,"end"); d.lines(112,y+10,L,11,400,GREY,"end",1.25); d.line(x0,y,x1,y,"#E6EAF0",1)
        if i==0: wave(d,m,x0,x1,y,22,INK,2.4)
        if i==1: wave(d,S(26),x0,x1,y,18,GREY,1.6,600)
        if i==2: wave(d,lambda q_:(1+.75*m(q_))*math.sin(2*math.pi*26*q_)/1.75,x0,x1,y,27,C.A,1.6,600)
        if i==3: wave(d,lambda q_:math.sin(2*math.pi*26*q_-7*math.cos(4*math.pi*q_)),x0,x1,y,20,C.A,1.6,700)
        if i==4: wave(d,lambda q_:math.sin(2*math.pi*26*q_+7*math.sin(4*math.pi*q_)),x0,x1,y,20,C.A,1.6,700)
    return d.out("One message sent in three ways")
def d_fdm():
    d=D(W,176,"fdm"); CO=[C.A,GOOD,WARN]
    d.o.append(f'<polygon points="118,14 170,34 170,146 118,166" fill="{C.T}" stroke="{C.A}" stroke-width="1.6"/><polygon points="524,14 472,34 472,146 524,166" fill="{C.T}" stroke="{C.A}" stroke-width="1.6"/>'); d.text(144,90,"MUX",13,700); d.text(498,90,"DEMUX",11.5,700)
    d.rect(172,34,298,112,WHITE,C.A,0,1.6)
    for i,c in enumerate(CO):
        y=40+i*36; d.rect(174,y,294,28,[C.T,GOODT,WARNT][i],None,3); wave(d,S(8+i*8),184,458,y+14,9,c,1.8); d.text(46,54+i*36,f"Input {i+1}",12.5,600); d.arrow(78,54+i*36,115,54+i*36,c,2); d.arrow(527,54+i*36,562,54+i*36,c,2); d.text(600,54+i*36,f"Output {i+1}",12.5,600)
    d.text(321,14,"all at the same time, each in its own frequency lane",12.5,600); d.text(321,162,"small gaps between lanes = guard bands",12,500,GREY); return d.out("Frequency-division multiplexing")
def d_wdm():
    d=D(W,136,"wdm"); CO=[("λ_{1}","#C0262D"),("λ_{2}",GOOD),("λ_{3}","#1D4F91")]
    for x in(200,442): d.o.append(f'<polygon points="{x},22 {x-34},112 {x+34},112" fill="{SOFT}" stroke="{GREY}" stroke-width="1.6"/>')
    for i,(t,c) in enumerate(CO): y=36+i*32; d.line(64,y,186+(i-1)*4,70+(i-1)*3,c,2.6); d.line(456-(i-1)*4,70+(i-1)*3,578,y,c,2.6); d.text(46,y,t,14,700,c); d.text(598,y,t,14,700,c); d.line(212,67+(i-1)*4+3,430,67+(i-1)*4+3,c,2.6)
    d.text(321,50,"one optical fibre",12.5,600); d.text(200,127,"prism joins",12,500,GREY); d.text(442,127,"prism splits",12,500,GREY); return d.out("Wavelength-division multiplexing: FDM with colours of light")
def d_tdm():
    d=D(W,176,"tdm"); CO=[(C.T,C.A),(GOODT,GOOD),(WARNT,WARN)]
    def row(y,lab,S_,s2,ws=30):
        d.text(0,y+6,lab,13,700,a="start"); d.text(0,y+24,s2,11.5,400,GREY,"start"); x=196
        for g in S_:
            x1=x
            for t in g:
                if t=="-": d.rect(x,y,ws-1.6,32,WHITE,LINE,2,1.2,"4 3")
                else: k="ABC".index(t[0]); d.rect(x,y,ws*(1.45 if len(t)>2 else 1)-1.6,32,CO[k][0],CO[k][1],2,1.4); d.text(x+ws*(1.45 if len(t)>2 else 1)/2-.8,y+16,t,12.5,700)
                x+=ws*(1.45 if len(t)>2 else 1)
            if len(g)>1 and lab.startswith("Synch"): d.path(f"M{x1+1} {y+37}L{x1+1} {y+42}L{x-3} {y+42}L{x-3} {y+37}",GREY,1.3); d.text((x1+x)/2,y+53,"frame",11,500,GREY)
            x+=8
    row(8,"Synchronous TDM",[["A1","B1","C1"],["A2","-","C2"],["-","-","C3"]],"fixed slot for each input"); row(108,"Statistical TDM",[["A1 a"],["B1 b"],["C1 c"],["A2 a"],["C2 c"],["C3 c"]],"slot only if there is data"); d.text(536,24,"empty slots",12,600,BAD,"start"); d.text(536,40,"are wasted",12,600,BAD,"start"); d.text(330,160,"small letter = address of the input",12,500,GREY); return d.out("Time-division multiplexing: everyone gets the full road, but in turns")
def d_tdmq():
    d=D(W,96,"tdm numerical"); x=6
    for f_ in range(3):
        for t,c in(("Ch 1",0),("Ch 2",1),("Ch 2",1)): d.box(x,8,66,36,t,(C.T,WARNT)[c],(C.A,WARN)[c],12.5,700,r=3); x+=67
        d.path(f"M{x-200} 50L{x-200} 56L{x-3} 56L{x-3} 50",GREY,1.4); d.text(x-101,70,"1 frame = 3 bits = 10 µs",12,600); x+=12
    return d.out("Channel 2 is twice as fast, so it gets two slots in every frame")

# ============================================================ content
def html():
    theme(5); h=""
    # ------------------------------------------------ 5.1
    h+=topic("5.1","Ethernet frame format","5–8")
    h+=idea(p("An Ethernet frame is an <b>envelope</b> for the wire: a “wake up” signal, who it is for, who sent it, what is inside, the content, and a damage check at the end. Learn the drawing with the sizes. It has come 8 times in almost the same words."))
    h+=q("Ethernet frame format",8,"5–8","Explain Ethernet Frame format with a neat diagram.")
    h+=ans(d_eth()+tbl(["Field","Bytes","Use"],[["Preamble","7","56 bits of alternating 1s and 0s. Wakes the receiver and lets it set its clock"],["SFD","1","Start frame delimiter, 10101011. The last two 1s mean “the address comes next”"],["Destination address","6","MAC address of the receiver or receivers"],["Source address","6","MAC address of the sender"],["Type","2","Which protocol is inside: IP, ARP or OSPF"],["Data and padding","46 to 1500","The data. If it is less than 46 bytes, extra 0s are added (padding)"],["CRC","4","Error check over addresses, type and data. A damaged frame is dropped"]],"tight",[25,15,60]))
    h+=fm("Smallest frame = 64 bytes (data 46)","Largest frame = 1518 bytes (data 1500)",where="6 + 6 + 2 + 46 + 4 = 64. Preamble and SFD are not counted, because the physical layer adds them.")
    h+=ul("<b>Why a minimum?</b> So that CSMA/CD can notice a collision before the frame ends (topic 4.12).","<b>Why a maximum?</b> So that one station cannot hold the cable too long.","Ethernet is <b>connectionless</b> and <b>unreliable</b>: no handshake and no ACK.")
    h+=num("How much padding?",3,"4–8","An Ethernet MAC sublayer receives 42 bytes of data from the upper layer. How many bytes of padding must be added to the data?")
    h+=fm("Padding = 46 − data bytes",where="Only if the data is less than 46 bytes. Otherwise 0.")+tbl(["Data","Paper","Padding"],[["42 bytes","Jan 2026 (Cyber)","46 − 42 = <b>4 bytes</b>"],["32 bytes","Aug 2025 and Aug 2024 (Cyber)","46 − 32 = <b>14 bytes</b>"]],"tight",[22,44,34])+end()
    # ------------------------------------------------ 5.2
    h+=topic("5.2","Ethernet addresses: unicast, multicast, broadcast","4–8")
    h+=idea(p("Is a frame meant for one device, a group, or everyone? You can tell from the address in one second: look at the <b>second hex digit</b>. <b>Even</b> means one receiver. <b>Odd</b> means a group. <b>All F</b> means everyone."))
    h+=d_lsb()
    h+=num("Type of the destination address",4,"4–8","Identify the type of the following destination address in standard ethernet: i. 4A:30:10:21:10:1A ii. 47:20:1B:2E:5C:EF iii. FF:FF:FF:FF:FF:FF iv. 5D:20:00:44:6E:FE.")
    h+=tbl(["Address","Second digit in binary","Type"],[["4A:30:10:21:10:1A","A = 101<b>0</b>, even","<b>Unicast</b>"],["47:20:1B:2E:5C:EF","7 = 011<b>1</b>, odd","<b>Multicast</b>"],["FF:FF:FF:FF:FF:FF","all 48 bits are 1","<b>Broadcast</b>"],["5D:20:00:44:6E:FE","D = 110<b>1</b>, odd","<b>Multicast</b>"],["05:01:02:03:04:05 (Aug 2024, Cyber)","5 = 010<b>1</b>, odd","<b>Multicast</b>"]],"tight",[46,30,24])
    h+=sub("How are they different in actual transmission? (Aug 2022)")+d_keep()
    h+=sub("Two more parts that were asked (Aug 2024, Cyber)")
    h+=p("<b>1. Why was a frame with source address 43:7B:6C:ED:10:00 discarded?</b> 3 = 0011 ends in 1, so it is a multicast address. A <b>source address must always be unicast</b>, because one device sends a frame. So the receiver discards it.")
    h+=p("<b>2. How is 47:20:1B:2E:08:EE sent on the line?</b> Byte by byte from left to right, but inside each byte the <b>last bit goes first</b>. So write each byte backwards:")
    h+=tbl(["Hex"]+"47:20:1B:2E:08:EE".split(":"),[["Binary"]+[f"{int(x,16):08b}" for x in "47:20:1B:2E:08:EE".split(":")],["Sent"]+[f"<b>{x}</b>" for x in rev("47:20:1B:2E:08:EE").split()]],"tight n",[10,15,15,15,15,15,15])+end()
    # ------------------------------------------------ 5.3
    h+=topic("5.3","Standard Ethernet implementations","8","snug")
    h+=idea(p("The names look scary but they are only labels. <b>10Base5</b>: 10 = 10 Mbps, Base = digital (baseband) signal, 5 = 500 metres. In <b>10Base-T</b>, T = twisted pair. In <b>10Base-F</b>, F = fibre."))
    h+=q("The four implementations",2,"8","Discuss and differentiate the common physical layer implementation of Standard Ethernet with suitable diagrams.")
    h+=ans(d_impl()+tbl(["Point","10Base5","10Base2","10Base-T","10Base-F"],[["Other name","Thick Ethernet","Thin Ethernet","Twisted-pair","Fibre"],["Medium","Thick coaxial","Thin coaxial","2 pairs of UTP","2 fibres"],["Longest segment","500 m","185 m","100 m","2000 m"],["Shape","Bus","Bus","Star, with a hub","Star, with a hub"],["Transceiver","Outside, on the cable","Inside the network card","Inside card and hub","External"],["Collision happens in","The cable","The cable","The hub","The hub"]],"tight",[20,20,20,20,20]))
    h+=num("How long does a bit take in 10Base5?",1,"8","Consider the length of 10Base5 cable is 2500m. If the speed of a propagation in a thick coaxial cable is 200,000,000 m/s, how long does it take for a bit to travel from the beginning to the end of the network? Assume there is 10μs delay in the equipment.")
    h+=work("Time = distance / speed + equipment delay","     = 2500 / 200,000,000 + 10 µs","     = 12.5 µs + 10 µs = <b>22.5 µs</b>")+end()
    # ------------------------------------------------ 5.4
    h+=topic("5.4","Wi-Fi (802.11): architecture, DCF and PCF","6–8")
    h+=idea(p("Wi-Fi has two ways to share the air. <b>DCF:</b> everybody competes, using CSMA/CA. <b>PCF:</b> the access point (AP) acts like a teacher and calls the stations one by one."))
    h+=sub("The architecture")+d_bss()
    h+=ul("<b>BSS (basic service set):</b> one group of stations. With an AP it is an <b>infrastructure</b> network, without an AP it is <b>ad hoc</b>.","<b>ESS (extended service set):</b> two or more BSSs with APs, joined by a <b>distribution system</b>.")
    h+=q("The two MAC sublayers: DCF and PCF",4,"6–8","Define two MAC sublayers in the IEEE 802.11 Standard. / Explain point coordination function and give an example of repetition interval.")
    h+=ans(d_mac()+p("<b>1. DCF (Distributed Coordination Function)</b>","li")+p("It uses <b>CSMA/CA</b>. All stations use it, with or without an AP. This is <b>contention service</b>: whoever wins may send.")+d_nav()
      +ol("When the channel is idle, wait <b>DIFS</b> (plus back-off) and send RTS.","The destination waits SIFS and sends CTS.","The source waits SIFS and sends the data.","The destination waits SIFS and sends ACK.","Other stations set their <b>NAV</b> timer and stay silent.")
      +p("<b>2. PCF (Point Coordination Function)</b>","li")+p("It is optional and needs an AP. The AP <b>polls</b> the stations one after another. There is no contention, so it suits time-sensitive data.")+d_pcf()
      +ul("The AP waits <b>PIFS</b>, which is shorter than DIFS, so PCF gets the channel before DCF.","The <b>repetition interval</b> has a contention-free part (PCF) and a contention part (DCF), so DCF stations also get a chance.","It starts with a <b>beacon</b> frame and is repeated all the time.")+d_ifs())
    h+=sub("If it asks for the MAC layer “in detail”, add the frame")+d_wfr()+p("There are three frame types: <b>management</b> (joining a network), <b>control</b> (RTS, CTS, ACK) and <b>data</b>.")+end()
    # ------------------------------------------------ 5.5
    h+=topic("5.5","Wi-Fi addressing: the four cases","6–10")
    h+=idea(p("A Wi-Fi frame has <b>four address boxes</b>, because the frame may pass through access points on its way. Two small flags, <b>To DS</b> and <b>From DS</b>, tell what each box means.")+p("Do not learn the table by heart. Learn these rules and rebuild it:")+ul("Address 1 = the <b>next</b> device that receives this frame.","Address 2 = the <b>previous</b> device, which sends this frame now.","Address 3 = the final destination or first source, if it is not already written.","Address 4 = used only between two APs over radio."))
    h+=q("The four cases of addressing",4,"6–10","Discuss the addressing mechanism in IEEE 802.11. / Illustrate different cases of IEEE 802.11 addressing mechanism.")
    h+=ans(p("The meaning of the four addresses depends on the <b>To DS</b> and <b>From DS</b> flags in the frame control field.")+d_cases()+tbl(["Case","To DS","From DS","Address 1","Address 2","Address 3","Address 4"],[["1. Station to station","0","0","Destination","Source","BSS ID","not used"],["2. AP to station","0","1","Destination","Sending AP","Source","not used"],["3. Station to AP","1","0","Receiving AP","Source","Destination","not used"],["4. AP to AP (radio)","1","1","Receiving AP","Sending AP","Destination","Source"]],"tight",[23,9,11,16,14,14,13])
      +ul("<b>Case 1:</b> inside one BSS without an AP. The ACK goes straight to the sender.","<b>Case 2:</b> the frame comes from an AP and goes to a station.","<b>Case 3:</b> the frame goes from a station to an AP.","<b>Case 4:</b> the distribution system is also wireless, so a frame goes from one AP to another. All four addresses are needed."))
    h+=num("A in BSS1 sends to C in BSS2",2,"6–8","Two wireless networks, BSS1 and BSS2, are connected through a wireless distribution system. Assume station A in BSS1 needs to send a data frame to station C in BSS2. Show the value of addresses in 802.11 frame for three transmissions: i) From station A to AP1, ii) From AP1 to AP2, iii) From AP2 to station C.")
    h+=d_two()+tbl(["Transmission","To DS, From DS","Address 1","Address 2","Address 3","Address 4"],[["1. A to AP1","1, 0","AP1","A","C","not used"],["2. AP1 to AP2","1, 1","AP2","AP1","C","A"],["3. AP2 to C","0, 1","C","AP2","A","not used"]],"tight",[22,20,15,15,15,13])
    h+=p("<b>If the distribution system is wired</b> (Jan 2026, an Ethernet LAN): transmissions 1 and 3 stay the same. Transmission 2 is an <b>802.3 (Ethernet) frame</b>, which has only two addresses: destination = <b>C</b>, source = <b>A</b>.")
    h+=trap(p("The August 2025 text says “wireless”, but its figure shows a wired LAN. Follow the text, and mention the wired case in one line."))+end()
    # ------------------------------------------------ 5.6
    h+=topic("5.6","Hidden and exposed station problems","4–10")
    h+=idea(p("<b>Hidden:</b> you do <b>not</b> hear someone who is talking, so you talk too, and it clashes. <b>Exposed:</b> you <b>do</b> hear someone who does not matter, so you stay silent for no reason."))
    h+=q("Hidden and exposed stations",7,"4–10","Explain the hidden and exposed station problems in IEEE 802.11. / Discuss the Hidden station problem and the possible mechanisms to overcome this problem.")
    h+=ans(p("<b>1. Hidden station problem</b>","li")+d_hidden()+ol("B is sending data to A.","C is outside B’s range. It hears nothing and thinks the medium is free.","C also sends to A. The two signals <b>collide at A</b>. B is hidden from C.")
      +p("<b>Solution: RTS and CTS.</b> C cannot hear B’s RTS, but it <b>does hear A’s CTS</b>, which contains the duration. So C waits.")+d_hsol()
      +p("<b>2. Exposed station problem</b>","li")+d_exposed()+ol("A is sending to B.","C wants to send to D. This would not disturb A and B at all.","But C hears A and stays silent. C is exposed to A, and the channel is <b>wasted</b>.")
      +p("<b>RTS/CTS does not help here.</b> C could send its own RTS to D, but D’s CTS may collide with A’s data at C, so C cannot be sure. It must wait.")
      +tbl(["Point","Hidden station","Exposed station"],[["Cause","Cannot hear another sender","Hears a sender that does not matter"],["Effect","Collision, data is lost","Channel is wasted, low efficiency"],["RTS and CTS","Solve it","Do not solve it"]],"tight",[20,38,42]))
    h+=p("<b>Example for the exposed problem:</b> A sends a video to B in room 1. C stands in the corridor and could send a print job to printer D, but it hears A and keeps waiting.")+end()
    # ------------------------------------------------ 5.7
    h+=topic("5.7","Analog and digital signals","4–8")
    h+=idea(p("An <b>analog</b> signal is smooth, like a dimmer that can stop anywhere. A <b>digital</b> signal has only a few fixed levels, like an on-off switch. Noise on a digital signal is easy to clean, because you only have to decide “on” or “off”."))
    h+=q("Analog vs digital signals",1,"6","Compare analog signal and digital signals.")
    h+=ans(d_sig()+tbl(["Point","Analog signal","Digital signal"],[["Shape","Continuous wave","Steps (square wave)"],["Values","Infinitely many in a range","Only a few levels, such as 0 and 1"],["Described by","Peak amplitude, frequency, phase","Bit rate and bit length"],["Noise","More affected, hard to repair","Less affected, easy to clean"],["Example","Voice, radio","Data inside a computer"]],"tight",[20,40,40])+p("<b>Terms:</b> frequency f = 1 / T. Bit rate = bits sent per second. Bit length = distance one bit occupies on the medium. Bits per level = log<sub>2</sub> L."))
    h+=num("100 pages per minute",2,"4–6","Assume we need to download text documents at the rate of 100 pages per minute. (Assume: A page is an average of 24 lines with 80 characters in each line). i. What is the required bit rate of the channel? ii. What is the required bit length of the channel?")
    h+=work("Bits     = 100 pages × 24 lines × 80 characters × 8 bits = 1,536,000 bits","Bit rate = 1,536,000 / 60 seconds = <b>25,600 bps = 25.6 kbps</b>","","Bit time   = 1 / 25,600 = 39.06 µs","Bit length = speed × bit time = 2 × 10^8 × 39.06 µs = <b>7812.5 m</b>")
    h+=trap(p("Read the time unit. The textbook example says 100 pages per <b>second</b> (1.536 Mbps). Both papers say per <b>minute</b>, so divide by 60. The speed is not given, so write “assuming 2 × 10<sup>8</sup> m/s”."))
    h+=num("Bit rate and sending time",1,"6–8","What is the bit rate for each of the following signals? i. A signal in which 1 bit lasts 0.001 s ii. A signal in which 1 bit lasts 2 ms iii. A signal in which 10 bits last 20 μs. / A device is sending out data at the rate of 1000 bps. How long does it take to send 10 bits, a single character (8 bits), and a file of 100,000 characters?")
    h+=fm("Bit rate = bits ÷ time &emsp;&emsp; Time = bits ÷ bit rate")+cols(tbl(["Signal","Bit rate"],[["1 bit in 0.001 s","1 / 0.001 = <b>1000 bps</b>"],["1 bit in 2 ms","1 / 0.002 = <b>500 bps</b>"],["10 bits in 20 µs","10 / (20 × 10<sup>−6</sup>) = <b>500 kbps</b>"]],"tight",[42,58]),tbl(["At 1000 bps","Time"],[["10 bits","10 / 1000 = <b>0.01 s</b>"],["8 bits","8 / 1000 = <b>8 ms</b>"],["100,000 characters","800,000 / 1000 = <b>800 s</b>"]],"tight",[46,54]))+end()
    # ------------------------------------------------ 5.8
    h+=topic("5.8","Transmission impairments and decibels","4–8")
    h+=idea(p("What you send is not exactly what arrives. Three things go wrong: the signal gets <b>weaker</b> (attenuation), changes its <b>shape</b> (distortion), or gets <b>mixed with unwanted signals</b> (noise). This is the most repeated question of Unit 5: <b>14 papers</b>."))
    h+=q("Three causes of transmission impairment",14,"4–8","Explain the different causes of transmission impairments during signal transmission through media. / Identify the three causes of impairments during data transmission. Explain in detail.")
    h+=ans(p("Signals travel through media that are not perfect. The signal at the end is not the same as the signal at the beginning. This is called <b>impairment</b>. It has three causes.")
      +p("<b>1. Attenuation: loss of energy</b>","li")+d_att()+ul("The resistance of the medium turns some of the signal’s energy into heat.","An <b>amplifier</b> makes the signal strong again.","It is measured in <b>decibels (dB)</b>. Example: Wi-Fi is weak two rooms away.")+fm("dB = 10 log<sub>10</sub> (P<sub>2</sub> / P<sub>1</sub>)",where="Negative = loss, positive = gain. Half the power = −3 dB")
      +p("<b>2. Distortion: change of shape</b>","li")+d_dist()+ul("It happens in a <b>composite signal</b>, which is made of several frequencies.","Each frequency travels at a slightly different speed, so the parts arrive with <b>different delays</b>, and the total shape changes.","Example: a voice sounds unclear over a long cable.")
      +p("<b>3. Noise: unwanted signals</b>","li")+d_noise()+tbl(["Type of noise","Cause","Example"],[["Thermal","Random motion of electrons in the wire","Hiss in a speaker"],["Induced","Motors and appliances","A mixer disturbs the TV"],["Crosstalk","One wire affects another","Hearing another phone call"],["Impulse","Sudden spikes from lightning or power lines","A click during a storm"]],"tight",[22,46,32])
      +fm("SNR = signal power / noise power &emsp; SNR<sub>dB</sub> = 10 log<sub>10</sub> SNR",where="High SNR = clean signal. Low SNR = the signal is lost in noise."))
    h+=mem(p("<b>A D N</b>: <b>A</b>ttenuation (weaker), <b>D</b>istortion (shape), <b>N</b>oise (unwanted signals). Three headings, three drawings, two formulas, one example each: full marks."))
    h+=num("Power after 5 km of cable",5,"4–8","The loss in a cable is defined as (dB/Km). If the signal at the beginning of a cable with −0.3dB/km has a power of 2 mW, what is the power of the signal at 5Km?")
    h+=fm("P<sub>2</sub> = P<sub>1</sub> × 10<sup> dB / 10</sup>",where="Total dB = loss per km × distance")
    h+=work("Total loss = 5 × (−0.3) = −1.5 dB","P2 = 2 mW × 10^(−1.5 / 10) = 2 × 10^(−0.15) = 2 × 0.708 = <b>1.4 mW</b>")
    h+=p("<b>Other version (Aug 2024, AI&ML):</b> attenuation is −10 dB and the original power was 5 W. Then P<sub>2</sub> = 5 × 10<sup>−1</sup> = <b>0.5 W</b>. Remember: −10 dB always means one tenth.")+end()
    # ------------------------------------------------ 5.9
    h+=topic("5.9","Data rate limits: Nyquist and Shannon","4–8")
    h+=idea(p("How fast can a channel go? <b>Nyquist</b> gives the speed limit of a <b>perfect road</b> without noise. <b>Shannon</b> gives the speed limit of a <b>real road</b> with noise. Two formulas solve <b>17 papers</b> worth of questions."))
    h+=d_road()
    h+=q("Nyquist bit rate and Shannon capacity",8,"6–8","Discuss Nyquist bit rate and Shannon Capacity with suitable formula. / What is Nyquist signaling rate for noiseless channel? What is Shannon capacity for Noisy Channel? Illustrate with suitable examples.")
    h+=ans(p("The data rate depends on <b>three things</b>: the bandwidth, the number of signal levels, and the quality of the channel (the noise).")+tbl(["Point","Nyquist","Shannon"],[["Channel","Noiseless (ideal)","Noisy (real)"],["Formula","<b>Bit rate = 2 × B × log<sub>2</sub> L</b>","<b>C = B × log<sub>2</sub> (1 + SNR)</b>"],["Letters","B = bandwidth in Hz, L = number of levels","C = capacity in bps, SNR = a ratio, not dB"],["Tells us","How many signal levels we need","The highest possible data rate"],["Remember","More levels give more speed, but the receiver finds it harder to tell them apart","You cannot beat C, whatever number of levels you use"],["Example","B = 3000 Hz, L = 2: 2 × 3000 × 1 = <b>6000 bps</b>. With L = 4: 12,000 bps","B = 3000 Hz, SNR = 3162: 3000 × log<sub>2</sub> 3163 = <b>34,881 bps</b>"]],"",[15,43,42])
      +p("<b>Using both together:</b> first find the upper limit with Shannon. Choose a slightly lower rate. Then use Nyquist to find how many levels are needed."))
    h+=mem(p("Calculator has no log<sub>2</sub>? Use <b>log<sub>2</sub> x = log<sub>10</sub> x ÷ 0.301</b>. If the question gives SNR in dB, <b>first convert it</b>: SNR = 10<sup>dB / 10</sup>."))
    h+=num("Capacity of a telephone line",3,"4–6","Using the given bandwidth of a telephone line (3000 Hz) and a signal-to-noise ratio of 3162, compute the channel capacity using Shannon’s capacity formula.")
    h+=work("C = B × log2(1 + SNR)","  = 3000 × log2(3163)","  = 3000 × 11.627 = <b>34,881 bps</b>, about 34.9 kbps")+p("The textbook rounds log<sub>2</sub> 3163 to 11.62 and prints 34,860 bps. Both are accepted.","small")
    h+=num("Voice channel: 3.4 kHz, 25 dB, then 3600 bps",3,"6","A voice grade channel of the telephone network has a bandwidth of 3.4 KHz. i) Calculate the channel capacity of the telephone channel for a SNR of 25 dB. ii) Calculate the minimum SNR required to support information transmission through the telephone channel at the rate of 3600bps.")
    h+=work("i)  SNR = 10^(25/10) = 316.23           <i>convert dB first</i>","    C   = 3400 × log2(317.23) = 3400 × 8.309 = <b>28,252 bps = 28.25 kbps</b>","","ii) 3600 = 3400 × log2(1 + SNR)","    log2(1 + SNR) = 3600 / 3400 = 1.0588","    1 + SNR = 2^1.0588 = 2.083, so <b>SNR = 1.083</b>, which is 0.35 dB")
    h+=num("Bit rate and signal levels: 1 MHz, SNR 63",5,"6–8","We have a channel with a 1 MHz bandwidth. The SNR for this channel is 63. What are appropriate bit rate and signal levels.")
    h+=work("Step 1  Shannon limit : C = 10^6 × log2(64) = 10^6 × 6 = <b>6 Mbps</b>","Step 2  choose lower  : 4 Mbps","Step 3  Nyquist       : 4 × 10^6 = 2 × 10^6 × log2 L","                        log2 L = 2, so <b>L = 4 levels</b>")+res("At most 6 Mbps. Choose 4 Mbps with 4 signal levels.")
    h+=p("<b>Some papers also ask “What is SNR and how do you get SNR<sub>dB</sub>?”</b> SNR = average signal power ÷ average noise power. SNR<sub>dB</sub> = 10 log<sub>10</sub> 63 = <b>18 dB</b>.")
    h+=p("<b>Aug 2024 (AI&ML), 100 MHz and SNR 255:</b> C = 100 × 10<sup>6</sup> × log<sub>2</sub> 256 = <b>800 Mbps</b>. Choose 400 Mbps: 400 = 2 × 100 × log<sub>2</sub> L, so <b>L = 4</b>. Any rate below 800 Mbps with a matching L is fine. State your choice.")
    h+=num("More capacity sums",4,"4–8","What is the theoretical capacity of a channel in each of the following cases? i. Bandwidth: 20 KHz SNRdB = 40 ii. Bandwidth: 200 KHz SNRdB = 4 iii. Bandwidth: 1 MHz SNRdB = 20")
    h+=tbl(["Paper","Bandwidth","SNR given","SNR as a ratio","Capacity"],[["Jan 2026 (Cyber)","20 kHz","40 dB","10,000","20k × 13.288 = <b>265.8 kbps</b>"],["","200 kHz","4 dB","2.512","200k × 1.812 = <b>362.4 kbps</b>"],["","1 MHz","20 dB","100","1M × 6.658 = <b>6.66 Mbps</b>"],["Jan 2026 (Cyber)","4000 kHz","1000 (ratio)","1000","4M × 9.967 = <b>39.87 Mbps</b>"],["Jun 2026, Aug 2024, Sep 2023","2 MHz","36 dB","3981","2M × 11.96 = <b>23.92 Mbps</b>"]],"tight",[25,14,14,16,31])
    h+=num("Find the SNR",3,"6–8","i. If the peak voltage value of a signal is 20 times the peak voltage value of the noise, what is the SNR? What is the SNRdB? ii. We have a channel with 4-kHz bandwidth. If we want to send data at 100 kbps, what is the minimum SNRdB? What is the SNR?")
    h+=fm("SNR = (signal voltage / noise voltage)<sup>2</sup>",where="Power grows with the square of the voltage. If powers are given, do not square.")
    h+=work("i)  SNR = 20^2 = <b>400</b>        SNRdB = 10 log10 400 = <b>26.02 dB</b>","","ii) 100,000 = 4000 × log2(1 + SNR)","    log2(1 + SNR) = 25","    SNR = 2^25 − 1 = <b>33,554,431</b>      SNRdB = <b>75.3 dB</b>")
    h+=tbl(["Other versions","Working","Answer"],[["Aug 2024 (AI&ML): 4 kHz line, signal 10 V, noise 5 mV. Maximum rate?","SNR = (10 / 0.005)<sup>2</sup> = 4,000,000. Then 4000 × log<sub>2</sub> 4,000,001 = 4000 × 21.93","<b>87.7 kbps</b>"],["Aug 2025 (Cyber): 20 kHz signal through a 30 kbps channel. SNR<sub>dB</sub>?","30,000 = 20,000 × log<sub>2</sub>(1 + SNR), so SNR = 2<sup>1.5</sup> − 1 = 1.828","<b>2.62 dB</b>"]],"",[40,44,16])
    h+=num("Signal levels for 265 kbps",3,"6–8","We need to send 265 kbps over a noiseless channel with a bandwidth of 20KHz, calculate the required signal levels.")
    h+=work("265,000 = 2 × 20,000 × log2 L","log2 L  = 6.625","L       = 2^6.625 = <b>98.7 levels</b>")
    h+=p("98.7 is not a power of 2. So either <b>raise</b> the levels to <b>128</b> (the bit rate becomes 280 kbps) or <b>reduce</b> them to <b>64</b> (the bit rate falls to 240 kbps). Always write this last line.")
    h+=p("The August 2022 paper prints the bandwidth as “0KHz”. That is a printing mistake for 20 kHz.","small")+end()
    # ------------------------------------------------ 5.10
    h+=topic("5.10","Performance: how long does a message take?","4–8")
    h+=idea(p("<b>Transmission time</b> is how long it takes to push the whole message out of your door. <b>Propagation time</b> is how long one bit travels on the road. A long train leaving a station: the first is the time for all coaches to leave, the second is the journey of the engine."))
    h+=d_lat()
    h+=fm("Propagation time = distance ÷ speed","Transmission time = message size in <b>bits</b> ÷ bandwidth","Latency = propagation + transmission + queuing + processing")
    h+=num("E-mail and large file",5,"4–8","What are the propagation time and the transmission time for a 2.5-kbyte message (an e-mail) if the bandwidth of the network is 1 Gbps? Assume that the distance between the sender and the receiver is 12,000 km and that light travels at 2.4 × 10⁸ m/s.")
    h+=work("Propagation  = 12,000 × 1000 / (2.4 × 10^8) = 0.05 s = <b>50 ms</b>","Transmission = 2500 × 8 / 10^9 = 0.00002 s = <b>0.020 ms</b>")+p("Short message, fast link: <b>propagation time dominates</b>. Transmission time can be ignored.")
    h+=tbl(["Paper","Given","Answer"],[["Jun 2026, Aug 2022","5 MB message, 1 Mbps, 12,000 km","Propagation <b>50 ms</b>. Transmission = 5,000,000 × 8 / 10<sup>6</sup> = <b>40 s</b>, which dominates"],["Aug 2024 (AI&DS)","Download 2 million bytes at 56 kbps and at 1 Mbps","16,000,000 / 56,000 = <b>285.7 s</b><br>16,000,000 / 1,000,000 = <b>16 s</b>"]],"",[22,35,43])
    h+=num("Total delay with 10 routers",3,"6","What is the total delay (latency) for a frame of size 5 million bits that is being sent on a link with 10 routers each having a queuing time of 2 μs and a processing time of 1 μs. The length of the link is 2000 Km. The speed of light inside the link is 2 × 10⁸ m/s. The link has a bandwidth of 5 Mbps. Which component of the total delay is dominant? Which one is negligible?")
    h+=work("Processing   = 10 × 1 µs                 = 0.00001 s","Queuing      = 10 × 2 µs                 = 0.00002 s","Transmission = 5,000,000 / 5,000,000     = 1 s","Propagation  = 2,000,000 / (2 × 10^8)    = 0.01 s","Total                                    = <b>1.01003 s</b>")
    h+=res("Total ≈ 1.01 s. Transmission time is dominant. Processing and queuing are negligible.")
    h+=p("One paper (Aug 2024, Cyber) prints “2 s” and “1 s”, because the µ was lost. With plain seconds the total would be 31.01 s. Write the µs version and mention your assumption.","small")
    h+=num("Bandwidth-delay product",1,"8","Illustrate the concept Bandwidth and delay product by i) assuming that we have a link with a bandwidth of 1 bps and the delay of the link is 5 secs. ii) assuming that we have a link with a bandwidth of 4 bps and the delay of the link is 5 secs.")
    h+=p("Think of a <b>water pipe</b>. Bandwidth is how thick it is, delay is how long it is. The product is <b>how much water fits inside</b>.")+d_pipe()+fm("Bandwidth-delay product = bandwidth × delay = bits that fill the link")
    h+=ol("1 bps × 5 s = <b>5 bits</b>. After 5 seconds the first bit reaches the receiver, and 5 bits are on the line.","4 bps × 5 s = <b>20 bits</b>. Each second 4 bits enter the link.")+p("<b>Use:</b> to keep the link full, a sender should send 2 × bandwidth × delay bits before waiting for an ACK. Go-Back-N and Selective Repeat do this.")+end()
    # ------------------------------------------------ 5.11
    h+=topic("5.11","Line coding: drawing bits as voltages","6–10")
    h+=idea(p("A wire cannot carry “0” and “1”. It carries <b>voltages</b>. Line coding is the <b>rule</b> that says how to draw each bit. There is nothing to understand deeply here: learn the rule of each scheme, and drawing becomes mechanical. This is easy marks."))
    h+=d_rules()
    h+=sub("How to draw without mistakes")+ol("Write the bits on top and draw a <b>dotted line</b> between every two bits.","Unipolar, NRZ-L, RZ: look only at the bit itself.","NRZ-I: start at the given level (usually plus). At every <b>1</b>, flip.","Manchester: mark the <b>middle</b> of each bit. 1 goes up there, 0 goes down there. Then join the pieces.","Differential Manchester: <b>always</b> flip in the middle. Flip at the start <b>only if the bit is 0</b>.")
    h+=trap(p("Some books and teachers use the opposite rule for Manchester and NRZ-L. Write your rule beside the figure and you are safe."))
    h+=keep(num("110011010 in five schemes",2,"8–10","Construct the unipolar NRZ, return to zero, bipolar, Manchester and differential Manchester signal pattern for the binary sequence 110011010."),waves("110011010",["Unipolar NRZ","Polar RZ","AMI","Manchester","Diff. Manchester"],"Level before the first bit is plus. The first 1 of AMI is drawn plus.",starts={"AMI":-1}))
    h+=keep(num("Other bit streams",9,"6–8","Draw the graph of unipolar NRZ, NRZ-I, Polar RZ, Manchester and Differential Manchester for the data stream 1001101010 assuming that the last signal level has been positive."),waves("1001101010",["Unipolar NRZ","NRZ-I","Polar RZ","Manchester","Diff. Manchester"],"1001101010 (Aug 2024, Cyber). Level before the first bit = plus."))
    h+=p("These are all the other streams that were asked. Draw each one yourself first, then check. In all of them the level before the first bit is <b>plus</b>, so the first AMI or pseudoternary pulse is <b>minus</b>.")
    def wv(b,s,c): return keep(waves(b,s,c,rowh=50))
    h+=wv("1100110101",["Unipolar NRZ","NRZ-I","Polar RZ","Manchester","Diff. Manchester"],"1100110101 (Jan 2026, AI&ML)")
    h+=wv("10011010",["Unipolar NRZ","NRZ-I","Diff. Manchester","Pseudoternary"],"10011010 (Aug 2025 AI&ML, Aug 2024 AI&DS)")
    h+=wv("01001110",["Unipolar NRZ","Polar NRZ-L","AMI"],"01001110 in unipolar, polar and bipolar (Jan 2026, Cyber)")
    h+=wv("010011",["Manchester","Diff. Manchester","NRZ-I","Polar RZ"],"010011 (Sep 2023, Cyber)")
    h+=wv("10011001",["NRZ-I","Manchester","Diff. Manchester"],"10011001 (Jun 2026, AI&ML)")
    h+=wv("00110011",["NRZ-I","Manchester","Diff. Manchester"],"00110011 (Aug 2024 AI&DS, Aug 2022)")
    h+=wv("10101010",["Manchester","Diff. Manchester"],"10101010 (Aug 2025, Cyber)")
    h+=wv("11111111",["Manchester","Diff. Manchester"],"11111111 (Aug 2022)")
    h+=wv("01010101",["Manchester","Diff. Manchester"],"01010101 (Aug 2022)")
    h+=q("The techniques of digital-to-digital conversion",6,"6–8","Discuss the three techniques of digital to digital conversion in brief. / Give the comparison among Unipolar, Polar and Bipolar Line Coding techniques.")
    h+=ans(p("Digital-to-digital conversion turns digital data into a digital signal. Three techniques are used: <b>line coding</b> (always needed), <b>block coding</b> and <b>scrambling</b> (may or may not be needed).")
      +p("<b>1. Line coding</b>","li")+tbl(["Family","Levels","Schemes","Good and bad"],[["Unipolar","0 and +","NRZ","Simple. But costly in power, has a DC component, poor synchronisation"],["Polar","+ and − (RZ also 0)","NRZ-L, NRZ-I, RZ, Manchester, differential Manchester","Less power. Manchester has no DC component and good synchronisation, but needs double bandwidth"],["Bipolar","+, 0 and −","AMI, pseudoternary","No DC component. In AMI, long runs of 0s lose synchronisation"]],"",[13,14,29,44])
      +p("<b>2. Block coding (mB/nB).</b> Every group of <b>m</b> bits is replaced by a longer group of <b>n</b> bits, for example 4B/5B. It gives synchronisation and some error detection. After that, line coding is applied.")
      +p("<b>3. Scrambling.</b> Long runs of zeros in AMI are replaced by a special pattern (B8ZS, HDB3). It keeps synchronisation without increasing the number of bits."))
    h+=sub("Small definitions that were asked with it")
    h+=tbl(["Term","Meaning"],[["Bit rate (data rate)","Number of <b>data bits</b> sent in one second"],["Baud rate (signal rate)","Number of <b>signal elements</b> sent in one second. S = c × N × 1/r"],["Baseline wandering","A long run of 0s or 1s shifts the average level at the receiver, so bits are read wrongly"],["DC component","A constant voltage makes very low frequencies, which many lines cannot pass"]],"tight",[28,72])+end()
    # ------------------------------------------------ 5.12
    h+=topic("5.12","Analog to digital: PCM and delta modulation","6–8")
    h+=idea(p("How does your phone store your voice as numbers? It <b>measures</b> the sound many times per second (sampling), <b>rounds</b> each value (quantizing), and <b>writes it in binary</b> (encoding). These three steps together are <b>PCM</b>."))
    h+=q("Pulse code modulation (PCM)",9,"6–8","Illustrate PCM (Pulse Code Modulation) with a neat diagram. / Explain the steps involved in analog-to-digital conversion with neat diagram.")
    h+=ans(p("<b>PCM</b> is the most common method to change an analog signal into digital data. A PCM encoder has three processes:")+d_pcmenc()+d_sampl()
      +ol("<b>Sampling:</b> the signal is measured every T<sub>s</sub> seconds. By the <b>Nyquist theorem</b>, the sampling rate must be at least <b>twice the highest frequency</b>. Three methods: ideal, natural and flat-top (sample and hold).","<b>Quantizing:</b> the range from V<sub>min</sub> to V<sub>max</sub> is divided into <b>L zones</b> of height Δ. Each sample is replaced by the middle value of its zone. This rounding causes a small <b>quantization error</b>, at most Δ/2.","<b>Encoding:</b> each quantized value is written as a binary code of <b>n<sub>b</sub> = log<sub>2</sub> L</b> bits.")
      +p("<b>PCM decoder:</b> the codes are turned back into samples, connected as a staircase, and smoothed by a <b>low-pass filter</b>."))
    h+=fm("Sampling rate f<sub>s</sub> ≥ 2 × f<sub>max</sub> &emsp;&emsp; Bit rate = f<sub>s</sub> × n<sub>b</sub>","Δ = (V<sub>max</sub> − V<sub>min</sub>) / L &emsp;&emsp; SNR<sub>dB</sub> = 6.02 n<sub>b</sub> + 1.76",where="PCM bandwidth = n<sub>b</sub> × analog bandwidth. Voice: 8000 samples × 8 bits = 64 kbps")
    h+=q("Three types of analog-to-digital conversion",3,"6–8","Explain three types of Analog to digital conversion.")
    h+=ans(p("<b>1. PCM:</b> sampling, quantizing and encoding, as above. Draw the encoder.")+p("<b>2. Delta modulation (DM):</b> PCM sends the full value of every sample. DM sends <b>only the change, as one bit</b>.")+d_dm()
      +ul("If the signal is above the staircase, send <b>1</b> and go up one step (δ). If below, send <b>0</b> and go down one step.","The receiver rebuilds the staircase and smooths it with a low-pass filter.","It is simpler than PCM, because there are no code words.")
      +p("<b>3. Adaptive delta modulation:</b> in DM the step δ is fixed. If it is too small, the staircase cannot follow a fast signal. If it is too large, a flat signal becomes noisy. In adaptive DM, <b>δ changes with the signal</b>, so the quality is better."))
    h+=trap(p("Books list two techniques, PCM and DM. The paper says “three types”, so add adaptive DM. If the examiner meant the three steps of PCM, your PCM part already covers them."))
    h+=num("Quantization with eight levels",1,"8","Illustrate the process of Quantization in Pulse Code Modulation by considering eight quantization levels, sample normalized amplitude values: 7.5, 19.7, 11.0, -5.5, -11.3, -6.0 and sample amplitudes between -20V and +20 V.")
    h+=work("Δ = (Vmax − Vmin) / L = (20 − (−20)) / 8 = <b>5 V</b>")
    h+=tbl(["Zone (V)"]+[f"{a} to {a+5}".replace("-","−") for a in range(-20,20,5)],[["Code"]+[f"<b>{i}</b>" for i in range(8)]],"tight c",[13]+[10.8]*8)
    sg=lambda v:("+" if v>0 else ("−" if v<0 else ""))+f"{abs(v):.2f}"
    h+=tbl(["Sample (V)"]+[str(v).replace("-","−") for v in SMP],[["Divide by Δ"]+[sg(v/5).replace("+","") for v in SMP],["Middle of its zone"]+[sg(v).replace("+","") for v in QN],["Error (middle − value)"]+[sg(v) for v in ER],["Code"]+[f"<b>{c}</b>" for c in CODE],["Encoded word"]+[f"<b>{c:03b}</b>" for c in CODE]],"tight c",[28,12,12,12,12,12,12])
    h+=p("The error is never more than ±0.5 (that is, ±Δ/2).")
    h+=num("Bit rate, SNR and bandwidth of PCM",1,"8","We have sampled a low-pass signal with a bandwidth of 200 KHz using 1024 levels of quantization. a. Calculate the bit rate of the digitized signal. b. Calculate the SNRdB for this signal. c. Calculate the PCM bandwidth of this signal.")
    h+=work("fs = 2 × 200,000 = 400,000 samples per second","nb = log2 1024   = 10 bits per sample","","a. Bit rate  = 400,000 × 10      = <b>4 Mbps</b>","b. SNRdB     = 6.02 × 10 + 1.76  = <b>61.96 dB</b>","c. Bandwidth = 10 × 200 kHz      = <b>2 MHz</b>")+end()
    # ------------------------------------------------ 5.13
    h+=topic("5.13","Modulation: ASK, FSK, PSK and AM, FM, PM","6–8")
    h+=idea(p("To send data by radio, you take a fast steady wave (the <b>carrier</b>) and <b>change one thing about it</b>: its <b>height</b>, its <b>speed</b> or its <b>starting point</b>. That is modulation.")+p("If the data is bits, the names are <b>ASK, FSK, PSK</b>. If the data is analog (voice), the names are <b>AM, FM, PM</b>. Same idea, same order."))
    h+=q("Digital to analog: ASK, FSK, PSK",3,"6–8","Explain any two Digital-to-analog conversion techniques in detail. / Write the Comparison ASK, FSK, PSK with suitable example. / What is meant by modulation? Explain any one modulation scheme.")
    h+=ans(p("<b>Modulation</b> means changing one property of a high-frequency carrier signal according to the data. It is needed when only a <b>band-pass channel</b> is available, such as radio.")+d_shift()
      +tbl(["Point","ASK","FSK","PSK"],[["What changes","Amplitude (height)","Frequency (speed)","Phase (start)"],["Stays the same","Frequency, phase","Amplitude, phase","Amplitude, frequency"],["1 and 0","1 = wave, 0 = no wave","1 = fast, 0 = slow","1 = 0°, 0 = 180°"],["Noise","Easily disturbed, because noise changes height","Less disturbed","Least disturbed"],["Bandwidth","(1 + d) × S","(1 + d) × S + 2Δf","(1 + d) × S"],["Used in","Optical fibre","Old modems","Wi-Fi, Bluetooth, satellite"]],"tight",[17,29,26,28])
      +p("S = signal rate = N / r, where N = bit rate and r = log<sub>2</sub> L. The factor d lies between 0 and 1.","small")+p("<b>QAM</b> combines ASK and PSK: <b>both height and phase change</b>, so more bits fit into one signal element. 16-QAM carries 4 bits per element.")+d_qam())
    h+=q("Analog to analog: AM, FM, PM",3,"6–8","Differentiate between amplitude modulation, frequency modulation and phase modulation. / Discuss the three categories of Analog-to-Analog signal conversion with an example.")
    h+=ans(p("Analog-to-analog conversion puts an <b>analog message</b> on an analog carrier. It is needed so that many stations can share the air, as in radio.")+d_amfm()
      +tbl(["Point","AM","FM","PM"],[["What follows the message","Amplitude of the carrier","Frequency of the carrier","Phase of the carrier"],["Stays the same","Frequency, phase","Peak amplitude, phase","Peak amplitude, frequency"],["Made with","A multiplier","Voltage-controlled oscillator (VCO)","VCO with a differentiator"],["Bandwidth","2B","2(1 + β)B, β often 4","2(1 + β)B, β = 1 or 3"],["Noise","More","Less","Less"],["Example","AM radio, 530 to 1700 kHz","FM radio, 88 to 108 MHz","Some satellite and digital systems"]],"tight",[22,24,29,25])+p("B = bandwidth of the message.","small"))
    h+=trap(p("If the question says “any two”, draw <b>ASK and PSK</b>: they are the quickest. If it says “one modulation scheme”, take ASK or AM."))+end()
    # ------------------------------------------------ 5.14
    h+=topic("5.14","Multiplexing: FDM, WDM and TDM","6–8")
    h+=idea(p("One road, many users. <b>FDM</b> gives each user a <b>separate lane</b>, all at the same time. <b>TDM</b> gives each user the <b>whole road, but only for a short turn</b>. <b>WDM</b> is FDM with colours of light."))
    h+=q("The three techniques",5,"6–8","Demonstrate the concept of multiplexing by applying three distinct techniques used to combine multiple signals for transmission over a single communication channel. Use scenarios to illustrate each technique. / Compare and contrast FDM and TDM with suitable diagram.")
    h+=ans(p("<b>Multiplexing</b> is the set of techniques that lets several signals travel together over <b>one</b> data link. A <b>MUX</b> combines them and a <b>DEMUX</b> separates them.")
      +p("<b>1. FDM (analog)</b>","li")+d_fdm()+p("Each signal modulates a <b>different carrier frequency</b>. It is used when the bandwidth of the link is larger than the total bandwidth of the signals. <b>Guard bands</b> keep the channels apart. <b>Scenario:</b> FM radio, cable TV.")
      +p("<b>2. WDM (analog)</b>","li")+d_wdm()+p("The same idea for <b>light in optical fibre</b>. <b>Scenario:</b> long-distance fibre networks.")
      +p("<b>3. TDM (digital)</b>","li")+d_tdm()+p("All users share the full bandwidth, but <b>in turns</b>. <b>Synchronous</b> TDM: each input has a fixed slot, even if it is empty. <b>Statistical</b> TDM: a slot is given only to an input that has data, so each slot must carry an <b>address</b>. <b>Scenario:</b> digital telephone lines.")
      +tbl(["Point","FDM","TDM"],[["What is divided","Frequency","Time"],["Signals","Analog","Digital"],["How they are sent","All at the same time, in different lanes","One after another, on the whole road"],["Extra needed","Guard bands","Synchronisation bits"],["Problem","Crosstalk between channels","Empty slots (in synchronous TDM)"],["Example","Radio, TV","Digital telephone lines"]],"tight",[22,39,39]))
    h+=num("Two channels of 100 kbps and 200 kbps",1,"8","Explain Time Division multiplexing. Two channels, one with a bit rate of 100 kbps and another with a bit rate of 200 kbps, are to be multiplexed. How this can be achieved? Find the frame rate, frame duration and the bit rate of the link?")
    h+=p("The second channel is twice as fast. So give it <b>two slots</b> for every one slot of the first (multiple-slot allocation). With 1 bit per slot, a frame carries 3 bits.")+d_tdmq()
    h+=work("Frame rate     = <b>100,000 frames/s</b>   <i>channel 1 gives 1 bit per frame</i>","Frame duration = 1 / 100,000 = <b>10 µs</b>","Link bit rate  = 100,000 × 3 = <b>300 kbps</b>")+end()
    # ------------------------------------------------ last page
    h+=onepage("Unit 5 formulas and numbers",tbl(["For","Formula"],[["Ethernet frame","64 to 1518 bytes, data 46 to 1500, padding = 46 − data"],["MAC address type","second hex digit even = unicast, odd = multicast, all F = broadcast"],["Decibel","dB = 10 log<sub>10</sub>(P<sub>2</sub> / P<sub>1</sub>) &emsp; P<sub>2</sub> = P<sub>1</sub> × 10<sup>dB/10</sup>"],["SNR","SNR<sub>dB</sub> = 10 log<sub>10</sub> SNR &emsp; from voltages: SNR = (V<sub>s</sub> / V<sub>n</sub>)<sup>2</sup>"],["Nyquist (no noise)","bit rate = 2 × B × log<sub>2</sub> L"],["Shannon (noise)","C = B × log<sub>2</sub>(1 + SNR)"],["Delay","propagation = distance ÷ speed &emsp; transmission = bits ÷ bandwidth"],["Bandwidth-delay","bandwidth × delay = bits on the link"],["PCM","f<sub>s</sub> = 2 f<sub>max</sub> &emsp; n<sub>b</sub> = log<sub>2</sub> L &emsp; bit rate = f<sub>s</sub> × n<sub>b</sub> &emsp; SNR<sub>dB</sub> = 6.02 n<sub>b</sub> + 1.76"]],"tight",[23,77])
      +sub("Test yourself: cover the right side")+tbl(["Question","Answer"],[["Data is 30 bytes. Padding?","16 bytes"],["Type of address 03:11:22:33:44:55?","Multicast (3 is odd)"],["Which is shorter, SIFS or DIFS?","SIFS"],["Which problem do RTS and CTS solve?","Hidden station"],["Three causes of impairment?","Attenuation, distortion, noise"],["SNR = 1000. In dB?","30 dB"],["B = 1 MHz, SNR = 15. Capacity?","10<sup>6</sup> × log<sub>2</sub> 16 = 4 Mbps"],["B = 4 kHz, L = 8, no noise. Bit rate?","2 × 4000 × 3 = 24 kbps"],["Manchester: how is 1 drawn?","Low to high in the middle"],["Three steps of PCM?","Sampling, quantizing, encoding"]],"qa tight",[56,44]))
    pre=prep("The maths for Unit 5",p("Unit 5 sums are only <b>put the numbers into a formula</b>. Three things usually go wrong: units, logs and decibels. Fix them now.")
      +sub("1. Units")+tbl(["Big","Means","Small","Means"],[["k (kilo)","10<sup>3</sup> = 1,000","<b>m (milli)</b>","10<sup>−3</sup> = 0.001"],["M (mega)","10<sup>6</sup> = 1,000,000","<b>µ (micro)</b>","10<sup>−6</sup> = 0.000001"],["G (giga)","10<sup>9</sup>","<b>n (nano)</b>","10<sup>−9</sup>"]],"tight",[17,33,17,33])
      +p("<b>1 byte = 8 bits.</b> File sizes are in bytes (B), but speeds are in bits per second (bps). So first multiply bytes by 8.")
      +sub("2. log base 2")+p("log<sub>2</sub> x asks: “2 to the power of <b>what</b> gives x?” 2<sup>3</sup> = 8, so log<sub>2</sub> 8 = 3.")
      +tbl(["x","2","4","8","16","32","64","128","256","1024"],[["log<sub>2</sub> x"]+[f"<b>{n}</b>" for n in(1,2,3,4,5,6,7,8,10)]],"tight c",[19]+[9]*9)
      +p("For any other number, use your calculator: <b>log<sub>2</sub> x = log x ÷ 0.301</b>. Check: log 3163 = 3.5, and 3.5 ÷ 0.301 = 11.63.")
      +sub("3. Decibels (dB)")+p("dB is only another way to write a <b>ratio</b> of two powers.")
      +fm("dB = 10 × log(ratio) &emsp;&emsp; ratio = 10<sup> dB ÷ 10</sup>")+tbl(["dB","0","3","10","20","30","−3","−10"],[["Ratio","1","2","10","100","1000","half","one tenth"]],"tight c",[16,12,12,12,12,12,12,12]),"prep5")
    op=opener(5,"LAN, Wi-Fi and the physical layer",p("This unit is long but friendly. First come wired and wireless LANs (5.1 to 5.6). Then the physical layer: signals, how fast a channel can be, and how bits become waves (5.7 to 5.14).")+p("<b>Numericals carry this unit.</b> Topics 5.8 and 5.9 are almost certain to appear."),["5.9","5.8","5.11","5.12","5.10","5.6","5.13","5.7"],15,16)
    return f'<div class="unit5">{op}{pre}{h}</div>'
