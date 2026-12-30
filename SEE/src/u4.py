from kit import *
W=642
# ============================================================ worked in code, compared with the hand-worked answers
def stuff(b):
    o="";n=0
    for c in b:
        o+=c; n=n+1 if c=="1" else 0
        if n==5: o+="0"; n=0
    return o
def unstuff(b):
    o="";n=0;i=0;cut=[]
    while i<len(b):
        o+=b[i]; n=n+1 if b[i]=="1" else 0
        if n==5: i+=1; cut.append(i); n=0
        i+=1
    return o,cut
X1="0001111111001111101000"; assert stuff(X1)=="000111110110011111001000" and unstuff(stuff(X1))[0]==X1
X2="00011111000001111101110100111011111000001111"; Y2,CUT=unstuff(X2); assert len(X2)==44 and len(Y2)==41 and Y2=="00011111000011111111010011101111100001111" and all(X2[i]=="0" for i in CUT) and len(CUT)==3
def hd(a,b): return sum(x!=y for x,y in zip(a,b))
def dmin(c): return min(hd(c[i],c[j]) for i in range(len(c)) for j in range(i))
C1=["01110000","11101011","10101111","11110001"]; C2=["00000","01011","10101","11110"]; C3=["1110","1111","0101","1010"]
assert (dmin(C1),dmin(C2),dmin(C3))==(2,3,1) and [hd(*q_) for q_ in(("10000","00000"),("10101","10000"),("00000","11111"),("00000","00000"),("10101","11110"))]==[1,2,5,0,3]
def ham(m):   # positions 7..1, even parity
    p_={7:int(m[0]),6:int(m[1]),5:int(m[2]),3:int(m[3])}; p_[1]=p_[3]^p_[5]^p_[7]; p_[2]=p_[3]^p_[6]^p_[7]; p_[4]=p_[5]^p_[6]^p_[7]
    return "".join(str(p_[i]) for i in range(7,0,-1))
def syn(w): b={7-i:int(c) for i,c in enumerate(w)}; return (b[4]^b[5]^b[6]^b[7],b[2]^b[3]^b[6]^b[7],b[1]^b[3]^b[5]^b[7])
assert ham("1101")=="1100110" and ham("1110")=="1111000" and syn("1000110")==(1,1,0) and syn("1101000")==(1,0,1) and syn("1100110")==(0,0,0)
KEY={("1001","1011"):"110",("101001111","10111"):"0101",("100100","1101"):"001",("0110","111"):"11",("1001","10011"):"1000",("10011101","1001"):"100",("1001010111","1001"):"101",("1010011010","10111"):"0001",("11100011","11001"):"0000",("101101","1101"):"010",("101010101010","11001"):"0011"}
for (a_,g_),r_ in KEY.items(): assert crc_rem(a_,g_)==r_ and set(crc_rem(a_+r_,g_,False))=={"0"}
assert crc_rem("1000110","10011",False)=="1010" and crc_rem("10111101100","1001",False)=="100" and crc_rem("1001010111001","1001",False)=="100" and crc_rem("1011101010100011","11001",False)=="0011"

# ============================================================ diagrams
def cells(d,x,y,items,h=32,size=12.5):
    """items: (text,width,kind)"""
    K={"f":(C.A,None,WHITE),"e":(WARNT,WARN,INK),"h":(C.T,C.A,INK),"":(WHITE,C.A,INK),"b":(BADT,BAD,BAD)}
    for t,w_,k in items: fl,st,co=K[k]; d.rect(x+.8,y,w_-1.6,h,fl,st or fl,4,1.3); d.text(x+w_/2,y+h/2,t,size,700 if k in"feb" and k else 600,co); x+=w_
    return x
def d_byte():
    d=D(W,226,"byte stuffing")
    d.text(0,9,"Data from the upper layer",12.5,600,GREY,"start"); cells(d,150,20,[("A",56,""),("FLAG",64,"b"),("B",56,""),("ESC",60,"b"),("C",56,"")])
    d.arrow(296,56,296,84,INK,1.6,size=7); d.text(306,70,"stuff: put ESC before every FLAG and every ESC",12,500,GREY,"start")
    d.text(0,103,"Sent",12.5,600,GREY,"start"); cells(d,42,88,[("FLAG",56,"f"),("Header",60,"h"),("A",40,""),("ESC",50,"e"),("FLAG",56,"b"),("B",40,""),("ESC",50,"e"),("ESC",50,"b"),("C",40,""),("Trailer",60,"h"),("FLAG",56,"f")])
    d.arrow(296,124,296,152,INK,1.6,size=7); d.text(306,138,"unstuff: remove each added ESC",12,500,GREY,"start")
    d.text(0,171,"Received",12.5,600,GREY,"start"); cells(d,150,156,[("A",56,""),("FLAG",64,"b"),("B",56,""),("ESC",60,"b"),("C",56,"")])
    d.text(321,212,"Yellow = the extra ESC bytes. The dark FLAGs are the real start and end of the frame.",12,500,GREY); return d.out("Byte stuffing and unstuffing")
def d_bit():
    d=D(W,196,"bit stuffing"); 
    def row(y,s,mark,lab):
        d.text(0,y,lab,12.5,600,GREY,"start"); cw=17; x0=100
        for i,c in enumerate(s):
            hot=i in mark; 
            if hot: d.rect(x0+i*cw,y-12,cw,24,WARN,None,3)
            d.text(x0+i*cw+cw/2,y,c,14.5,700 if hot else 500,WHITE if hot else INK,mono=True)
    st_=stuff(X1); _,cut=unstuff(st_)
    row(18,X1,[],"Data"); d.arrow(287,34,287,62,INK,1.6,size=7); d.text(298,48,"after five 1s in a row, add a 0",12,500,GREY,"start")
    row(82,st_,cut,"Sent"); d.arrow(287,98,287,126,INK,1.6,size=7); d.text(298,112,"after five 1s in a row, remove the 0",12,500,GREY,"start"); row(146,X1,[],"Received")
    d.text(321,182,"22 bits became 24. Only one extra bit each time.",12,500,GREY); return d.out("Bit stuffing and unstuffing. Orange = the added 0s.")
def d_frames():
    d=D(W,112,"frame formats"); d.text(0,20,"Character-oriented",12.5,700,C.A,"start"); d.text(0,38,"flag = one special byte",11.5,400,GREY,"start"); cells(d,168,12,[("FLAG",70,"f"),("Header",80,"h"),("Data: 8-bit characters",174,""),("Trailer",80,"h"),("FLAG",70,"f")],36)
    d.text(0,76,"Bit-oriented",12.5,700,C.A,"start"); d.text(0,94,"flag = 01111110",11.5,400,GREY,"start"); cells(d,168,68,[("01111110",78,"f"),("Header",76,"h"),("Data: any bits",166,""),("Trailer",76,"h"),("01111110",78,"f")],36); return d.out()
def d_err():
    d=D(W,206,"errors")
    def bits(x,y,s,bad=(),cw=22):
        for i,c in enumerate(s): d.rect(x+i*cw+1,y,cw-2,28,BADT if i in bad else SOFT,BAD if i in bad else LINE,3,1.3); d.text(x+i*cw+cw/2,y+14,c,14,700 if i in bad else 500,BAD if i in bad else INK,mono=True)
    d.text(0,12,"Single-bit error",13,700,C.A,"start"); d.text(120,44,"Sent",12,500,GREY,"end"); bits(132,30,"00000010"); d.text(400,44,"Received",12,500,GREY,"end"); bits(412,30,"00001010",(4,))
    d.line(0,76,642,76,"#E6EAF0",1.2); d.text(0,94,"Burst error",13,700,C.A,"start"); a,b="0100010001000011","0101110101100011"; bad=[i for i in range(16) if a[i]!=b[i]]
    d.text(120,124,"Sent",12,500,GREY,"end"); bits(132,110,a); d.text(120,160,"Received",12,500,GREY,"end"); bits(132,146,b,bad)
    x1,x2=132+bad[0]*22,132+(bad[-1]+1)*22; d.path(f"M{x1} 180L{x1} 187L{x2} 187L{x2} 180",WARN,2); d.text((x1+x2)/2,198,f"length of burst = {bad[-1]-bad[0]+1} bits",12,700,WARN); return d.out()
def d_block():
    d=D(W,192,"block coding")
    d.box(2,8,118,38,"Dataword",WHITE,C.A,13,sub=None); d.text(61,58,"k bits",11.5,500,GREY); d.arrow(120,27,160,27); d.box(162,8,118,38,"Generator",C.A,None,13,700,WHITE); d.arrow(221,46,221,84); d.box(162,86,118,38,"Codeword",C.T,C.A,13); d.text(221,136,"n = k + r bits",11.5,500,GREY)
    d.arrow(282,105,358,105,WARN,2.4,"6 4"); d.text(320,92,"noise!",12,700,WARN); d.box(360,86,118,38,"Codeword",C.T,C.A,13); d.arrow(419,84,419,48); d.box(360,8,118,38,"Checker",C.A,None,13,700,WHITE); d.text(419,136,"is it in the list?",11.5,500,GREY)
    d.arrow(480,20,520,20,GOOD,2); d.box(522,4,118,32,"yes: take data",GOODT,GOOD,12,700,GOOD); d.poly([(480,34),(500,34),(500,62),(520,62)],BAD,2); d.box(522,46,118,32,"no: discard",BADT,BAD,12,700,BAD)
    d.text(140,176,"Sender",13.5,700); d.text(480,176,"Receiver",13.5,700); d.line(320,150,320,186,"#E6EAF0",1.2); return d.out("Error detection in block coding")
