from kit import *
W=642
# ============================================================ diagrams
def d_jitter():
    d=D(W,128,"jitter"); x=lambda t:150+t*2.35
    d.text(10,34,"Sent",13,600,a="start"); d.text(10,94,"Arrived",13,600,a="start")
    S=[0,30,60,90,120]; R=[45,75,115,145,195]
    for y in (34,94): d.arrow(120,y,632,y,GREY,1.3,size=6)
    for a,b in zip(S,R): d.line(x(a),44,x(b),84,"#D5DBE4",1.3,"3 4")
    for T,y,g in ((S,34,[30]*4),(R,94,[30,40,30,50])):
        for i,t in enumerate(T):
            d.rect(x(t)-7,y-10,14,20,C.A if y==34 else GOOD,None,3)
            if i: d.text((x(T[i-1])+x(t))/2,y-(18 if y==34 else -20),f"{g[i-1]} ms",11.5,600,INK if g[i-1]==30 else BAD)
    return d.out("Packets leave every 30 ms but arrive with uneven gaps. That unevenness is jitter.")
def d_components():
    d=D(W,212,"components")
    d.pc(86,86,"",96); d.pc(556,86,"",96)
    d.line(138,86,504,86,C.A,5); d.box(262,42,118,32,"Message",WARNT,WARN,13)
    d.arrow(392,58,452,58,WARN,1.8)
    d.text(321,106,"Transmission medium",13,600); d.text(321,123,"copper wire, fibre or air",11.5,400,GREY)
    for x,t in ((86,"Sender"),(556,"Receiver")): d.text(x,137,t,13,700)
    for x in (26,496): d.box(x,166,120,34,"Protocol",C.T,C.A,13)
    d.line(150,183,492,183,C.A,1.5,"5 5"); d.text(321,183,"both follow the same rules",12,500,GREY,halo=True)
    for x,y,n in ((250,42,1),(24,60,2),(618,60,3),(230,106,4),(26,166,5)): d.circle(x,y,10.5,C.A); d.text(x,y,str(n),12,700,WHITE)
    return d.out("The five components")
def d_flow():
    d=D(W,246,"dataflow")
    for i,(t,s) in enumerate((("Simplex","one way only"),("Half duplex","both ways, one at a time"),("Full duplex","both ways, same time"))):
        y=36+i*82
        d.text(4,y-8,t,14,700,a="start"); d.text(4,y+11,s,11.5,400,GREY,a="start")
        d.box(190,y-22,84,44,("Keyboard","Walkie A","Phone A")[i]); d.box(556,y-22,84,44,("Computer","Walkie B","Phone B")[i])
        if i==0: d.arrow(282,y,548,y,sw=2.4)
        if i==1:
            d.arrow(282,y-10,548,y-10,sw=2.4); d.arrow(548,y+12,282,y+12,GOOD,2.4,"7 5")
            d.text(415,y-20,"first A talks",11.5,500,GREY); d.text(415,y+24,"then B talks",11.5,500,GREY)
        if i==2: d.arrow(282,y-8,548,y-8,sw=2.4); d.arrow(548,y+8,282,y+8,GOOD,2.4)
    return d.out("Three ways data can flow")
