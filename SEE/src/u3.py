from kit import *
import ipaddress as ip
W=642
# ============================================================ solved in code, compared with the hand-worked answers
AG=[("A","B",2),("A","D",3),("B","C",5),("B","E",4),("D","E",5),("C","F",4),("C","G",3),("E","F",2),("F","G",1)]
AGP=dict(A=(60,44),B=(210,44),C=(360,44),D=(60,176),E=(210,176),F=(360,176),G=(486,110))
SE=[("s","a",1),("s","b",5),("a","b",2),("a","c",2),("a","d",1),("b","d",2),("c","d",3),("c","e",1),("d","e",2)]
SEP=dict(s=(40,110),a=(170,40),b=(170,180),c=(330,40),d=(330,180),e=(460,110))
N5=[("A","B",7),("A","E",1),("B","E",8),("B","C",3),("C","E",2),("C","D",6),("E","D",7)]
N5P=dict(A=(40,112),B=(150,34),C=(330,34),D=(330,190),E=(150,190))
N6=[("A","C",3),("A","D",5),("A","B",3),("B","D",1),("B","E",4),("C","D",2),("C","F",1),("D","E",3),("E","F",2)]
N6P=dict(A=(50,46),C=(230,46),D=(140,112),F=(400,112),B=(50,190),E=(230,190))
def fin(E,s,dr=False): return {n:c for n,(c,v) in dijkstra(E,s,dr)[-1][2].items()}
assert fin(AG,"A")==dict(A=0,B=2,C=7,D=3,E=6,F=8,G=9) and dijkstra(AG,"A")[-1][1]==list("ABDECFG")
assert fin(AG,"B")==dict(A=2,B=0,C=5,D=5,E=4,F=6,G=7)
assert fin(SE,"s",True)==dict(s=0,a=1,b=3,c=3,d=2,e=4)
assert fin(N5,"A")==dict(A=0,B=6,C=3,D=8,E=1) and fin(N6,"E")==dict(A=6,B=4,C=3,D=3,E=0,F=2)
def blk(a,n): z=ip.ip_network(f"{a}/{n}",strict=False); return str(z[0]),str(z[-1]),z.num_addresses
assert blk("167.199.170.82",27)==("167.199.170.64","167.199.170.95",32)
assert blk("192.168.10.55",26)==("192.168.10.0","192.168.10.63",64)
assert blk("80.70.56.0",21)==("80.70.56.0","80.70.63.255",2048) and blk("16.12.64.0",20)[1]=="16.12.79.255" and blk("16.12.72.0",21)[1]=="16.12.79.255"
assert blk("12.44.184.0",21)[1]=="12.44.191.255" and blk("12.44.190.0",23)[1]=="12.44.191.255"
assert blk("198.16.32.0",20)[1]=="198.16.47.255" and blk("198.16.64.0",19)[1]=="198.16.95.255" and blk("198.16.16.0",21)[1]=="198.16.23.255"
def dvmin(own,c,other): return {k:min(own[k],c+other[k]) for k in own}
_G=adj(AG); V0={n:{m:(0 if m==n else _G[n].get(m,INF)) for m in "ABCDEFG"} for n in "ABCDEFG"}
B1=dvmin(V0["B"],4,V0["E"]); E1=dvmin(V0["E"],2,V0["F"]); B2=dvmin(B1,4,E1); BA=dvmin(V0["B"],2,V0["A"]); BAE=dvmin(BA,4,V0["E"])
assert [B1[k] for k in "ABCDEFG"]==[2,0,5,9,4,6,INF] and [B2[k] for k in "ABCDEFG"]==[2,0,5,9,4,6,7] and [BAE[k] for k in "ABCDEFG"]==[2,0,5,5,4,6,INF]
z=lambda v:"∞" if v==INF else str(v)

# ============================================================ diagrams
def d_place():
    d=D(W,112,"place values")
    for i,(v,b) in enumerate(zip((128,64,32,16,8,4,2,1),"01010010")):
        x=60+i*66; on=b=="1"; d.text(x+29,12,str(v),14,700,C.A if on else GREY); d.box(x,28,58,40,b,C.A if on else WHITE,C.A,17,700,WHITE if on else GREY)
    d.text(321,92,"64 + 16 + 2 = 82",14.5,700); return d.out("Writing 82 in binary: switch on the places that add up to it")
def d_slash():
    d=D(W,84,"slash n")
    d.rect(4,30,534,42,C.T,C.A,5,1.6); d.rect(538,30,100,42,WARNT,WARN,5,1.6)
    d.text(271,51,"prefix: n = 27 bits, fixed",14,700); d.text(588,51,"5 free bits",13,700)
    d.text(271,14,"which network (like the street name)",12.5,500,C.A); d.text(588,14,"which host",12.5,500,WARN)
    return d.out("What a /27 means: the first 27 bits are locked, the last 5 can change, so 2 × 2 × 2 × 2 × 2 = 32 addresses")
def d_nota():
    d=D(W,170,"notations")
    B=["10000000","00001011","00000011","00011111"]; X=["80","0B","03","1F"]; T=["128","11","3","31"]
    for y,t in((24,"Binary"),(82,"Dotted decimal"),(140,"Hexadecimal")): d.text(2,y,t,13.5,700,C.A,"start")
    for i in range(4):
        x=136+i*127; d.box(x,6,118,36,"",C.T,C.A); d.text(x+59,24,B[i],14,600,mono=True); d.arrow(x+59,43,x+59,63,GREY,1.3,size=6); d.box(x+24,64,70,36,T[i],WHITE,C.A,16,700)
        d.arrow(x+59,101,x+59,121,GREY,1.3,size=6); d.box(x+24,122,70,36,X[i],WARNT,WARN,16,700,mono_ if False else INK)
        if i<3: d.circle(x+122.5,96,2.6,INK)
    return d.out("The same address in three notations: 128.11.3.31 = 800B031F")
def d_class():
    d=D(W,320,"classes")
    x=0; S=[("A",.5,"50%"),("B",.25,"25%"),("C",.125,"12.5%"),("D",.0625,"6.25%"),("E",.0625,"6.25%")]; F=[C.T,"#CFE9E3","#FFF4DC","#F6D9B8","#E5E9F0"]
    d.text(0,8,"Address space: 4,294,967,296 addresses",12.5,600,GREY,"start")
    for (n,w,p_),f_ in zip(S,F): d.rect(x+.8,20,W*w-1.6,44,f_,C.A,3,1.3); d.text(x+W*w/2,42 if w<.1 else 35,n,16,700); (d.text(x+W*w/2,53,p_,11.5,500,GREY) if w>.1 else d.text(x+W*w/2,75,p_,10.5,500,GREY)); x+=W*w
    x0=150; bw=96
    for i in range(4): d.text(x0+bw*i+bw/2,100,f"byte {i+1}",12,500,GREY)
    d.text(594,100,"First byte",12,700,C.A)
    R=[("Class A","0",1,"0 to 127"),("Class B","10",2,"128 to 191"),("Class C","110",3,"192 to 223"),("Class D","1110",0,"224 to 239"),("Class E","1111",0,"240 to 255")]
    for i,(n,b,k,r) in enumerate(R):
        y=112+i*41; d.text(2,y+17,n,14,700,a="start"); f_=F[i]
        d.text(x0-12,y+17,b,13.5,700,WARN,"end",mono=True)
        if k: d.rect(x0,y,bw*k-1.5,34,f_,C.A,3,1.3); d.text(x0+bw*k/2,y+17,"prefix" if k==1 else "prefix (network)",12.5,600); d.rect(x0+bw*k+.5,y,bw*(4-k)-.5,34,WHITE,C.A,3,1.3); d.text(x0+bw*k+bw*(4-k)/2,y+17,"suffix" if k==3 else "suffix (host)",12.5,500,GREY)
        else: d.rect(x0,y,bw*4,34,f_,C.A,3,1.3); d.text(x0+bw*2,y+17,"multicast addresses" if n[-1]=="D" else "reserved for future use",12.5,500)
        d.text(594,y+17,r,13,600)
    return d.out("Classful addressing: how the space is shared, and how each class splits its 4 bytes")
def d_jump():
    d=D(W,118,"block jump"); 
    for i in range(8):
        x=1+i*80; on=i==2; d.rect(x+1,34,78,38,C.A if on else C.T,C.A,3,1.3); d.text(x+40,53,f"{i*32} to {i*32+31}",12.5,700 if on else 500,WHITE if on else INK)
    x=1+80*(82/32); d.arrow(x,96,x,75,WARN,2.2); d.text(x,106,".82 is here",12.5,700,WARN)
    d.text(321,16,"/27 cuts the last byte into blocks of 32",13,600)
    return d.out("The jump trick: count in steps of the block size until you pass your number")
def bar(parts,cap,name,total=256,h=100,ticks=True):
    d=D(W,h,name); x=0; F={"a":C.T,"b":"#CFE9E3","c":WARNT,"u":SOFT}
    for t,n,k,lab in parts:
        w_=W*n/total; d.rect(x+.8,24,w_-1.6,44,F[k],C.A if k!="u" else LINE,3,1.3,"5 4" if k=="u" else None)
        if tw(t.split("\n")[0],13,700)<w_-6: d.lines(x+w_/2,46,t,13,700 if k!="u" else 500,INK if k!="u" else GREY)
        else: d.text(x+w_/2,14,t.replace("\n"," "),11.5,700,INK if k!="u" else GREY)
        if lab: d.text(x+1,82,lab,11.5,500,GREY,"start")
        x+=w_
    return d.out(cap)
def d_cake():
    d=D(W,104,"cake"); x=0
    for t,s,n,f_ in(("120 people","128 addresses, /25",128,C.T),("60 people","64, /26",64,"#CFE9E3"),("10","/28",16,WARNT),("48 unused","",48,SOFT)):
        w_=W*n/256; d.rect(x+.8,20,w_-1.6,48,f_,LINE if s=="" else C.A,3,1.3,"5 4" if s=="" else None)
        if s: d.text(x+w_/2,37,t,13,700); d.text(x+w_/2,55,s,11.5,500,GREY)
        else: d.text(x+w_/2,44,t,12.5,500,GREY)
        x+=w_
    for v in(0,128,192,208): d.text(max(W*v/256,1)+(0 if v else 0),82,f".{v}",12,600,C.A,"start" if v==0 else "middle")
    d.text(W-1,82,".255",12,600,C.A,"end"); d.text(321,9,"14.24.74.0/24 = 256 addresses",12.5,600,GREY)
    return d.out("Cut the biggest slice first")