def d_hd():
    d=D(W,122,"hamming distance"); a,b="10101","11110"
    for r,(s,t) in enumerate(((a,"x"),(b,"y"))):
        d.text(170,24+r*38,t,14,700,GREY)
        for i,c in enumerate(s): h_=a[i]!=b[i]; d.box(196+i*50,8+r*38,44,32,c,BADT if h_ else SOFT,BAD if h_ else LINE,16,700,BAD if h_ else INK)
    for i in range(5): h_=a[i]!=b[i]; d.text(218+i*50,98,"differs" if h_ else "same",11.5,700 if h_ else 400,BAD if h_ else GREY)
    d.text(470,42,"3 places differ, so d = 3",14,700,a="start"); return d.out()
def d_watch():
    d=D(W,176,"hamming positions"); P=[(7,"d"),(6,"d"),(5,"d"),(4,"P4"),(3,"d"),(2,"P2"),(1,"P1")]; V=dict(zip(range(7,0,-1),"1100110"))
    d.text(96,12,"position",12,500,GREY,"end")
    for i,(n,t) in enumerate(P):
        x=112+i*74; d.text(x+31,12,str(n),13,700,C.A); par=t[0]=="P"; d.box(x,24,62,38,t if par else V[n],WARN if par else C.T,WARN if par else C.A,15,700,WHITE if par else INK)
    for r,(nm,S) in enumerate((("P1 watches",(1,3,5,7)),("P2 watches",(2,3,6,7)),("P4 watches",(4,5,6,7)))):
        y=86+r*32; d.text(96,y,nm,12.5,700,a="end"); xs=[112+(7-n)*74+31 for n in S]; d.line(min(xs),y,max(xs),y,C.M,2)
        for n in S: d.circle(112+(7-n)*74+31,y,8,WARN if n in(1,2,4) else C.A)
    return d.out("Data 1101 goes into positions 7, 6, 5 and 3. Check bits sit at 1, 2 and 4.")
def d_crcbox():
    d=D(W,316,"crc encoder decoder")
    for x,t,pw in((2,"Encoder (sender)",290),(350,"Decoder (receiver)",276)): d.rect(x,24,pw,250,SOFT,LINE,10,1.4); d.text(x+pw/2,11,t,13.5,700)
    def bits(x,y,L,k,cw=34):
        for i,t in enumerate(L): d.rect(x+i*cw+1,y,cw-2,28,{"d":WHITE,"r":WARNT,"z":SOFT}[k[i]],{"d":C.A,"r":WARN,"z":GREY}[k[i]],3,1.3); d.text(x+i*cw+cw/2,y+14,t,13,600)
    d.text(14,42,"Dataword + zeros",11.5,500,GREY,"start"); bits(26,54,["a_{3}","a_{2}","a_{1}","a_{0}","0","0","0"],"ddddzzz"); d.arrow(145,84,145,110); d.box(66,112,158,36,"Generator: divide",C.A,None,13,700,WHITE)
    d.arrow(145,148,145,172); d.text(154,161,"remainder r_{2} r_{1} r_{0}",11.5,600,WARN,"start"); d.text(14,190,"Codeword",11.5,500,GREY,"start"); bits(26,202,["a_{3}","a_{2}","a_{1}","a_{0}","r_{2}","r_{1}","r_{0}"],"ddddrrr")
    bits(374,54,["b_{3}","b_{2}","b_{1}","b_{0}","q_{2}","q_{1}","q_{0}"],"ddddrrr"); d.text(362,42,"Received codeword",11.5,500,GREY,"start"); d.arrow(493,84,493,110); d.box(414,112,158,36,"Checker: divide",C.A,None,13,700,WHITE)
    d.arrow(493,148,493,172); d.text(502,161,"syndrome s_{2} s_{1} s_{0}",11.5,600,WARN,"start"); d.dia(493,196,170,46,"all zeros?",WHITE,C.A,12.5)
    d.arrow(440,211,412,236,GOOD,2); d.box(360,238,114,28,"yes: accept",GOODT,GOOD,12,700,GOOD); d.arrow(546,211,568,236,BAD,2); d.box(502,238,114,28,"no: discard",BADT,BAD,12,700,BAD)
    d.box(296,113,50,34,"",WHITE,C.A); d.lines(321,130,"same\ndivisor",11,700,C.A); d.arrow(295,130,226,130,C.A,1.8,size=7); d.arrow(347,130,412,130,C.A,1.8,size=7)
    d.poly([(145,231),(145,304),(636,304),(636,68),(616,68)],WARN,2.2,"6 4"); d.text(390,293,"travels over a noisy link",12,600,WARN); return d.out("CRC encoder and decoder: both sides use the same divisor")
def d_ppp(): return frame([("Flag","1 byte",1.1,"d"),("Address","1 byte",1.15,"h"),("Control","1 byte",1.1,"h"),("Protocol","1 or 2 bytes",1.25,"h"),("Payload + padding","up to 1500 bytes",2.6,""),("FCS","2 or 4 bytes",1.15,"h"),("Flag","1 byte",1.1,"d")],"PPP frame",name="ppp",h=50)
def d_pppst():
    d=D(W,196,"ppp phases"); P=dict(Dead=(4,16),Establish=(250,16),Authenticate=(496,16),Network=(496,130),Open=(250,130),Terminate=(4,130)); w_,h=142,44
    for t,(x,y) in P.items(): d.box(x,y,w_,h,t,C.A if t=="Open" else C.T,C.A,14,700,WHITE if t=="Open" else INK)
    d.arrow(146,38,248,38); d.text(197,26,"carrier found",11.5,500,GREY); d.arrow(392,38,494,38); d.text(443,26,"options agreed",11.5,500,GREY)
    d.arrow(567,60,567,128); d.text(560,95,"password OK",11.5,500,GREY,"end"); d.arrow(496,152,394,152); d.text(445,140,"IP is set up",11.5,500,GREY); d.arrow(250,152,148,152); d.text(199,140,"finished",11.5,500,GREY); d.arrow(75,130,75,62); d.text(84,95,"carrier dropped",11.5,500,GREY,"start"); return d.out("Life of a PPP connection. Data flows in the Open phase.")