def d_topo():
    d=D(W,452,"topologies"); R=14
    def nd(x,y,t,fill=None): d.circle(x,y,R,fill or C.T,C.A,1.8); d.text(x,y,t,13,700)
    # mesh
    cx,cy,r=150,118,72; P=[(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in (-90,-18,54,126,198)]
    for i in range(5):
        for j in range(i): d.line(*P[i],*P[j],C.A,1.5)
    for q_,t in zip(P,"ABCDE"): nd(*q_,t)
    d.text(cx,16,"Mesh",15,700); d.text(cx,212,"everyone joined to everyone",12,400,GREY)
    # star
    cx=490; P=[(cx+r*1.15*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in (-90,-18,54,126,198)]
    for q_ in P: d.line(cx,cy,*q_,C.A,1.8)
    d.box(cx-27,cy-15,54,30,"Hub",C.A,None,13,700,WHITE)
    for q_,t in zip(P,"ABCDE"): nd(*q_,t)
    d.text(cx,16,"Star",15,700); d.text(cx,212,"everyone joined to one hub",12,400,GREY)
    # bus
    y0=360; d.line(30,y0,270,y0,INK,5); d.line(30,y0-10,30,y0+10,INK,5); d.line(270,y0-10,270,y0+10,INK,5)
    for x,t in zip((66,122,178,234),"ABCD"): d.line(x,y0,x,y0-44,C.A,1.8); d.circle(x,y0,4.5,WARN); nd(x,y0-56,t)
    d.text(150,252,"Bus",15,700); d.text(150,y0+22,"one long cable (backbone)",12,500); d.text(150,436,"everyone taps into one cable",12,400,GREY)
    d.text(59,y0-22,"drop line",11,500,GREY,"end"); d.text(272,y0+22,"cable end",11,500,GREY); d.text(66,y0+14,"tap",11,500,WARN,"middle") if False else None
    # ring
    cx,cy,r=490,346,64; A_=(-90,-30,30,90,150,210); P=[(cx+r*1.25*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in A_]
    for i in range(6):
        (x1,y1),(x2,y2)=P[i],P[(i+1)%6]; an=math.atan2(y2-y1,x2-x1); d.arrow(x1+16*math.cos(an),y1+16*math.sin(an),x2-17*math.cos(an),y2-17*math.sin(an),sw=1.8,size=7)
    for q_,t in zip(P,"ABCDEF"): nd(*q_,t)
    d.text(cx,252,"Ring",15,700); d.text(cx,436,"each joined to its two neighbours",12,400,GREY)
    d.line(321,8,321,442,"#E6EAF0",1.2); d.line(8,232,634,232,"#E6EAF0",1.2)
    return d.out("Draw these four from memory. They carry most of the marks.")
def d_hybrid():
    d=D(420,132,"hybrid")
    d.line(40,24,380,24,INK,5); d.text(210,9,"bus backbone",11.5,500,GREY)
    for cx in (90,210,330):
        d.line(cx,24,cx,62,C.A,1.8); d.box(cx-20,56,40,24,"Hub",C.A,None,12,700,WHITE)
        for dx in(-34,0,34): d.line(cx,80,cx+dx,106,C.A,1.6); d.circle(cx+dx,114,9,C.T,C.A,1.6)
    return d.out("Hybrid: three small stars joined by a bus")
LAY=[("5","Application"),("4","Transport"),("3","Network"),("2","Data link"),("1","Physical")]
def d_stack():
    d=D(W,262,"tcpip"); U=["Message","Segment","Datagram","Frame","Bits"]
    J=["what the user wants: web, mail, files","from one program to another program","from one host to another host","across one link, to the next device","bits become signals on the medium"]
    d.text(110,10,"Layer",12,700,C.A); d.text(278,10,"Unit",12,700,C.A); d.text(352,10,"Job",12,700,C.A,"start")
    for i,(n,t) in enumerate(LAY):
        y=24+i*47; d.box(4,y,212,40,f"{n}  {t}",C.T if i<3 else WARNT,C.A if i<3 else WARN,14.5,700)
        d.text(278,y+20,U[i],13.5,600); d.text(352,y+20,J[i],13,400,a="start")
        if i<4: d.arrow(110,y+40.5,110,y+47,GREY,1.2,size=4)
    return d.out("The five layers. Blue layers work end to end. Yellow layers work one link at a time.")
def d_path():
    d=D(W,286,"layers through a router"); bw,bh,gp=132,34,42; xa,xr,xb=2,255,508
    for x,t,k in((xa,"Host A",0),(xr,"Router",2),(xb,"Host B",0)):
        d.text(x+bw/2,10 if k==0 else 10+gp*2,t,13.5,700)
        for i in range(k,5): d.box(x,24+i*gp,bw,bh,LAY[i][1],C.T if i<3 else WARNT,C.A if i<3 else WARN,13,600)
    U=["message","segment","datagram","frame","bits"]
    for i in range(5):
        y=24+i*gp+bh/2; col=C.A if i<3 else WARN
        if i<2: d.arrow(xa+bw+3,y,xb-3,y,col,1.6,"6 5","both",7); d.text(321,y-9,f"same {U[i]} at both ends",12,600,col)
        else:
            for a,b in((xa+bw,xr),(xr+bw,xb)): d.arrow(a+3,y,b-3,y,col,1.6,"6 5","both",7); d.text((a+b)/2,y-9,U[i],12,600,col)
    d.line(xa+bw/2,24+5*gp-4,xa+bw/2,262,INK,2.4); d.line(xa+bw/2,262,xr+40,262,INK,2.4); d.line(xr+40,262,xr+40,24+5*gp-4,INK,2.4)
    d.line(xr+bw-40,24+5*gp-4,xr+bw-40,262,INK,2.4); d.line(xr+bw-40,262,xb+bw/2,262,INK,2.4); d.line(xb+bw/2,262,xb+bw/2,24+5*gp-4,INK,2.4)
    d.text(172,277,"link 1",12,500,GREY); d.text(468,277,"link 2",12,500,GREY)
    return d.out("Dashed lines are imaginary (logical) connections. Only the solid line at the bottom really carries bits.")
def d_encap():
    d=D(W,262,"encapsulation"); rh=36; gp=46
    rows=[("Application",[("Message",150,WHITE)],"Message",""),
          ("Transport",[("H4",46,C.T),("Message",150,WHITE)],"Segment","adds port numbers"),
          ("Network",[("H3",46,"#D5E3F6"),("H4",46,C.T),("Message",150,WHITE)],"Datagram","adds IP addresses"),
          ("Data link",[("H2",46,WARNT),("H3",46,"#D5E3F6"),("H4",46,C.T),("Message",150,WHITE),("T2",40,WARNT)],"Frame","adds MAC addresses + check")]
    right=404
    for i,(l,cells,u,n) in enumerate(rows):
        y=4+i*gp; d.text(2,y+rh/2,l,13,600,a="start")
        ws=[c[1] for c in cells]; x=right-sum(ws)+(40 if i==3 else 0)
        for t,w_,fl in cells: d.rect(x,y,w_,rh,fl,C.A,3,1.4); d.text(x+w_/2,y+rh/2,t,13,600); x+=w_
        d.text(460,y+rh/2-(8 if n else 0),u,13.5,700,C.A,"start"); 
        if n: d.text(460,y+rh/2+9,n,11.5,400,GREY,"start")
        if i<3: d.arrow(330,y+rh+1,330,y+gp-1,GREY,1.4,size=5)
    y=4+4*gp; d.text(2,y+16,"Physical",13,600,a="start"); d.rect(116,y,328,32,INK,None,4); d.text(280,y+16,"1 0 1 1 0 0 1 0 1 1 1 0 0 1 0 1 1 0",13,600,WHITE,mono=True); d.text(460,y+16,"Bits",13.5,700,C.A,"start")
    d.text(280,y+46,"H = header, T = trailer",11.5,400,GREY)
    return d.out("Encapsulation: each layer adds its own header in front of what it received")
def d_osi():
    d=D(W,336,"osi"); N=["Application","Presentation","Session","Transport","Network","Data link","Physical"]
    J=["the user’s apps","format, encrypt, compress","start, manage, end the talk","program to program","host to host, routing","next device, frames","bits on the wire"]
    d.text(96,10,"OSI: 7 layers",13.5,700); d.text(546,10,"TCP/IP: 5 layers",13.5,700)
    for i,t in enumerate(N):
        y=26+i*44; d.box(2,y,188,37,f"{7-i}  {t}",C.T if i<4 else (C.T if i<5 else WARNT),C.A if i<5 else WARN,14,600); d.text(206,y+18.5,J[i],12.5,400,GREY,"start")
    d.box(452,26,188,125,"Application",C.T,C.A,14.5,700,sub="does the work of\nall three")
    for i,t in ((3,"Transport"),(4,"Network"),(5,"Data link"),(6,"Physical")):
        d.box(452,26+i*44,188,37,t,C.T if i<5 else WARNT,C.A if i<5 else WARN,14,600)
    for i in range(7): y=26+i*44+18.5; d.line(400,y,446,(y if i>2 else 26+62.5+(i-1)*20),"#B9C3D1",1.4,"3 4")
    return d.out("OSI has two extra layers. TCP/IP leaves that work to the application.")
def d_addr():
    d=D(W,252,"addresses")
    d.pc(60,52,"Host A",78); d.router(321,52,"Router",23); d.pc(582,52,"Host B",78)
    d.line(104,52,295,52,INK,2.4); d.line(347,52,538,52,INK,2.4)
    d.text(200,38,"link 1",12,500,GREY); d.text(442,38,"link 2",12,500,GREY)
    for x,m1,m2 in ((74,"MAC of A","MAC of router"),(336,"MAC of router","MAC of B")):
        d.box(x,126,232,42,"",WARNT,WARN); d.text(x+116,147,f"{m1}  →  {m2}",12.5,600)
        d.box(x,174,232,42,"",C.T,C.A); d.text(x+116,195,"IP of A  →  IP of B",12.5,600)
    d.arrow(200,96,200,120,GREY,1.4,size=6); d.arrow(442,96,442,120,GREY,1.4,size=6)
    d.text(60,147,"changes",12,700,WARN,"end"); d.text(60,195,"same",12,700,C.A,"end")
    d.text(321,238,"The frame is rebuilt on every link. The packet inside it is not.",12,500,GREY)
    return d.out("MAC addresses change at every hop. IP addresses stay the same end to end.")
def d_http():
    d=D(W,424,"http connections")
    def panel(x0,title,sub_,ev,h):
        c,s=x0+70,x0+226
        d.text(x0+148,10,title,14,700); d.text(x0+148,28,sub_,11.5,400,GREY)
        for x,t in((c,"Client"),(s,"Server")): d.tag(x,50,t,C.A,WHITE,12)
        d.line(c,62,c,h,C.M,2); d.line(s,62,s,h,C.M,2)
        for y,kind,t in ev:
            if kind=="syn": d.arrow(c+2,y,s-2,y+12,GREY,1.6,"5 4",size=7); d.arrow(s-2,y+14,c+2,y+26,GREY,1.6,"5 4",size=7); d.text((c+s)/2,y-4,t,11.5,600,GREY)
            if kind=="req": d.arrow(c+2,y,s-2,y+12,sw=2,size=7); d.arrow(s-2,y+18,c+2,y+32,GOOD,2,size=7); d.text((c+s)/2,y-4,t,11.5,600,C.A)
            if kind=="end": d.line(c-14,y,s+14,y,BAD,1.6,"3 4"); d.text((c+s)/2,y-9,t,11.5,600,BAD)
            if kind=="rtt":
                a,b=t; d.line(c-14,a,c-14,b,WARN,2); d.line(c-18,a,c-10,a,WARN,2); d.line(c-18,b,c-10,b,WARN,2); d.text(c-22,(a+b)/2,"1 RTT",11,700,WARN,"end")
    panel(0,"Non-persistent","HTTP/1.0: new connection every time",[(84,"syn","open TCP"),(84,"rtt",(84,110)),(134,"req","GET page"),(134,"rtt",(134,166)),(190,"end","server closes"),(216,"syn","open TCP again"),(216,"rtt",(216,242)),(266,"req","GET image 1"),(266,"rtt",(266,298)),(322,"end","server closes")],360)
    panel(338,"Persistent","HTTP/1.1: one connection, reused",[(84,"syn","open TCP once"),(84,"rtt",(84,110)),(134,"req","GET page"),(134,"rtt",(134,166)),(190,"req","GET image 1"),(190,"rtt",(190,222)),(246,"req","GET image 2"),(246,"rtt",(246,278)),(326,"end","closed later, when idle")],360)
    d.line(321,6,321,404,"#E6EAF0",1.2)
    d.tag(148,386,"2 RTT for every object",WARN,WHITE,12.5,700); d.tag(486,386,"2 RTT once, then 1 RTT each",GOOD,WHITE,12.5,700)
    return d.out("RTT (round-trip time) = time for a small packet to go to the server and come back")
def d_url():
    s=Seq("Browser","Servers",372,name="url",lx=212,rx=430)
    s.band(50,"1  DNS: find the number"); s.go(76,"IP of site?","ask local DNS",sl=12); s.back(100,"93.184.216.34",r="DNS replies",sl=12)
    s.band(144,"2  TCP: make the call"); s.go(170,"SYN","open connection",sl=12); s.back(194,"SYN + ACK",r="web server, port 80",sl=12); s.go(218,"ACK",sl=12)
    s.band(262,"3  HTTP: now talk"); s.go(288,"GET /index.html","ask for the page",sl=12); s.back(312,"200 OK + page",r="send the page",sl=12); s.lt(348,"read HTML, fetch\nimages, show page")
    return s.out("Find the number, make the call, then talk")
def d_msg(kind):
    d=D(W,236,"http "+kind); X=0; Wd=470; y=2; rh=38
    first=[("Method",92),("sp",30),("URL",168),("sp",30),("Version",100),("cr lf",50)] if kind=="request" else [("Version",112),("sp",30),("Status code",118),("sp",30),("Phrase",130),("cr lf",50)]
    def row(cells,lab,sub_,y):
        x=X
        for t,w_ in cells:
            g=t in("sp","cr lf"); d.rect(x+.7,y,w_-1.4,rh,SOFT if g else C.T,C.A,3,1.3); d.text(x+w_/2,y+rh/2,t,11 if g else 13,400 if g else 600,GREY if g else INK); x+=w_
        d.text(Wd+14,y+rh/2-8,lab,13,700,C.A,"start"); d.text(Wd+14,y+rh/2+9,sub_,11.5,400,GREY,"start")
    row(first,"Request line" if kind=="request" else "Status line","always the first line",y)
    row([("Header name:",150),("sp",30),("Value",240),("cr lf",50)],"Header lines","zero or more",y+46)
    d.text(Wd/2,y+46+rh+9,"⋮",16,700,GREY)
    row([("cr lf",60)],"Blank line","headers end here",y+112)
    d.rect(X+.7,y+158,Wd-1.4,70,WHITE,C.A,3,1.3,"6 5"); d.text(Wd/2,y+193,"Entity body",13,600)
    d.text(Wd+14,y+185,"Body",13,700,C.A,"start"); d.lines(Wd+14,y+209,("empty for GET,\nused by POST" if kind=="request" else "the page or file\nitself"),11.5,400,GREY,"start")
    return d.out("Format of an HTTP "+kind+" message. sp = space, cr lf = end of line")
def d_cookie():
    s=Seq("Susan’s browser","Amazon server",392,name="cookie",lx=222,rx=420)
    s.lt(52,"cookie file is empty",GREY); s.go(68,"normal request","first visit",sl=12)
    s.rt(98,"makes ID 1678, saves\nit in its database")
    s.back(122,"Set-cookie: 1678",sl=12); s.lt(150,"browser saves 1678\nin the cookie file")
    s.go(188,"Cookie: 1678","adds item to cart",sl=12); s.rt(214,"finds 1678 in database,\nknows it is Susan")
    s.back(240,"her cart",sl=12)
    s.band(286,"one week later")
    s.go(312,"Cookie: 1678","opens the site again",sl=12); s.back(340,"welcome back, Susan",sl=12); s.rt(332,"still knows her")
    return s.out("The server gives an ID once. The browser shows it every time after that.")
def d_cache():
    d=D(W,206,"web cache")
    d.pc(48,48,"",62); d.pc(48,142,"",62); d.text(48,190,"Clients",13,600)
    d.server(268,92,"Proxy server\n(web cache)",56,70); d.server(590,48,"",46,54); d.server(590,136,"",46,54); d.text(590,186,"Origin servers",12.5,600)
    d.arrow(84,46,234,80,sw=1.9); d.arrow(234,92,84,60,GOOD,1.9,"6 4"); d.arrow(84,142,234,112,sw=1.9)
    d.arrow(302,82,562,46,sw=1.9); d.arrow(562,60,302,96,GOOD,1.9,"6 4")
    d.text(160,38,"1  request",12,600,C.A); d.text(170,96,"2  hit: reply now",12,600,GOOD,halo=True)
    d.text(432,38,"3  miss: ask origin",12,600,C.A,halo=True); d.text(432,104,"4  keep a copy, reply",12,600,GOOD)
    return d.out("The cache answers if it can. Only a miss goes out to the Internet.")
def d_condget():
    s=Seq("Web cache","Web server",246,name="conditional get",lx=218,rx=424)
    s.go(54,"GET /fruit/kiwi.gif","first time",sl=12); s.back(82,"200 OK + the image",r="Last-Modified:\nWed 9 Sep 2015",sl=12); s.lt(112,"saves image and date")
    s.band(142,"one week later: is my copy still fresh?")
    s.go(172,"GET + If-Modified-Since",l="asks with that date",sl=12); s.back(204,"304 Not Modified",r="no change, so\nno image is sent",sl=12); s.lt(228,"uses its own copy")
    return s.out("A conditional GET saves bandwidth when nothing has changed")
def d_ftp():
    d=D(W,210,"ftp")
    for x,t in((2,"Client"),(452,"Server")): d.rect(x,22,188,180,SOFT,LINE,10,1.4); d.text(x+94,10,t,14,700)
    d.box(16,34,160,34,"User interface",WHITE,GREY,13)
    for x in(16,466): d.box(x,82,160,44,"Control process",C.T,C.A,13); d.box(x,146,160,44,"Data transfer process",WARNT,WARN,12.5)
    d.arrow(178,104,464,104,C.A,2.6,None,"both"); d.arrow(178,168,464,168,WARN,2.6,None,"both")
    d.text(321,90,"Control connection: port 21",13,700,C.A); d.text(321,120,"commands and replies, open all session",11.5,400,GREY)
    d.text(321,154,"Data connection: port 20",13,700,WARN); d.text(321,184,"the file itself, opened per file",11.5,400,GREY)
    return d.out("FTP uses two connections: one to talk, one to move the file")
def d_ftpseq():
    s=Seq("Client","Server",470,name="ftp session",lx=212,rx=430); y=52
    L=[("r","220 service ready","","ready on port 21"),("g","USER forouzan","log in",""),("r","331 need password","",""),("g","PASS xxxxxx","",""),("r","230 login OK","",""),
       ("g","PORT 1267","use this port for data",""),("r","150 data conn. opening","","opens data connection"),("g","RETR file1","download this file",""),("r","250 OK","","")]
    for k,t,l,r in L:
        (s.go if k=="g" else s.back)(y,t,l,r,sl=10); y+=33
    s.d.rect(s.lx+6,y-8,s.rx-s.lx-12,30,WARNT,WARN,6); s.d.text((s.lx+s.rx)/2,y+7,"file moves on the data connection",11.5,600,WARN); y+=40
    s.back(y,"226 closing data conn.",sl=10); y+=33; s.go(y,"QUIT","finished",sl=10); y+=33; s.back(y,"221 bye",sl=10)
    return s.out("One FTP download, message by message")
def d_mail():
    d=D(W,190,"email")
    d.box(2,58,100,54,"A’s user\nagent",C.T,C.A,13); d.server(216,84,"A’s mail server",58,72); d.server(430,84,"B’s mail server",58,72); d.box(540,58,100,54,"B’s user\nagent",C.T,C.A,13)
    d.arrow(106,84,184,84,sw=2.2); d.arrow(248,84,398,84,sw=3); d.arrow(462,84,536,84,GOOD,2.2,"6 4")
    d.text(145,70,"SMTP",12,700,C.A); d.text(323,68,"SMTP, port 25",13,700,C.A); d.text(323,102,"direct, over TCP",11.5,400,GREY); d.text(499,66,"POP3",11.5,700,GOOD); d.text(499,102,"or IMAP",11.5,700,GOOD)
    d.text(216,36,"message queue",11.5,500,GREY); d.text(430,36,"B’s mailbox",11.5,500,GREY)
    for x,y,n in((52,42,1),(145,48,2),(300,44,3),(346,44,4),(430,16,5),(590,42,6)): d.circle(x,y,10.5,C.A); d.text(x,y,str(n),12,700,WHITE)
    d.text(210,176,"PUSH: the sender’s side drives it",12,600,C.A); d.text(512,176,"PULL: B fetches it",12,600,GOOD)
    return d.out("The path of one e-mail. Numbers match the six steps below.")
def d_dnstree():
    d=D(W,232,"dns tree")
    d.box(231,4,180,36,"Root DNS servers",C.A,None,14,700,WHITE)
    for x,t in((60,".com servers"),(256,".org servers"),(452,".edu servers")): d.box(x,88,130,36,t,C.T,C.A,13.5); d.line(321,40,x+65,88,C.M,1.8)
    L=[(0,"yahoo.com",125),(128,"amazon.com",125),(264,"pbs.org",321),(388,"nyu.edu",517),(516,"umass.edu",517)]
    for x,t,px in L: d.box(x+2,170,114,36,t,WHITE,C.A,13); d.line(px,124,x+59,170,C.M,1.8)
    d.text(436,22,"level 1: knows the TLD servers",12,400,GREY,"start"); d.text(321,140,"level 2: top-level domain (TLD)",12,400,GREY,halo=True); d.text(321,222,"level 3: authoritative servers, which hold the real IP address",12,400,GREY)
    return d.out("The DNS hierarchy: root, then TLD, then authoritative")
def d_iter():
    d=D(W,272,"dns iterative")
    d.box(2,112,112,48,"Your computer",C.T,C.A,13); d.box(214,106,122,60,"Local DNS\nserver",C.A,None,14,700,WHITE)
    for y,t in((10,"Root server"),(112,"TLD server (.edu)"),(214,"Authoritative\nserver")): d.box(500,y,140,48,t,C.T,C.A,13)
    def pair(x1,y1,x2,y2,n1,n2):
        an=math.atan2(y2-y1,x2-x1); ox,oy=-math.sin(an)*7,math.cos(an)*7
        d.arrow(x1+ox*-1,y1-oy,x2-ox,y2-oy,sw=1.9); d.arrow(x2+ox,y2+oy,x1+ox,y1+oy,GOOD,1.9,"6 4")
        for k,n,s_,c in((0.36,n1,-1,C.A),(0.64,n2,1,GOOD)): x,y=x1+(x2-x1)*k+ox*s_*1.0,y1+(y2-y1)*k+oy*s_*1.0; d.circle(x,y,10.5,c); d.text(x,y,str(n),12,700,WHITE)
    pair(114,136,214,136,1,8); pair(338,118,498,40,2,3); pair(338,136,498,136,4,5); pair(338,154,498,232,6,7)
    d.text(275,186,"does all the running",12,500,GREY)
    d.text(8,236,"solid = question",12,500,C.A,"start"); d.text(8,254,"dashed = reply",12,500,GOOD,"start")
    return d.out("Iterative: each server says “I don’t know, ask that one”. The local server keeps asking.")
def d_recur():
    d=D(W,136,"dns recursive"); T=["Your\ncomputer","Local DNS\nserver","Root\nserver","TLD server\n(.edu)","Authoritative\nserver"]; w_=98; g=(W-5*w_)/4
    for i,t in enumerate(T):
        x=i*(w_+g); d.box(x+1,40,w_-2,52,t,C.A if i==1 else C.T,None if i==1 else C.A,13,700 if i==1 else 600,WHITE if i==1 else INK)
        if i<4:
            a,b=x+w_,x+w_+g; d.arrow(a+1,54,b-1,54,sw=1.9,size=7); d.arrow(b-1,80,a+1,80,GOOD,1.9,"6 4",size=7)
            d.circle((a+b)/2,34,10.5,C.A); d.text((a+b)/2,34,str(i+1),12,700,WHITE); d.circle((a+b)/2,101,10.5,GOOD); d.text((a+b)/2,101,str(8-i),12,700,WHITE)
    d.text(321,12,"questions 1 to 4 go forward",12,500,C.A); d.text(321,126,"answers 5 to 8 come back the same way",12,500,GOOD)
    return d.out("Recursive: each server asks the next one for you, and the answer returns along the chain")
def d_p2p():
    d=D(W,236,"p2p")
    d.text(150,10,"Client-server",14,700); d.text(488,10,"P2P",14,700)
    d.server(150,62,"",50,58); 
    for i in range(4): x=42+i*72; d.arrow(150,96,x,166,sw=1.8); d.box(x-28,170,56,32,f"Peer {i+1}",C.T,C.A,12)
    d.text(150,222,"server uploads every copy",12,400,GREY)
    d.server(488,62,"",50,58); P=[]
    for i in range(4): x=380+i*72; P.append(x); d.arrow(488,96,x,166,C.M,1.5); d.box(x-28,170,56,32,f"Peer {i+1}",GOODT,GOOD,12)
    for i in range(3): d.arrow(P[i]+30,186,P[i+1]-30,186,GOOD,2,None,"both",6)
    d.text(488,222,"peers also upload to each other",12,600,GOOD); d.line(321,6,321,228,"#E6EAF0",1.2)
    return d.out()
def d_p2pgraph():
    pl=Plot(430,210,(0,35),(0,3.6),"p2p graph"); pl.axes("number of peers N","time",(0,10,20,30),())
    pl.pl([(0.5,0.3),(33,3.35)],BAD); u=[(n,1.05*n/(n+9)+.25) for n in [x*.5 for x in range(1,67)]]; pl.pl(u,GOOD)
    pl.d.text(pl.X(20)-6,pl.Y(2.55),"Client-server",12.5,700,BAD,"end"); pl.d.text(pl.X(24),pl.Y(.72),"P2P",12.5,700,GOOD)
    return pl.d.out("Client-server time keeps growing with N. P2P time flattens out.")

# ============================================================ content
def html():
    theme(1); h=""
    # ---------------- 1.1
    h+=topic("1.1","Data communication basics","4–7","snug")
    h+=idea(p("Data communication means <b>two devices exchanging data</b> over some medium, such as a wire or the air. Everything else in this subject is about doing that well.")+p("Two lists answer most questions here: the <b>5 things you need</b> to communicate, and the <b>4 things that decide how good</b> it is."))
    h+=q("Four characteristics of data communication",2,"6","Define data communication. Explain the four fundamental characteristics that determine the effectiveness of a data communication system.")
    h+=ans(p("<b>Data communication</b> is the exchange of data between two devices through a transmission medium. Its effectiveness depends on four characteristics:")
      +tbl(["Characteristic","What it means","Example"],[["Delivery","Data must reach the correct device or user, and only that one.","Your WhatsApp message reaches your friend, not a stranger."],["Accuracy","Data must arrive unchanged. Altered data is useless.","₹500 must not arrive as ₹5000."],["Timeliness","Data must arrive on time. Late audio or video is worthless.","A live match must arrive as it happens."],["Jitter","The <b>variation in packet arrival time</b>. Uneven gaps spoil audio and video.","A video call that freezes, then jumps."]],"",[19,44,37])+d_jitter())
    h+=mem(p("<b>DATJ</b>: Delivery, Accuracy, Timeliness, Jitter. Say it as “<b>D</b>id <b>A</b>unty <b>T</b>ext <b>J</b>ay?”"))
    h+=q("Five components of a data communication system",3,"6–7","Explain the components of data communication systems with a neat diagram.")
    h+=ans(p("A data communication system has five components:")+d_components()+ol("<b>Message:</b> the information to be sent, such as text, numbers, pictures, audio or video.","<b>Sender:</b> the device that sends the message, such as a computer, phone or camera.","<b>Receiver:</b> the device that receives it, such as a computer, phone or TV.","<b>Transmission medium:</b> the physical path between them, such as twisted-pair cable, coaxial cable, fibre-optic cable or radio waves.","<b>Protocol:</b> the set of rules both devices follow. Without it they may be connected but cannot understand each other, like a French speaker talking to a Japanese speaker."))
    h+=q("Simplex, half duplex and full duplex",1,"6","Illustrate using suitable diagrams and examples the simplex, half duplex and full duplex data flow types.")
    h+=ans(d_flow()+tbl(["Mode","Direction","Use of the channel","Example"],[["Simplex","One way only","Sender uses the full capacity","Keyboard to computer"],["Half duplex","Both ways, but one at a time","Whoever is sending uses the full capacity","Walkie-talkie"],["Full duplex","Both ways at the same time","Capacity is shared by the two directions","Phone call"]],"",[17,27,33,23]))
    h+=q("Protocol and its three key elements",3,"4–6","What is a protocol? Briefly explain its key elements.")
    h+=ans(p("A <b>protocol</b> is a set of rules that governs data communication. It defines <b>what</b> is communicated, <b>how</b> it is communicated and <b>when</b>. Its key elements are:")+ol("<b>Syntax:</b> the format of the data, meaning the order in which it is presented. Example: first 8 bits = sender address, next 8 bits = receiver address, the rest = message.","<b>Semantics:</b> the meaning of each group of bits, and what action to take. Example: does this address mean the next stop or the final destination?","<b>Timing:</b> when to send and how fast. Example: a sender at 100 Mbps will flood a receiver that can handle only 1 Mbps."))
    h+=mem(p("<b>SST</b>: <b>S</b>yntax is the format, <b>S</b>emantics is the meaning, <b>T</b>iming is when and how fast."))+end()
    # ---------------- 1.2
    h+=topic("1.2","Network topologies: mesh, star, bus, ring","6–8")
    h+=idea(p("<b>Topology</b> means the shape in which devices are joined together. There are four basic shapes. If you can draw the four and say what breaks each one, you can answer almost every question on this topic."))
    h+=d_topo()
    h+=q("Compare the topologies",14,"6–8","Differentiate between mesh topology and star topology with suitable example. / Explain the different types of network topology with diagrams.")
    h+=ans(p("<b>Topology</b> is the geometric arrangement of the links and devices of a network. (Draw the diagrams, then give the table.)")
      +tbl(["Point","Mesh","Star","Bus","Ring"],[["How it is joined","Every device has its own link to every other device","Every device is joined only to a central hub or switch","One long cable; devices join by drop lines and taps","Each device is joined to the two beside it"],["Links for n devices","n(n − 1)/2","n","1 backbone + n drop lines","n"],["Ports per device","n − 1","1","1","2"],["If one link breaks","Others keep working","Only that device is cut off","If the backbone breaks, all stops","The whole ring can stop"],["Cost","Highest","Medium","Lowest","Low"],["Adding a device","Hard","Easy","Hard","Easy"],["Main weakness","Too many cables and ports","Hub fails, so everything fails","Faults are hard to find","Data flows one way only"],["Example","Telephone exchanges","Office or college LAN","Early Ethernet","Old IBM Token Ring"]],"tight",[17,21,21,21,20])
      +p("<b>Mesh or star?</b> Mesh is the most reliable and most private, but cables and ports grow very fast. Star is cheap and easy to manage, but the hub is a single point of failure. So most LANs use star, and mesh is kept for important backbones."))
    h+=trap(p("If the question names only two topologies, write only those two columns and draw only those two figures. Do not spend time on the other two."))
    h+=sub("Two small extras that have been asked")
    h+=cols(d_hybrid(),p("<b>Hybrid topology</b> joins two or more basic topologies. It is how large campuses are really built.")+p("<b>Office with 20 devices, star or bus?</b> Star needs 20 cables and 20 hub ports. Bus needs 1 backbone, 20 drop lines and 20 taps. Adding a device is one plug in star, but a new tap in bus."),cls="mid")
    h+=num("How many cables does a mesh need?",6,"6–8","The number of duplex mode links in a mesh topology is n(n−1)/2. Justify the statement. List the merits and demerits of mesh topology.")
    h+=fm("Links in a mesh = n(n − 1) / 2","Ports per device = n − 1",where="n = number of devices")
    h+=ans(p("<b>Why this formula?</b> Each of the n devices must reach the other (n − 1) devices. That gives n(n − 1) one-way links. A duplex cable works in both directions, so A to B and B to A are the same cable. So we divide by 2.")
      +cols(p("<b>Merits</b>")+ul("Dedicated links, so no traffic jams","One broken link does not stop the network","Private and secure","Faults are easy to find"),p("<b>Demerits</b>")+ul("A huge amount of cable","Many ports on every device","Hard to install and change","Expensive")))
    h+=sub("Every counting question asked so far")
    h+=tbl(["Devices","Mesh","Star","Ring","Bus"],[["n = 5","5 × 4 / 2 = <b>10</b>","5","5","1 backbone + 5 drop lines"],["n = 20","20 × 19 / 2 = <b>190</b>","20","20","1 backbone + 20 drop lines"],["Ports per device, n = 5","4","1","2","1"]],"",[24,24,12,12,28])+end()
    # ---------------- 1.3
    h+=topic("1.3","TCP/IP protocol suite and encapsulation","5–10")
    h+=idea(p("Sending data is too big a job for one program, so it is split into <b>five smaller jobs called layers</b>. Each layer does its own job and hands the result to the layer below.")+p("Think of a parcel. You write a letter, put it in an envelope with a flat number, put that in a bigger envelope with the street address, and give it to a courier who drives it. Nobody does the whole job alone."))
    h+=q("The five layers and what they do",15,"5–10","Discuss the functionalities of layers in the TCP/IP protocol suite with a neat figure.")
    h+=ans(p("<b>TCP/IP</b> is the protocol suite used in the Internet. It is a <b>hierarchical</b> model: each upper layer is supported by the layers below it. It was first defined with four software layers over the hardware, and is now seen as <b>five layers</b>.")+d_stack()
      +tbl(["Layer","What it does","Protocols"],[["5 Application","Gives services to the user. Communication is between two processes (programs), using requests and responses.","HTTP, SMTP, FTP, DNS"],["4 Transport","Delivers the message from one process to another, end to end. Adds port numbers. TCP also adds flow, error and congestion control.","TCP, UDP"],["3 Network","Delivers a datagram from the source host to the destination host. Adds IP addresses, and routers choose the best path.","IP, ICMP, IGMP, ARP"],["2 Data link","Moves a frame across one link to the next device. Adds MAC addresses, detects errors, controls access to the medium.","Ethernet, Wi-Fi, PPP"],["1 Physical","Carries the individual bits as electrical, light or radio signals.","Cable, fibre, radio"]],"",[17,60,23])
      +p("<b>Why use layers?</b> A complex task is broken into smaller ones. One layer can be changed without disturbing the others. Devices in the middle need only some layers: a <b>router uses 3</b> and a <b>switch uses 2</b>."))
    h+=mem(p("Layers, top to bottom: <b>A</b>ll <b>T</b>eachers <b>N</b>eed <b>D</b>aily <b>P</b>raise. Units: <b>M</b>y <b>S</b>ister <b>D</b>raws <b>F</b>unny <b>B</b>irds (Message, Segment, Datagram, Frame, Bits)."))
    h+=q("Encapsulation, decapsulation and identical objects",5,"4–8","Define Encapsulation and Decapsulation. Explain the encapsulation/decapsulation at the source host, router and destination host.")
    h+=ans(p("<b>Encapsulation:</b> each layer takes what it gets from the layer above, treats it as payload, and adds its own <b>header</b>. The data-link layer also adds a trailer.")+p("<b>Decapsulation:</b> the receiver does the reverse. Each layer removes its header and passes the payload up.")+d_encap()
      +ol("<b>Source host: only encapsulation.</b> The message gets a transport header (ports), then a network header (IP addresses), then a data-link header and trailer (MAC addresses), and leaves as bits.","<b>Router: both.</b> It opens the frame to get the datagram, checks the destination IP in its forwarding table, then packs the datagram into a <b>new frame</b> for the next link. The datagram itself is not changed.","<b>Destination host: only decapsulation.</b> Each layer removes its header and checks for errors, until the message reaches the application."))
    h+=sub("Identical objects at each layer")+d_path()
    h+=p("The object under each layer is identical at both ends. The message and segment are the same at the two hosts. A datagram stays the same end to end unless it is fragmented. A frame and its bits are the same only across <b>one link</b>.")
    h+=tbl(["If the question says","Write this"],[["PDU","<b>Protocol Data Unit:</b> the data unit made by a layer, such as segment, datagram or frame."],["SAP","<b>Service Access Point:</b> the interface where a layer serves the layer above, such as a port number."],["Host-to-host","Network layer. IP addresses bring the packet to the right <b>computer</b>."],["End-to-end (process-to-process)","Transport layer. Port numbers bring it to the right <b>program</b>."]],"",[31,69])
    h+=q("Match each function to its layer",1,"5","Match the following to one or more layers of the TCP/IP protocol suite: route determination, connection to transmission medium, providing services to end user, creating user datagrams, handling frames between adjacent nodes.")
    h+=ans(tbl(["Function","Layer"],[["Route determination","Network"],["Connection to transmission medium","Physical"],["Providing services to the end user","Application"],["Creating <b>user datagrams</b>","Transport (UDP)"],["Handling frames between adjacent nodes","Data link"]],"tight",[60,40]))
    h+=trap(p("A <b>user datagram</b> is made by UDP, so it is transport layer. A plain <b>datagram</b> is network layer."))+end()
    # ---------------- 1.4
    h+=topic("1.4","The OSI reference model","5–10")
    h+=idea(p("OSI is the textbook version of layering, with <b>7 layers</b>. The Internet really runs on TCP/IP with 5. OSI simply splits the top layer into three: application, presentation and session."))
    h+=q("Functions of the seven OSI layers",8,"5–10","Discuss the functions of 7 layered OSI reference model with neat diagram.")
    h+=ans(p("<b>OSI (Open Systems Interconnection)</b> is a model published by <b>ISO</b> in the late 1970s. It lets two different systems communicate whatever their internal design. It is a <b>model, not a protocol</b>.")+d_osi()
      +tbl(["Layer","Functions"],[["7 Application","Lets the user access the network: web, e-mail, file transfer, directory services."],["6 Presentation","Handles the form of the data: <b>translation</b> between codes, <b>encryption</b> and <b>compression</b>."],["5 Session","Sets up, manages and ends sessions. <b>Dialog control</b> (who talks when) and <b>synchronisation</b> with checkpoints, so a failed transfer can resume."],["4 Transport","Process-to-process delivery: port addressing, segmentation and reassembly, connection, flow and error control."],["3 Network","Source-to-destination delivery across networks: logical (IP) addressing and routing."],["2 Data link","Node-to-node delivery: framing, physical (MAC) addressing, flow, error and access control."],["1 Physical","Sends bits: signal type, data rate, bit synchronisation, cables and connectors."]],"",[20,80]))
    h+=mem(p("Top to bottom: <b>A</b>ll <b>P</b>eople <b>S</b>eem <b>T</b>o <b>N</b>eed <b>D</b>ata <b>P</b>rocessing."))
    h+=sub("If it asks “how is OSI different from TCP/IP?”")
    h+=tbl(["Point","OSI","TCP/IP"],[["Layers","7","5"],["Session and presentation","Separate layers","Not present; the application does this work"],["What came first","The model, then protocols","The protocols, then the model"],["Used today for","Teaching and design","The actual Internet"]],"",[28,34,38])
    h+=p("<b>Why OSI did not replace TCP/IP:</b> it was completed when TCP/IP was already in wide use, some of its layers were never fully defined, and it did not perform well enough to justify the change.")
    h+=trap(p("<b>ISO</b> is the organisation. <b>OSI</b> is the model. Mixing them up is a common slip. For the CIE-style question “justify that you are eligible for a network role”, write this same table and link jobs to layers: technician to physical, network admin to network, tester to transport and application."))+end()
    # ---------------- 1.5
    h+=topic("1.5","The four addresses, one per layer","4–8")
    h+=idea(p("The same parcel needs a <b>person’s name</b>, a <b>flat number</b>, a <b>street address</b> and the <b>next courier’s stop</b>. Data is the same. Each layer asks a different question, so each has its own kind of address."))
    h+=q("Addresses used at each layer",11,"4–8","What are the types of addresses (identifiers) used in each of the following layers? i. Application layer ii. Network layer iii. Transport layer iv. Data-link layer.")
    h+=ans(tbl(["Layer","Address","Size","Example","What it finds"],[["Application","Name (specific address)","varies","www.msrit.edu, a@msrit.edu","A service, in a form people can remember"],["Transport","Port number","16 bits","80, 25, 53","The right <b>program</b> on the host"],["Network","Logical (IP) address","32 bits (IPv4)","167.199.170.82","The right <b>host</b> anywhere on the Internet"],["Data link","Physical (MAC) address","48 bits","4A:30:10:21:10:1A","The <b>next device</b> on this link"]],"",[15,20,14,25,26])+p("The physical layer has no address, because it only sends bits.")+d_addr())
    h+=sub("If it asks “logical vs physical address”")
    h+=tbl(["Point","Logical (IP)","Physical (MAC)"],[["Given by","Software, by the network administrator","Hardware, stored in the network card"],["Size","32 bits","48 bits"],["Scope","Global, across all networks","Local, inside one link"],["On the way","Stays the same end to end","Changes at every hop"],["If you move to another network","It changes","It stays the same"]],"",[30,35,35])+end()
    # ---------------- 1.6
    h+=topic("1.6","HTTP: persistent and non-persistent connections","5–10")
    h+=idea(p("<b>HTTP</b> is how a browser asks a web server for pages. It runs over TCP, so a TCP connection must be opened first.")+p("A page is usually one HTML file plus many images. The question is: do we open a <b>new connection for each file</b> (non-persistent), or <b>stay on the same connection</b> and ask for everything (persistent)? It is like making a new phone call for every question, or staying on one call."))
    h+=q("Persistent and non-persistent connections",7,"6–10","Explain persistent and Non-persistent TCP connections.")
    h+=ans(d_http()+tbl(["Point","Non-persistent","Persistent"],[["Used by default in","HTTP/1.0","HTTP/1.1"],["TCP connections","A new one for every object","One, reused for many objects"],["After each response","Server closes the connection","Server keeps it open for some time"],["Time per object","2 RTT + transmission time","1 RTT + transmission time (after the first)"],["Load on the server","High: buffers and variables for every connection","Low"],["Drawback","Extra RTT every time","An idle connection wastes server resources"]],"",[24,37,39]))
    h+=sub("Steps for a page with 10 images, non-persistent")
    h+=p("URL: <code>http://www.someSchool.edu/someDepartment/home.index</code>")
    h+=ol("The client opens a TCP connection to <code>www.someSchool.edu</code> on <b>port 80</b>.","The client sends an HTTP request with the path <code>/someDepartment/home.index</code>.","The server puts the object in a response message and sends it.","The server tells TCP to <b>close</b> the connection.","The client reads the HTML file and finds links to 10 images.","Steps 1 to 4 repeat for each image, so <b>11 TCP connections</b> are used in total.")
    h+=p("<b>A page with one text file and one large image</b> (SEE Jun 2026) needs three transactions: the main page, the text file and the image. With non-persistent HTTP that means three separate connections, and the files may even be on different servers.","small")
    h+=num("How long does a page take?",0,"","How much time is needed to fetch one HTML page with 10 images?")
    h+=fm("Non-persistent = (n + 1)(2 RTT + t)","Persistent = 2 RTT + n × RTT + (n + 1) t",where="n = number of images, t = time to transmit one file")
    h+=work("n = 10 images, so 11 objects","","Non-persistent = 11 × 2 RTT       = <b>22 RTT</b> + 11 t","Persistent     = 2 RTT + 10 × RTT = <b>12 RTT</b> + 11 t")
    h+=p("With <b>pipelining</b>, the browser sends all 10 requests together without waiting, so it takes only about 3 RTT.")
    h+=q("What happens when you type a URL",1,"5","A student enters a website URL in a browser. Summarize the interaction between DNS, TCP and HTTP from the time the URL is entered until the webpage is displayed.")
    h+=ans(d_url()+ol("<b>DNS:</b> the browser needs an IP address. It checks its cache, then asks the local DNS server.","<b>TCP:</b> it does the three-way handshake with that address on port 80 (or 443 for HTTPS).","<b>HTTP request:</b> it sends GET with the path and headers such as Host.","<b>HTTP response:</b> the server returns 200 OK, headers and the page.","The browser reads the HTML, asks for the images and other files, and displays the page."))
    h+=p("This was question 1a of your own CIE-1 (October 2026).","small")+end()
    # ---------------- 1.7
    h+=topic("1.7","HTTP request and response messages","6–10")
    h+=idea(p("The browser sends a <b>request</b>. The server sends a <b>response</b>. Both are plain readable text with the same shape: <b>one first line, some header lines, a blank line, then an optional body</b>. Learn that shape once and you know both."))
    h+=q("Request and response message format",7,"6–10","Demonstrate the format of HTTP request and response messages with appropriate examples. Explain the significance of each component in the message structure.")
    h+=ans(sub("Request message")+d_msg("request")+code("<b>GET /somedir/page.html HTTP/1.1</b>   <i>method, URL, version</i>\nHost: www.someschool.edu          <i>where the page is stored</i>\nConnection: close                 <i>do not keep the connection open</i>\nUser-agent: Mozilla/5.0           <i>type of browser</i>\nAccept-language: fr               <i>language the user prefers</i>\n                                  <i>blank line ends the headers</i>")
      +sub("Response message")+d_msg("response")+code("<b>HTTP/1.1 200 OK</b>                              <i>version, status code, phrase</i>\nConnection: close\nDate: Tue, 18 Aug 2015 15:44:04 GMT          <i>when the response was sent</i>\nServer: Apache/2.2.3 (CentOS)                <i>type of web server</i>\nLast-Modified: Tue, 18 Aug 2015 15:11:03 GMT <i>used for caching</i>\nContent-Length: 6821                         <i>size in bytes</i>\nContent-Type: text/html                      <i>kind of object</i>\n\n(data data data ...)                         <i>the page itself</i>"))
    h+=cols(sub("Methods")+tbl(None,[["GET","Ask for an object"],["POST","Send form data in the body"],["HEAD","Like GET, but only headers come back"],["PUT","Upload an object"],["DELETE","Delete an object"]],"tight",[28,72]),sub("Status codes")+tbl(None,[["200","OK: here is the object"],["301","Moved Permanently"],["304","Not Modified: use your copy"],["400","Bad Request: not understood"],["404","Not Found"],["505","HTTP Version Not Supported"]],"tight",[20,80]))
    h+=mem(p("Status codes by first digit: <b>2</b> = success, <b>3</b> = go elsewhere, <b>4</b> = the client made a mistake, <b>5</b> = the server has a problem."))+end()
    # ---------------- 1.8
    h+=topic("1.8","Cookies: how a site remembers you","5–6")
    h+=idea(p("HTTP is <b>stateless</b>. The server forgets you the moment it replies. So how does a shopping site keep your cart?")+p("With a <b>cookie</b>. It works like a token number: the site gives you a number once, and you show it every time you come back."))
    h+=q("How cookies track a user",6,"5–6","Demonstrate how cookies are used by a web server to track user sessions by describing a real-world scenario where cookies help maintain user-specific data.")
    h+=ans(p("HTTP is a <b>stateless</b> protocol, so the server keeps no information about past requests. Sites use cookies to identify users. The cookie technology has <b>four components</b>:")+ol("a <code>Set-cookie:</code> header line in the HTTP <b>response</b>","a <code>Cookie:</code> header line in the HTTP <b>request</b>","a <b>cookie file</b> kept on the user’s computer by the browser","a <b>back-end database</b> at the website")+p("<b>Example: Susan shops on Amazon</b>")+d_cookie()+p("Every request now carries the ID, so the site can find her login, cart and purchase history, and recommend products."))
    h+=p("<b>Uses:</b> login sessions, shopping carts, recommendations. <b>Drawback:</b> privacy, because a site can learn a lot about a user and may share it.")
    h+=trap(p("If asked “is HTTP stateless or stateful?”, the answer is <b>stateless</b>. Cookies add a session layer on top of it."))+end()
    # ---------------- 1.9
    h+=topic("1.9","Web caching and conditional GET","6–8")
    h+=idea(p("A <b>web cache</b> is like a nearby shop that keeps copies of popular items, so you do not travel to the factory every time. A <b>conditional GET</b> is the shop calling the factory to ask: “has this changed since I got my copy?”"))
    h+=q("Need for web caching",1,"6","Describe the need for web caching.")
    h+=ans(p("A <b>web cache</b>, also called a <b>proxy server</b>, answers HTTP requests on behalf of the origin server. It is a <b>server</b> to the browser and a <b>client</b> to the origin server.")+d_cache()+ol("The browser sends its request to the cache.","If the cache has a copy (a <b>hit</b>), it returns it at once.","If not (a <b>miss</b>), it fetches the object from the origin server.","It stores a copy and sends the object to the browser.")+p("<b>Why we need it:</b>")+ul("Faster response, because the cache is close to the user.","Less traffic on the institution’s access link, so a costly upgrade can be avoided.","Less load on origin servers and on the Internet as a whole."))
    h+=num("How much does a cache help?",0,"","Object size 1 Mbit, 15 requests per second, access link 15 Mbps, LAN 100 Mbps, Internet delay 2 s. What changes with a cache of hit rate 0.4?")
    h+=fm("Traffic intensity = (requests per second × object size) / link speed",where="Close to 1 means the link is jammed and delay grows very large")
    h+=work("LAN         = 15 × 1 / 100 = 0.15   <i>fine</i>","Access link = 15 × 1 / 15  = <b>1</b>      <i>jammed</i>","","With the cache only 60% goes out:","Access link = 0.6 × 1      = 0.6    <i>fine</i>","Average delay = 0.4 × 0.01 + 0.6 × 2.01 ≈ <b>1.2 s</b>")
    h+=q("GET and conditional GET",4,"6–8","Illustrate how conditional GET operates in HTTP and show how GET messages are different from conditional GET messages.")
    h+=ans(p("A request is a <b>conditional GET</b> if (1) it uses the GET method and (2) it has an <code>If-Modified-Since:</code> header line. A cache uses it to check that its copy is still fresh.")+d_condget()
      +cols(p("<b>Conditional request</b>")+code("GET /fruit/kiwi.gif HTTP/1.1\nHost: www.exotiquecuisine.com\n<b>If-modified-since: Wed,</b>\n<b>9 Sep 2015 09:23:24</b>"),p("<b>Reply when nothing changed</b>")+code("<b>HTTP/1.1 304 Not Modified</b>\nDate: Sat, 10 Oct 2015 15:39:29\nServer: Apache/1.3.0 (Unix)\n(empty body)"))
      +tbl(["Point","GET","Conditional GET"],[["Purpose","Fetch the object","Check whether my copy is still fresh"],["Extra header","None","If-Modified-Since"],["Reply","200 OK with the object","304 with an empty body if unchanged, 200 with the new object if changed"],["Bandwidth","Always used","Saved when nothing has changed"]],"",[22,30,48]))+end()
    # ---------------- 1.10
    h+=topic("1.10","FTP: file transfer with two connections","5–6")
    h+=idea(p("<b>FTP</b> copies files between two computers. Its one special feature: it uses <b>two separate connections</b>, one for talking (commands) and one for moving the file. Remember: <b>21 talks, 20 carries</b>."))
    h+=q("Why FTP is “out-of-band”, with commands and replies",4,"6","Discuss why FTP is called out-of-band protocol. List few FTP commands and replies.")
    h+=ans(d_ftp()+tbl(["","Control connection","Data connection"],[["Server port","21","20"],["Carries","Commands and replies","The actual files"],["Lifetime","Open for the whole session","Opened and closed for each file"]],"",[22,39,39])
      +p("<b>Why out-of-band?</b> FTP sends its control information on a <b>separate connection</b> from the data. HTTP sends headers and data on the same connection, so HTTP is <b>in-band</b>.")+p("FTP also <b>keeps state</b>: during the session the server must remember who the user is and which directory they are in."))
    h+=cols(sub("Commands")+tbl(None,[["USER, PASS","Log in"],["LIST","List the files"],["RETR file","Download a file"],["STOR file","Upload a file"],["PORT","Give the client’s port"],["QUIT","End the session"]],"tight",[42,58]),sub("Replies")+tbl(None,[["220","Service ready"],["331","User name OK, need password"],["230","Login OK"],["150","Data connection opens shortly"],["226","Closing data connection"],["425","Cannot open data connection"]],"tight",[20,80]))
    h+=q("Sequence of an FTP session",2,"5–6","Write the sequence of information transmitted in FTP session.")
    h+=ans(d_ftpseq())+end()
    # ---------------- 1.11
    h+=topic("1.11","E-mail: SMTP, POP3 and IMAP","5–10")
    h+=idea(p("You drop a letter at <b>your</b> post office. It travels to <b>your friend’s</b> post office. Your friend picks it up from there. E-mail works the same way, with mail servers as the post offices.")+p("<b>SMTP pushes</b> the mail to the friend’s server. <b>POP3 or IMAP pulls</b> it down when the friend wants to read."))
    h+=q("How SMTP sends mail from A to B",9,"5–10","Demonstrate the operation of the Simple Mail Transfer Protocol (SMTP) in the process of sending an email from user A to user B, where the sender and recipient are on different mail servers. Clearly outline the sequence of events.")
    h+=ans(p("An e-mail system has three parts: <b>user agents</b> (Gmail, Outlook), <b>mail servers</b> (which hold mailboxes and a queue of outgoing mail) and <b>SMTP</b>, the protocol that transfers the mail.")+d_mail()
      +ol("A uses a user agent to write a message to B’s address.","A’s user agent sends it to A’s mail server, where it waits in the <b>message queue</b>.","The SMTP client on A’s server opens a <b>TCP connection to port 25</b> on B’s mail server.","After the SMTP handshake, it sends the message over this connection.","B’s mail server puts the message in <b>B’s mailbox</b>.","B reads it later with a user agent, using <b>POP3, IMAP or HTTP</b>."))
    h+=sub("The conversation between the two servers")+cols(code("S: 220 hamburger.edu\nC: <b>HELO</b> crepes.fr\nS: 250 Hello crepes.fr\nC: <b>MAIL FROM:</b> &lt;alice@crepes.fr&gt;\nS: 250 Sender ok\nC: <b>RCPT TO:</b> &lt;bob@hamburger.edu&gt;\nS: 250 Recipient ok\nC: <b>DATA</b>\nS: 354 Enter mail, end with \".\"\nC: Do you like ketchup?\nC: .\nS: 250 Message accepted\nC: <b>QUIT</b>\nS: 221 closing connection"),p("<b>Points that add marks</b>")+ul("SMTP is a <b>push</b> protocol and runs over TCP, so transfer is reliable.","It uses <b>persistent</b> connections: several mails can go on one connection.","If B’s server is down, the mail stays in A’s queue and is tried again (about every 30 minutes).","Mail goes <b>straight</b> from A’s server to B’s server. It never stops at a server in between.","The body must be <b>7-bit ASCII</b>. MIME converts pictures and other languages into that form."))
    h+=mem(p("SMTP commands in order: <b>H</b>ello <b>M</b>ail, <b>R</b>eceive <b>D</b>ata, <b>Q</b>uit = HELO, MAIL FROM, RCPT TO, DATA, QUIT."))
    h+=q("POP3 vs IMAP",1,"8","Differentiate between POP3 and IMAP. Write the transcript of messages exchanged between an SMTP client (C) and an SMTP server (S) once the TCP connection is established.")
    h+=ans(tbl(["Point","POP3 (port 110)","IMAP (port 143)"],[["Main idea","Downloads mail to your device, usually deleting it from the server","Keeps mail on the server and keeps it in sync"],["Folders","Only on your own computer","Created and kept on the server"],["Many devices","Not suitable","Suitable: same view everywhere"],["Memory between sessions","None","Remembers folders and read messages"],["Partial download","No","Yes, only headers or one part"],["Complexity","Simple","More complex"]],"",[26,37,37])+p("<b>POP3 has three phases:</b> authorisation (user, pass), transaction (list, retr, dele) and update (after quit). For the transcript, write the SMTP conversation above."))+end()
    # ---------------- 1.12
    h+=topic("1.12","SMTP, FTP and HTTP compared","6–8")
    h+=idea(p("All three run over TCP. The easy way to tell them apart: <b>SMTP pushes</b> mail, <b>HTTP pulls</b> pages, and <b>FTP does both</b> with two connections."))
    h+=q("Compare SMTP, FTP and HTTP",3,"6–8","Compare SMTP, FTP, and HTTP Protocols.")
    h+=ans(tbl(["Point","SMTP","FTP","HTTP"],[["Full form","Simple Mail Transfer Protocol","File Transfer Protocol","HyperText Transfer Protocol"],["Purpose","Sends e-mail between mail servers","Copies files between hosts","Transfers web pages"],["Port","25","21 control, 20 data","80"],["Transport","TCP","TCP","TCP"],["Connections","One, persistent","Two: control and data","One, persistent or not"],["Direction","Push","Both (STOR and RETR)","Pull"],["Control information","In-band","Out-of-band","In-band"],["State","Only during the session","Stateful: user and directory","Stateless"],["Data format","7-bit ASCII","ASCII, EBCDIC or image","Any type"],["Objects","All in one message","One file per data connection","Each in its own response"]],"tight",[19,27,27,27]))
    h+=trap(p("If only “SMTP vs HTTP” is asked, three points are enough: <b>push vs pull</b>, <b>7-bit ASCII vs any data</b>, and <b>all objects in one message vs one object per response</b>."))+end()
    # ---------------- 1.13
    h+=topic("1.13","DNS: turning names into IP addresses","4–10")
    h+=idea(p("People remember names. Computers use numbers. <b>DNS is the phone book of the Internet</b>: you give it <code>www.msrit.edu</code> and it gives back an IP address.")+p("There are two ways to look up a name. <b>Recursive:</b> “you find the answer for me.” <b>Iterative:</b> “if you don’t know, tell me whom to ask next.”"))
    h+=q("What DNS does, and its server hierarchy",4,"4–8","Explain the three classes of DNS servers organized in a hierarchy. / Explain the process of mapping a domain name to its corresponding IP address using DNS.")
    h+=ans(p("<b>DNS (Domain Name System)</b> is a distributed database that translates host names to IP addresses. It runs over <b>UDP, port 53</b>. Its servers form a hierarchy of three classes:")+d_dnstree()+ol("<b>Root servers</b> give the addresses of the TLD servers.","<b>Top-level domain (TLD) servers</b> look after com, org, edu, and countries such as in and uk. They give the address of the authoritative server.","<b>Authoritative servers</b> belong to the organisation itself (such as msrit.edu) and hold the actual name-to-IP records.")+p("The <b>local DNS server</b> of your college or ISP is <b>not</b> part of the hierarchy. It works as a proxy: your computer asks it, and it asks the hierarchy."))
    h+=cols(sub("Services of DNS")+ul("Host name to IP address","Host aliasing: a short name for a long real name","Mail server aliasing","Load distribution over copies of a server"),sub("Why not one central server?")+ul("Single point of failure","Too much traffic for one server","Far-away users get long delays","A huge database to maintain"))
    h+=q("Recursive vs iterative resolution",8,"5–10","Compare the recursive and iterative DNS resolution processes. Highlight the differences in their operation, efficiency, and role of DNS servers involved in each approach.")
    h+=p("Example for both: your computer <code>cse.nyu.edu</code> wants the IP address of <code>gaia.cs.umass.edu</code>.")
    h+=ans(sub("Iterative resolution")+d_iter()+ol("Host asks its local DNS server.","Local server asks the <b>root</b>.","Root replies: “ask this .edu TLD server”.","Local server asks the <b>TLD</b> server.","TLD replies: “ask this authoritative server”.","Local server asks the <b>authoritative</b> server.","It replies with the IP address.","Local server gives the IP address to the host.")
      +sub("Recursive resolution")+d_recur()+tbl(["Point","Recursive","Iterative"],[["Who does the work","Each server asks the next one","The local DNS server asks every server itself"],["What a server replies","The final answer","The answer, or “ask that server”"],["Load on root and TLD","High","Low"],["Used in practice","Host to local server","Local server to root, TLD and authoritative"]],"",[25,34,41])+p("Both use <b>8 messages</b> here: 4 queries and 4 replies. <b>DNS caching</b> reduces this: a server keeps recent answers for some time (the TTL) and replies at once."))
    h+=trap(p("Number your arrows. The numbers show the order, and that is what the marks are for."))+end()
    # ---------------- 1.14
    h+=topic("1.14","DNS records and message format","4–10")
    h+=idea(p("A DNS <b>query</b> and a DNS <b>reply</b> use the same form. The query fills in only the question. The reply also fills in the answer. The answers are stored as small rows called <b>resource records</b>."))
    h+=q("DNS message format and resource records",8,"4–10","Explain the DNS Message format for both query and reply.")
    h+=ans(bitrows([[("Identification",16,"h"),("Flags",16,"h")],[("Number of questions",16,"h"),("Number of answer records",16,"h")],[("Number of authority records",16,"h"),("Number of additional records",16,"h")],[("Questions: name and type being asked",32,"","variable length")],[("Answers: records for the name",32,"","variable length, only in a reply")],[("Authority: records of other authoritative servers",32,"","variable length")],[("Additional: other helpful records",32,"","variable length")]],"DNS message format. The blue part is the 12-byte header.",scale=(0,16,31),name="dns message")
      +tbl(["Field","What it is for"],[["Identification","A number copied into the reply, so the client can match a reply to its query."],["Flags","Query (0) or reply (1), authoritative answer, recursion desired, recursion available."],["Four count fields","How many entries are in each of the four sections below."],["Questions","The name being asked and the type wanted, such as A or MX."],["Answers","The resource records found. There can be more than one."],["Authority","Records of other authoritative servers."],["Additional","Extra help, such as the IP address of a mail server named in the answer."]],"",[25,75]))
    h+=sub("Resource records")
    h+=fm("Resource record = (Name, Value, Type, TTL)",where="TTL = how long the record may be kept in a cache")
    h+=tbl(["Type","Name is","Value is","Example"],[["A","a host name","its <b>IP address</b>","(relay1.bar.foo.com, 145.37.93.126, A)"],["NS","a domain","the <b>name server</b> for it","(foo.com, dns.foo.com, NS)"],["CNAME","an alias","the real (<b>canonical</b>) name","(foo.com, relay1.bar.foo.com, CNAME)"],["MX","an alias","the real name of the <b>mail server</b>","(foo.com, mail.bar.foo.com, MX)"]],"",[12,17,27,44])
    h+=mem(p("<b>A</b> = Address, <b>NS</b> = Name Server, <b>CNAME</b> = Canonical Name, <b>MX</b> = Mail eXchange. The letters already tell you."))+end()
    # ---------------- 1.15
    h+=topic("1.15","P2P file distribution","6–10")
    h+=idea(p("One teacher must give notes to 100 students. <b>Client-server:</b> the teacher photocopies all 100 sets alone. <b>P2P:</b> every student who gets a page also copies it for others. More students means more copying hands, so P2P stays fast."))
    h+=d_p2p()
    h+=q("Distribution time: client-server and P2P",6,"6–10","Discuss the file distribution using BitTorrent with an example and write the suitable formulas used for distributing file using client server approach and point-to-point approach.")
    h+=ans(p("Let <b>F</b> = file size in bits, <b>N</b> = number of peers, <b>u<sub>s</sub></b> = server upload rate, <b>u<sub>i</sub></b> = upload rate of peer i, <b>d<sub>min</sub></b> = slowest download rate.")
      +fm("D<sub>cs</sub> = max { N·F / u<sub>s</sub> ,  F / d<sub>min</sub> }",where="Client-server: the server alone sends N copies, and the slowest peer must finish its download.")
      +fm("D<sub>P2P</sub> = max { F / u<sub>s</sub> ,  F / d<sub>min</sub> ,  N·F / (u<sub>s</sub> + Σu<sub>i</sub>) }",where="P2P: the server sends the file at least once, the slowest peer must finish, and everyone together uploads all N copies.")
      +d_p2pgraph()+p("In client-server, time grows <b>in a straight line with N</b>, because every new user adds load to one server. In P2P every new peer also brings its own upload capacity, so P2P is <b>self-scaling</b>."))
    h+=num("Put numbers into the formula",0,"","F = 1 GB, N = 10, server upload 2 GB/min, slowest download 0.5 GB/min. Find the client-server distribution time.")
    h+=work("N·F / us  = 10 × 1 / 2 = 5 min","F / dmin  = 1 / 0.5    = 2 min","Dcs = max(5, 2)        = <b>5 minutes</b>")
    h+=sub("BitTorrent in five lines")
    h+=ul("A <b>torrent</b> is the group of peers sharing one file. The file is cut into <b>chunks</b> of 256 KB.","A new peer registers with the <b>tracker</b> and gets a list of peers. The ones it connects to are its neighbours.","It asks for the <b>rarest chunk first</b>, so rare chunks spread quickly.","<b>Tit-for-tat:</b> it uploads to the 4 neighbours that upload to it fastest, checked every 10 seconds.","Every 30 seconds it also picks one random peer (<b>optimistically unchoked</b>), so newcomers get a chance.")+end()
    # ---------------- closing pages
    h+=onepage("Unit 1 formulas and numbers",tbl(["For","Formula"],[["Mesh links","n(n − 1) / 2 &emsp; ports per device = n − 1"],["Star, ring links","n"],["Non-persistent HTTP","(n + 1)(2 RTT + t)"],["Persistent HTTP","2 RTT + n × RTT + (n + 1) t"],["Traffic intensity","(requests per second × object size) / link speed"],["Client-server distribution","max { N·F / u<sub>s</sub> , F / d<sub>min</sub> }"],["P2P distribution","max { F / u<sub>s</sub> , F / d<sub>min</sub> , N·F / (u<sub>s</sub> + Σu<sub>i</sub>) }"]],"",[32,68])
      +tbl(["Port","Used by","Port","Used by"],[["20, 21","FTP data, FTP control","80, 443","HTTP, HTTPS"],["25","SMTP","110","POP3"],["53","DNS (over UDP)","143","IMAP"]],"",[14,36,14,36])
      +sub("Test yourself: cover the right side")+tbl(["Question","Answer"],[["Four characteristics of data communication?","Delivery, accuracy, timeliness, jitter"],["Cables for a mesh of 8 devices?","8 × 7 / 2 = 28"],["Which layers does a router use?","Network, data link, physical"],["Data unit of the transport layer?","Segment (TCP) or user datagram (UDP)"],["Which address changes at every hop?","MAC address"],["Two layers in OSI but not in TCP/IP?","Presentation and session"],["What does 304 mean?","Not modified: use your own copy"],["Which port does FTP use for commands?","21"],["Is SMTP push or pull?","Push"],["Which DNS record gives an IP address?","Type A"]],"qa",[56,44]))
    op=opener(1,"Networks and the application layer",p("This unit has two halves. The first half (1.1 to 1.5) is about <b>how a network is organised</b>: shapes, layers and addresses. The second half (1.6 to 1.15) is about <b>what apps say to each other</b>: web, files, mail and names.")+p("It is mostly theory, so it is the easiest unit to score in. Start with the diagrams."),["1.3","1.2","1.5","1.13","1.11","1.4","1.6","1.7","1.10"],19,23)
    return f'<div class="unit1">{op}{h}</div>'