def d_isp():
    d=D(W,206,"isp split"); d.box(236,2,170,42,"ISP router",C.A,None,14,700,WHITE); d.text(414,23,"80.70.56.0/21, 2048 addresses",12.5,600,C.A,"start")
    L=[("Org 1","56.0/23","512"),("Org 2","58.0/23","512"),("Org 3","60.0/24","256"),("Org 4","61.0/24","256"),("Org 5","62.0/26","64"),("Org 6","62.64/26","64"),("Org 7","62.128/26","64"),("Free","62.192 on","320")]
    for i,(a,b,c) in enumerate(L):
        x=i*80.4; fr=a=="Free"; d.line(321,44,x+39,104,LINE if fr else C.M,1.6,"5 4" if fr else None); d.box(x+1,104,76,76,"",SOFT if fr else C.T,LINE if fr else C.A); d.text(x+39,120,a,13,700); d.text(x+39,142,b,11.5,600,C.A); d.text(x+39,163,c,12,500,GREY)
    d.text(321,197,"all addresses start with 80.70",12,400,GREY)
    return d.out()
def d_isp20():
    d=D(W,190,"isp 20"); d.box(240,72,162,42,"ISP router",C.A,None,14,700,WHITE)
    for i in range(8):
        up=i<4; x=6+(i%4)*160; y=4 if up else 146; d.box(x,y,150,34,f"Org {i+1}: 16.12.{64+i}.0/24",C.T,C.A,11.5); bx=262+(i%4)*40
        d.line(x+75,y+34 if up else y,bx,72 if up else 114,C.M,1.6); d.text((x+75+bx)/2+(16 if i%4<2 else -16),(y+34+72)/2 if up else (y+114)/2,f"m{i}",11,600,GREY,halo=True)
    d.arrow(403,93,520,93,INK,2); d.text(462,82,"m8",11,600,GREY); d.text(526,93,"Internet",13,600,a="start"); return d.out("Outline of the distribution: eight /24 blocks and one link to the Internet")
def d_abcd():
    d=D(W,112,"abcd"); u=W/96
    for t,a,n,f_ in(("A",0,16,C.T),("B",16,8,"#CFE9E3"),("skip",24,8,None),("C",32,16,WARNT),("skip",48,16,None),("D",64,32,"#F6D9B8")):
        x=a*u; w_=n*u
        if f_: d.rect(x+.8,20,w_-1.6,44,f_,C.A,3,1.3); d.text(x+w_/2,42,t,16,700)
        else: d.rect(x+.8,20,w_-1.6,44,SOFT,LINE,3,1.2,"5 4"); d.text(x+w_/2,42,t,12,500,GREY)
        if f_: d.text(x+1,78,f"{a}.0",12,600,C.A,"start")
    d.text(321,8,"third byte of 198.16.x.y",12,500,GREY); d.text(321,100,"each block must start at a multiple of its own size",12.5,600)
    return d.out()
def d_agg():
    d=D(W,216,"aggregation")
    d.text(60,96,"Internet",13.5,700); d.arrow(98,96,196,96,sw=2.4); d.text(150,66,"sees only one\nblock",11,500,GREY) if False else None
    d.lines(147,70,"sees one block:\n12.44.184.0/21",11.5,600,C.A); d.router(222,96,"Company router",24)
    for y,t,b in((30,"Small company 1","12.44.188.0/23"),(96,"Small company 2","12.44.190.0/23"),(162,"Medium company","12.44.184.0/22")): d.line(247,96,420,y,C.M,2); d.box(420,y-24,216,48,t,C.T,C.A,13.5,700,sub=b)
    d.text(321,208,"The router checks /23 before /22: longest mask first",12.5,600); return d.out()
def d_n8():
    d=D(W,186,"12 bit"); d.router(321,93,"",26); d.text(321,134,"Router",12.5,600)
    for i in range(8):
        L=i<4; y=6+(i%4)*46; x=20 if L else 470; d.box(x,y,152,36,f"N{i}: {i*512} to {i*512+511}",C.T,C.A,12); d.line(x+152 if L else x,y+18,296 if L else 346,93,C.M,1.6); d.text(236 if L else 406,(y+18-93)*.5+93,f"m{i}",11,600,GREY,halo=True)
    return d.out("Outline: one router, eight interfaces, 512 addresses in each network")
def d_ip():
    return bitrows([[("Version",4,"h","4"),("HLEN",4,"h","4"),("Service type",8,"h","8"),("Total length",16,"h","16")],[("Identification",16,"d","16"),("Flags",3,"d","3"),("Fragmentation offset",13,"d","13")],[("Time to live",8,"h","8"),("Protocol",8,"h","8"),("Header checksum",16,"h","16")],[("Source IP address",32,"h","32")],[("Destination IP address",32,"h","32")],[("Options and padding",32,"x","0 to 40 bytes")],[("Data (payload)",32,"","the segment from TCP or UDP")]],"IPv4 datagram. Yellow row = the fields used for fragmentation. Header = 20 to 60 bytes.",scale=(0,4,8,16,31),name="ipv4")
def d_frag():
    d=D(W,212,"fragmentation")
    d.box(2,8,40,36,"H",C.A,None,13,700,WHITE,r=4); d.rect(43,8,597,36,C.T,C.A,4,1.4); d.text(340,26,"4384 bytes of data (packet of 4404 bytes)",13.5,700)
    X=[(43,200,"bytes 0 to 1479"),(245,200,"bytes 1480 to 2959"),(447,193,"2960 to 4383")]
    for x,w_,t in X: d.line(x,44,x,92,"#CBD2DC",1.2,"3 4")
    d.text(321,68,"too big for a link with MTU 1500, so the router cuts it",12,500,GREY,halo=True)
    P=[(2,212,"0 to 1479","1","0"),(218,212,"1480 to 2959","1","185"),(434,206,"2960 to 4383","0","370")]
    for x,w_,t,m,o in P:
        d.box(x,92,30,36,"H",C.A,None,12.5,700,WHITE,r=4); d.rect(x+31,92,w_-31,36,C.T,C.A,4,1.4); d.text(x+31+(w_-31)/2,110,t,13,600)
        d.text(x+w_/2,146,f"M = {m}",13,700,WARN); d.text(x+w_/2,166,f"offset = {o}",13,700,C.A)
    d.text(321,196,"offset = number of the first byte ÷ 8",12.5,600); return d.out("Fragmentation of a 4404-byte packet for an MTU of 1500 bytes")
def d_mtu():
    d=D(W,92,"mtu"); d.pc(44,34,"",56); d.router(230,38,"",20); d.router(420,38,"",20); d.pc(598,34,"",56)
    for a,b,t,c in((76,208,"MTU 4500",INK),(252,398,"MTU 1500",BAD),(442,566,"MTU 4500",INK)): d.line(a,38,b,38,c,2.6); d.text((a+b)/2,24,t,12,600,c)
    d.text(230,78,"cuts the packet",12,600,C.A); d.text(592,80,"joins the pieces",12,600,GOOD); d.text(325,58,"small door",11.5,500,BAD); return d.out()
def d_bf():
    d=D(W,196,"bellman ford"); d.circle(60,96,20,C.A,C.A); d.text(60,96,"x",16,700,WHITE); d.circle(582,96,20,C.T,C.A,2); d.text(582,96,"y",16,700)
    for y,n in((28,"a"),(96,"b"),(164,"c")):
        d.arrow(79,96+(y-96)*.09,262,y-(y-96)*.05,C.A,2); d.circle(284,y,18,C.T,C.A,2); d.text(284,y,n,15,700); d.arrow(304,y,561,96+(y-96)*.10,GREY,1.6,"6 5")
        k_=dict(a=-24,b=-11,c=25)[n]; d.text(158,(96+y)/2+k_,f"cost to {n}",12.5,600,C.A); d.text(446,(96+y)/2+k_,f"{n}’s distance to y",12.5,500,GREY)
    return d.out("x asks each neighbour “how far are you from y?”, adds the cost to reach that neighbour, and keeps the smallest total")
def d_cti():
    d=D(W,300,"count to infinity"); d.text(140,8,"X is a network, A and B are routers",11.5,500,GREY)
    for x,t in((374,"A’s cost to X"),(466,"B’s cost to X")): d.text(x,8,t,12,700,C.A)
    R=[("before",1,"1","2","all is well"),("break",0,"∞","2","link breaks, A knows"),("ba",0,"3","2","B’s old table reaches A"),("ab",0,"3","4","A’s table reaches B"),("end",0,"5, 7, 9 ...","6, 8 ...","and so on, up to 16")]
    for i,(k,l,a,b,t) in enumerate(R):
        y=42+i*54; d.circle(34,y,14,WHITE,INK,1.8); d.text(34,y,"X",13,700)
        d.line(48,y,121,y,INK if l else "#CBD2DC",2.2,None if l else "4 5")
        if not l: d.cross(84,y,6)
        else: d.text(84,y-10,"1",12,600)
        d.line(151,y,231,y,INK,2.2); d.text(191,y-10,"1",12,600)
        for x,n in((136,"A"),(246,"B")): d.circle(x,y,15,C.A); d.text(x,y,n,13.5,700,WHITE)
        if k=="ba": d.arrow(228,y+15,156,y+15,WARN,2,size=7)
        if k=="ab": d.arrow(156,y+15,228,y+15,WARN,2,size=7)
        ca=WARNT if k in("ba","end") else (BADT if a=="∞" else SOFT); cb=WARNT if k in("ab","end") else SOFT
        d.box(326,y-15,96,30,a,ca,LINE,13,700); d.box(430,y-15,72,30,b,cb,LINE,13,700); d.text(512,y,t,12,500,INK,"start") if tw(t,12,500)<130 else d.lines(512,y,t.replace("reaches","\nreaches").replace("breaks, ","breaks,\n"),12,500,INK,"start")
    return d.out("The two-node loop: each router trusts the other’s old news, so the cost keeps climbing")