def d_tax():
    d=D(W,206,"taxonomy"); d.box(196,2,250,36,"Multiple-access protocols",C.A,None,14,700,WHITE)
    for x,t,s_,L in((2,"Random access","anyone may try",["ALOHA","CSMA","CSMA/CD","CSMA/CA"]),(222,"Controlled access","ask permission first",["Reservation","Polling","Token passing"]),(442,"Channelization","share the bandwidth",["FDMA","TDMA","CDMA"])):
        d.line(321,38,x+99,62,C.M,2); d.box(x,62,198,46,t,C.T,C.A,14,700,sub=s_)
        for i,n in enumerate(L):
            if len(L)==4: xx,yy=x+(i%2)*101,120+(i//2)*38; ww=97
            else: xx,yy=x+(0 if i<2 else 50)+(i%2)*101,120+(i//2)*38; ww=97
            d.box(xx,yy,ww,31,n,WHITE,C.A,12)
    return d.out("Three families of multiple-access protocols")
def d_coll():
    d=D(W,218,"collision"); X=[(70,"A"),(240,"B"),(400,"C"),(572,"D")]
    for x,t in X: d.box(x-22,2,44,28,t,C.A if t in"AC" else WHITE,C.A,14,700,WHITE if t in"AC" else INK); d.line(x,30,x,206,LINE,1.4,"4 4")
    y=lambda t:48+t*26
    d.poly([(70,y(0)),(572,y(4.6)),(572,y(5.6)),(70,y(4.15))],C.A,0,head=False) if False else None
    d.arrow(70,y(0),400,y(3),C.A,2.4); d.arrow(400,y(1.7),70,y(4.7),WARN,2.4); d.arrow(400,y(1.7),572,y(3.3),WARN,2.4)
    d.text(58,y(0),"t_{1}",13,700,C.A,"end"); d.text(412,y(1.7)-7,"t_{2}",13,700,WARN,"start"); d.text(412,y(3)+7,"t_{3}",13,700,BAD,"start"); d.text(58,y(4.7),"t_{4}",13,700,BAD,"end")
    d.circle(400,y(3),6,BAD); d.circle(70,y(4.7),6,BAD); d.text(200,y(.72),"A’s first bit",12,600,C.A); d.text(200,y(4.6),"C’s first bit",12,600,WARN)
    d.text(438,y(3)+7,"C notices, stops",12,600,BAD,"start"); d.text(84,y(4.7)+16,"A notices, stops",12,600,BAD,"start"); return d.out("Time runs downwards. A starts at t₁. C still hears silence, so it starts at t₂.")
def d_cdflow():
    d=D(W,500,"csma cd flow"); cx=236
    d.box(cx-105,2,210,32,"Station has a frame to send",C.A,None,13,700,WHITE,r=16); d.arrow(cx,34,cx,52); d.box(cx-50,54,100,30,"K = 0",C.T,C.A,13.5); d.arrow(cx,84,cx,106); d.box(cx-120,108,240,42,"Sense the channel",C.T,C.A,13.5,sub="using a persistence method"); d.arrow(cx,150,cx,172)
    d.box(cx-120,174,240,42,"Transmit and listen together",C.T,C.A,13.5); d.arrow(cx,216,cx,238); d.dia(cx,268,196,58,"Collision?",WARNT,WARN,13.5)
    d.arrow(cx+98,268,cx+196,268,GOOD,2.2); d.text(cx+142,257,"no",12.5,700,GOOD); d.box(cx+198,250,130,36,"Success",GOODT,GOOD,14,700,GOOD)
    d.arrow(cx,297,cx,322,BAD,2.2); d.text(cx+12,309,"yes",12.5,700,BAD,"start"); d.box(cx-120,324,240,42,"Send jamming signal",BADT,BAD,13.5,sub="then K = K + 1"); d.arrow(cx,366,cx,388); d.dia(cx,418,196,58,"K < 15?",WARNT,WARN,13.5)
    d.arrow(cx+98,418,cx+196,418,BAD,2.2); d.text(cx+142,407,"no",12.5,700,BAD); d.box(cx+198,400,130,36,"Abort",BADT,BAD,14,700,BAD)
    d.arrow(cx,447,cx,464,GOOD,2.2); d.text(cx+12,455,"yes",12.5,700,GOOD,"start"); d.box(cx-150,466,300,32,"Pick R from 0 to 2^{K} − 1, wait R × T_{fr}",C.T,C.A,13)
    d.poly([(cx-150,482),(26,482),(26,129),(cx-122,129)],C.A,2); d.text(36,300,"try again",12,600,C.A,"start"); 
    d.lines(cx+205,130,"K = number of attempts\nR = random number\nT_{fr} = time to send one frame",12,500,GREY,"start"); return d.out("Flow diagram of CSMA/CD")
def d_twotp():
    d=D(W,186,"two tp"); 
    for i,(t,a,b,c) in enumerate((("1  A starts sending",0,.94,C.A),("2  Just before it arrives, B starts too",1,.94,WARN),("3  The news of the collision travels back",2,0,BAD))):
        y=22+i*56; d.box(196,y-13,34,28,"A",C.A,None,13.5,700,WHITE); d.box(606,y-13,34,28,"B",WHITE,C.A,13.5,700); d.line(231,y,605,y,LINE,5)
        d.lines(0,y,t.replace("arrives, ","arrives,\n").replace("collision ","collision\n"),12.5,600,INK,"start")
        if i==0: d.arrow(233,y,570,y,C.A,3.4); d.text(400,y-13,"takes T_{p}",12,600,C.A)
        if i==1: d.line(233,y,560,y,C.A,3.4); d.arrow(604,y,574,y,WARN,3.4); d.cross(567,y,7); d.text(400,y-13,"collision at the far end",12,600,BAD)
        if i==2: d.arrow(566,y,235,y,BAD,3.4); d.text(400,y-13,"takes T_{p} again",12,600,BAD)
    d.text(321,178,"A must still be sending when the news comes back: T_{fr} ≥ 2 × T_{p}",13,700); return d.out()
def d_persist():
    d=D(W,350,"persistence"); 
    def ttl(x,t,s_): d.text(x,9,t,13.5,700); d.text(x,27,s_,11.5,400,GREY)
    # 1-persistent
    x=92; ttl(x,"1-persistent","stare until free"); d.arrow(x,42,x,64); d.dia(x,94,124,56,"Channel?",WARNT,WARN,12.5); d.poly([(x+62,94),(x+86,94),(x+86,52),(x+4,52)],BAD,1.8); d.text(x+66,82,"busy",11.5,700,BAD,"start") if False else d.text(x+72,106,"busy",11.5,700,BAD)
    d.arrow(x,122,x,158,GOOD,2); d.text(x+9,140,"idle",11.5,700,GOOD,"start"); d.box(x-56,160,112,34,"Send now",GOODT,GOOD,13,700,GOOD)
    # non-persistent
    x=292; ttl(x,"Non-persistent","go away, come back later"); d.arrow(x,42,x,64); d.dia(x,94,124,56,"Channel?",WARNT,WARN,12.5); d.arrow(x,122,x,158,GOOD,2); d.text(x+9,140,"idle",11.5,700,GOOD,"start"); d.box(x-56,160,112,34,"Send now",GOODT,GOOD,13,700,GOOD)
    d.arrow(x-62,94,x-76,94,BAD,0.1) if False else None; d.box(x+60,120,68,47,"Wait a\nrandom\ntime",WHITE,C.A,11); d.poly([(x+62,94),(x+94,94),(x+94,118)],BAD,1.8); d.text(x+80,83,"busy",11.5,700,BAD); d.poly([(x+128,143),(x+140,143),(x+140,52),(x+4,52)],C.A,1.8)
    # p-persistent
    x=516; ttl(x,"p-persistent","wait, then toss a coin"); d.arrow(x,42,x,64); d.dia(x,94,124,56,"Channel?",WARNT,WARN,12.5); d.poly([(x+62,94),(x+88,94),(x+88,52),(x+4,52)],BAD,1.8); d.text(x+74,106,"busy",11.5,700,BAD)
    d.arrow(x,122,x,144,GOOD,2); d.text(x+9,132,"idle",11.5,700,GOOD,"start"); d.dia(x,174,124,58,"R ≤ p ?",WARNT,WARN,12.5); d.arrow(x,203,x,230,GOOD,2); d.text(x+9,216,"yes",11.5,700,GOOD,"start"); d.box(x-50,232,100,32,"Send now",GOODT,GOOD,13,700,GOOD)
    d.poly([(x+62,174),(x+88,174),(x+88,286)],BAD,1.8); d.text(x+74,186,"no",11.5,700,BAD); d.box(x+18,288,106,34,"Wait one slot",WHITE,C.A,12); d.poly([(x+18,305),(x-30,305)],C.A,1.8); d.dia(x-88,305,112,50,"Channel?",WARNT,WARN,12)
    d.poly([(x-88,280),(x-88,174),(x-64,174)],GOOD,1.8); d.text(x-94,240,"idle",11.5,700,GOOD,"end"); d.poly([(x-144,305),(x-178,305)],BAD,1.8); d.text(x-160,293,"busy",11.5,700,BAD); d.box(x-292,286,112,38,"Back off, as if\na collision",BADT,BAD,11.5,600,BAD)
    d.text(x-30,341,"R = random number from 0 to 1",11.5,500,GREY); d.line(192,6,192,206,"#E6EAF0",1.2); d.line(418,6,418,170,"#E6EAF0",1.2) if False else None; return d.out("What each method does when the channel is busy or idle")
def d_caflow():
    d=D(W,470,"csma ca flow"); cx=230
    d.box(cx-105,2,210,30,"Station has a frame to send",C.A,None,13,700,WHITE,r=15); d.arrow(cx,32,cx,45); d.box(cx-50,47,100,26,"K = 0",C.T,C.A,13.5); d.arrow(cx,73,cx,88); d.dia(cx,114,180,50,"Channel idle?",WARNT,WARN,13); d.poly([(cx+90,114),(cx+124,114),(cx+124,81),(cx+5,81)],BAD,1.8); d.text(cx+107,126,"no",12,700,BAD)
    d.arrow(cx,139,cx,157,GOOD,2.2); d.text(cx+11,147,"yes",12,700,GOOD,"start"); d.box(cx-120,159,240,30,"Wait IFS (a fixed short time)",C.T,C.A,13); d.arrow(cx,189,cx,203); d.box(cx-120,205,240,42,"Pick R from 0 to 2^{K} − 1",C.T,C.A,13,sub="count down R slots, pause if busy"); d.arrow(cx,247,cx,261); d.box(cx-120,263,240,30,"Send the frame, start a timer",C.T,C.A,13); d.arrow(cx,293,cx,307)
    d.dia(cx,334,190,52,"ACK in time?",WARNT,WARN,13); d.arrow(cx+95,334,cx+198,334,GOOD,2.2); d.text(cx+146,323,"yes",12,700,GOOD); d.box(cx+200,317,130,34,"Success",GOODT,GOOD,14,700,GOOD); d.arrow(cx,360,cx,377,BAD,2.2); d.text(cx+11,368,"no",12,700,BAD,"start"); d.box(cx-60,379,120,26,"K = K + 1",BADT,BAD,13.5); d.arrow(cx,405,cx,418); d.dia(cx,443,180,48,"K > limit?",WARNT,WARN,13)
    d.arrow(cx+90,443,cx+198,443,BAD,2.2); d.text(cx+146,432,"yes",12,700,BAD); d.box(cx+200,426,130,34,"Abort",BADT,BAD,14,700,BAD); d.poly([(cx-90,443),(28,443),(28,114),(cx-92,114)],C.A,2); d.text(cx-104,431,"no",12,700,C.A); d.text(38,280,"try again",12,600,C.A,"start")
    for y,n,t in((174,"1","interframe space"),(226,"2","contention window"),(278,"3","acknowledgment")): d.circle(cx+148,y,11,WARN); d.text(cx+148,y,n,12.5,700,WHITE); d.text(cx+166,y,t,12.5,600,WARN,"start")
    return d.out("Flow diagram of CSMA/CA. The three orange numbers are the three strategies.")
def d_nav():
    d=D(W,268,"nav"); X=[(70,"Source"),(250,"Destination"),(500,"All other stations")]
    for x,t in X: d.tag(x,13,t,C.A,WHITE,12.5); d.line(x,27,x,262,C.M,2)
    def br(x,y1,y2,t,s_=-1): d.line(x+s_*9,y1,x+s_*9,y2,WARN,2.2); d.text(x+s_*15,(y1+y2)/2,t,11.5,700,WARN,"end" if s_<0 else "start")
    br(70,36,64,"DIFS"); d.arrow(72,66,248,80,C.A,2.2); d.text(160,62,"RTS",12.5,700,C.A); br(250,82,100,"SIFS",1); d.arrow(248,102,72,116,GOOD,2.2); d.text(160,98,"CTS",12.5,700,GOOD); br(70,118,136,"SIFS")
    d.poly([(72,138),(248,152),(248,190),(72,176)],C.A,0,head=False) if False else None; d.path("M72 138L248 150L248 192L72 180Z",C.A,1.6,C.T); d.text(160,165,"Data",14,700); br(250,194,212,"SIFS",1); d.arrow(248,214,72,228,GOOD,2.2); d.text(160,210,"ACK",12.5,700,GOOD)
    d.rect(448,104,104,126,SOFT,GREY,6,1.4,"5 4"); d.lines(500,166,"NAV\nstay silent",13,700,INK); d.arrow(252,103,446,107,GOOD,1.6,"3 4",size=6); d.text(362,93,"everyone hears CTS too",11.5,500,GREY); d.text(500,248,"channel free again",11.5,600,GOOD,halo=True); return d.out("RTS = request to send, CTS = clear to send, SIFS = a very short wait, DIFS = a longer wait")
def d_res():
    d=D(W,146,"reservation"); 
    def rf(x,b,lab):
        for i,c in enumerate(b): on=c=="1"; d.rect(x+i*20+.6,52,18.8,38,WARN if on else WHITE,WARN if on else GREY,2,1.2); d.text(x+i*20+10,71,c,13,700,WHITE if on else GREY); d.text(x+i*20+10,42,str(i+1),10.5,500,GREY)
        d.text(x+50,102,lab,11,500,GREY)
    d.line(0,90,642,90,INK,1.4); rf(2,"10110","reservation"); 
    for x,t in((108,"Station 1"),(196,"Station 3"),(284,"Station 4")): d.box(x,52,84,38,t,C.T,C.A,12.5,r=3)
    rf(374,"10000","reservation"); d.box(480,52,84,38,"Station 1",C.T,C.A,12.5,r=3); rf(540+28,"000"+"","") if False else None
    d.text(238,102,"data frames, in order",11,500,GREY); d.text(522,102,"data",11,500,GREY); d.arrow(570,71,636,71,GREY,1.6); d.text(603,60,"time",11,500,GREY); d.text(321,16,"5 stations, so 5 small slots: write 1 if you want to send",12.5,600); d.text(321,130,"Stations 1, 3 and 4 booked first. Next time only station 1 booked.",12,500,GREY); return d.out("Reservation")
def d_poll():
    d=D(W,232,"polling"); a=Mini(d,-4,"Select: primary wants to send","","",224,lx=60,rx=262,names=("Primary","Secondary B")); a.go(70,lab="SEL"); a.back(104,lab="ACK (ready)"); a.go(138,lab="Data"); a.back(172,lab="ACK")
    d.text(486,9,"Poll: primary wants to receive",13.5,700); X=[(380,"Primary"),(500,"A"),(604,"B")]
    for x,t in X: d.tag(x,36,t,C.A,WHITE,11); d.line(x,48,x,224,C.M,2)
    def ar(x1,y1,x2,y2,t,c,ds=None): d.arrow(x1,y1,x2,y2,c,1.7,ds,size=7); d.text((x1+x2)/2,(y1+y2)/2-12,t,11,600,c)
    ar(382,68,498,78,"POLL",C.A); ar(498,96,382,106,"NAK: nothing",BAD,"5 4"); ar(382,126,602,140,"POLL",C.A); ar(602,158,382,172,"Data",GOOD,"5 4"); ar(382,190,602,204,"ACK",C.A); d.line(321,4,321,224,"#E6EAF0",1.2); return d.out("Polling: everything goes through the primary")
def d_token():
    d=D(W,216,"token")
    def nd(x,y,t,r=14): d.circle(x,y,r,C.T,C.A,1.8); d.text(x,y,t,12.5,700)
    def ring(cx,cy,r,off=0,col=None,dash=None,arr=True):
        for i in range(4):
            a1=math.radians(-90+i*90+17+off); a2=math.radians(-90+(i+1)*90-17-off); p1=(cx+r*math.cos(a1),cy+r*math.sin(a1)); p2=(cx+r*math.cos(a2),cy+r*math.sin(a2))
            d.path(f"M{p1[0]:.1f} {p1[1]:.1f}A{r} {r} 0 0 1 {p2[0]:.1f} {p2[1]:.1f}",col or C.A,2,"none",dash)
            if arr: d.head(p2[0],p2[1],a2+math.pi/2,col or C.A,8)
    N="ABCD"; P=lambda cx,cy,r:[(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)]
    for k,(cx,t) in enumerate(((80,"Physical ring"),(240,"Dual ring"),(402,"Bus ring"),(562,"Star ring"))):
        d.text(cx,10,t,13,700); cy=108; r=58
        if k==0: ring(cx,cy,r); [nd(*q_,n) for q_,n in zip(P(cx,cy,r),N)]; d.box(cx+20,cy-62,44,20,"token",WARN,None,10.5,700,WHITE,r=4)
        if k==1: ring(cx,cy,r); ring(cx,cy,r-15,14,GREY,"4 4",False); [nd(*q_,n) for q_,n in zip(P(cx,cy,r),N)]
        if k==2:
            d.line(cx-70,cy,cx+70,cy,INK,4)
            for i,n in enumerate(N): x=cx-54+i*36; d.line(x,cy,x,cy-30,C.A,1.8); nd(x,cy-44,n,13)
            d.path(f"M{cx-54} {cy+10}C{cx-54} {cy+60},{cx+54} {cy+60},{cx+54} {cy+12}",C.A,1.8,"none","5 4"); d.head(cx+54,cy+10,-math.pi/2,C.A,7); d.text(cx,cy+64,"logical ring",11,500,GREY)
        if k==3:
            for q_ in P(cx,cy,r): d.line(cx,cy,*q_,C.A,1.8)
            d.box(cx-20,cy-13,40,26,"Hub",C.A,None,12,700,WHITE); [nd(*q_,n) for q_,n in zip(P(cx,cy,r),N)]
    d.text(321,204,"In all four, the token visits the stations in the order A, B, C, D, A ...",12,500,GREY); return d.out("Token passing: a logical ring on four different physical layouts")
def pair(data,gen,recv=None,rt="Receiver: divide the codeword",names=("Sender: add zeros, then divide",)):
    r=crc_rem(data,gen); w2=recv or (data+r)
    return '<div class="cols crc">'+f'<div>{crc_svg(data,gen,True,names[0])}</div><div>{crc_svg(w2,gen,False,rt)}</div></div>'
def walk(data,gen):
    bits,q_,rows,rem=crc_steps(data,gen); k=len(gen); o=[]
    for j,(i,cur,sub_,res_) in enumerate(rows):
        nb=bits[i+k] if i+k<len(bits) else None
        s_=f"<b>{cur}</b> starts with <b>{cur[0]}</b>, so XOR with {'the divisor '+gen if cur[0]=='1' else 'zeros '+'0'*k}. Result 0{res_}. Drop the first 0"
        o.append(s_+(f" and bring down the next bit, {nb}. Now we have <b>{res_+nb}</b>." if nb is not None else f". No bits are left, so <b>{res_}</b> is the remainder."))
    return ol(*o)

# ============================================================ content
def html():
    theme(4); h=""
    # ------------------------------------------------ 4.1
    h+=topic("4.1","Framing: byte stuffing and bit stuffing","4–12")
    h+=idea(p("The physical layer only sends a long stream of bits. Where does one message end and the next one begin? The data-link layer puts the bits into envelopes called <b>frames</b>. That is <b>framing</b>.")+p("Each frame starts and ends with a special mark called a <b>flag</b>. But what if the same mark appears <b>inside the data</b>? The receiver would think the frame is over. <b>Stuffing</b> solves this problem."))
    h+=q("Framing: character-oriented and bit-oriented",10,"6–12","Define Framing. Explain character-oriented framing and bit-oriented framing. / Differentiate between bit stuffing and byte stuffing with suitable examples.")
    h+=ans(p("<b>Framing</b> means dividing the stream of bits into frames with clear boundaries, and adding the sender and receiver addresses.")
      +p("<b>Why not send the whole message in one frame?</b> One wrong bit would force the whole message to be sent again. With small frames only one frame is resent, flow control is easier, and other stations also get a turn.")
      +ul("<b>Fixed-size framing:</b> all frames have the same size, so no mark is needed (ATM cells).","<b>Variable-size framing:</b> frames differ in size, so the start and end must be marked. There are two ways:")+d_frames()
      +tbl(["Point","Character-oriented (byte)","Bit-oriented"],[["Data is seen as","8-bit characters","Just a sequence of bits"],["Flag","One special byte","The pattern 01111110"],["Problem","The flag byte may appear in the data","01111110 may appear in the data"],["Solution","<b>Byte stuffing:</b> add an ESC byte before every FLAG or ESC","<b>Bit stuffing:</b> add a 0 after five 1s in a row"],["Extra added","8 bits each time","1 bit each time"],["Example","A FLAG B → A <b>ESC</b> FLAG B","0111111 → 011111<b>0</b>1"],["Used in","PPP","HDLC"]],"",[18,43,39])+d_byte()+d_bit())
    h+=trap(p("Bit stuffing adds the 0 after five 1s <b>whatever the next bit is</b>, even if the next bit is already 0. In a comparison question, give one byte example <b>and</b> one bit example."))
    h+=q("Need for byte stuffing and unstuffing",4,"4–6","Justify the need for Byte stuffing and unstuffing.")
    h+=ans(p("In character-oriented framing a frame looks like FLAG, header, data, trailer, FLAG. Text never contained the flag character. But <b>pictures, audio and video can contain any byte</b>, including one equal to FLAG. Then the receiver would stop in the middle of the frame.")
      +tbl(["Step","What it looks like"],[["Data","A FLAG B ESC C"],["Sent without stuffing","FLAG  A  FLAG ... <span class='no'>the receiver stops after A</span>"],["Sent with stuffing","FLAG  A  <b>ESC</b> FLAG  B  <b>ESC</b> ESC  C  FLAG"],["After unstuffing","A FLAG B ESC C <span class='ok'>same as the data</span>"]],"tight",[30,70])
      +ul("<b>Sender (stuffing):</b> put ESC before every FLAG and before every ESC in the data.","<b>Receiver (unstuffing):</b> on seeing ESC, remove it and take the next byte as plain data.")+p("<b>Drawbacks:</b> it adds whole bytes, and it does not suit 16-bit or 32-bit characters such as Unicode. So bit-oriented framing is used."))
    h+=num("Byte-stuff and unstuff a payload",1,"6","i. Byte-stuff the following frame payload in which E is the escape byte, F is the flag byte, D is a data byte other than an escape or a flag character: D E D D F D D E E D F D. ii. Unstuff the frame payload: E E D E F D D E F E E D D D.")
    h+=p("<b>i. Stuffing:</b> put an extra E before every E and every F.")+work("Payload :  D   E   D D   F   D D   E   E   D   F   D","Stuffed :  D  <b>E</b>E   D D  <b>E</b>F   D D  <b>E</b>E  <b>E</b>E   D  <b>E</b>F   D")
    h+=p("<b>ii. Unstuffing:</b> read from the left. When you see E, drop it and keep the next byte as it is.")+work("Received:  <b>E</b>E   D  <b>E</b>F   D D  <b>E</b>F  <b>E</b>E   D D D","Result  :   E   D   F   D D   F   E   D D D")
    h+=num("Bit stuffing",1,"6","Illustrate the bit stuffing at the sender and bit unstuffing at the receiver for the data “0001111111001111101000”. What are the advantages of bit stuffing over byte stuffing.")
    h+=work("Data    :  000 11111   11 00 11111   01000        <i>22 bits</i>","Stuffed :  000 11111 <b>0</b> 11 00 11111 <b>0</b> 01000        <i>24 bits</i>","Receiver:  remove the 0 after every five 1s, and get the data back")
    h+=res("Sent: 000111110110011111001000")+p("<b>Advantages over byte stuffing:</b> adds only 1 bit instead of 8, works on any bit pattern, does not depend on character codes, and is easy to do in hardware.")
    h+=num("Bit unstuffing",1,"7","Discuss the variable size framing techniques. Unstuff the following frame payload: 00011111000001111101110100111011111000001111")
    h+=p("Rule: after five 1s in a row, delete the next 0. The deleted zeros are marked.")+work("Received:  000 11111<b>[0]</b> 0000 11111<b>[0]</b> 11101001110 11111<b>[0]</b> 00001111","Result  :  000 11111    0000 11111    11101001110 11111    00001111")+res("00011111000011111111010011101111100001111 &ensp;(44 bits came, 3 zeros removed, 41 bits left)")+end()
    # ------------------------------------------------ 4.2
    h+=topic("4.2","Types of errors","6")
    h+=idea(p("Noise on the wire <b>flips bits</b>: a 1 becomes 0, or a 0 becomes 1. If one bit flips, it is a <b>single-bit error</b>. If several bits flip together, it is a <b>burst error</b>."))
    h+=q("Single-bit and burst errors",2,"6","Explain the types of errors in data transmission.")
    h+=ans(d_err()+tbl(["Point","Single-bit error","Burst error"],[["Meaning","Only 1 bit of the data unit changes","2 or more bits change"],["Length","1","Counted from the first to the last wrong bit. Bits in between may be correct"],["How common","Rare in serial transmission, because the noise must be very short","More common, because noise usually lasts longer than one bit"]],"",[18,38,44])
      +p("<b>How noise affects speed:</b> noise lasting 1/100 second damages 10 bits at 1 kbps, but 10,000 bits at 1 Mbps. Faster links suffer longer bursts.")
      +p("<b>Redundancy</b> means adding extra bits so that errors can be found. <b>Detection</b> only asks “is there an error?”. <b>Correction</b> must also find <b>how many</b> bits are wrong and <b>where</b>, so it is harder."))+end()
    # ------------------------------------------------ 4.3
    h+=topic("4.3","Block coding and error detection","6")
    h+=idea(p("Make a <b>list of allowed words</b>. The sender only sends words from this list. If the word that arrives is <b>not in the list</b>, something went wrong on the way. A dictionary finds spelling mistakes in the same way."))
    h+=q("How block coding detects errors",4,"6","Delineate the process of error detection in block coding. / Describe block coding and how can errors be detected by using block coding?")
    h+=ans(p("In <b>block coding</b> the message is divided into blocks of <b>k</b> bits called <b>datawords</b>. We add <b>r</b> extra bits to make <b>codewords</b> of <b>n = k + r</b> bits. There are 2<sup>n</sup> possible words, but only <b>2<sup>k</sup> valid codewords</b>.")+d_block()
      +ol("The generator turns each dataword into a codeword.","The codeword may change on the way.","The receiver checks the received word against the list of valid codewords.","If it is in the list, it is accepted and the dataword is taken out. If not, it is discarded.")
      +p("<b>Example:</b> k = 2, n = 3","li")+tbl(["Dataword","00","01","10","11"],[["Codeword","000","011","101","110"]],"tight",[32,17,17,17,17])+p("The sender wants to send 01, so it sends <b>011</b>:")
      +tbl(["Received","In the list?","Result"],[["011","Yes","Accepted, dataword 01. <span class='ok'>Correct</span>"],["111 (1 bit wrong)","No","Error detected, discarded. <span class='ok'>Correct</span>"],["000 (2 bits wrong)","Yes","Accepted as 00. <span class='no'>Error not detected</span>"]],"tight",[28,20,52])+p("So a code detects only the kind of errors it was designed for. This one detects <b>one</b> wrong bit."))
    h+=sub("Parity-check code: the simplest block code (in your syllabus)")
    h+=p("Add <b>one extra bit</b> so that the number of 1s becomes <b>even</b>.")+tbl(["Dataword","Number of 1s","Parity bit","Codeword sent"],[["1011","3, odd","<b>1</b>","10111"],["1001","2, even","<b>0</b>","10010"]],"tight",[25,25,25,25])
    h+=p("The receiver counts the 1s again. Even means accept, odd means error. It finds <b>any odd number</b> of errors (1, 3, 5 ...) but misses an even number, because two flips cancel each other. Its minimum Hamming distance is 2.")+end()
    # ------------------------------------------------ 4.4
    h+=topic("4.4","Hamming distance","4–8")
    h+=idea(p("Put two words of the same length one below the other and <b>count the places where they differ</b>. That count is the Hamming distance. If all allowed words are far apart from each other, a few wrong bits can never turn one allowed word into another."))
    h+=d_hd()
    h+=q("Meaning, importance and simple problems",3,"6–8","Discuss the hamming distance. How important it is for error detection. Find the Hamming distance d (10101, 11110). / What is the Hamming distance for each of the following codewords? i. d (10000, 00000) ii. d (10101, 10000) iii. d (00000, 11111) iv. d (00000, 00000)")
    h+=ans(p("The <b>Hamming distance</b> d(x, y) between two words of the same size is the <b>number of positions in which they differ</b>. To find it, XOR the two words and count the 1s.")
      +tbl(["Question","XOR","Distance"],[[f"d ({a}, {b})","".join(str(int(x!=y)) for x,y in zip(a,b)),f"<b>{hd(a,b)}</b>"] for a,b in(("10000","00000"),("10101","10000"),("00000","11111"),("00000","00000"),("10101","11110"))],"tight",[42,32,26])
      +p("<b>Why it is important</b>")+ul("The distance between the sent and the received word is the <b>number of wrong bits</b>.","<b>d<sub>min</sub></b> is the smallest distance between any two valid codewords. If fewer than d<sub>min</sub> bits change, the received word cannot be another valid codeword, so the error is <b>always detected</b>."))
    h+=fm("To <b>detect</b> s errors: d<sub>min</sub> = s + 1","To <b>correct</b> t errors: d<sub>min</sub> = 2t + 1",where="Turned around: detects d<sub>min</sub> − 1 errors, corrects (d<sub>min</sub> − 1) / 2 errors, rounded down")
    def pairs(c): return tbl(["Pair","Distance"],[[f"{c[i]}, {c[j]}",(f"<b>{hd(c[i],c[j])}</b>" if hd(c[i],c[j])==dmin(c) else str(hd(c[i],c[j])))] for i in range(4) for j in range(i+1,4)],"tight",[72,28])
    h+=num("Find d<sub>min</sub> and what the code can do",3,"4–6","Consider a binary code that contains 4 valid code words: 01110000, 11101011, 10101111, and 11110001. i) Calculate the minimum Hamming distance (d_min) between the code words. ii) Calculate the maximum number of erroneous bits that can be corrected by the code. Calculate the maximum number of errors that can be detected by the code.")
    h+=p("With 4 codewords there are 6 pairs. Find all 6 distances and take the smallest.")+cols(sub("Jan 2026")+pairs(C1)+p("d<sub>min</sub> = <b>2</b>. Detects 2 − 1 = <b>1</b> error. Corrects (2 − 1)/2 = 0.5, so <b>0</b> errors."),sub("Aug 2024 (Cyber): 00000, 01011, 10101, 11110")+pairs(C2)+p("d<sub>min</sub> = <b>3</b>. Detects 3 − 1 = <b>2</b> errors. Corrects (3 − 1)/2 = <b>1</b> error."))
    h+=p("<b>Aug 2025 (Cyber):</b> codewords 1110, 1111, 0101, 1010. What d<sub>min</sub> is needed? To <b>detect two</b> errors, 2 + 1 = <b>3</b>. To <b>correct two</b> errors, 2 × 2 + 1 = <b>5</b>. The given code has d<sub>min</sub> = 1 (1110 and 1111 differ in one place), so it can guarantee neither.")+end()
    # ------------------------------------------------ 4.5
    h+=topic("4.5","Hamming code: finding and fixing one wrong bit","6–8")
    h+=idea(p("Put three <b>check bits</b> at positions 1, 2 and 4. Each one watches a different group of positions. If a bit flips, some checks fail, and <b>adding the numbers of the failed checks gives the position of the wrong bit</b>. If checks 2 and 4 fail, bit 6 is wrong. Beautiful."))
    h+=fm("2<sup>r</sup> ≥ m + r + 1",where="m = data bits, r = check bits. For m = 4, r = 3 works: 8 ≥ 8. So 4 data bits become 7 bits.")
    h+=q("Hamming code for 1101",2,"6","Consider Alice wants to securely transmit a 4-bit message 1101 to Bob over an unreliable communication channel. She decides to encode the message using Hamming code before transmission. Calculate the hamming code to ensure error detection during transmission.")
    h+=ans(ol("m = 4, so r = 3 check bits are needed, and the codeword has 7 bits.","Number the positions from <b>right to left</b>, 7 to 1. Check bits go to 1, 2, 4. Data bits go to 7, 6, 5, 3.","Use <b>even parity</b>: each check bit makes the number of 1s in its group even.")+d_watch()
      +tbl(["Check bit","Group","Data bits in the group","Number of 1s","Value"],[["P1","1, 3, 5, 7","1, 0, 1","2, already even","<b>0</b>"],["P2","2, 3, 6, 7","1, 1, 1","3, odd","<b>1</b>"],["P4","4, 5, 6, 7","0, 1, 1","2, already even","<b>0</b>"]],"tight",[15,20,28,22,15])+res("Codeword = 1 1 0 <u>0</u> 1 <u>1</u> <u>0</u> = 1100110")
      +p("<b>Bob checks it.</b> Suppose bit 6 flips on the way, so he receives <b>1000110</b>:")+work("check 1 (bits 1,3,5,7) = 0,1,0,1   even   <i>passes</i>   0","check 2 (bits 2,3,6,7) = 1,1,0,1   odd    <b>fails</b>    1","check 4 (bits 4,5,6,7) = 0,0,0,1   odd    <b>fails</b>    1","","failed checks 2 + 4 = <b>6</b>, so bit 6 is wrong. Flip it: 1100110, data 1101"))
    h+=q("Hamming code for 1110, and correct the error",1,"8","Generate the Hamming code for the message 1110 and solve the error.")
    h+=ans(p("Data bits: position 7 = 1, position 6 = 1, position 5 = 1, position 3 = 0.")+work("P1 checks 3,5,7 = 0,1,1   even, so P1 = <b>0</b>","P2 checks 3,6,7 = 0,1,1   even, so P2 = <b>0</b>","P4 checks 5,6,7 = 1,1,1   odd,  so P4 = <b>1</b>")+res("Codeword = 1111000")+p("The question gives no received word, so <b>assume one error</b>. Say bit 5 flips and 1101000 arrives:")+work("check 1 (1,3,5,7) = 0,0,0,1   odd    <b>fails</b>    1","check 2 (2,3,6,7) = 0,0,1,1   even   <i>passes</i>   0","check 4 (4,5,6,7) = 1,0,1,1   odd    <b>fails</b>    1","","failed checks 1 + 4 = <b>5</b>, so bit 5 is wrong. Corrected: 1111000, data 1110"))
    h+=trap(p("Say which way you number the bits. Numbered from left to right, 1101 gives 1010101 and 1110 gives 0010110. Both ways are correct if you state the direction."))+end()
    # ------------------------------------------------ 4.6
    h+=topic("4.6","Cyclic codes: CRC encoder and decoder","5–9")
    h+=idea(p("Sender and receiver share a secret <b>divisor</b>. The sender adds a few bits so that the whole number <b>divides exactly</b>. The receiver divides again. Remainder zero means fine. Any other remainder means something changed on the way.")+p("It is like agreeing that every number you send must be divisible by 7. If 50 arrives, you know at once that it is wrong."))
    h+=q("Cyclic code, encoder and decoder",9,"5–9","Define Cyclic Code and explain with neat block diagrams CRC encoder and decoder. / Discuss the design of the CRC encoder and decoder. Also, discuss the performance of CRC.")
    h+=ans(p("A <b>cyclic code</b> is a linear block code in which <b>rotating</b> any codeword gives another codeword. For example, 1011000 rotated left gives 0110001, which is also a codeword. The <b>cyclic redundancy check (CRC)</b> is the cyclic code used in LANs and WANs.")+d_crcbox()
      +cols(p("<b>Encoder</b>")+ol("The dataword has k bits, the codeword n bits, the divisor n − k + 1 bits.","Add <b>n − k zeros</b> to the right of the dataword.","Divide by the divisor using XOR.","Throw the quotient away. Add the <b>remainder</b> to the dataword. This is the codeword."),p("<b>Decoder</b>")+ol("Divide the <b>whole</b> received codeword by the same divisor.","The remainder is called the <b>syndrome</b>.","Syndrome all 0s: accept, the left k bits are the dataword.","Syndrome not 0: discard."))
      +p("<b>Example:</b> dataword 1001, divisor 1011","li")+tbl(["","Division","Result"],[["Encoder","1001<b>000</b> ÷ 1011","remainder 110, codeword <b>1001110</b>"],["Decoder, no error","1001110 ÷ 1011","syndrome 000, accept"],["Decoder, one bit changed","1000110 ÷ 1011","syndrome 011, discard"]],"tight",[30,30,40])
      +p("<b>Performance of CRC</b>")+ul("Detects <b>all single-bit</b> errors.","Detects <b>any odd number</b> of errors if x + 1 is a factor of the generator.","Detects <b>all burst errors</b> up to the degree of the generator, and longer ones with very high probability.","Very fast in hardware (shift registers and XOR gates)."))+end()
    # ------------------------------------------------ 4.7
    h+=topic("4.7","CRC numericals","5–10")
    h+=idea(p("This is the <b>most repeated topic in the entire paper: 18 of 24</b>. It is one method, done again and again. Learn it once, practise it five times, and these marks are yours.")+p("The only new thing is <b>XOR</b>: same bits give 0, different bits give 1. There is no borrowing and no carrying."))
    h+=sub("The method")+ol("If the generator is a polynomial, write it as bits. Put 1 for each power present, 0 for each missing one. x³ + x + 1 = 1x³ + <b>0</b>x² + 1x + 1 = <b>1011</b>.","Add zeros to the data: <b>one less than the number of divisor bits</b>. Divisor of 4 bits, add 3 zeros.","Divide. If the first bit is 1, XOR with the divisor. If it is 0, XOR with all zeros. Then bring down the next bit.","The last remainder is the <b>CRC</b>. <b>Codeword = data + remainder.</b>","At the receiver, divide the codeword. Remainder zero means no error.")
    h+=num("1001 with x³ + x + 1",4,"5–8","Find the codeword for the data word: 1001 and generator: x³+x+1.")
    h+=p("Generator = 1011. Four bits, so add three zeros: 1001<b>000</b>. Follow the steps with your finger on the division:")
    h+='<div class="cols walk">'+f'<div>{crc_svg("1001","1011",True,"Sender",cw=17,lh=19)}</div><div>{walk("1001","1011")}</div></div>'+res("Remainder = 110. Codeword = 1001 + 110 = 1001110")
    h+=keep('<div class="cols walk">'+f'<div>{crc_svg("1001110","1011",False,"Receiver",cw=17,lh=19)}</div><div>'+p("<b>At the receiver</b>, divide the whole codeword 1001110 by the same divisor. Do not add zeros this time.")+p("The remainder is <b>000</b>, so there is no error. The receiver accepts it and takes the first four bits, <b>1001</b>, as the data.")+p("This remainder at the receiver is called the <b>syndrome</b>.")+"</div></div>")
    Q=[("101001111 with 10111",6,"6–10","Given the dataword 101001111 and the divisor 10111, show the generation of the CRC codeword at the sender site and compute the decoding on receiving side to check errors.","101001111","10111","The divisor has 5 bits, so add 4 zeros. This is the most repeated CRC sum of all."),
       ("100100 with 1101",2,"6–7","Using CRC, given the data word 100100 and the divisor is 1101: i. Show the generation of the code word at sender site. ii. Show the checking of code word at receiver site using binary division.","100100","1101","The divisor has 4 bits, so add 3 zeros."),
       ("0110 with 111",1,"6","A sender wants to transmit the dataword 0110 using CRC with generator 111. Determine the codeword.","0110","111","The divisor has 3 bits, so add 2 zeros. The data starts with 0, so the first step uses zeros."),
       ("1010011010 with 10111",1,"9","Draw the block diagram to show the process of encoding and decoding in CRC. Using CRC, given the data word 1010011010 and the divisor is 10111: i. Show the generation of the code word at sender site. ii. Show the checking of code word at receiver site using polynomial division.","1010011010","10111","Draw the block diagram of topic 4.6 first. Then add 4 zeros and divide."),
       ("11100011 with x⁴ + x³ + 1",1,"10","Explain the CRC error detection technique using generator polynomial x⁴+x³+1 and data 11100011. Check whether the transmitted data is erroneous or errorless.","11100011","11001","x⁴ + x³ + 1 = 11001. Add 4 zeros."),
       ("101101 with 1101",1,"6","Describe the concept of error detection using Cyclic Redundancy Check (CRC). Compute the CRC for data word 101101 using the divisor 1101.","101101","1101","Add 3 zeros.")]
    for t,n,m,a,da,ge,nt in Q:
        r=crc_rem(da,ge); h+=keep(num(t,n,m,a),p(nt),pair(da,ge),res(f"Remainder = {r}. Codeword = {da} + {r} = {da+r}"),p("Here the remainder is 0000 because 11100011 is already divisible by 11001. The receiver also gets 0000, so the data is <b>errorless</b>.") if da=="11100011" else "")
    h+=keep(sub("Questions where a bit is changed on the way"),num("1001 with 10011, received 1000110",2,"6","Consider a dataword 1001 and the Generator polynomial 10011. Compute the sent codeword using CRC and also find the syndrome if the received codeword is 1000110."),pair("1001","10011","1000110","Receiver: divide 1000110"),res("Codeword sent = 10011000. Syndrome = 1010, not zero, so the received word is corrupted and discarded."),p("A 5-bit divisor gives an 8-bit codeword, but the paper gives a 7-bit received word. Divide it exactly as given.","small"))
    h+=keep(num("10011101 with x³ + 1, third bit from the left inverted",2,"10","A bit stream 10011101 is transmitted using the standard CRC method. The generator polynomial is x³+1. i. What is the actual bit string transmitted? ii. Suppose the third bit from the left is inverted during transmission. How will receiver detect this error?"),p("x³ + 1 = 1x³ + 0x² + 0x + 1 = <b>1001</b>. Add 3 zeros.")+pair("10011101","1001","10111101100","Receiver: divide 10111101100")+res("Sent: 10011101100. Received: 10111101100. Remainder 100, not zero, so the error is detected."))
    h+=keep(num("1001010111 with x³ + 1, third bit from the right inverted",1,"8","A bit stream 1001010111 is transmitted using the standard CRC method. The generator polynomial is x³+1. i. What is the actual bit string transmitted? ii. Suppose the third bit from the right is inverted during transmission. How will receiver detect this error?"),pair("1001010111","1001","1001010111001","Receiver: divide 1001010111001")+res("Sent: 1001010111101. Received: 1001010111001. Remainder 100, not zero, so the error is detected."))
    h+=keep(num("Data given as a polynomial, bit x¹² corrupted",1,"7","Explain how CRC is used to detect errors. Use generator polynomial X⁴+X³+1 to calculate CRC for data word X¹¹+X⁹+X⁷+X⁵+X³+X. If the X¹² bit of the transmitted frame is corrupted during transmission, perform the CRC division at the receiver and show the resulting remainder."),p("Powers 11, 9, 7, 5, 3, 1 are present, so the data is <b>101010101010</b> (12 bits). Generator = <b>11001</b>. Add 4 zeros. The codeword has 16 bits, x¹⁵ to x⁰, so x¹² is the <b>4th bit from the left</b>.")+pair("101010101010","11001","1011101010100011","Receiver: divide the changed word")+res("Sent: 1010101010100011. After the error the remainder is 0011, not zero, so the error is detected."))
    h+=trap(p("Three usual mistakes: adding too many zeros (it is divisor bits <b>minus one</b>), forgetting to write 0 for a <b>missing power</b>, and stopping before the <b>last bit</b> has been brought down."))+end()
    # ------------------------------------------------ 4.8
    h+=topic("4.8","CRC-8 and burst errors","6–8")
    h+=idea(p("How good is a generator at catching errors? You only need its <b>highest power, r</b>, and three rules. Four short lines give 8 marks."))
    h+=fm("Burst length L ≤ r : always detected","L = r + 1 : probability = 1 − (1/2)<sup>r − 1</sup>","L > r + 1 : probability = 1 − (1/2)<sup>r</sup>")
    h+=num("CRC-8: x⁸ + x² + x + 1",3,"6–8","Consider CRC-8 x⁸+x²+x+1, and answer the following questions: i) Does it detect a single error? Defend your answer. ii) Does it detect a burst error of size 6? Defend your answer. iii) What is the probability of detecting a burst error of size 9? iv) What is the probability of detecting a burst error of size 15?")
    h+=p("The highest power is 8, so <b>r = 8</b>.")+tbl(["Part","Reason","Answer"],[["i) Single error","The generator has more than one term, and its x⁰ term is 1","<b>Yes</b>, all single-bit errors"],["ii) Burst of 6","6 ≤ 8","<b>Yes</b>, always"],["iii) Burst of 9","9 = r + 1, so 1 − (1/2)<sup>7</sup> = 1 − 1/128","<b>0.9922</b> (99.22%)"],["iv) Burst of 15","15 > r + 1, so 1 − (1/2)<sup>8</sup> = 1 − 1/256","<b>0.9961</b> (99.61%)"]],"",[20,48,32])+end()
    # ------------------------------------------------ 4.9
    h+=topic("4.9","PPP: Point-to-Point Protocol","6")
    h+=idea(p("PPP is the rule for a <b>private road between just two devices</b>, such as your home router and the internet provider. No crowd, no collisions, so its frame is simple. It was asked only once, but it is named in your syllabus."))
    h+=q("PPP frame format",1,"6","Describe each field in the format of a Point-to-Point Protocol (PPP) frame with neat diagram.")
    h+=ans(p("<b>PPP</b> is a byte-oriented data-link protocol used on point-to-point links.")+d_ppp()+tbl(["Field","Value","Use"],[["Flag","01111110","Marks the start and end of the frame"],["Address","11111111","Always the broadcast value, because there are only two devices"],["Control","00000011","Constant. PPP has no flow control and no sequence numbers"],["Protocol","varies","Tells what is in the payload: user data, or a control protocol"],["Payload","up to 1500 bytes","The data. If the flag appears inside, it is byte-stuffed with 01111101"],["FCS","2 or 4 bytes","Frame check sequence: a CRC for error detection"]],"",[14,22,64])
      +d_pppst()+p("<b>PPP gives:</b> framing, link negotiation (LCP), authentication (PAP or CHAP) and network set-up (NCP). <b>It does not give:</b> flow control, or addressing for more than two devices."))+end()
    # ------------------------------------------------ 4.10
    h+=topic("4.10","Multiple access: why, and the three families","4–10")
    h+=idea(p("When 60 students talk at the same time, nobody is heard. On a shared cable or on Wi-Fi it is the same: two stations sending together cause a <b>collision</b>, and both frames are destroyed. <b>Media access (MAC) protocols</b> decide who may speak, and when."))
    h+=q("Need and classification",5,"4–10","Classify multiple-access protocols based on their operational principles, and demonstrate their taxonomy with suitable examples. / Justify the need for MAC protocols with suitable example.")
    h+=ans(p("<b>Need:</b> on a shared (broadcast) link, a MAC protocol decides who can send, when to send, and what to do if the channel is busy or a collision happens. A point-to-point link does not need one.")+d_tax()
      +tbl(["Family","Principle","Example in real life"],[["Random access","No station is in charge. Anyone may try, so collisions are possible","Wired Ethernet (CSMA/CD), Wi-Fi (CSMA/CA)"],["Controlled access","A station must get permission first, so there are no collisions","Token Ring"],["Channelization","The bandwidth is shared in frequency, time or code","FDMA: radio channels, TDMA: 2G, CDMA: 3G"]],"",[20,45,35])
      +p("<b>Two features of random access:</b> (1) there is no fixed time to send, so it is <b>random</b>, (2) no rule says who sends next, so stations compete. This is called <b>contention</b>."))
    h+=sub("If it asks to compare CSMA, CSMA/CD and CSMA/CA (SEE Jan 2026)")
    h+=tbl(["Point","CSMA","CSMA/CD","CSMA/CA"],[["Listens","Before sending","Before <b>and during</b> sending","Before sending, plus a waiting time"],["On a collision","Does nothing special","Detects, stops, jams, waits, resends","Tries to avoid it. No ACK means resend"],["Needs an ACK","No","No","Yes"],["Suits","The basic idea","<b>Wired</b> LAN","<b>Wireless</b> LAN"],["Why","","A collision is easy to notice on a cable","The signal is weak, so a collision cannot be noticed"]],"tight",[17,20,31,32])
    h+=p("<b>CSMA vs ALOHA:</b> ALOHA sends without listening, so its danger period is 2 × T<sub>fr</sub>. CSMA listens first, so its danger period is only T<sub>p</sub>, and it has far fewer collisions.")+end()
    # ------------------------------------------------ 4.11
    h+=topic("4.11","CSMA and its three persistence methods","4–8")
    h+=idea(p("<b>CSMA</b> means “listen before you talk”. But what do you do if the line is <b>busy</b>? Imagine a busy phone booth:")+ul("<b>1-persistent:</b> stand and stare, then rush in the moment it is free.","<b>Non-persistent:</b> go away and come back after some time.","<b>p-persistent:</b> wait till it is free, then toss a coin before entering."))
    h+=q("The three persistence methods",8,"4–8","Explain three different persistence methods of CSMA with flow diagram and the necessity of such methods.")
    h+=ans(p("<b>CSMA (Carrier Sense Multiple Access)</b> requires a station to sense the channel before sending. It does <b>not</b> say what to do when the channel is busy. A <b>persistence method</b> gives that rule.")+d_persist()
      +tbl(["Method","Channel busy","Channel idle","Good and bad"],[["1-persistent","Keep sensing all the time","Send at once (probability 1)","Simple, no time wasted. But <b>most collisions</b>, because all waiting stations send together"],["Non-persistent","Wait a random time, then sense again","Send at once","<b>Fewer collisions</b>. But the channel may stay idle, so it is less efficient"],["p-persistent","Keep sensing","Send with probability p, otherwise wait one slot","<b>Best of both</b>. Needs time slots"]],"",[17,23,25,35])
      +p("<b>p-persistent, step by step</b>")+ol("When the channel is idle, pick a random number R between 0 and 1.","If <b>R ≤ p</b>, send the frame.","If <b>R > p</b>, wait one time slot and sense again. If idle, go to step 1. If busy, act as if a collision happened and back off."))
    h+=sub("CSMA cannot remove all collisions")+p("A station may sense “idle” only because another station’s first bit has not reached it yet. This danger period is called the <b>vulnerable time</b>, and for CSMA it equals the <b>propagation time T<sub>p</sub></b>.")+end()
    # ------------------------------------------------ 4.12
    h+=topic("4.12","CSMA/CD and the minimum frame size","4–10")
    h+=idea(p("Listen before you talk, <b>and keep listening while you talk</b>. If someone else starts at the same time, both stop at once, shout “collision!” so that everyone knows, wait for a <b>random time</b>, and try again. This is how wired Ethernet worked."))
    h+=q("CSMA/CD with flow diagram",12,"4–8","Explain CSMA/CD with a neat flow diagram. / Illustrate how the CSMA/CD protocol functions in a network environment and demonstrate its operation with an example of collision detection.")
    h+=ans(p("<b>CSMA/CD</b> = Carrier Sense Multiple Access with <b>Collision Detection</b>.")+d_cdflow()
      +ol("The station has a frame. Set the number of attempts <b>K = 0</b>.","Sense the channel, using a persistence method.","<b>Transmit and listen at the same time.</b>","No collision until the end: <b>success</b>.","Collision found: stop, and send a short <b>jamming signal</b> so that all stations know. K = K + 1.","If K is below 15, pick a random R from 0 to 2<sup>K</sup> − 1, wait R × T<sub>fr</sub>, and go to step 2. This is <b>binary exponential back-off</b>.","If the limit is reached, <b>abort</b>.")
      +p("<b>Example of collision detection</b>")+d_coll()+p("At t₃, C receives A’s first bit, detects the collision and stops. At t₄, C’s first bit reaches A, and A stops too.")
      +p("<b>How is a collision noticed?</b> By the <b>energy level</b>. Zero = idle, normal = one station sending, about double = collision."))
    h+=num("Minimum frame size",4,"4–10","A network using CSMA/CD has a bandwidth of 10 Mbps. If the maximum propagation time (including the delays in the devices and ignoring the time needed to send a jamming signal) is 25.6 μs, what is the minimum size of the frame?")
    h+=d_twotp()+fm("Minimum frame size = bandwidth × 2 × T<sub>p</sub>",where="T<sub>p</sub> = distance / speed of the signal")
    h+=work("Tfr  = 2 × 25.6 µs = 51.2 µs","Size = 10 × 10^6 × 51.2 × 10^-6 = <b>512 bits = 64 bytes</b>")+p("This is the real minimum frame size of standard Ethernet.")
    h+=sub("Other versions. Try them first.")
    h+=tbl(["Paper","Given","Working","Answer"],[["Jun 2026 (AI&DS)","1 Mbps, T<sub>p</sub> = 15.6 µs","10<sup>6</sup> × 31.2 µs = 31.2 bits","<b>32 bits</b> = 4 bytes"],["Aug 2025 (Cyber), 8 marks","100 Mbps, 1500 m, 2 × 10<sup>8</sup> m/s","T<sub>p</sub> = 1500 / (2 × 10<sup>8</sup>) = 7.5 µs, then 10<sup>8</sup> × 15 µs","<b>1500 bits</b>, about 188 bytes"],["Aug 2024 (Cyber), 6 marks","512 bits at 10 Mbps. What at higher speeds?","Same cable, same T<sub>p</sub>, so size grows with speed","100 Mbps: <b>5,120</b><br>1 Gbps: <b>51,200</b><br>10 Gbps: <b>512,000</b> bits"]],"",[21,26,31,22])
    h+=trap(p("Do not forget the <b>2</b>. The worst collision happens at the far end, and its news must travel all the way back."))+end()
    # ------------------------------------------------ 4.13
    h+=topic("4.13","CSMA/CA: how Wi-Fi avoids collisions","6–10","snug")
    h+=idea(p("In Wi-Fi you cannot hear a collision while you are talking, because your own signal is much louder than anyone else’s. So you try hard to <b>avoid</b> one: wait a little, count down a random number, then speak, and ask for a “got it” reply."))
    h+=q("CSMA/CA with flow diagram",10,"6–10","Enumerate the working of CSMA/CA with the help of flow diagram. / Explain the three strategies used in CSMA/CA to avoid collision.")
    h+=ans(p("<b>CSMA/CA</b> = Carrier Sense Multiple Access with <b>Collision Avoidance</b>. It is used in wireless LANs, where a station cannot detect a collision while sending: the received signal is very weak, some stations are hidden, and signals fade.")+d_caflow()
      +p("<b>The three strategies</b>")+ol("<b>Interframe space (IFS).</b> Even if the channel is idle, wait a fixed short time. A far station may already have started. A <b>shorter</b> IFS means higher priority.","<b>Contention window.</b> Time is divided into slots. Pick a random number of slots and count down. The window <b>doubles</b> after each failure. If the channel becomes busy, <b>pause</b> the countdown, do not restart it.","<b>Acknowledgment.</b> The receiver sends an ACK. No ACK before the timer ends means the frame is lost, so send again."))
    h+=sub("For 8 to 10 marks, add RTS and CTS")+d_nav()
    h+=ol("The source waits <b>DIFS</b>, then sends <b>RTS</b> (request to send).","The destination waits <b>SIFS</b> and replies with <b>CTS</b> (clear to send).","The source waits SIFS and sends the <b>data</b>.","The destination waits SIFS and sends an <b>ACK</b>.","Everyone else reads the duration in RTS or CTS and sets a timer called <b>NAV</b> (network allocation vector). They stay silent until it ends.")+end()
    # ------------------------------------------------ 4.14
    h+=topic("4.14","Controlled access: reservation, polling, token","5–8")
    h+=idea(p("No fighting for the channel. Either <b>book</b> your turn (reservation), wait until the <b>teacher calls your name</b> (polling), or wait until the <b>microphone</b> reaches you (token passing)."))
    h+=q("The three controlled access methods",6,"5–8","Illustrate controlled access protocols with suitable diagrams. / Discuss two controlled access protocols for media access.")
    h+=ans(p("In <b>controlled access</b> a station can send only when it has been given the right to send. There are no collisions.")
      +p("<b>1. Reservation</b>")+d_res()+p("Time is divided into intervals. Each interval begins with a <b>reservation frame</b> that has one small slot for each station. A station with data writes 1 in its own slot. Then the stations that booked send their frames in order.")
      +p("<b>2. Polling</b>")+d_poll()+p("One device is the <b>primary</b>, the others are <b>secondary</b>. All data goes through the primary. With <b>select</b> it sends data to a secondary. With <b>poll</b> it asks each secondary in turn, which answers with data or NAK (nothing to send). <b>Drawback:</b> if the primary fails, the whole system stops.")
      +p("<b>3. Token passing</b>")+d_token()+p("The stations form a <b>logical ring</b>. A small special packet, the <b>token</b>, goes round. Only the station holding the token may send. When it finishes, it passes the token on.")+p("<b>Token management</b> is needed: limit how long a station may hold it, watch for a lost token, and give priorities."))
    h+=trap(p("If the question says “any two”, choose polling and token passing. Their diagrams are the clearest."))+end()
    # ------------------------------------------------ last page
    h+=onepage("Unit 4 formulas and numbers",tbl(["For","Formula"],[["Codeword","n = k + r, and 2<sup>k</sup> of the 2<sup>n</sup> words are valid"],["Detect s errors","d<sub>min</sub> = s + 1"],["Correct t errors","d<sub>min</sub> = 2t + 1"],["Hamming code","2<sup>r</sup> ≥ m + r + 1, check bits at 1, 2, 4, 8"],["CRC","add (divisor bits − 1) zeros, codeword = data + remainder"],["Burst errors","L ≤ r: always &emsp; L = r + 1: 1 − (1/2)<sup>r−1</sup> &emsp; longer: 1 − (1/2)<sup>r</sup>"],["Bit stuffing","after five 1s, add a 0"],["Byte stuffing","ESC before every FLAG and every ESC"],["CSMA/CD frame","minimum size = bandwidth × 2 × T<sub>p</sub>"],["Back-off","R from 0 to 2<sup>K</sup> − 1"]],"tight",[24,76])
      +sub("Test yourself: cover the right side")+tbl(["Question","Answer"],[["Stuff these bits: 01111110","011111<b>0</b>10"],["d (1100, 1010)?","0110, so 2"],["d<sub>min</sub> = 5. Detects? Corrects?","4 errors, 2 errors"],["x⁴ + x + 1 as bits?","10011"],["Divisor 11001. How many zeros to add?","4"],["What does a syndrome of 000 mean?","No error found, accept"],["Which method has the most collisions?","1-persistent"],["Minimum frame: 10 Mbps, T<sub>p</sub> = 10 µs?","200 bits"],["Three strategies of CSMA/CA?","IFS, contention window, ACK"],["What do other stations do on hearing RTS?","Set NAV and stay silent"]],"qa tight",[56,44]))
    pre=prep("Three small ideas for this unit",sub("1. One link at a time")+p("The network layer plans the whole trip. The data-link layer only carries the packet <b>across one link</b>, to the next device. It has two jobs, and they are the two halves of this unit:")
      +tbl(["Half","Question it answers","Topics"],[["Data link control","How do I pack bits into frames, and how do I find errors?","4.1 to 4.9"],["Media access control","Many devices share one channel. Who sends now?","4.10 to 4.14"]],"tight",[24,58,18])
      +sub("2. XOR: same is 0, different is 1")+p("All error checking uses XOR. It is addition without any carry.")+tbl(["0 XOR 0","0 XOR 1","1 XOR 0","1 XOR 1"],[["0","1","1","0"]],"tight c",[25,25,25,25])
      +work("      1011","XOR   1001","      ----","      <b>0010</b>      <i>only the third bit is different</i>")
      +sub("3. A polynomial is only a way to write bits")+p("Each power of x is a position. Write 1 if the power is present and 0 if it is missing. Do not forget that <b>1 is x⁰</b>.")
      +tbl(["Polynomial","With missing powers","Bits"],[["x³ + x + 1","1x³ + <b>0x²</b> + 1x + 1","1011"],["x³ + 1","1x³ + <b>0x²</b> + <b>0x</b> + 1","1001"],["x⁴ + x³ + 1","1x⁴ + 1x³ + <b>0x²</b> + <b>0x</b> + 1","11001"]],"tight",[30,48,22]),"prep4")
    op=opener(4,"Data-link layer",p("The data-link layer moves a frame safely from one device to the next. First it packs bits into <b>frames</b> and finds <b>errors</b> (4.1 to 4.9). Then it decides <b>who may use a shared channel</b> (4.10 to 4.14).")+p("CRC and framing alone appear in almost every paper. Do them first."),["4.7","4.1","4.12","4.13","4.6","4.11","4.4","4.3"],16,17)
    return f'<div class="unit4">{op}{pre}{h}</div>'