def d_flood():
    d=D(W,190,"lsp"); T=[("1","Know your neighbours","and the cost of\neach link"),("2","Write a small note","this is a link-state\npacket (LSP)"),("3","Flood it","copy it to every\nrouter"),("4","Build the full map","same LSDB in\nevery router"),("5","Run Dijkstra","own least-cost tree\nand table")]
    for i,(n,a,b) in enumerate(T):
        x=i*130; d.box(x+1,34,120,124,"",C.T,C.A); d.circle(x+61,34,14,C.A); d.text(x+61,34,n,14,700,WHITE)
        L={"Know your neighbours":"Know your\nneighbours","Write a small note":"Write a\nsmall note","Flood it":"Flood it","Build the full map":"Build the\nfull map","Run Dijkstra":"Run\nDijkstra"}[a]
        d.lines(x+61,78,L,13.5,700); d.lines(x+61,128,b,11.5,400,GREY)
        if i<4: d.arrow(x+122,96,x+131,96,INK,1.8,size=6)
    return d.out("Link-state routing in five steps")
def d_grow():
    R=dijkstra(AG,"A"); d=D(W,330,"dijkstra steps"); k=.36
    for i,(w,T,Dd) in enumerate(R[1:]):
        x0=(i%3)*218+0; y0=34+(i//3)*182; te=[(Dd[n][1],n) for n in T if n!="A"]
        gmini(d,x0,y0+14,k,AGP,AG,T,te,w,f"Step {i+1}: pick {w}, cost {Dd[w][0]}"); d.text(x0+4,y0+100,{"B":"nearest to A","D":"next nearest","E":"6 through B","C":"7 through B","F":"8 through E","G":"9 through F, not 10 through C"}[w],11.5,400,GREY,"start")
    return d.out("Orange = the node picked in this step. Dark = already in the tree.")
def d_net(tree=None,start=None,cap=None,w=530): return graph({k:(x+(w-530)/2,y) for k,(x,y) in AGP.items()},AG,cap,w,216,start,tree)
def d_hops():
    d=D(W,150,"rip hops"); X=[(2,"N1"),(202,"N2"),(402,"N3"),(566,"N4")]
    N=[(38,"N1"),(222,"N2"),(406,"N3"),(596,"N4")]; R=[(130,"R1"),(314,"R2"),(500,"R3")]
    d.line(38,94,596,94,INK,2.4)
    for x,t in N: d.box(x-36,76,72,36,t,C.T,C.A,14,700)
    for x,t in R: d.router(x,94,t,20)
    for x1,y,t in((130,16,"R1 to N4: 3 hops"),(314,40,"R2 to N4: 2 hops")): d.arrow(x1,y,628,y,WARN,1.8,size=7); d.line(x1,y,x1,72,WARN,1.4,"3 4"); d.text((x1+620)/2 if y>20 else 330,y-9,t,12.5,700,WARN)
    d.text(566,62,"R3: 1 hop",12,700,WARN); return d.out("Hop count = number of networks the packet must cross")
def d_ripnet():
    d=D(W,176,"rip network"); L=[((38,40),(150,88)),((38,136),(150,88)),((150,88),(330,88)),((330,88),(512,36)),((330,88),(512,140)),((512,36),(604,88)),((512,140),(604,88))]
    for a,b in L: d.line(*a,*b,INK,2.2)
    for x,y,t in((38,40,"N1"),(38,136,"N2"),(240,88,"N3"),(421,62,"N4"),(421,114,"N5"),(604,88,"N6")): d.box(x-28,y-15,56,30,t,C.T,C.A,13,700)
    for x,y,t in((150,88,"R1"),(330,88,"R2"),(512,36,"R3"),(512,140,"R4")): d.circle(x,y,20,C.A); d.text(x,y,t,13,700,WHITE)
    return d.out("The network used in class: 4 routers, 6 networks")
def d_as():
    d=D(W,196,"internet structure"); 
    for x,t,p_ in((2,"AS 1","OSPF inside"),(224,"AS 2","RIP inside"),(446,"AS 3","OSPF inside")):
        d.rect(x,28,194,132,SOFT,C.A,20,1.6,"7 5"); d.text(x+97,14,t,13.5,700); P=[(x+44,66),(x+150,66),(x+44,120),(x+150,120)]
        for a,b in((0,1),(0,2),(2,3),(1,3)): d.line(*P[a],*P[b],C.M,2)
        for q_ in P: d.router(*q_,"",13)
        d.text(x+97,94,p_,12.5,600,C.A,halo=True)
    d.line(163,66,255,66,WARN,3.4); d.line(387,120,477,120,WARN,3.4); d.text(321,182,"orange = links between ASs, run by an interdomain protocol (BGP)",12.5,600,WARN)
    return d.out()
def d_ospf():
    d=D(W,100,"ospf cost"); N=[(38,"N1",4),(222,"N2",5),(406,"N3",3),(596,"N4",4)]; R=[(130,"R1"),(314,"R2"),(500,"R3")]
    d.line(38,56,596,56,INK,2.4)
    for x,t,c in N: d.box(x-36,38,72,36,t,C.T,C.A,14,700); d.tag(x,20,f"cost {c}",WARN,WHITE,12,700)
    for x,t in R: d.router(x,56,t,20)
    return d.out("Cost from R1 to N4 = 5 + 3 + 4 = 12. Every network has its own cost, set by the administrator.")
def d_areas():
    d=D(W,272,"ospf areas"); d.rect(1,30,640,236,WHITE,C.A,16,1.8,"8 5"); d.text(321,14,"Autonomous system (AS)",13.5,700)
    for x,w_,t,f_ in((14,160,"Area 1",C.T),(252,138,"Area 0",WARNT),(468,160,"Area 2",C.T)): d.rect(x,86,w_,168,f_,C.A if f_==C.T else WARN,14,1.5); d.text(x+w_/2,240 if t!="Area 0" else 228,t,13.5,700)
    d.text(321,244,"the backbone",11.5,500,GREY)
    for a,b in(((50,126),(50,190)),((50,126),(124,158)),((50,190),(124,158)),((124,158),(518,158)),((518,158),(592,126)),((518,158),(592,190)),((592,126),(592,190)),((321,158),(321,104))): d.line(*a,*b,C.M,2.2)
    for q_ in((50,126),(50,190),(124,158),(284,158),(358,158),(518,158),(592,126),(592,190)): d.router(*q_,"",13)
    for x in(213,429): d.router(x,158,"",17); d.lines(x,199,"area border\nrouter",11,700,C.A)
    d.router(321,94,"",17); d.text(346,70,"AS boundary router",11.5,700,C.A,"start"); d.arrow(321,76,321,33,INK,2); d.text(312,48,"to other ASs",11.5,500,GREY,"end")
    return d.out("Areas in OSPF. All areas join the backbone, Area 0.")
def d_arp():
    d=D(W,212,"arp")
    def pan(x0,t,s_,rep):
        d.text(x0+148,10,t,13.5,700); d.line(x0+20,112,x0+280,112,INK,4)
        for i,n in enumerate(("A","C","B","D")):
            x=x0+42+i*70; d.line(x,112,x,84,INK,1.8); hot=(n=="A" or (rep and n=="B") or (not rep and n!="A")); d.box(x-26,50,52,34,n,C.A if n=="A" else (GOOD if n=="B" else WHITE),C.A if n!="B" else GOOD,14,700,WHITE if n in"AB" else INK)
        if not rep:
            for i in(1,2,3): x=x0+42+i*70; d.arrow(x+9,108,x+9,88,WARN,2,size=6)
            d.lines(x0+150,146,"“Who has IP address of B?”\nto FF:FF:FF:FF:FF:FF, everyone",12,600,WARN); d.text(x0+150,186,"C and D ignore it",11.5,400,GREY)
        else:
            d.arrow(x0+182,126,x0+46,126,GOOD,2.4,size=8); d.lines(x0+150,152,"“That is me. My MAC\naddress is B2:34:55:10:22:10”",12,600,GOOD); d.text(x0+150,190,"only A receives it",11.5,400,GREY)
    pan(0,"1  Request: broadcast","",False); pan(338,"2  Reply: unicast","",True); d.line(321,4,321,204,"#E6EAF0",1.2); return d.out("ARP finds the MAC address when only the IP address is known")
def d_icmp():
    d=D(W,186,"icmp"); 
    d.text(0,9,"Error report: one way",13,700,C.A,"start"); d.pc(44,46,"",50); d.router(260,48,"",17); d.router(420,48,"",17); d.box(556,30,82,36,"Host B",WHITE,LINE,12.5,500,GREY)
    d.arrow(72,42,240,42,sw=2); d.arrow(280,42,400,42,sw=2); d.line(438,48,556,48,"#CBD2DC",2,"5 5"); d.cross(496,48,7); d.arrow(400,56,280,56,BAD,2,"6 4"); d.arrow(240,56,72,56,BAD,2,"6 4"); d.text(340,30,"datagram",11.5,600,C.A); d.text(260,80,"ICMP: destination unreachable",12,600,BAD)
    d.line(0,96,642,96,"#E6EAF0",1.2); d.text(0,112,"Query: ask and answer (ping)",13,700,C.A,"start"); d.pc(44,148,"",50); d.box(556,132,82,36,"Host B",C.T,C.A,12.5)
    d.arrow(72,142,552,142,sw=2); d.arrow(552,160,72,160,GOOD,2,"6 4"); d.text(312,130,"echo request",12,600,C.A); d.text(312,174,"echo reply",12,600,GOOD); return d.out()
def d_igmp():
    d=D(W,186,"igmp"); d.server(44,70,"Live stream",50,60); d.arrow(74,68,222,68,sw=2.4); d.text(148,54,"one copy",12,600,C.A); d.router(250,68,"Local router",24)
    for y,n,c in((26,"H1",1),(70,"H2",1),(114,"H3",0)):
        d.box(470,y-17,74,34,n,GOODT if c else WHITE,GOOD if c else LINE,13.5,700,INK if c else GREY); 
        if c: d.arrow(276,68+(y-68)*.12,466,y-4,C.A,2)
        else: d.line(276,68+(y-68)*.12,466,y-4,"#CBD2DC",1.6,"5 5")
        d.text(552,y,"joined group" if c else "not a member",12,600 if c else 400,GOOD if c else GREY,"start")
    d.arrow(466,40,290,56,GOOD,1.8,"6 4",size=7) if False else None
    d.text(321,158,"IGMP messages travel between the hosts and their local router:",12.5,600); d.text(321,177,"“I want this group”  ·  “is anyone still interested?”  ·  “I am leaving”",12.5,500,GREY); return d.out()

# ============================================================ small table helpers
def rtab(title,rows,new=()): return f'<div class="rt"><div class="rh">{title}</div><table><thead><tr><th>Net</th><th>Next</th><th>Cost</th></tr></thead><tbody>'+"".join(f'<tr class="{"nw" if r[0] in new else ""}"><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td></tr>' for r in rows)+"</tbody></table></div>"
def four(*t): return '<div class="four">'+"".join(t)+"</div>"
def three(*t): return '<div class="three3">'+"".join(t)+"</div>"
def ripsim():
    own=dict(R1=("N1","N2","N3"),R2=("N3","N4","N5"),R3=("N4","N6"),R4=("N5","N6")); T={r:{n:("–",1) for n in v} for r,v in own.items()}
    nb=[(a,b) for a in own for b in own if a!=b and set(own[a])&set(own[b])]
    def recv(t,frm,src):
        t=dict(t)
        for n,(h,c) in src.items():
            if n not in t or c+1<t[n][1] or t[n][0]==frm: t[n]=(frm,c+1)
        return t
    s1={r:dict(t) for r,t in T.items()}; s2={r:(recv(T[r],"R2",T["R2"]) if (r,"R2") in nb else dict(T[r])) for r in T}
    cur={r:dict(t) for r,t in s2.items()}
    for _ in range(6):
        for a,b in nb: cur[a]=recv(cur[a],b,cur[b])
    return s1,s2,cur
S1,S2,S3=ripsim()
assert {n:c for n,(h,c) in S3["R1"].items()}==dict(N1=1,N2=1,N3=1,N4=2,N5=2,N6=3) and S3["R3"]["N1"]==("R2",3) and S3["R4"]["N4"]==("R2",2) and S3["R2"]["N6"][1]==2
def rset(S,prev=None,rs=("R1","R2","R3","R4")): return four(*[rtab(r,[(n,S[r][n][0],S[r][n][1]) for n in sorted(S[r])],[n for n in S[r] if prev and prev[r].get(n)!=S[r][n]]) for r in rs])

# ============================================================ content
def html():
    theme(3); h=""
    # ------------------------------------------------ 3.1
    h+=topic("3.1","IPv4 addresses and the five classes","4–8")
    h+=idea(p("Every device on the Internet has an <b>IP address</b>, like a house has a postal address. It is really a <b>32-bit number</b>. People write it as four small numbers with dots, such as 128.11.3.31.")+p("At first, addresses were sold in only <b>three sizes</b>: very big (class A), big (class B) and small (class C). Most buyers got a size that was too large or too small, so huge numbers of addresses were wasted."))
    h+=q("Three ways to write an IPv4 address",2,"4","Explain Three different notations in IPv4 addressing with neat diagram.")
    h+=ans(p("An IPv4 address has <b>32 bits</b>, so there are 2<sup>32</sup> = 4,294,967,296 addresses. It can be written in three ways:")+d_nota()+tbl(["Notation","How it is written","Used by"],[["Binary (base 2)","32 bits, with a space after every 8 bits","The computer"],["Dotted decimal (base 256)","Each byte as a number from 0 to 255, with dots between","People"],["Hexadecimal (base 16)","Every 4 bits become one hex digit, 8 digits in all","Network programmers"]],"",[27,51,22]))
    h+=q("Classful addressing with the block allocation diagram",6,"6–8","Illustrate classful addressing with a block allocation diagram. / Why has classful addressing become obsolete? Mention long-term remedies for the problem.")
    h+=ans(p("In <b>classful addressing</b> the address space is divided into five classes. In classes A, B and C each address has a <b>prefix</b> (which network) and a <b>suffix</b> (which host), and the prefix length is fixed.")+d_class()
      +tbl(["Class","Prefix","Addresses in one block","Meant for"],[["A","/8","2<sup>24</sup> = 16,777,216","Very large organisations"],["B","/16","2<sup>16</sup> = 65,536","Medium organisations"],["C","/24","2<sup>8</sup> = 256","Small organisations"],["D","none","one single block","Multicast (one sender, a group of receivers)"],["E","none","one single block","Reserved"]],"tight",[11,13,33,43])
      +p("<b>Why it became obsolete: address depletion.</b> There are only 128 class A blocks, and nobody needs 16 million addresses. Class C with 256 is too small for most companies. Class B wastes most of its addresses. So the Internet ran out of blocks while most addresses lay unused.")
      +p("<b>Remedies.</b> Short term: classless addressing (CIDR), and private addresses with NAT. Long term: <b>IPv6</b>, which has 128-bit addresses."))
    h+=num("Find the class of an address",2,"4","Name the different classes of addressing. Given an IP address, determine its class: i. 192.68.1.18 ii. 48.8.1.1 iii. 250.16.1.1 iv. 122.1.1.1")
    h+=p("In decimal, look only at the <b>first number</b>. In binary, look only at the <b>first bits</b>. These are the easiest 4 marks in the paper.")
    h+=cols(tbl(["Address","First byte","Class"],[["192.68.1.18","192","<b>C</b>"],["48.8.1.1","48","<b>A</b>"],["250.16.1.1","250","<b>E</b>"],["122.1.1.1","122","<b>A</b>"]],"tight",[46,30,24]),tbl(["Starts with (Sep 2023)","First bits","Class"],[["00000001 ...","0","<b>A</b>"],["11000001 ...","110","<b>C</b>"],["10100111 ...","10","<b>B</b>"],["11110011 ...","1111","<b>E</b>"]],"tight",[50,26,24]))
    h+=mem(p("The first byte jumps at <b>128, 192, 224, 240</b>. Each jump adds half of what is left: +128, +64, +32, +16."))+end()
    # ------------------------------------------------ 3.2
    h+=topic("3.2","CIDR: classless addressing","5–8","snug")
    h+=idea(p("Classful addressing sold shirts only in S, L and XXXL. <b>Classless</b> addressing is a tailor: you get a block close to the size you need.")+p("How do we know where the network part ends? We write it after a <b>slash</b>. In 167.199.170.82/27 the first 27 bits are the network. This slash notation is called <b>CIDR</b>."))
    h+=q("Why CIDR is needed, and classful vs classless",4,"5–8","Explain the need for CIDR in detail. / Differentiate between classful and classless addressing mechanism with an example.")
    h+=ans(p("<b>CIDR (Classless Inter-Domain Routing)</b> removes the classes. The prefix can have <b>any length from 0 to 32</b>, written after a slash as <b>a.b.c.d/n</b>.")+d_slash()+p("<b>Why it was needed:</b>")+ol("<b>Address depletion.</b> Class A and B blocks were mostly wasted.","<b>Flexible block size.</b> A user can get 2, 4, 8, 16 ... addresses, close to the real need.","<b>Smaller routing tables.</b> An ISP can announce one big block for many customers (address aggregation), and divide it among them easily.")
      +tbl(["Point","Classful","Classless (CIDR)"],[["Prefix length","Fixed: 8, 16 or 24","Any value from 0 to 32"],["How it is known","From the first bits of the address","From the number after the slash"],["Block sizes","2<sup>24</sup>, 2<sup>16</sup>, 2<sup>8</sup> only","Any power of 2"],["Waste","High","Low"],["Example: a company needs 500","Gets class B: 65,036 wasted","Gets /23 = 512: only 12 wasted"]],"",[27,35,38])
      +p("<b>Two rules for giving a block:</b> (1) the number of addresses must be a <b>power of 2</b>, (2) the first address must be <b>divisible by the block size</b>."))
    h+=num("Number of addresses, first and last address",4,"5–6","Given the CIDR block 167.199.170.82/27, determine: i. the total number of IP addresses in the block, ii. the first IP address of the block, iii. the last IP address of the block.")
    h+=fm("Number of addresses N = 2<sup>32 − n</sup>","First address: set the last (32 − n) bits to 0","Last address: set the last (32 − n) bits to 1")
    h+=work("n = 27, free bits = 32 − 27 = 5      N = 2^5 = <b>32 addresses</b>","","Last byte 82  =  010 10010    <i>3 bits locked, 5 bits free</i>","First         =  010 <b>00000</b>  =  64","Last          =  010 <b>11111</b>  =  95")
    h+=res("32 addresses, from 167.199.170.64/27 to 167.199.170.95/27")+d_jump()
    h+=p("This was question 1c of your CIE-1 (October 2026).","small")
    h+=sub("The other two that were asked")
    h+=tbl(["Address","Working","Addresses","First","Last"],[["192.168.10.55/26","6 free bits. Steps of 64: 0, 64 ... and 55 is in 0 to 63","64 (62 usable)","192.168.10.0","192.168.10.63"],["73.22.17.25","No slash, so use the class. 73 is class A, so n = 8","2<sup>24</sup> = 16,777,216","73.0.0.0","73.255.255.255"]],"",[21,31,18,14,16])
    h+=trap(p("<b>Usable</b> or <b>valid</b> hosts = N − 2, because the first address names the network and the last one is for broadcast. If the question says “valid”, write both numbers: 64 in total, 62 for hosts."))+end()
    # ------------------------------------------------ 3.3
    h+=topic("3.3","Subnetting: cutting a block into pieces","6–10","snug")
    h+=idea(p("You have a cake of 256 pieces. Three groups want slices for 120, 60 and 10 people. Two rules: every slice must be a <b>power of 2</b> (2, 4, 8, 16, 32, 64, 128 ...), and you <b>cut the biggest slice first</b>.")+p("That is all of subnetting. It is one of the most repeated numericals in the whole paper."))
    h+=sub("The method, in four steps")+ol("Write the needs from <b>largest to smallest</b>.","Round each need <b>up</b> to a power of 2. For 120 take 128.","Find the slash: /n = 32 − (the power). For 128 = 2<sup>7</sup>, n = 32 − 7 = <b>/25</b>.","Give the blocks one after another. The next block starts right after the last one ends.")
    h+=num("120, 60 and 10 addresses from one /24",8,"6–10","An organization is granted a block of addresses with the beginning address 14.24.74.0/24. The organization needs to have three subblocks of addresses to use in its three subnets: one subblock of 10 addresses, one subblock of 60 addresses, and one subblock of 120 addresses. Design the subblocks.")
    h+=p("The block has 2<sup>32 − 24</sup> = <b>256 addresses</b>, from 14.24.74.0 to 14.24.74.255. Take the largest first:")
    h+=d_cake()+tbl(["Need","Round up","Slash","First address","Last address","Mask"],[["120","128 = 2<sup>7</sup>","32 − 7 = <b>/25</b>","14.24.74.0","14.24.74.127","255.255.255.128"],["60","64 = 2<sup>6</sup>","32 − 6 = <b>/26</b>","14.24.74.128","14.24.74.191","255.255.255.192"],["10","16 = 2<sup>4</sup>","32 − 4 = <b>/28</b>","14.24.74.192","14.24.74.207","255.255.255.240"]],"",[9,15,18,19,20,19])
    h+=p("Used = 128 + 64 + 16 = 208. <b>Unused = 256 − 208 = 48</b> addresses, from 14.24.74.208 to 14.24.74.255.")
    h+=sub("Same question, other numbers. Try them before you look.")
    h+=tbl(["Paper","Given","Answer"],[["Sep 2023 (AI&ML)","195.1.2.0/24 for 10, 60, 120","120: 195.1.2.0/25, 60: 195.1.2.128/26, 10: 195.1.2.192/28"],["Aug 2024 (AI&ML)","223.1.17/24 for at least 60, 90 and 12 interfaces","Subnet 2 (90): 223.1.17.0/25, Subnet 1 (60): 223.1.17.128/26, Subnet 3 (12): 223.1.17.192/28"],["Aug 2024 (AI&DS)","194.2.2.0/24 for 5, 50, 130","Not possible with three single blocks. See below."]],"",[20,30,50])
    h+=trap(p("<b>194.2.2.0/24 for 130, 50 and 5 looks like a mistake in the paper.</b> 130 rounds up to 256, which is the whole block. Say so, then give a workable answer: serve the 130 with two pieces, 194.2.2.0/25 (128) and 194.2.2.200/29 (8). Give the 50 people 194.2.2.128/26 and the 5 people 194.2.2.192/29."))
    h+=num("ISP block 80.70.56.0/21",4,"6–8","An ISP is granted the block 80.70.56.0/21. The ISP needs to allocate addresses for two organizations each with 500 addresses, two organizations each with 250 addresses, and three organizations each with 50 addresses. i. Find the number and range of addresses in the ISP block. ii. Find the range of addresses for each organization and the range of unallocated addresses.")
    h+=p("<b>i.</b> N = 2<sup>32 − 21</sup> = 2<sup>11</sup> = <b>2048 addresses</b>, from 80.70.56.0 to 80.70.63.255.")+p("<b>ii.</b> Round up: 500 → 512 (/23), 250 → 256 (/24), 50 → 64 (/26). Largest first:")
    h+=d_isp()+tbl(["Organisation","Given","Block","From","To"],[["1","512","80.70.56.0/23","80.70.56.0","80.70.57.255"],["2","512","80.70.58.0/23","80.70.58.0","80.70.59.255"],["3","256","80.70.60.0/24","80.70.60.0","80.70.60.255"],["4","256","80.70.61.0/24","80.70.61.0","80.70.61.255"],["5","64","80.70.62.0/26","80.70.62.0","80.70.62.63"],["6","64","80.70.62.64/26","80.70.62.64","80.70.62.127"],["7","64","80.70.62.128/26","80.70.62.128","80.70.62.191"],["Unallocated","320","","80.70.62.192","80.70.63.255"]],"tight",[18,12,26,22,22])
    h+=p("<b>Check:</b> 2 × 512 + 2 × 256 + 3 × 64 = 1728, and 2048 − 1728 = <b>320</b> left.")
    h+=trap(p("512 addresses fill <b>two</b> values of the third number, because one value holds only 256. That is why organisation 1 ends at 57.255 and not at 56.511."))
    h+=num("ISP block 16.12.64.0/20 for eight organisations",2,"6","An ISP is granted the block 16.12.64.0/20. The ISP needs to allocate addresses for 8 organizations, each with 256 addresses. i) Find the number and range of addresses in the ISP block. ii) Find the range of addresses for each organization and the range of unallocated addresses. iii) Show the outline of the address distribution and the forwarding table.")
    h+=p("<b>i.</b> N = 2<sup>32 − 20</sup> = 2<sup>12</sup> = <b>4096 addresses</b>, from 16.12.64.0 to 16.12.79.255.")+p("<b>ii.</b> 256 = 2<sup>8</sup>, so each organisation gets a <b>/24</b>. Organisation 1 gets 16.12.64.0 to 16.12.64.255, organisation 2 gets 16.12.65.0 to 16.12.65.255, and so on up to organisation 8 with 16.12.71.0 to 16.12.71.255. Unallocated: 4096 − 2048 = <b>2048 addresses, 16.12.72.0 to 16.12.79.255</b>, which is the block 16.12.72.0/21.")
    h+=p("<b>iii.</b> Outline and forwarding table:")+d_isp20()+tbl(["Network address / mask","Interface","Network address / mask","Interface"],[["16.12.64.0/24","m0","16.12.68.0/24","<b>m4</b>"],["16.12.65.0/24","m1","16.12.69.0/24","m5"],["16.12.66.0/24","m2","16.12.70.0/24","m6"],["16.12.67.0/24","m3","16.12.71.0/24","m7"],["","","0.0.0.0/0 (default)","m8, to the Internet"]],"tight",[30,16,30,24])
    h+=num("Fixed order: A, B, C, D from 198.16.0.0",1,"8","A large number of consecutive IP address are available starting at 198.16.0.0. Suppose that four organizations, A, B, C, and D, request 4000, 2000, 4000, and 8000 addresses, respectively, and in that order. For each of these, give the first IP address assigned, the last IP address assigned, and the mask in the w.x.y.z/s notation.")
    h+=p("Here you <b>cannot</b> sort by size, because the order is given. So sometimes you must <b>skip</b> addresses, since a block has to start at a multiple of its own size.")
    h+=d_abcd()+tbl(["Org","Need","Given","Mask","First address","Last address"],[["A","4000","4096 = 2<sup>12</sup>","/20","198.16.0.0","198.16.15.255"],["B","2000","2048 = 2<sup>11</sup>","/21","198.16.16.0","198.16.23.255"],["C","4000","4096 = 2<sup>12</sup>","/20","198.16.32.0","198.16.47.255"],["D","8000","8192 = 2<sup>13</sup>","/19","198.16.64.0","198.16.95.255"]],"tight",[8,12,22,12,23,23])
    h+=p("<b>Why skip?</b> C needs 4096 = 16 values of the third number, so it must start at 0, 16, 32, 48 ... After B ends at 23, the next one is <b>32</b>. D needs 32 values, so it must start at 0, 32, 64 ... After 47 the next one is <b>64</b>.")+end()
    # ------------------------------------------------ 3.4
    h+=topic("3.4","Address aggregation and longest mask matching","6–8")
    h+=idea(p("A courier in Delhi does not need every flat number in Bengaluru. One entry, “Bengaluru”, is enough. Only the local office looks at the exact flat. <b>Aggregation</b> is that one entry. <b>Longest mask matching</b> means: when two entries fit, use the more exact one."))
    h+=q("12.44.184.0/21 split into three companies",2,"6–8","A large organization with a large block address (12.44.184.0/21) is split into one medium-size company using the block address (12.44.184.0/22) and two small organizations. If the first small company uses the block (12.44.188.0/23), what is the remaining block that can be used by the second small company? Explain how the datagram destined for the two small companies can be correctly routed.")
    h+=ans(p("<b>Step 1: find the remaining block.</b> /21 = 2<sup>11</sup> = 2048 addresses.")+tbl(["Company","Block","Addresses","Range"],[["Medium","12.44.184.0/22","1024","12.44.184.0 to 12.44.187.255"],["Small 1","12.44.188.0/23","512","12.44.188.0 to 12.44.189.255"],["Small 2","<b>12.44.190.0/23</b>","512","12.44.190.0 to 12.44.191.255"]],"tight",[15,25,17,43])+p("Check: 2048 − 1024 − 512 = 512, so the remaining block is <b>12.44.190.0/23</b>.")
      +p("<b>Step 2: route correctly.</b> Routers outside still see one block, 12.44.184.0/21. This is <b>address aggregation</b>, and it keeps their tables small. The router that joins the three companies uses <b>longest mask matching</b>:")+d_agg()
      +tbl(["Network address / mask","Send to"],[["12.44.188.0/23","Small company 1"],["12.44.190.0/23","Small company 2"],["12.44.184.0/22","Medium company"],["0.0.0.0/0","Rest of the Internet"]],"tight",[50,50])+p("<b>Example:</b> a datagram for 12.44.189.7. With /23 its network is 12.44.188.0, so it goes to small company 1. If the short mask /21 were checked first, it would match too, and the datagram would go the wrong way. So the table is sorted from <b>longest mask to shortest</b>."))
    h+=num("12-bit address space, eight networks",1,"6","Assume we have an internet with a 12-bit address space. The addresses are equally divided between eight networks (N0 to N7). The internetwork communication is done through a router with eight interfaces (m0 to m7). Show the internet outline and the forwarding table (with two columns: prefix in binary and the interface number) for the only router that connects the networks. Assign a network address to each network.")
    h+=work("Total addresses  = 2^12 = 4096","Each network     = 4096 / 8 = 512 = 2^9","Suffix = 9 bits, so prefix = 12 − 9 = <b>3 bits</b>")+d_n8()
    h+=tbl(["Network","Network address","Prefix","Interface","Network","Network address","Prefix","Interface"],[[f"N{i}",f"{i:03b} 000000000",f"<b>{i:03b}</b>",f"m{i}",f"<b>N{i+4}</b>",f"{i+4:03b} 000000000",f"<b>{i+4:03b}</b>",f"m{i+4}"] for i in range(4)],"tight",[11,19,9,11,11,19,9,11])+end()
    # ------------------------------------------------ 3.5
    h+=topic("3.5","IPv4 datagram format","6–10")
    h+=idea(p("This is the label pasted on every packet: which version, how big, how many more stops it may make, who sent it and where it is going. Draw it in <b>rows of 32 bits</b>. The drawing alone carries about half the marks."))
    h+=q("IPv4 datagram format and every field",8,"6–10","Draw the IPv4 datagram format and discuss the need of each field.")
    h+=ans(p("An IPv4 packet is called a <b>datagram</b>. It has a header of 20 to 60 bytes and data. The total size can be up to 65,535 bytes.")+d_ip()
      +tbl(["Field","Bits","What it is for"],[["Version","4","4 (binary 0100) for IPv4"],["HLEN","4","Header length in <b>4-byte words</b>: 5 (20 bytes) to 15 (60 bytes)"],["Service type","8","How the packet should be treated, such as priority"],["Total length","16","Header + data, in bytes. Data = total length − HLEN × 4"],["Identification","16","Same number in all fragments of one datagram"],["Flags","3","Reserved, <b>D</b> (do not fragment), <b>M</b> (more fragments)"],["Fragmentation offset","13","Where this piece belongs, in units of 8 bytes"],["Time to live (TTL)","8","Maximum hops. Each router subtracts 1. At 0 the packet is dropped, so it cannot loop for ever"],["Protocol","8","Who gets the data: ICMP 1, IGMP 2, TCP 6, UDP 17, OSPF 89"],["Header checksum","16","Error check for the <b>header only</b>. Each router recalculates it, because TTL changes"],["Source, destination address","32 + 32","Sender and receiver. They do not change on the way"],["Options and padding","0 to 40 bytes","Testing and debugging, such as recording the route"]],"tight",[27,14,59]))
    h+=mem(p("Rows from top to bottom: <b>V</b>ery <b>H</b>ungry <b>S</b>tudents <b>T</b>ake (Version, HLEN, Service, Total). <b>I</b>dli, <b>F</b>ish, <b>O</b>nion (Identification, Flags, Offset). <b>T</b>ea <b>P</b>lus <b>C</b>offee (TTL, Protocol, Checksum). Then source, destination, options."))
    h+=num("Why is the packet 01000011 thrown away?",2,"6","An IPv4 packet arrives with the first 8 bits as (01000011)<sub>2</sub>. Analyze why the receiver would discard this packet. Justify your reasoning based on the IPv4 header format.")
    h+=work("0100  0011","  |     |","  |     HLEN = 3, so header = 3 × 4 = <b>12 bytes</b>","  version = 4, which is correct")
    h+=res("Discarded. A 12-byte header is impossible, because the minimum IPv4 header is 20 bytes (HLEN at least 5). So the header is corrupted.")
    h+=p("The class example was 01000010, where HLEN = 2 gives 8 bytes. The reasoning is the same. In both papers this came together with count to infinity (topic 3.8).","small")+end()
    # ------------------------------------------------ 3.6
    h+=topic("3.6","Fragmentation","5–8")
    h+=idea(p("A big parcel does not fit through a small door. So you split it into boxes, number them, and put them together at the other end.")+p("The door size of a link is its <b>MTU</b> (maximum transmission unit). For Ethernet it is 1500 bytes."))
    h+=q("What, why, and the fields used",7,"5–8","What is fragmentation? Explain the fragmentation fields in IPV4 header format. / Justify the need for fragmentation in packet-switched networks. Evaluate its impact on network efficiency and reliability.")
    h+=ans(p("<b>Fragmentation</b> means dividing a datagram into smaller pieces so that each piece fits into the frame of the next link.")+p("<b>Why it is needed:</b> each link has its own MTU, and a path can cross links with different MTUs. If the datagram is larger than the MTU of the next link, the router must fragment it.")+d_mtu()+d_frag()
      +tbl(["Header field","Job in fragmentation"],[["Identification (16 bits)","The same number in all fragments, so the destination knows which pieces belong together"],["Flags (3 bits)","First bit reserved. <b>D = 1</b>: do not fragment (the router drops the packet if it is too big). <b>M = 1</b>: more fragments follow, <b>M = 0</b>: this is the last one"],["Fragmentation offset (13 bits)","Position of this piece in the original data = number of its first byte ÷ 8"]],"",[31,69])
      +ul("Only the <b>destination</b> joins the pieces, because fragments may travel by different routes.","The router changes three fields: <b>flags, offset and total length</b>. The checksum is calculated again.","A fragment can be fragmented again. Offsets always refer to the original datagram.")
      +tbl(["Effect on efficiency","Effect on reliability"],[["Every fragment carries its own header","If <b>one</b> fragment is lost, the whole datagram is lost"],["More work for routers and the destination","The destination must keep buffers and a timer"],["But it allows links with a small MTU to be used","Lost pieces are not resent by IP. TCP must resend the data"]],"plain",[50,50])+p("<b>TTL</b> (asked together in Jan 2026): every router reduces it by 1 and drops the packet at 0, so lost packets do not circulate for ever."))
    h+=num("4404-byte packet, MTU 1500",2,"5–6","An IP router with MTU of 1500 bytes has received an IP packet of size 4404 bytes with an IP packet header length 20 bytes. Find the number of fragments generated and identify the MF bit and offset value for each fragment.")
    h+=fm("Data per fragment = MTU − header &emsp; (must divide by 8)","Offset = first byte ÷ 8",where="M = 1 in every fragment except the last")
    h+=work("Data in the packet = 4404 − 20 = 4384 bytes","Data per fragment  = 1500 − 20 = 1480 bytes   <i>1480 / 8 = 185, fine</i>","Fragments          = 4384 / 1480 = 2.96, so <b>3</b>")
    h+=tbl(["Fragment","Data bytes","Byte range","Total length","MF bit","Offset"],[["1","1480","0 to 1479","1500","<b>1</b>","<b>0</b>"],["2","1480","1480 to 2959","1500","<b>1</b>","1480 / 8 = <b>185</b>"],["3","1424","2960 to 4383","1444","<b>0</b>","2960 / 8 = <b>370</b>"]],"tight",[14,15,21,17,11,22])
    h+=p("<b>Check:</b> 1480 + 1480 + 1424 = 4384.")
    h+=num("Offset 100, HLEN 5, total length 100",2,"6","A packet has arrived in which the offset value is 100, the value of HLEN is 5, and the value of the total length field is 100. What are the numbers of the first byte and the last byte?")
    h+=work("First byte = offset × 8       = 100 × 8      = <b>800</b>","Header     = HLEN × 4         = 5 × 4        = 20 bytes","Data       = total − header   = 100 − 20     = 80 bytes","Last byte  = first + data − 1 = 800 + 80 − 1 = <b>879</b>")
    h+=trap(p("Forgetting the <b>× 8</b> and the <b>− 1</b> are the two usual mistakes. Also, without the M bit you cannot say whether this is the last fragment."))+end()
    # ------------------------------------------------ 3.7
    h+=topic("3.7","Distance-vector routing (Bellman-Ford)","6–9")
    h+=idea(p("You are new in town and want to reach the station. You ask each neighbour: “How far are <b>you</b> from the station?” You add the distance to that neighbour, and choose the smallest total.")+p("Every router does exactly this. Its list of distances to everyone is called its <b>distance vector</b>. Neighbours keep exchanging these lists until nothing changes."))
    h+=fm("D<sub>xy</sub> = min { D<sub>xy</sub> , c<sub>xz</sub> + D<sub>zy</sub> }",where="Keep my old distance to y, or go through neighbour z: whichever is smaller. This is the Bellman-Ford equation.")+d_bf()
    h+=q("Bellman-Ford on the A to G graph",4,"6–9","Perform the following operations using Bellman ford equation: i. Write the distance vectors for all nodes. ii. Update the vector for node B after receiving vector from node E. iii. Again update the vector for node B after E receiving vector from node F and forwarding updated vector from node E to node B.")
    h+=d_net(cap="This same graph has come in 7 of the 24 papers (topics 3.7 and 3.9). Learn it.")
    h+=ans(p("<b>i. First distance vectors.</b> Each node knows only its direct neighbours. Everything else is ∞. Read each column as one vector:")
      +tbl(["To"]+list("ABCDEFG"),[[t]+[z(V0[n][t]) for n in "ABCDEFG"] for t in "ABCDEFG"],"tight c")
      +p("<b>ii. B receives E’s vector.</b> The cost from B to E is <b>4</b>, so B adds 4 to each value of E and keeps the smaller one:")
      +tbl(["To","Old B","E says","4 + E","New B"],[[t,z(V0["B"][t]),z(V0["E"][t]),z(4+V0["E"][t]),(f"<b>{z(B1[t])}</b>" if B1[t]!=V0["B"][t] else z(B1[t]))] for t in "ABCDEFG"],"tight c",[16,21,21,21,21])
      +p("New routes found: <b>D = 9</b> and <b>F = 6</b>, both through E.")
      +p("<b>iii. E first receives F’s vector (cost 2), then sends its new vector to B:</b>")
      +tbl(["To","Old E","2 + F","New E","4 + new E","Old B","New B"],[[t,z(V0["E"][t]),z(2+V0["F"][t]),(f"<b>{z(E1[t])}</b>" if E1[t]!=V0["E"][t] else z(E1[t])),z(4+E1[t]),z(B1[t]),(f"<b>{z(B2[t])}</b>" if B2[t]!=B1[t] else z(B2[t]))] for t in "ABCDEFG"],"tight c",[10,15,15,15,15,15,15])
      +p("Now B also knows <b>G = 7</b>, through E."))
    h+=sub("The September 2022 version: B hears from A first, then from E")
    h+=p("After A’s vector (cost 2): D becomes 2 + 3 = <b>5</b>. After E’s vector (cost 4): F becomes 4 + 2 = <b>6</b>. So B = [A 2, B 0, C 5, D 5, E 4, F 6, G ∞]. It also asked for the final tree and distance vector of B:")
    _DB=dijkstra(AG,"B")[-1][2]
    h+=cols(graph({k:(x*.62+4,y*.72) for k,(x,y) in AGP.items()},AG,"Final least-cost tree of B",330,156,"B",dtree(_DB,"B"),r=14),path_tbl(AG,"B"),cls="mid")
    h+=sub("If it asks for the algorithm")
    h+=code("<b>Distance_Vector_Routing()</b>\n  D[myself] = 0\n  for each node y:\n      if y is a neighbour: D[y] = cost of the link to y\n      else:                D[y] = infinity\n  send my vector to all neighbours\n\n  repeat for ever:\n      wait for a vector from neighbour w, or a change in a link\n      for each node y:\n          D[y] = min( D[y], cost(myself, w) + Dw[y] )\n      if anything changed: send my vector to all neighbours")+end()
    # ------------------------------------------------ 3.8
    h+=topic("3.8","Count to infinity","6")
    h+=idea(p("Two friends each believe the other knows the way to a shop that has <b>closed</b>. “I can go through you.” “And I can go through you.” Nobody checks, and the distance they believe in keeps growing. In distance-vector routing, <b>good news travels fast, but bad news travels slowly</b>."))
    h+=q("The problem and its solutions",6,"6","Explain the Count-to-infinity problem and discuss the solution.")
    h+=ans(p("When a link breaks, its cost becomes infinity. In distance-vector routing it may take many updates before every router learns this. Meanwhile the cost climbs step by step. This is the <b>count-to-infinity</b> problem.")+d_cti()
      +ol("<b>Before:</b> A reaches X directly with cost 1. B reaches X through A with cost 2.","The link A–X <b>breaks</b>. A sets its cost to ∞.","But B sends its <b>old table</b> first: “I can reach X with cost 2.”","A believes it and sets cost 2 + 1 = <b>3</b>, through B.","A tells B, so B sets 3 + 1 = <b>4</b>. Then A sets 5, and so on up to infinity (16 in RIP).","All this time, packets for X bounce between A and B. This is a <b>routing loop</b>.")
      +p("<b>Solutions</b>")+tbl(["Method","How it works","Limit"],[["Small infinity","Define infinity as <b>16</b>, as RIP does, so the counting stops soon","The network can have at most 15 hops"],["Split horizon","<b>Never tell a neighbour what you learned from that neighbour.</b> B learned X from A, so B stays silent about X","A cannot tell whether the route is gone or only hidden"],["Poisoned reverse","B does tell A about X, but with distance <b>∞</b>: “do not use this, I learned it from you”","Longer update messages"],["Triggered update","Send bad news at once, without waiting for the timer","More traffic"]],"",[20,50,30])
      +p("Split horizon with poisoned reverse cures the two-node loop. A loop of <b>three or more</b> nodes is not guaranteed to be cured. Link-state routing avoids the problem."))+end()
    # ------------------------------------------------ 3.9
    h+=topic("3.9","Link-state routing and Dijkstra","5–10")
    h+=idea(p("In distance vector you only know what your neighbours tell you. In link state, <b>every router gets the full map</b> and finds the shortest routes by itself, like Google Maps.")+p("The method for finding the shortest routes is <b>Dijkstra’s algorithm</b>, and it is one simple rule: <b>always pick the nearest node you have not picked yet</b>, then see whether it gives a shorter way to its neighbours."))
    h+=q("The link-state routing algorithm",6,"6–8","Explain the Link state routing algorithm with an example.")
    h+=ans(d_flood()+ol("Each node finds its neighbours and the cost of each link.","It writes this in a <b>link-state packet (LSP)</b> and sends it to all nodes. This is <b>flooding</b>.","From all the LSPs, every node builds the same <b>link-state database (LSDB)</b>, which is the full map.","Each node runs <b>Dijkstra’s algorithm</b> on the LSDB to get its own least-cost tree and forwarding table.")
      +code("<b>Dijkstra(root)</b>\n  Tree = { root },  D[root] = 0\n  for each other node y:\n      if y is a neighbour of root: D[y] = cost of that link\n      else:                        D[y] = infinity\n\n  repeat until all nodes are in Tree:\n      w = the node outside Tree with the smallest D[w]\n      add w to Tree\n      for each neighbour x of w that is outside Tree:\n          D[x] = min( D[x], D[w] + cost(w, x) )")+p("As the example, solve the graph on the next page."))
    h+=tbl(["Point","Distance vector","Link state"],[["What it sends","Its distances to all nodes","Only the costs to its neighbours"],["To whom","Neighbours only","Every node (flooding)"],["Algorithm","Bellman-Ford","Dijkstra"],["Speed","Slow, count to infinity","Fast"],["Protocol","RIP","OSPF"]],"tight",[24,38,38])
    h+=num("Least-cost paths from A",3,"5–8","Using the given network graph, apply the Link State Routing algorithm to determine the least cost path from source node A to all other nodes. Show your calculations and the resulting routing table.")
    h+=d_grow()+p("Now the same thing as a table. This is what you write in the exam. “7, B” means cost 7, coming from B. The boxed value is the smallest one left, so that node is picked next. Grey values are final.")
    h+=dij_tbl(AG,"A")+cols(path_tbl(AG,"A"),graph({k:(x*.62+4,y*.72) for k,(x,y) in AGP.items()},AG,"Least-cost tree of A",330,156,"A",dtree(dijkstra(AG,"A")[-1][2],"A"),r=14),cls="mid")
    h+=trap(p("Watch <b>G</b>. It is 10 through C at first, then improves to <b>9 through F</b>. Examiners look for this step."))
    h+=num("Tree and forwarding table for B",1,"6","Create the shortest-path tree and the forwarding table for node B in the network given below using Dijkstra’s routing algorithm.")
    h+=p("Same graph, but start at B.")+dij_tbl(AG,"B")+p("The tree and the forwarding table are the ones at the end of topic 3.7. Note <b>D</b>: through A it costs 2 + 3 = 5, through E it costs 4 + 5 = 9, so A is chosen.")
    h+=num("From s to e, with one-way links",1,"8","Write an algorithm for Dijkstra’s. Apply Dijkstra’s algorithm, to find the least-cost path from node ‘s’ to node ‘e’ for the given topology.")
    h+=p("Arrows show the only allowed direction.")+graph({k:(x+66,y) for k,(x,y) in SEP.items()},SE,None,W-10,216,"s",dtree(dijkstra(SE,"s",True)[-1][2],"s"),True)+dij_tbl(SE,"s",True)
    h+=res("Least cost from s to e = 4. Path: s → a → d → e (1 + 1 + 2).")+p("The path s → a → c → e (1 + 2 + 1) also costs 4. It is a tie, so mention both.")
    h+=num("Five nodes, from A",1,"10","Given the network diagram with the specified link costs, apply Dijkstra’s shortest path algorithm to find the shortest path from node A to every other node in the network. Then, construct and draw the corresponding least-cost spanning tree rooted at node A.")
    h+=cols(graph(N5P,N5,"Least-cost tree rooted at A",370,222,"A",dtree(dijkstra(N5,"A")[-1][2],"A")),path_tbl(N5,"A"),cls="mid")+dij_tbl(N5,"A")+p("B improves from 7 (direct) to <b>6</b> through E and C.")
    h+=num("Six nodes, from E",1,"8","Consider the network given below, use Dijkstra’s algorithm to find the shortest path from source node E to all other nodes. Find the shortest path tree from node E to all other node.")
    h+=cols(graph({k:(x*.86,y) for k,(x,y) in N6P.items()},N6,"Shortest-path tree of E",370,222,"E",dtree(dijkstra(N6,"E")[-1][2],"E")),path_tbl(N6,"E"),cls="mid")+dij_tbl(N6,"E")+p("There are ties: C and D both cost 3, and B costs 4 either directly or through D (3 + 1). Any choice is accepted.")+end()
    # ------------------------------------------------ 3.10
    h+=topic("3.10","RIP: Routing Information Protocol","6–10","snug")
    h+=idea(p("RIP simply <b>counts how many networks you must cross</b>. Fewer hops means a better route. It does not care whether a road is fast or slow. It is distance-vector routing (topic 3.7) turned into a real protocol."))
    h+=sub("First: the structure of the Internet")+p("The Internet is too big for one routing protocol. So it is divided into <b>autonomous systems (AS)</b>: groups of networks and routers under one administration, such as one ISP.")+d_as()
    h+=tbl(["","Intradomain (inside one AS)","Interdomain (between ASs)"],[["Protocols","<b>RIP</b> (distance vector), <b>OSPF</b> (link state)","<b>BGP</b> (path vector)"],["Goal","Best path","Follow the policy agreed between ASs"]],"tight",[16,42,42])
    h+=q("How RIP works",6,"6–10","Explain RIP protocol with an example. / Illustrate Hop Count in RIP with a suitable example. / Mention the problems related to RIP and how some of them could be solved.")
    h+=ans(p("<b>RIP (Routing Information Protocol)</b> is an intradomain routing protocol based on the <b>distance-vector</b> algorithm. Its cost is the <b>hop count</b>: the number of networks a packet crosses to reach the destination.")+d_hops()
      +ul("The maximum is <b>15 hops</b>. <b>16 means infinity</b> (no connection). So RIP suits small networks only.","A forwarding table has three columns: destination network, next router, cost in hops.")
      +three(rtab("R1",[("N1","–",1),("N2","–",1),("N3","R2",2),("N4","R2",3)]),rtab("R2",[("N1","R1",2),("N2","–",1),("N3","–",1),("N4","R3",2)]),rtab("R3",[("N1","R2",3),("N2","R2",2),("N3","–",1),("N4","–",1)]))
      +p("<b>Messages.</b> RIP runs over <b>UDP, port 520</b>. A <b>request</b> asks for routes, for example when a router has just started. A <b>response</b> gives them, either as an answer or by itself every 30 seconds.")
      +tbl(["Timer","Value","Job"],[["Periodic","25 to 35 s","When to send the next update"],["Expiration","180 s","No update for this route, so set its cost to 16"],["Garbage collection","120 s","After that, delete the route"]],"tight",[28,20,52])
      +p("<b>Problems and their solutions</b>")+ul("Slow to settle, and count to infinity: use split horizon, poisoned reverse and triggered updates.","Limit of 15 hops: use OSPF for large networks.","Ignores speed and delay: OSPF uses a cost instead."))
    h+=q("How RIP updates the tables",3,"6","Illustrate routing information protocol with suitable network and show changes in tables when update messages have been exchanged between routers.")
    h+=ans(p("A router sends its <b>whole forwarding table</b> to its neighbours. The receiver <b>adds 1</b> to every cost and writes the <b>sender as next router</b>. Then, for each received row:")
      +tbl(["If","Then"],[["the network is not in my table","add it"],["the new cost is lower","replace my row"],["the new cost is higher, but it comes from the same next router","replace my row, because that router has newer information"],["anything else","keep my row"]],"tight plain",[54,46])+d_ripnet()
      +p("<b>1. At the start</b> each router knows only its own networks:")+rset(S1)+p("<b>2. R1, R3 and R4 receive R2’s table.</b> Yellow rows are new:")+rset(S2,S1)+p("<b>3. After all exchanges</b> the tables are stable:")+rset(S3,S2)
      +p("<b>One row explained:</b> R2 says “N5, cost 1”. R1 adds 1 and stores “N5, next router R2, cost 2”."))
    h+=q("RIP vs OSPF",1,"6","Differentiate between intradomain routing protocol RIP and OSPF protocol with respect to performance.")
    h+=ans(tbl(["Point","RIP","OSPF"],[["Algorithm","Distance vector (Bellman-Ford)","Link state (Dijkstra)"],["Cost","Hop count, at most 15","Set by the administrator: speed, delay, reliability"],["Update messages","Simple, only to neighbours, little traffic","Flooded in the whole area, can use much bandwidth"],["Settles","Slowly, may count to infinity","Quickly after flooding, but Dijkstra needs time"],["Robustness","One wrong table spreads to others","Better: each router calculates its own tree"],["Areas","No","Yes, with a backbone"],["Carried in","UDP, port 520","IP directly, protocol 89"],["Good for","Small networks","Medium and large networks"]],"",[20,38,42]))+end()
    # ------------------------------------------------ 3.11
    h+=topic("3.11","OSPF: Open Shortest Path First","5–8","snug")
    h+=idea(p("OSPF is <b>link-state routing in real life</b>. Every router has the map, every network has a <b>cost</b>, and a big network is divided into <b>areas</b> so that the map stays small."))
    h+=q("How OSPF works, with an example",6,"5–8","Illustrate how the OSPF protocol operates in a network and demonstrate its key features through an example. / Using a suitable Autonomous Systems, illustrate OSPF intra domain routing protocol.")
    h+=ans(p("<b>OSPF (Open Shortest Path First)</b> is an intradomain routing protocol based on <b>link-state routing</b>. Each router floods its link information, builds the same database, and runs Dijkstra.")
      +p("<b>1. Metric.</b> The administrator gives each network a cost, based on throughput, delay or reliability. Costs are added along the path:")+d_ospf()
      +three(rtab("R1",[("N1","–",4),("N2","–",5),("N3","R2",8),("N4","R2",12)]),rtab("R2",[("N1","R1",9),("N2","–",5),("N3","–",3),("N4","R3",7)]),rtab("R3",[("N1","R2",12),("N2","R2",8),("N3","–",3),("N4","–",4)]))
      +p("<b>2. Areas.</b> Flooding a large AS would create too much traffic. So the AS is divided into areas, and flooding stays inside an area.")+d_areas()
      +ul("<b>Area 0 is the backbone.</b> It connects all other areas.","An <b>area border router</b> passes a summary of its area to the backbone.","An <b>AS boundary router</b> connects to other autonomous systems.")
      +p("<b>3. Five message types</b>")+tbl(["Message","Use"],[["1 Hello","Greet neighbours and check that they are alive"],["2 Database description","Send a summary of my database to a new neighbour"],["3 Link-state request","Ask for missing information"],["4 Link-state update","Carries the link-state advertisements. The main message"],["5 Link-state acknowledgment","Confirms them, so flooding is reliable"]],"tight",[36,64])
      +p("<b>4. Key features</b>")+cols(ul("Settles fast, no count to infinity.","Cost can reflect speed or delay.","Areas make it scalable."),ul("Authentication stops false routing messages.","Runs directly over IP (protocol 89).")))
    h+=sub("For 8 marks, add the five link-state advertisements (LSA)")
    h+=tbl(["LSA","What it announces"],[["Router link","A router and its links"],["Network link","A network, announced by its designated router"],["Summary link to network","Networks of one area, told to other areas by the area border router"],["Summary link to AS","Where the AS boundary router is"],["External link","Networks outside the AS"]],"tight",[32,68])+end()
    # ------------------------------------------------ 3.12
    h+=topic("3.12","ARP, ICMP and IGMP: the helpers of IP","4–8","snug")
    h+=idea(p("IP is the <b>main</b> protocol of the network layer. It needs three helpers, called <b>auxiliary protocols</b>:")+ul("<b>ARP</b> finds a MAC address when only the IP address is known.","<b>ICMP</b> reports problems, because IP itself has no way to complain.","<b>IGMP</b> manages who wants to receive a group (multicast) stream."))
    h+=q("ARP and address mapping",1,"6","Explain ARP (Address Resolution Protocol). Describe ARP request and reply message formats. / What is address mapping? Explain why mapping between logical and physical addresses is required.")
    h+=ans(p("<b>Address mapping</b> means finding the MAC (physical) address for a known IP (logical) address. It is needed because routers decide with IP addresses, but a <b>frame on a link can be delivered only with a MAC address</b>. A fixed table would go out of date when a card or an IP address changes, so <b>ARP</b> does it dynamically.")+d_arp()
      +tbl(["Field of the ARP packet","Request","Reply"],[["Hardware type, protocol type","1 (Ethernet), 0800 (IPv4)","same"],["Hardware length, protocol length","6, 4 (bytes)","same"],["Operation","<b>1</b>","<b>2</b>"],["Source MAC and IP address","A’s","B’s"],["Destination MAC address","All 0s, because it is unknown","A’s MAC"],["Destination IP address","B’s IP","A’s IP"],["Frame is sent to","FF:FF:FF:FF:FF:FF (everyone)","A only"]],"tight",[38,36,26]))
    h+=q("ICMP error and query messages",1,"8","Differentiate between ICMP error messages and ICMP query messages, with examples such as Destination Unreachable, Echo Request, and Redirect.")
    h+=ans(p("<b>ICMP (Internet Control Message Protocol)</b> carries error reports and simple questions for IP.")+d_icmp()+tbl(["Point","Error-reporting messages","Query messages"],[["Purpose","Tell the source that its datagram had a problem","Test something or ask for information"],["Reply","None. One way, always to the original source","Yes. Request and reply come in pairs"],["Carries","IP header + first 8 bytes of the failed datagram","Identifier and sequence number"]],"",[16,44,40])
      +tbl(["Message (type)","Kind","Meaning"],[["Destination unreachable (3)","Error","The network, host or port cannot be reached"],["Source quench (4)","Error","Slow down (no longer used)"],["Redirect (5)","Error","There is a better router for this destination"],["Time exceeded (11)","Error","TTL became 0. Used by traceroute"],["Parameter problem (12)","Error","A wrong value in the header"],["Echo request (8), reply (0)","Query","Used by <b>ping</b> to see if a host is alive"],["Timestamp request (13), reply (14)","Query","Round-trip time and clock check"]],"tight",[39,13,48]))
    h+=q("IGMP and group membership",2,"4–8","Explain IGMP (Internet Group Management Protocol). Discuss group membership operations (Join, Leave, Report). / Explain IGMP packet format with neat figure.")
    h+=ans(p("<b>IGMP</b> tells a local router which <b>multicast groups</b> have members on its network. It works between hosts and their router. It is not a routing protocol, and its messages travel inside IP (protocol 2).")+d_igmp()
      +tbl(["Operation","What happens"],[["Join (membership report)","A host that wants a group sends a report. The router adds the group to its list."],["Query","The router asks regularly: “is anyone still interested?”"],["Report","One member answers after a random delay, so that not everyone replies at once."],["Leave","A host sends a leave message. The router asks once more. If nobody answers, it removes the group."]],"",[27,73])
      +bitrows([[("Type",8,"h","8 bits"),("Max. response time",8,"h","8 bits"),("Checksum",16,"h","16 bits")],[("Group address",32,"","32 bits, all 0s in a general query")]],"IGMP message, 8 bytes. Type: query 0x11, report 0x16, leave 0x17.",scale=(0,8,16,31),name="igmp fmt"))
    h+=tbl(["","Unicast","Multicast","Broadcast"],[["Who receives","One device","A group that joined","Everyone on the network"],["Example","A video call to one friend","Live match on hostel IPTV","An ARP request"]],"tight",[17,27,31,25])+end()
    # ------------------------------------------------ last page
    h+=onepage("Unit 3 formulas and numbers",tbl(["For","Formula"],[["Addresses in a /n block","2<sup>32 − n</sup> &emsp; usable hosts = 2<sup>32 − n</sup> − 2"],["Slash for a need","round up to 2<sup>k</sup>, then n = 32 − k"],["Classes by first byte","A 0–127, B 128–191, C 192–223, D 224–239, E 240–255"],["IPv4 header","HLEN × 4 bytes, from 20 to 60"],["Fragment","offset = first byte ÷ 8 &emsp; last byte = offset × 8 + data − 1"],["Bellman-Ford","D<sub>xy</sub> = min { D<sub>xy</sub> , c<sub>xz</sub> + D<sub>zy</sub> }"],["RIP","max 15 hops, 16 = infinity, UDP 520, timers 30, 180, 120 s"],["OSPF","protocol 89, Area 0 = backbone"],["Protocol field","ICMP 1, IGMP 2, TCP 6, UDP 17, OSPF 89"]],"tight",[28,72])
      +sub("Test yourself: cover the right side")+tbl(["Question","Answer"],[["Class of 200.1.2.3?","C"],["How many addresses in a /28?","16 (14 usable)"],["Which slash for 100 hosts?","128 = 2<sup>7</sup>, so /25"],["First and last address of 10.0.0.70/26?","10.0.0.64 and 10.0.0.127"],["HLEN = 6. Header size?","24 bytes"],["Offset 185. First byte number?","1480"],["Who joins the fragments again?","Only the destination"],["Which routing counts to infinity?","Distance vector"],["Dijkstra: which node is picked next?","The nearest one not yet in the tree"],["ARP request and reply: how are they sent?","Broadcast, then unicast"]],"qa tight",[56,44]))
    pre=prep("Binary in five minutes",p("Unit 3 numericals need only three small skills. Learn them once and every address question becomes easy.")
      +sub("1. A byte is 8 switches")+p("Each switch has a fixed value. A number is the sum of the switches that are on.")+d_place()
      +sub("2. The slash number tells you the size")+p("An IP address has 32 bits. A /n locks the first n bits. The rest are free, and each free bit doubles the number of addresses.")
      +tbl(["Slash","Addresses","Last mask byte","Slash","Addresses","Slash","Addresses"],[["/24","256","0","<b>/28</b>","16 &ensp;(mask 240)","<b>/23</b>","512"],["/25","128","128","<b>/29</b>","8 &ensp;(mask 248)","<b>/22</b>","1024"],["/26","64","192","<b>/30</b>","4 &ensp;(mask 252)","<b>/21</b>","2048"],["/27","32","224","<b>/32</b>","1 &ensp;(mask 255)","<b>/20</b>","4096"]],"tight",[10,14,17,11,22,11,15])
      +p("One step up in the slash means <b>half</b> the addresses. One step down means <b>double</b>.")
      +sub("3. Blocks start at multiples of their size")+p("A /27 has 32 addresses, so its blocks start at 0, 32, 64, 96 and so on. To find the block of .82, count in 32s until you pass 82. It lies between 64 and 95. No binary needed.")
      +mem(p("Learn this line by heart: <b>2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096</b>. These are 2<sup>1</sup> to 2<sup>12</sup>."),"Do this now"),"prep3")
    op=opener(3,"Network layer",p("The network layer has two jobs. <b>Addressing:</b> give every device a unique IP address (3.1 to 3.6). <b>Routing:</b> find the best path through many routers (3.7 to 3.11).")+p("This unit has the most reliable marks in the paper. The numericals repeat almost word for word."),["3.3","3.6","3.10","3.5","3.1","3.2","3.8","3.11"],12,16)
    return f'<div class="unit3">{op}{pre}{h}</div>'
