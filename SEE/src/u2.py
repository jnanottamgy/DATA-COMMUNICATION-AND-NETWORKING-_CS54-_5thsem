from kit import *
W=642
# ============================================================ diagrams
def d_ideas():
    d=D(W,236,"stop and wait"); 
    a=Mini(d,0,"Stop and wait: send 1, then wait","","",226,lx=92,rx=212)
    a.go(62,"send 0",sl=18); a.back(82,sl=18,r="ACK 0"); a.go(116,"send 1",sl=18); a.back(136,sl=18,r="ACK 1"); a.go(170,"send 2",sl=18); a.back(190,sl=18,r="ACK 2")
    b=Mini(d,326,"Window of 3: send 3, then wait","","",226,lx=92,rx=212)
    for i,y in enumerate((62,76,90)): b.go(y,f"send {i}",sl=18)
    for i,y in enumerate((84,98,112)): b.back(y,sl=18,r=f"ACK {i}")
    for i,y in enumerate((148,162,176)): b.go(y,f"send {i+3}",sl=18)
    for i,y in enumerate((170,184,198)): b.back(y,sl=18,r=f"ACK {i+3}")
    d.line(321,4,321,228,"#E6EAF0",1.2)
    return d.out("In the same time, the window method delivers three times as many packets")
def d_mux():
    d=D(W,236,"mux")
    for x,t in((2,"Sending host"),(424,"Receiving host")): d.rect(x,22,216,206,SOFT,LINE,10,1.4); d.text(x+108,10,t,13.5,700)
    P=[("Browser","port 4000"),("E-mail","port 5000")]; Q=[("Web server","port 80"),("Mail server","port 25")]
    for i,(a,b) in enumerate(P): d.box(14+i*100,36,92,40,a,WHITE,C.A,12.5); d.box(24+i*100,84,72,22,b,WARNT,WARN,11); d.arrow(60+i*100,108,60+i*100,136,sw=2)
    for i,(a,b) in enumerate(Q): d.box(436+i*100,36,92,40,a,WHITE,C.A,12.5); d.box(446+i*100,84,72,22,b,WARNT,WARN,11); d.arrow(482+i*100,136,482+i*100,108,GOOD,2)
    d.box(14,138,192,34,"Multiplexing",C.A,None,13.5,700,WHITE); d.box(436,138,192,34,"Demultiplexing",GOOD,None,13.5,700,WHITE)
    d.box(14,186,192,30,"Network layer",WHITE,GREY,12.5); d.box(436,186,192,30,"Network layer",WHITE,GREY,12.5)
    d.line(110,172,110,186,GREY,1.6); d.line(532,172,532,186,GREY,1.6); d.arrow(208,201,434,201,sw=3)
    d.text(321,186,"one shared path (IP)",12,600); d.text(321,217,"segments of all apps, mixed",11.5,400,GREY)
    d.text(321,60,"socket = door of a program,",12,500,GREY); d.text(321,77,"named by its port number",12,500,GREY)
    return d.out("Multiplexing gathers from many programs. Demultiplexing hands out to the right one.")
def d_mux80():
    d=D(W,268,"two clients port 80")
    d.box(2,24,150,58,"Host A",C.T,C.A,14,700,sub="IP address A"); d.box(2,146,150,96,"Host C",C.T,C.A,14,700,sub="IP address C")
    d.rect(452,8,188,252,SOFT,C.A,10,1.6); d.text(546,24,"Web server B, port 80",13,700)
    S=[("socket for A",60),("socket for C, no. 1",142),("socket for C, no. 2",212)]
    for t,y in S: d.box(466,y-17,160,34,t,WHITE,C.A,12.5)
    L=[(53,60,"source port 26145"),(172,142,"source port 26145"),(216,212,"source port 7532")]
    for (y1,y2,t),c in zip(L,(C.A,GOOD,WARN)): d.arrow(154,y1,463,y2,c,2.1); d.text(308,(y1+y2)/2-13,t,12,600,c)
    d.text(308,(53+60)/2+13,"destination port 80",11.5,400,GREY); 
    return d.out("All three use destination port 80, yet each reaches its own socket")
def d_window(sr=False):
    n=14; bw=40; d=D(W,150,"window"+str(sr)); x0=(W-n*bw)/2
    st=["ok"]*4+["sent"]*3+["use"]*3+["no"]*4
    if sr: st=["ok"]*3+["sent","ok","sent","ok"]+["use"]*3+["no"]*4; b=3; N=7
    else: b=4; N=6
    F={"ok":(GOODT,GOOD),"sent":(WARNT,WARN),"use":(C.T,C.A),"no":(SOFT,LINE)}
    for i in range(n): fl,sc=F[st[i]]; d.box(x0+i*bw+2,50,bw-4,36,str(i),fl,sc,13.5,700,r=5)
    a,z=x0+b*bw,x0+(b+N)*bw
    d.path(f"M{a} 42L{a} 32L{z} 32L{z} 42",INK,1.8); d.text((a+z)/2,20,f"window of N = {N}",13,700)
    d.arrow(a+bw/2,108,a+bw/2,90,INK,1.6,size=7); d.text(a+bw/2,116,"base",12,600)
    d.arrow(x0+7.5*bw,108,x0+7.5*bw,90,INK,1.6,size=7); d.text(x0+7.5*bw,116,"nextseqnum",12,600)
    x=20
    for k,t in(("ok","ACK received"),("sent","sent, waiting for ACK"),("use","may be sent now"),("no","not allowed yet")):
        d.rect(x,134,13,13,F[k][0],F[k][1],3,1.4); d.text(x+19,140.5,t,12,400,a="start"); x+=tw(t,12)+48
    return d.out()
def d_gbn():
    s=Seq("Sender (N = 4)","Receiver",474,name="gbn",lx=196,rx=402)
    for i,y in enumerate((52,76,100,124)):
        s.go(y,"",f"send packet {i}",sl=26,lost=(i==2))
    s.rt(78,"got 0, send ACK 0"); s.rt(102,"got 1, send ACK 1")
    s.back(82,"",sl=70); s.back(106,"",sl=70)
    s.rt(150,"got 3, but wants 2:\nthrow away, ACK 1 again",BAD)
    s.go(158,"","ACK 0: send packet 4",sl=26); s.go(182,"","ACK 1: send packet 5",sl=26)
    s.rt(186,"4: throw away, ACK 1",BAD); s.rt(209,"5: throw away, ACK 1",BAD)
    for y in (154,188,212): s.back(y,"",sl=46,color=GREY,dash="4 4")
    s.timer(100,286,"TIMEOUT for 2",x=s.lx-160)
    s.lt(300,"go back to 2, send all again",BAD,700)
    for i,y in enumerate((324,348,372,396)): s.go(y,"",f"send packet {i+2}",sl=26)
    for i,y in enumerate((350,374,398,422)): s.rt(y,f"deliver {i+2}, send ACK {i+2}",GOOD)
    s.back(428,"",sl=30,l="ACK 5: all received")
    return s.out("Go-Back-N with packet 2 lost. Four packets are sent again, though only one was lost.")
def d_sr():
    s=Seq("Sender (N = 4)","Receiver",410,name="sr",lx=196,rx=402)
    for i,y in enumerate((52,76,100,124)): s.go(y,"",f"send packet {i}",sl=26,lost=(i==2))
    s.rt(78,"got 0, deliver, ACK 0"); s.rt(102,"got 1, deliver, ACK 1"); s.back(82,"",sl=70); s.back(106,"",sl=70)
    s.rt(150,"3 is early: keep it, ACK 3",WARN,600)
    s.go(158,"","ACK 0: send packet 4",sl=26); s.go(182,"","ACK 1: send packet 5",sl=26)
    s.rt(184,"4: keep it, ACK 4",WARN,600); s.rt(208,"5: keep it, ACK 5",WARN,600)
    for y in (154,188,212): s.back(y,"",sl=46)
    s.timer(100,286,"TIMEOUT for 2",x=s.lx-160)
    s.lt(300,"send only packet 2",GOOD,700); s.go(318,"","",sl=26)
    s.rt(348,"got 2: deliver 2, 3, 4, 5\ntogether, send ACK 2",GOOD,700); s.back(364,"",sl=26,l="window moves to 6")
    return s.out("Selective Repeat with packet 2 lost. Only one packet is sent again.")
def d_both():
    d=D(W,310,"gbn vs sr")
    for x,t,k in((0,"Go-Back-N",0),(326,"Selective Repeat",1)):
        m=Mini(d,x,t,"","",304,lx=88,rx=196)
        for i,y in enumerate((62,80,98,116,134)):
            m.go(y,f"send {i}",sl=16,lost=(i==2))
            if i!=2: m.rt(y+17,f"{i}: "+("ACK" if i<2 else ("dropped" if not k else "kept, ACK")),INK if i<2 else (BAD if not k else WARN),400 if i<2 else 600)
        m.timer(98,206,"timeout for 2",dx=-62)
        if k: m.go(214,"send 2",sl=16); m.rt(230,"deliver\n2, 3, 4",GOOD,700); m.lt(280,"1 sent again",GOOD,700)
        else:
            for i,y in enumerate((214,232,250)): m.go(y,f"send {i+2}",sl=16); m.rt(y+16,f"{i+2}: ACK",GOOD,600)
            m.lt(284,"3 sent again",BAD,700)
    d.line(321,4,321,304,"#E6EAF0",1.2)
    return d.out("Five packets, packet 2 lost: the exact case from CIE-1, October 2026")
def d_buf():
    d=D(W,212,"tcp buffers")
    for x,t in((2,"Sender"),(432,"Receiver")): d.rect(x,20,208,186,SOFT,LINE,10,1.4); d.text(x+104,9,t,13.5,700)
    d.box(24,34,164,36,"Process writes data",WHITE,C.A,12.5); d.box(454,34,164,36,"Process reads data",WHITE,C.A,12.5)
    d.tag(106,88,"socket",WARN,WHITE,11.5); d.tag(536,88,"socket",WARN,WHITE,11.5)
    d.box(24,108,164,40,"Send buffer",C.T,C.A,13.5); d.box(454,108,164,40,"Receive buffer",C.T,C.A,13.5)
    d.arrow(106,71,106,77,INK,1.4,size=4); d.arrow(106,99,106,107,INK,1.4,size=4); d.arrow(536,107,536,99,INK,1.4,size=4); d.arrow(536,77,536,71,INK,1.4,size=4)
    for i in range(3): d.box(222+i*68,164,62,26,"segment",WHITE,C.A,11.5)
    d.poly([(106,149),(106,177),(218,177)],INK,1.8); d.poly([(422,177),(536,177),(536,150)],INK,1.8)
    d.text(321,150,"TCP cuts the data into pieces",12,500,GREY)
    return d.out("Data waits in buffers at both ends, because apps and the network run at different speeds")
def d_rtt():
    s=Seq("Sender","Receiver",146,name="rtt",lx=232,rx=420)
    s.go(50,"segment",sl=24,l="start the clock"); s.back(80,"ACK",sl=24,l="stop the clock")
    s.d.line(120,50,120,104,WARN,2.4); s.d.line(114,50,126,50,WARN,2); s.d.line(114,104,126,104,WARN,2); s.d.text(110,77,"SampleRTT",12.5,700,WARN,"end")
    s.lt(134,"too short a timer: resend for nothing.  too long: sit idle.",GREY) if False else None
    return s.out("One measurement: the time from sending a segment to getting its ACK")
def d_seq127():
    s=Seq("Host A","Host B",372,name="seq127",lx=214,rx=424)
    s.go(54,"Seq = 127, 80 bytes",sl=16); s.go(88,"Seq = 207, 40 bytes",sl=16)
    s.rt(74,"has bytes to 206"); s.back(104,"ACK = 207",sl=30,lost=True); s.rt(122,"has bytes to 246")
    s.back(146,"ACK = 247 (late)",sl=70,k=.42)
    s.timer(54,196,"TIMEOUT",x=s.lx-30); s.lt(178,"")
    s.go(204,"",sl=22); s.d.text((s.lx+s.rx)/2+26,236,"Seq = 127, 80 bytes again",12,600,C.A,halo=True)
    s.rt(230,"duplicate: throw away,\nstill wants 247"); s.back(268,"ACK = 247",sl=16)
    s.lt(222,"ACK 247 arrives:\nall data is safe",GOOD,600); s.lt(300,"nothing more to resend",GREY)
    return s.out("Only the first segment is sent again")
def d_three():
    d=D(W,274,"loss scenarios"); w3=W/3
    a=Mini(d,0,"1  ACK is lost","","",266,lx=50,rx=164,names=("A","B")); a.go(66,lab="Seq 92, 8 bytes"); a.back(98,lost=True,lab="ACK 100",k=.3); a.timer(66,146); a.go(160,lab="Seq 92 again"); a.back(196,lab="ACK 100")
    b=Mini(d,w3,"2  Timeout too early","","",266,lx=50,rx=164,names=("A","B")); b.go(62,lab="Seq 92, 8 bytes"); b.go(92,lab="Seq 100, 20 bytes"); b.back(112,sl=78); b.back(140,sl=78); b.timer(62,138); b.go(150,sl=14); 
    b.d.text(b.l+30,146,"",11); b.rt(116,"100",GOOD,600); b.rt(142,"120",GOOD,600); b.back(196,sl=36); b.rt(196,"120",GOOD,600); b.d.text((b.l+b.r)/2,250,"100 is not resent",11.5,600,GOOD,halo=True)
    c=Mini(d,2*w3,"3  Next ACK covers it","","",266,lx=50,rx=164,names=("A","B")); c.go(62,lab="Seq 92, 8 bytes"); c.go(92,lab="Seq 100, 20 bytes"); c.back(120,lost=True,lab="ACK 100",k=.3); c.back(152,lab="ACK 120"); c.d.text((c.l+c.r)/2,206,"nothing is resent",11.5,600,GOOD,halo=True)
    for x in(w3,2*w3): d.line(x,4,x,266,"#E6EAF0",1.2)
    return d.out("Three cases of loss at the TCP sender")
def d_rwnd():
    d=D(W,178,"rwnd")
    d.path("M150 40L150 30L590 30L590 40",INK,1.8); d.text(370,16,"RcvBuffer: total size of the buffer",13,700)
    d.rect(150,48,240,58,WARNT,WARN,5,1.6); d.rect(390,48,200,58,GOODT,GOOD,5,1.6)
    d.lines(270,77,"data waiting\nto be read",13,600); d.lines(490,77,"empty space\n= rwnd",13.5,700,GOOD)
    d.arrow(146,77,64,77,sw=2.2); d.text(62,60,"to the app",12,500,GREY,"start"); d.arrow(640,77,594,77,sw=2.2)
    d.text(618,60,"in",12,500,GREY)
    for x,t in((150,"LastByteRead"),(390,"LastByteRcvd")): d.arrow(x,136,x,110,INK,1.5,size=7); d.text(x,147,t,12.5,600)
    d.text(370,169,"rwnd is written in the window field of every segment B sends to A",12,400,GREY)
    return d.out()
def d_shake():
    d=D(W,300,"handshake")
    a=Mini(d,-6,"Opening: 3 steps","","",292,lx=66,rx=262,names=("Client","Server"))
    a.go(74,sl=18,lab="SYN = 1, seq = c"); a.back(116,sl=18,lab="SYN = 1, seq = s, ack = c + 1"); a.go(158,sl=18,lab="ACK, seq = c+1, ack = s+1")
    d.tag((a.l+a.r)/2,204,"connection open",GOOD,WHITE,12); d.lines((a.l+a.r)/2,240,"c = client’s first number\ns = server’s first number",11.5,400,GREY)
    for i,y in enumerate((74,116,158)): x=a.l-24 if i!=1 else a.r+24; d.circle(x,y,10.5,C.A); d.text(x,y,str(i+1),12,700,WHITE)
    b=Mini(d,322,"Closing: 4 steps","","",292,lx=66,rx=262,names=("Client","Server"))
    b.go(74,sl=16,lab="FIN"); b.back(108,sl=16,lab="ACK"); b.back(144,sl=16,lab="FIN"); b.go(178,sl=16,lab="ACK")
    for i,(y,l) in enumerate(((74,1),(108,0),(144,0),(178,1))): x=b.l-24 if l else b.r+24; d.circle(x,y,10.5,C.A); d.text(x,y,str(i+1),12,700,WHITE)
    d.line(b.l-6,196,b.l-6,256,WARN,3); d.lines(b.l+8,226,"TIME_WAIT: waits about 30 s\nin case the last ACK is lost",11.5,600,WARN,"start"); d.text(b.l+8,270,"then closed",11.5,500,GREY,"start")
    d.line(321,4,321,292,"#E6EAF0",1.2)
    return d.out("Write SYN, seq and ack on the arrows")
def d_states():
    d=D(W,430,"tcp states")
    def col(x,t,S):
        d.text(x+92,10,t,14,700); y=28
        for i,(st,ev) in enumerate(S):
            fl=(C.A,WHITE) if st=="ESTABLISHED" else (C.T,INK)
            d.box(x,y,184,30,st,fl[0],C.A,13,700,fl[1])
            if ev: d.arrow(x+92,y+31,x+92,y+61,INK,1.6,size=7); d.text(x+102,y+45,ev,11.5,400,GREY,"start")
            y+=62
    col(20,"Client",[("CLOSED","app opens: send SYN"),("SYN_SENT","get SYN + ACK, send ACK"),("ESTABLISHED","app closes: send FIN"),("FIN_WAIT_1","get ACK"),("FIN_WAIT_2","get FIN, send ACK"),("TIME_WAIT","wait about 30 s"),("CLOSED","")])
    col(346,"Server",[("CLOSED","app creates a socket"),("LISTEN","get SYN, send SYN + ACK"),("SYN_RCVD","get ACK"),("ESTABLISHED","get FIN, send ACK"),("CLOSE_WAIT","send own FIN"),("LAST_ACK","get ACK"),("CLOSED","")])
    d.line(321,4,321,426,"#E6EAF0",1.2)
    return d.out("Read from top to bottom. The text beside each arrow is the event that moves TCP to the next state.")
def d_ecn():
    d=D(W,186,"ecn")
    d.pc(56,70,"Sender",74); d.router(321,68,"Congested router",26); d.pc(586,70,"Receiver",74)
    d.arrow(98,62,290,62,sw=2.4); d.arrow(352,62,544,62,sw=2.4)
    d.text(194,48,"1  ECT set: “I support ECN”",11.5,600,C.A); d.text(448,48,"2  marked CE in IP header",11.5,600,WARN)
    d.poly([(586,126),(586,154),(56,154),(56,126)],GOOD,2.2,"6 4")
    d.text(321,142,"3  ACK with ECE = 1 in the TCP header",12,600,GOOD); d.text(321,173,"4  Sender halves cwnd, then sets CWR = 1 in its next segment",12,600,C.A)
    return d.out("ECN uses the IP header to mark, and the TCP header to report back")
def d_slow():
    s=Seq("Sender","Receiver",316,name="slow start",lx=236,rx=440)
    y=52
    def tk(y,n,t): s.d.tag(118,y,t,C.A,WHITE,12.5,700)
    tk(56,1,"cwnd = 1"); s.go(56,"",sl=18); s.rt(66,"1 segment"); s.back(80,"",sl=18)
    tk(118,2,"cwnd = 2")
    for k in range(2): s.go(114+k*9,"",sl=18); s.back(140+k*9,"",sl=18)
    s.rt(132,"2 segments")
    tk(190,4,"cwnd = 4")
    for k in range(4): s.go(180+k*9,"",sl=18); s.back(214+k*9,"",sl=18)
    s.rt(206,"4 segments"); tk(284,8,"cwnd = 8")
    for a,b in((56,98),(118,166),(190,252)): s.d.line(196,a,196,b,WARN,2.2); s.d.line(191,a,201,a,WARN,2); s.d.line(191,b,201,b,WARN,2); s.d.text(188,(a+b)/2+(16 if a!=190 else 18),"1 RTT",11,700,WARN,"end")
    s.rt(284,"8 segments, and so on")
    return s.out("Slow start: every ACK adds 1, so cwnd doubles every RTT")
def d_aimd():
    pl=Plot(560,218,(0,40),(0,13),"aimd"); pl.axes("time (in RTTs)","cwnd",(),()); d=pl.d
    pts=[(0,4)]; x=0
    pk=[(0,4)]
    for i in range(4): pk+= [(x+8,12),(x+8,6)] if i else [(8,12),(8,6)]; x+=8 if i==0 else 6
    seq=[(0,6),(6,12),(6,6),(12,12),(12,6),(18,12),(18,6),(24,12),(24,6),(30,12),(30,6),(35,11)]
    pl.pl(seq); d.line(pl.X(0),pl.Y(12),pl.X(38),pl.Y(12),BAD,1.2,"5 5"); d.text(pl.X(36.5),pl.Y(12)-10,"loss here",11.5,600,BAD)
    d.text(pl.X(2)-2,pl.Y(9.8),"+1 each RTT",12,700,C.A,"middle",rot=-51) if False else None
    d.arrow(pl.X(20.2),pl.Y(3.2),pl.X(20.6),pl.Y(7.6),C.A,1.5,size=6); d.text(pl.X(20.2),pl.Y(2.3),"adds 1 MSS every RTT",12,600,C.A)
    d.arrow(pl.X(32.8),pl.Y(3.2),pl.X(30.5),pl.Y(8.2),BAD,1.5,size=6); d.text(pl.X(33),pl.Y(2.3),"cut to half",12,600,BAD)
    return d.out("The saw-tooth: climb slowly, drop to half, climb again")
def d_reno():
    pl=Plot(600,262,(0,16),(0,16.5),"tahoe reno"); pl.axes("transmission round","cwnd (segments)",range(1,16),(0,4,8,12,16)); d=pl.d
    A=[(1,1),(2,2),(3,4),(4,8),(5,9),(6,10),(7,11),(8,12)]
    d.line(pl.X(0),pl.Y(8),pl.X(8),pl.Y(8),WARN,1.5,"6 5"); d.text(pl.X(.25),pl.Y(8)-9,"ssthresh = 8",11.5,600,WARN,"start")
    d.line(pl.X(8),pl.Y(6),pl.X(15.6),pl.Y(6),WARN,1.5,"6 5"); d.text(pl.X(15.6),pl.Y(6)+11,"ssthresh = 6",11.5,600,WARN,"end")
    T=[(8,12),(9,1),(10,2),(11,4),(12,6),(13,7),(14,8),(15,9)]; R=[(8,12),(9,9),(10,10),(11,11),(12,12),(13,13),(14,14),(15,15)]
    pl.pl(T,GREY,2.4,"7 5"); pl.pl(R,GOOD,3); pl.pl(A,C.A,3)
    for L,c in((A,C.A),(R[1:],GOOD),(T[1:],GREY)):
        for a,b in L: d.circle(pl.X(a),pl.Y(b),3.6,c)
    d.text(pl.X(2.5)+18,pl.Y(3.1)+10,"slow start",12,700,C.A,"start"); d.text(pl.X(5.7),pl.Y(11.6)-6,"congestion avoidance",12,700,C.A,"middle",halo=False)
    d.text(pl.X(8)+2,pl.Y(13.6),"3 duplicate ACKs",11.5,700,BAD); d.text(pl.X(13.1),pl.Y(14.9),"Reno",13,700,GOOD); d.text(pl.X(11.2)+8,pl.Y(3.4),"Tahoe",13,700,GREY,"start")
    return d.out("Both lose a packet at cwnd = 12. Tahoe starts again from 1. Reno drops to 9 and carries on.")
def d_fsm():
    d=D(W,318,"fsm"); 
    d.box(66,62,186,76,"Slow start",C.T,C.A,15,700,sub="each new ACK:\ncwnd + 1 MSS"); d.box(410,62,186,76,"Congestion avoidance",C.T,C.A,14,700,sub="each RTT:\ncwnd + 1 MSS"); d.box(238,232,186,76,"Fast recovery",C.T,C.A,15,700,sub="each extra duplicate ACK:\ncwnd + 1 MSS",subsize=11)
    d.arrow(159,30,159,60,INK,1.8); d.text(159,18,"start: cwnd = 1 MSS, ssthresh = 64 KB",12,600)
    d.arrow(253,84,408,84,GOOD,2.2); d.text(331,72,"cwnd ≥ ssthresh",12,700,GOOD)
    d.arrow(408,118,253,118,BAD,2.2); d.text(331,132,"timeout",12,700,BAD)
    d.poly([(120,139),(120,256),(236,256)],WARN,2.2); d.text(132,186,"3 duplicate ACKs",12,700,WARN,"start")
    d.poly([(542,139),(542,256),(426,256)],WARN,2.2); d.text(530,186,"3 duplicate ACKs",12,700,WARN,"end")
    d.poly([(237,288),(84,288),(84,140)],BAD,2.2); d.text(160,301,"timeout",12,700,BAD)
    d.poly([(425,288),(578,288),(578,140)],GOOD,2.2); d.text(502,301,"new ACK arrives",12,700,GOOD)
    return d.out("FSM (finite state machine) of TCP congestion control")
def d_fast():
    s=Seq("Sender","Receiver",364,name="fast retransmit",lx=214,rx=424)
    for i,y in enumerate((50,72,94,116,138,160)): s.go(y,"",f"segment {i+1}",sl=20,lost=(i==2))
    s.rt(70,"ACK 1",GOOD,600); s.rt(92,"ACK 2",GOOD,600); s.back(74,"",sl=58); s.back(96,"",sl=58)
    for i,y in enumerate((136,158,180)): s.rt(y,f"got {i+4}, still wants 3: ACK 2",BAD); s.back(y+4,"",sl=58,color=BAD)
    for i,y in enumerate((198,220,242)): s.lt(y,f"duplicate ACK {i+1}",BAD,600)
    s.d.tag(s.lx-14,268,"3 duplicates: resend now",GOOD,WHITE,12,700,a="end"); s.go(270,"segment 3",sl=20,color=GOOD); s.rt(292,"gap is filled",GOOD,600); s.back(300,"ACK 6",sl=20)
    s.lt(344,"the timer had not even expired",GREY)
    return s.out("Fast retransmit: three duplicate ACKs prove that segment 3 is lost")

# ============================================================ numbers
def rtt(samples,e,v):
    o=[]
    for s in samples:
        e2=.875*e+.125*s; v2=.75*v+.25*abs(s-e2); o.append((s,e,v,e2,v2,e2+4*v2)); e,v=e2,v2
    return o
def n2(x): return f"{x+1e-9:.2f}"      # round halves up
def rtt_old(samples,e,v):               # the other convention: DevRTT uses the EstimatedRTT from before the sample
    o=[]
    for s in samples: v=.75*v+.25*abs(s-e); e=.875*e+.125*s; o.append((s,e,v,e+4*v))
    return o
def rtt_tbl(samples,e,v): return tbl(["SampleRTT","EstimatedRTT","DevRTT","Timeout"],[[f"{s} ms",n2(a)+" ms",n2(b)+" ms",f"<b>{n2(c)} ms</b>"] for s,_,_,a,b,c in rtt(samples,e,v)],"tight",[25,25,25,25])

# ============================================================ content
def html():
    theme(2); h=""
    h+=topic("2.1","Multiplexing and demultiplexing","6–10","snug")
    h+=idea(p("Your laptop runs a browser, WhatsApp and an e-mail app at the same time, but it has <b>one</b> Internet connection. Who decides which arriving data belongs to which app?")+p("The transport layer does, using <b>port numbers</b>. Collecting data from many apps is <b>multiplexing</b>. Handing arriving data to the right app is <b>demultiplexing</b>. Think of one postman for a whole house: he collects everyone’s letters, and gives each arriving letter to the person named on it."))
    h+=q("Multiplexing and demultiplexing in general",6,"6–10","What is meant by multiplexing and demultiplexing? Explain with neat diagram transport layer multiplexing and demultiplexing.")
    h+=ans(ul("<b>Multiplexing (at the sender):</b> collecting data from different sockets, adding a header with the <b>source and destination port numbers</b>, and passing the segments to the network layer.","<b>Demultiplexing (at the receiver):</b> reading the port numbers in each arriving segment and delivering the data to the <b>correct socket</b>.")+d_mux()
      +p("A port number has <b>16 bits</b> (0 to 65535). Ports 0 to 1023 are <b>well-known</b>: HTTP 80, SMTP 25, FTP 21, DNS 53.")+p("IP brings the packet to the right <b>host</b>. The port number brings it to the right <b>process</b>. This is how process-to-process communication becomes possible."))
    h+=sub("Remember: UDP needs 2 values, TCP needs 4")+tbl(["Point","Connectionless (UDP)","Connection-oriented (TCP)"],[["A socket is identified by","<b>2 values</b>: destination IP, destination port","<b>4 values</b>: source IP, source port, destination IP, destination port"],["Two clients, same destination port","Reach the <b>same</b> socket","Reach <b>different</b> sockets"],["Example","DNS server on port 53","Web server on port 80"]],"",[28,34,38])
    h+=q("Two clients, both using port 80",3,"6–8","Illustrate connection oriented multiplexing and demultiplexing with two clients using the same port number (80) to communicate with the same web server application with an example.")
    h+=ans(p("A TCP socket is identified by a <b>4-tuple</b>: (source IP, source port, destination IP, destination port). The server uses all four values to demultiplex.")+d_mux80()+tbl(["Connection","Source IP","Source port","Dest. IP","Dest. port"],[["Client A","A","26145","B","80"],["Client C, first","<b>C</b>","26145","B","80"],["Client C, second","C","<b>7532</b>","B","80"]],"tight",[28,18,20,17,17])
      +ol("Server B waits on port 80 and creates a <b>new socket for each connection</b>.","A and C both chose source port 26145. That is fine, because their <b>source IP addresses differ</b>.","C’s two connections share one IP address, but their <b>source ports differ</b>. So all three 4-tuples are different, and every segment reaches the correct process."))
    h+=""+end()
    # ---------------- 2.2
    h+=topic("2.2","UDP: segment, checksum and why use it","4–10")
    h+=idea(p("<b>UDP</b> is a postcard. No booking, no receipt, just a small header and the data. It is fast, but it does not promise delivery.")+p("<b>TCP</b> is a registered courier: slower to start, but every piece is tracked and confirmed."))
    h+=q("UDP segment structure and error detection",4,"6–10","Discuss the working of the User Datagram Protocol (UDP). Describe its segment structure and the role of the UDP checksum in ensuring data integrity.")
    h+=ans(p("UDP is <b>connectionless</b> (no handshake) and <b>unreliable</b> (no ACK, no retransmission, no ordering). Its header is only <b>8 bytes</b>. It is used for DNS, streaming, gaming and voice calls.")+bitrows([[("Source port",16,"h"),("Destination port",16,"h")],[("Length",16,"h"),("Checksum",16,"h")],[("Application data",32,"","the message")]],"UDP segment: four header fields of 2 bytes each",scale=(0,16,31),name="udp")
      +tbl(["Field","Purpose"],[["Source port","The sending process. Used as the return address."],["Destination port","The receiving process. Used for demultiplexing."],["Length","Header + data, in bytes. The minimum is 8."],["Checksum","Detects errors. Optional in IPv4, compulsory in IPv6."]],"",[24,76])
      +p("<b>How UDP detects errors:</b>")+ol("<b>Sender:</b> adds all the 16-bit words. If there is a carry out of the last bit, it is added back (wrapped around). The <b>1’s complement</b> of the sum is the checksum.","<b>Receiver:</b> adds all the words <b>including the checksum</b>. If the result is all 1s, no error is detected. If any bit is 0, there is an error.","UDP does <b>not repair</b> errors. It discards the segment or passes it up with a warning."))
    h+=num("UDP checksum",2,"6","Discuss with your own example how UDP checksum provides the error detection.")
    h+=p("1’s complement simply means: flip every bit. Take the three 16-bit words used in class.")
    h+=work("  0110011001100000   <i>word 1</i>","+ 0101010101010101   <i>word 2</i>","  ----------------","  1011101110110101","+ 1000111100001100   <i>word 3</i>","  ----------------","<b>1</b> 0100101011000001   <i>there is a carry of 1</i>","+                1   <i>add the carry back</i>","  ----------------","  0100101011000010   <i>final sum</i>","","  <b>1011010100111101</b>   <i>flip every bit: this is the checksum</i>")
    h+=p("<b>At the receiver</b>, add the sum of the three words and the checksum:")
    h+=work("  0100101011000010","+ 1011010100111101","  ----------------","  <b>1111111111111111</b>   <i>all 1s, so no error is detected</i>")
    h+=q("Can the receiver be sure there is no error?",1,"4","The UDP receiver finds that the computed checksum matches the value carried in the checksum field. Can the receiver be absolutely certain that no bit errors have occurred? Explain.")
    h+=ans(p("<b>No.</b> The checksum only checks the <b>sum</b>. If two errors cancel each other, the sum stays the same and nobody notices.")+tbl(["","Word 1","Word 2","Sum"],[["Sent","0101 (5)","0010 (2)","7"],["Received","010<b>0</b> (4)","001<b>1</b> (3)","7, same as before"]],"tight",[22,26,26,26])+p("One bit changed in each word, but the checksum still matches. So the checksum is a weak test. Stronger checks such as CRC are used in the data-link layer."))
    h+=q("Why choose UDP instead of TCP?",3,"4","Why an application developer would ever choose to build an application over UDP rather than over TCP? Justify.")
    h+=ans(ol("<b>Finer control over what is sent and when.</b> UDP sends data at once. TCP may hold it back because of congestion control. In a live call, a late word is worse than a lost word.","<b>No connection setup.</b> There is no 3-way handshake, so no extra RTT. This is why DNS uses UDP.","<b>No connection state.</b> The server stores no buffers or sequence numbers, so it can support many more clients.","<b>Small header.</b> 8 bytes, against 20 bytes in TCP."))
    h+=tbl(["Point","TCP: connection-oriented","UDP: connectionless"],[["Setup","3-way handshake","None"],["Reliability","ACKs, retransmission, in-order delivery","None"],["Flow and congestion control","Yes","No"],["Header","20 to 60 bytes","8 bytes"],["Speed","Slower","Faster"],["Used by","HTTP, SMTP, FTP","DNS, streaming, voice"]],"",[30,38,32])+end()
    # ---------------- 2.3
    h+=topic("2.3","Go-Back-N (GBN)","5–10")
    h+=idea(p("A teacher reads out many lines without waiting for you to say “done” each time. If you miss line 2, she <b>goes back to line 2 and reads everything after it again</b>, even the lines you had already heard. That is Go-Back-N: simple, but wasteful."))
    h+=q("Go-Back-N with sequence diagram",8,"5–10","Discuss Go-Back-N Protocol along with the sequence diagram. / Apply the concept of Go-Back-N to a scenario where a data frame is lost during transmission.")
    h+=ans(p("<b>Go-Back-N</b> is a sliding-window (pipelined) protocol. The sender may send up to <b>N</b> packets without waiting for an ACK.")+d_window()
      +ul("<b>base</b> is the oldest packet not yet acknowledged. <b>nextseqnum</b> is the next number to send.","<b>Cumulative ACK:</b> ACK n means “everything up to n has arrived”.","<b>One timer</b> runs for the oldest unacknowledged packet. On timeout, the sender resends <b>all</b> packets sent but not yet acknowledged.","The receiver’s window is <b>1</b>. It accepts only the packet it expects. Anything out of order is <b>thrown away</b>, and the last correct ACK is sent again.")+d_gbn()
      +ol("Packets 0, 1, 2 and 3 are sent. Packet 2 is lost.","The receiver gets 0 and 1, and sends ACK 0 and ACK 1.","These ACKs slide the window, so packets 4 and 5 are sent.","The receiver gets 3, 4 and 5, but it expects 2. It throws them away and sends ACK 1 each time.","The timer for packet 2 expires. The sender goes back and resends 2, 3, 4 and 5."))
    h+=sub("If it asks for the algorithm")
    h+=cols(p("<b>Sender</b>")+code("<b>data from above:</b>\n  if nextseqnum &lt; base + N:\n    send packet[nextseqnum]\n    if base == nextseqnum:\n      start timer\n    nextseqnum++\n  else: refuse data\n\n<b>ACK n received:</b>\n  base = n + 1\n  if base == nextseqnum:\n    stop timer\n  else: restart timer\n\n<b>timeout:</b>\n  restart timer\n  resend base to nextseqnum - 1"),p("<b>Receiver</b>")+code("<b>packet arrives:</b>\n  if no error and\n     seq == expected:\n    deliver data\n    send ACK(expected)\n    expected++\n  else:\n    throw packet away\n    resend last ACK")+p("<b>Advantage:</b> the receiver is simple and needs no buffer.")+p("<b>Drawback:</b> one lost packet causes many needless retransmissions."))
    h+=q("Go-Back-N vs Selective Repeat",3,"5–10","A sender transmits five packets numbered 0, 1, 2, 3, and 4, but packet 2 is lost during transmission. Explain how the Go-Back-N and Selective Repeat ARQ protocols handle the loss. Compare the number of packet retransmissions required by each.")
    h+=ans(d_both()+p("Go-Back-N resends <b>3 packets</b> (2, 3, 4). Selective Repeat resends <b>1 packet</b> (2).")+tbl(["Point","Go-Back-N","Selective Repeat"],[["What is resent","The lost packet and all after it","Only the lost packet"],["Receiver window","1","N"],["Out-of-order packets","Thrown away","Kept in a buffer"],["ACK","Cumulative","One for each packet"],["Timers","One, for the oldest packet","One for each packet"],["Largest window (m bits)","2<sup>m</sup> − 1","2<sup>m−1</sup>"],["On a bad link","Wastes bandwidth","Uses bandwidth well"],["Complexity","Simple","More complex, needs buffers"]],"",[28,36,36]))
    h+=q("Why the window must be less than 2<sup>m</sup>",1,"6","Explain why should the send window size be less than 2<sup>m</sup> in Go-Back-N protocol? Explain with an example.")
    h+=ans(p("With m bits, sequence numbers run from 0 to 2<sup>m</sup> − 1 and then repeat. Take <b>m = 2</b>, so the numbers are 0, 1, 2, 3, 0, 1 ...")+cols(p("<b>Window = 3 (correct)</b>")+ol("Sender sends 0, 1, 2. All arrive, but all ACKs are lost.","Receiver now expects <b>3</b>.","Sender times out and resends 0, 1, 2.","Receiver sees 0 but wants 3, so it throws the duplicate away. <span class='ok'>Correct.</span>"),p("<b>Window = 4 (wrong)</b>")+ol("Sender sends 0, 1, 2, 3. All arrive, but all ACKs are lost.","Receiver now expects the <b>next 0</b>.","Sender times out and resends the old 0.","Receiver thinks it is the new 0 and accepts a duplicate. <span class='no'>Error.</span>"))+p("So in Go-Back-N the send window must be less than 2<sup>m</sup>, that is at most <b>2<sup>m</sup> − 1</b>."))
    h+=trap(p("A timing diagram with a lost packet is expected even if the question only says “discuss”. Show the thrown-away packets and the repeated ACK clearly."))+end()
    # ---------------- 2.4
    h+=topic("2.4","Selective Repeat (SR)","6–8")
    h+=idea(p("Same teacher, better plan. If you miss line 2, you <b>keep</b> lines 3, 4 and 5 that you already wrote, and ask her to repeat <b>only line 2</b>. That is Selective Repeat."))
    h+=q("Selective Repeat with figure",6,"6–8","Discuss the operation of selective repeat protocol with neat figure.")
    h+=ans(p("In <b>Selective Repeat</b> both the sender and the receiver have a window of size N.")+ul("The receiver acknowledges <b>each packet separately</b>, even if it is out of order.","Packets that arrive early are kept in a <b>buffer</b> until the missing ones arrive. Then all are delivered in order.","The sender keeps <b>a separate timer for each packet</b> and resends only the one that timed out.")+d_window(True)+d_sr()
      +ol("Packets 0, 1, 2 and 3 are sent. Packet 2 is lost.","0 and 1 arrive, are delivered, and are acknowledged. The window slides, so 4 and 5 are sent.","3, 4 and 5 arrive early. They are kept in the buffer, and ACK 3, ACK 4 and ACK 5 are sent.","The timer for packet 2 expires. <b>Only packet 2</b> is sent again.","When 2 arrives, packets 2, 3, 4 and 5 are delivered together."))
    h+=sub("Events at each side (if it asks for the algorithm)")
    h+=cols(p("<b>Sender</b>")+code("<b>data from above:</b>\n  if number is in window:\n    send, start its own timer\n  else: wait\n\n<b>timeout(n):</b>\n  resend only packet n\n  restart timer n\n\n<b>ACK(n):</b>\n  mark n as received\n  if n is the base:\n    slide to the next\n    unACKed packet"),p("<b>Receiver</b>")+code("<b>n in current window:</b>\n  send ACK(n)\n  if early: keep in buffer\n  if n is the base:\n    deliver n and all that\n    follow in order\n    slide the window\n\n<b>n just below the window:</b>\n  send ACK(n) again\n\n<b>anything else:</b> ignore"))
    h+=fm("Window size N ≤ 2<sup>m−1</sup>",where="At most half of the sequence numbers. Otherwise an old packet can be mistaken for a new one.")
    h+=trap(p("The receiver must ACK again a packet that is <b>below</b> its window. If the first ACK was lost, the sender would otherwise stay stuck. Few students write this point."))+end()
    # ---------------- 2.5
    h+=topic("2.5","TCP segment structure","5–10","snug")
    h+=idea(p("This header is the form TCP fills in for every piece of data: from which port, to which port, which byte number this is, and what it has received so far. Learn the drawing row by row. Every row is <b>32 bits</b> wide."))
    h+=q("TCP segment structure and flag bits",9,"5–10","Draw the TCP segment structure and discuss the use of flag bits in TCP segment structure.")
    h+=ans(bitrows([[("Source port",16,"h"),("Destination port",16,"h")],[("Sequence number",32,"h")],[("Acknowledgment number",32,"h")],[("Header length",4,"h","4"),("Unused",4,"x","4"),("Flags",8,"d","8 bits"),("Receive window",16,"h")],[("Internet checksum",16,"h"),("Urgent data pointer",16,"h")],[("Options",32,"x","variable length")],[("Data",32,"","variable length")]],"TCP segment. The header is 20 bytes without options.",name="tcp")
      +frame([(t,"",1,"d") for t in("CWR","ECE","URG","ACK","PSH","RST","SYN","FIN")],"The 8 flags, one bit each",h=34,name="flags")
      +tbl(["Field","Use"],[["Source, destination port","Identify the two processes."],["Sequence number","Number of the <b>first data byte</b> in this segment. TCP numbers bytes, not segments."],["Acknowledgment number","The <b>next byte expected</b> from the other side. It is cumulative."],["Header length","Length of the header in 4-byte words: 5 to 15, that is 20 to 60 bytes."],["Receive window","Free space in the receiver’s buffer. Used for flow control."],["Checksum","Error detection over header and data."],["Urgent data pointer","Points to the last byte of urgent data."],["Options","MSS, window scaling, timestamps."]],"",[27,73]))
    h+=sub("The flags")
    h+=tbl(["Flag","Meaning"],[["CWR","Congestion window reduced: the sender has slowed down"],["ECE","ECN echo: the network is congested"],["URG","The urgent pointer is valid"],["ACK","The acknowledgment number is valid"],["PSH","Pass the data to the application at once"],["RST","Reset the connection"],["SYN","Set up a connection"],["FIN","Finish: close the connection"]],"tight",[14,86])
    h+=mem(p("Flags in order: <b>C</b>an <b>E</b>very <b>U</b>ser <b>A</b>lways <b>P</b>ay <b>R</b>ent <b>S</b>ome <b>F</b>riday."))
    h+=sub("Short definitions that were asked (SEE Jun 2026)")
    h+=ul("<b>Segment:</b> the TCP data unit, header plus data.","<b>Sequence number:</b> byte number of the first data byte in the segment.","<b>Checksum:</b> a 16-bit value used to detect errors.","<b>Window size:</b> number of bytes the receiver can accept now (rwnd).","<b>Piggybacking:</b> sending an ACK inside a data segment that is going the other way. It saves one packet.")+end()
    # ---------------- 2.6
    R=rtt([106,120,140,90,115],100,5)
    h+=topic("2.6","RTT estimation and timeout","5–8","snug")
    h+=idea(p("TCP sends a segment and waits for its ACK. How long should it wait before sending again? <b>Too short</b>, and it resends for no reason. <b>Too long</b>, and it wastes time.")+p("So TCP keeps a <b>running average</b> of the round-trip time and adds a <b>safety margin</b>. Three formulas, always in the same order."))
    h+=q("How TCP estimates RTT and timeout",4,"6–8","With suitable formulas illustrate estimation of round trip time and timeout interval.")
    h+=ans(d_rtt()+fm("EstimatedRTT = 0.875 × old EstimatedRTT + 0.125 × SampleRTT","DevRTT = 0.75 × old DevRTT + 0.25 × | SampleRTT − new EstimatedRTT |","TimeoutInterval = EstimatedRTT + 4 × DevRTT",where="General form: (1 − α) and α with α = 0.125, then (1 − β) and β with β = 0.25")
      +ul("<b>SampleRTT</b> is measured for one segment at a time, and never for a retransmitted one.","<b>EstimatedRTT</b> is a weighted average. Recent samples count more, because old ones fade away exponentially (EWMA).","<b>DevRTT</b> tells how much the samples vary. More variation gives a bigger safety margin.","The first TimeoutInterval is <b>1 second</b>. After a timeout it is <b>doubled</b>. After a new ACK it is calculated by the formula again."))
    h+=num("EstimatedRTT, DevRTT and timeout",8,"5–8","Suppose the five measured SampleRTT values are 106, 120, 140, 90 and 115 ms. Compute the EstimatedRTT, DevRTT and TimeoutInterval after each sample. Use α = 0.125, β = 0.25. EstimatedRTT was 100 ms and DevRTT was 5 ms just before the first sample.")
    h+=sub("The method, on the first two samples")
    h+=work("<b>Sample 1 = 106</b>        <i>old Est = 100, old Dev = 5</i>","Est = 0.875 × 100 + 0.125 × 106            = <b>100.75 ms</b>","Dev = 0.75 × 5 + 0.25 × |106 − 100.75|     = <b>5.06 ms</b>","TO  = 100.75 + 4 × 5.06                    = <b>121.00 ms</b>","","<b>Sample 2 = 120</b>        <i>now old Est = 100.75, old Dev = 5.06</i>","Est = 0.875 × 100.75 + 0.125 × 120         = <b>103.16 ms</b>","Dev = 0.75 × 5.06 + 0.25 × |120 − 103.16|  = <b>8.01 ms</b>","TO  = 103.16 + 4 × 8.01                    = <b>135.19 ms</b>")
    h+=p("Continue the same way for the rest:")+rtt_tbl([106,120,140,90,115],100,5)
    h+=p("The first two rows also answer the version with only 106 and 120 ms. The first three answer 106, 120, 140 ms.","small")
    h+=sub("All other versions asked so far. Cover the answers and try them.")
    def row(lbl,s,e,v): return [[lbl if i==0 else "",f"{e}, {v}" if i==0 else "",f"{x[0]}",n2(x[3]),n2(x[4]),f"<b>{n2(x[5])}</b>"] for i,x in enumerate(rtt(s,e,v))]
    h+=tbl(["Paper","Start Est, Dev","Sample","Est","Dev","Timeout"],row("CIE-1 Oct 2026",[140,90],100,5)+row("CIE-1 Apr 2025",[170],150,20)+row("SEE Aug 2024 (old), Sep 2022",[106,115],100,5),"tight",[30,17,12,14,13,14])
    h+=trap(p("Here the <b>new</b> EstimatedRTT goes into DevRTT. Some solutions use the <b>old</b> one: then 106 gives Dev 5.25 and timeout 121.75. Write which one you use. The multiplier at the end is <b>4</b>."))+end()
    # ---------------- 2.7
    h+=topic("2.7","TCP sequence and ACK numbers","5–10")
    h+=idea(p("TCP does not number segments 1, 2, 3. It numbers every <b>byte</b>. A segment’s sequence number is the number of its <b>first byte</b>. The ACK number is the <b>next byte the receiver wants</b>.")+p("So if a segment starts at 127 and carries 80 bytes, it holds bytes 127 to 206, and the receiver answers “now send me 207”."))
    h+=fm("Next sequence number = this one + bytes of data","ACK number = next byte expected")
    h+=num("The 127, 80 and 40 bytes question",1,"8","Host B has already received from A all bytes up through byte 126. A sends two segments of 80 and 40 bytes. In the first segment the sequence number is 127, source port 302, destination port 80. (i) Sequence number and ports of the second segment? (ii) ACK if the first segment arrives first? (iii) ACK if the second arrives first? (iv) The first ACK is lost and the second arrives after the timeout. Draw the timing diagram.")
    h+=tbl(["Part","Answer","Why"],[["(i) Second segment","Sequence number <b>207</b>, source port 302, destination port 80","127 + 80 = 207"],["(ii) First arrives first","ACK number <b>207</b>, source port 80, destination port 302","B has up to 206. Ports swap in the reply."],["(iii) Second arrives first","ACK number <b>127</b>","B is still waiting for byte 127"],["(iv) First ACK lost","See the diagram","207 + 40 = 247"]],"",[25,43,32])
    h+=d_seq127()
    h+=num("Sequence numbers for a 5000-byte file",1,"5","A TCP connection is transferring a file of 5000 bytes. The first byte is numbered 10,001. What are the sequence numbers for each segment if data are sent in five segments, each carrying 1000 bytes?")
    h+=tbl(["Segment","Sequence number","Bytes carried"],[[str(i+1),f"<b>{10001+i*1000:,}</b>",f"{10001+i*1000:,} to {11000+i*1000:,}"] for i in range(5)],"tight",[24,34,42])
    h+=p("This was question 1b of your CIE-1 (October 2026). The ACK for segment 1 would be 11,001.","small")
    h+=q("Three events at the TCP sender, and loss scenarios",2,"6–10","Write an algorithm that shows three major events related to data transmission and retransmission on the TCP sender site.")
    h+=ans(p("The TCP sender reacts to only <b>three events</b>: new data to send, the timer expiring, and an ACK arriving.")+code("NextSeqNum = InitialSeqNumber\nSendBase   = InitialSeqNumber\nloop forever:\n  <b>event: data received from the application</b>\n      create segment with sequence number NextSeqNum\n      if timer is not running: start timer\n      pass segment to IP\n      NextSeqNum = NextSeqNum + length(data)\n\n  <b>event: timer timeout</b>\n      resend the unACKed segment with the smallest\n      sequence number\n      start timer\n\n  <b>event: ACK received, value y</b>\n      if y &gt; SendBase:\n          SendBase = y\n          if there are unACKed segments: start timer"))
    h+=sub("If it asks how TCP behaves when something is lost")+d_three()
    h+=ol("<b>Lost ACK:</b> after the timeout A resends segment 92. B already has it, so B throws it away and sends ACK 100 again.","<b>Early timeout:</b> the ACKs were only slow. A resends 92 but not 100, because ACK 120 arrives before its timer ends.","<b>Cumulative ACK:</b> ACK 100 is lost, but ACK 120 arrives in time. A knows that everything up to byte 119 has arrived, so it resends nothing.")+end()
    # ---------------- 2.8
    h+=topic("2.8","TCP flow control","5–10")
    h+=idea(p("The receiver has a <b>bucket</b> (its buffer). The sender pours data in. The application drinks from it slowly. If the sender pours too fast, the bucket overflows and data is lost.")+p("So the receiver keeps telling the sender <b>how much empty space is left</b>. That number is the <b>receive window, rwnd</b>. The sender never sends more than that."))
    h+=q("Flow control with the receive window",3,"6–8","Summarize the flow control mechanism in TCP along with receiver window calculations. / What happens if the network layer delivers data faster than the application layer reads it?")
    h+=ans(p("If data arrives faster than the application reads it, the receive buffer <b>overflows</b> and segments are lost. <b>Flow control</b> prevents this by matching the sender’s speed to the receiver’s reading speed.")+d_rwnd()+fm("rwnd = RcvBuffer − (LastByteRcvd − LastByteRead)",where="Free space = total buffer − data still waiting to be read")+fm("LastByteSent − LastByteAcked ≤ rwnd",where="The sender’s rule: data in the pipe must fit in the free space")
      +ol("B puts its current rwnd in the <b>receive window</b> field of every segment it sends to A.","A keeps its unacknowledged data ≤ rwnd.","If the buffer is full, <b>rwnd = 0</b> and A stops.","While rwnd = 0, A keeps sending <b>1-byte probe segments</b>. Their ACKs tell A when space is free. Without this, A would stay blocked for ever."))
    h+=num("Find rwnd",0,"","RcvBuffer = 4000 bytes, LastByteRcvd = 5000, LastByteRead = 2500. A already has 1000 unacknowledged bytes. How much more may A send?")
    h+=work("waiting in buffer = 5000 − 2500 = 2500","rwnd              = 4000 − 2500 = <b>1500 bytes</b>","A may send        = 1500 − 1000 = <b>500 bytes more</b>")
    h+=q("Flow control and error control compared",4,"5–10","Illustrate flow control and error control at the transport layer. / Compare and contrast flow control and error control with suitable examples.")
    h+=ans(tbl(["Point","Flow control","Error control"],[["Aim","Stop a fast sender from flooding a slow receiver","Deliver data without error, loss or duplication"],["The question it answers","“How much can I send now?”","“Did it arrive correctly?”"],["Tools in TCP","Receive window (rwnd), 1-byte probes","Checksum, ACKs, sequence numbers, timers, retransmission"],["Who starts it","The receiver, by announcing rwnd","The receiver detects, the sender resends"],["Example","rwnd = 0, so the sender pauses","Segment 92 is lost, times out, and is sent again"]],"",[24,38,38])+p("TCP keeps them separate: flow control works on the <b>window field</b>, error control works on the <b>checksum, ACK number and timer</b>."))
    h+=trap(p("Flow control protects the <b>receiver</b>. Congestion control (topic 2.10) protects the <b>network</b>. Do not mix them. UDP has neither."))+end()
    # ---------------- 2.9
    h+=topic("2.9","TCP connection: open, states and close","5–10")
    h+=idea(p("Like a phone call. “Hello, can you hear me?” “Yes, can you hear me?” “Yes.” Then you talk. That is the <b>three-way handshake</b>. At the end <b>both sides</b> must say goodbye, which takes four messages."))
    h+=q("3-way handshake and closing a connection",8,"5–10","Explain the 3-way handshake and closing a TCP connection. / Analyze the significance of each step.")
    h+=ans(d_shake()+p("<b>Opening the connection</b>")+ol("<b>SYN:</b> the client sends SYN = 1 and a random starting number <b>c</b>. It carries no data. <i>Meaning: I want to talk, my numbering starts at c.</i>","<b>SYN + ACK:</b> the server allocates buffers and replies with SYN = 1, its own number <b>s</b>, and ack = c + 1. <i>Meaning: agreed, mine starts at s.</i>","<b>ACK:</b> the client allocates buffers and sends ack = s + 1. This one may carry data. <i>Meaning: I got your number.</i>")
      +p("<b>Why three steps and not two?</b> Both sides must send their starting number <b>and</b> know that the other side received it. The third message confirms the server’s number. It also stops old duplicate requests from opening a connection.")
      +p("<b>Closing the connection</b>")+ol("Client sends <b>FIN</b>.","Server replies with <b>ACK</b>.","Server sends its own <b>FIN</b>.","Client replies with <b>ACK</b> and waits about 30 seconds (<b>TIME_WAIT</b>) in case its last ACK is lost. Then all resources are released.")+p("<b>Why four?</b> TCP is full duplex, so each direction is closed separately."))
    h+=q("TCP states of client and server",2,"6–8","Illustrate with neat figures the sequence of TCP states visited by the TCP client and TCP server. Explain the events that make the client and server to transition into these states.")
    h+=ans(d_states())
    h+=q("How data moves through a TCP connection",1,"8","Describe the complete working of TCP connection for the given figure (send and receive buffers).")
    h+=ans(d_buf()+ol("The sending process writes data into its <b>socket</b>. From here TCP is in charge.","TCP stores it in the <b>send buffer</b>, created during the handshake.","TCP takes chunks from the buffer. Each is at most one <b>MSS</b> (maximum segment size), usually 1460 bytes = 1500 − 20 (IP) − 20 (TCP).","It adds a TCP header to each chunk, forming <b>segments</b>, and passes them to IP.","At the other end TCP places the data in the <b>receive buffer</b>, in order.","The receiving process reads the data from its socket.")+p("The connection is <b>full duplex</b> (each side has both buffers) and <b>point-to-point</b> (one sender, one receiver). Routers do not know about it. Its state is kept only in the two hosts."))+end()
    # ---------------- 2.10
    h+=topic("2.10","TCP congestion control","4–10")
    h+=idea(p("If everyone drives fast at rush hour, the road jams and nobody moves. A network is the same: when routers get too many packets, their queues fill up and packets are dropped.")+p("TCP controls its own speed with a number called the <b>congestion window, cwnd</b>: how much unacknowledged data it allows itself. When ACKs arrive, it speeds up. When a packet is lost, it slows down.")+p("That is the whole topic. The rest is <b>how fast</b> to speed up and <b>how much</b> to slow down."))
    h+=fm("Unacknowledged data ≤ min(cwnd, rwnd) &emsp; Sending rate ≈ cwnd / RTT")
    h+=q("Slow start",5,"5–8","Illustrate slow start TCP congestion control mechanism with neat figure.")
    h+=ans(p("When a connection begins, TCP does not know how much the network can take, so it starts with <b>cwnd = 1 MSS</b> and grows quickly.")+d_slow()+ol("Start with cwnd = <b>1 MSS</b>.","For every ACK received, cwnd = cwnd + 1 MSS. So cwnd <b>doubles every RTT</b>: 1, 2, 4, 8. This is <b>exponential growth</b>.","Slow start ends in one of three ways:")
      +tbl(["Event","What TCP does"],[["Timeout","ssthresh = cwnd / 2, cwnd = 1 MSS, begin slow start again"],["cwnd reaches ssthresh","Move to congestion avoidance (linear growth)"],["3 duplicate ACKs","Fast retransmit, then fast recovery"]],"",[30,70])+p("<b>ssthresh</b> (slow-start threshold) is the point where TCP stops doubling and becomes careful."))
    h+=q("The three algorithms, Tahoe and Reno, and the FSM",4,"5–10","Discuss in detail the three algorithms used by TCP to handle the congestion in the network. / Draw the FSM to illustrate the congestion control mechanisms.")
    h+=ans(ol("<b>Slow start:</b> cwnd starts at 1 MSS and <b>doubles every RTT</b> until it reaches ssthresh.","<b>Congestion avoidance:</b> starts when cwnd ≥ ssthresh. cwnd now grows by only <b>1 MSS per RTT</b> (linear). For each ACK: cwnd = cwnd + MSS × (MSS / cwnd).","<b>Fast recovery:</b> entered after 3 duplicate ACKs. TCP sets <b>ssthresh = cwnd / 2</b> and <b>cwnd = ssthresh + 3 MSS</b>, and adds 1 MSS for each further duplicate ACK. When the new ACK arrives, cwnd = ssthresh and TCP goes to congestion avoidance.")+d_fsm()
      +tbl(["Event","New ssthresh","New cwnd","Next state"],[["Timeout (serious)","cwnd / 2","<b>1 MSS</b>","Slow start"],["3 duplicate ACKs (mild)","cwnd / 2","<b>ssthresh + 3 MSS</b>","Fast recovery"]],"",[30,20,26,24])+p("<b>Why different?</b> A timeout means nothing is getting through. Three duplicate ACKs mean later packets <b>are</b> arriving, so the network still works."))
    h+=sub("TCP Tahoe and TCP Reno")+d_reno()
    h+=tbl(["Event","Tahoe (old)","Reno (newer)"],[["Timeout","cwnd = 1 MSS","cwnd = 1 MSS"],["3 duplicate ACKs","cwnd = 1 MSS, slow start again","cwnd = half + 3, fast recovery"]],"tight",[28,36,36])
    h+=p("In the graph ssthresh is 8 at first. The loss happens at cwnd = 12, so the new ssthresh = 12 / 2 = <b>6</b>. Tahoe drops to 1. Reno drops to 6 + 3 = <b>9</b> and grows in a straight line.")
    h+=q("Why it is called AIMD",5,"6–8","Justify the statement: TCP congestion control is referred to as Additive-increase, multiplicative-decrease congestion control.")
    h+=ans(ul("<b>Additive increase:</b> while ACKs arrive there is no congestion, so TCP <b>adds</b> 1 MSS to cwnd every RTT. It is slowly testing for more bandwidth.","<b>Multiplicative decrease:</b> when a loss is shown by 3 duplicate ACKs, TCP <b>multiplies</b> cwnd by ½.")+d_aimd()+p("<b>Justification:</b> the increase is by adding a constant (1 MSS), and the decrease is by multiplying by ½. So the name <b>additive-increase, multiplicative-decrease</b> is correct. This ignores the first slow start and assumes losses are shown by duplicate ACKs. AIMD is also <b>fair</b>: connections that share a link move towards equal shares.")+p("Average throughput ≈ 0.75 × W / RTT, where W is the window when the loss occurs."))
    h+=q("Approaches to congestion control, and ECN",4,"4–6","Explain the approaches to Congestion Control. / Illustrate how Explicit Congestion Notification (ECN) provides network-assisted congestion control by involving both TCP and IP.")
    h+=ans(tbl(["Point","End-to-end","Network-assisted"],[["Who finds the congestion","The hosts, by watching loss and delay","Routers, which give feedback"],["Signs","Timeout or 3 duplicate ACKs","A mark in the packet, or a direct “choke packet”"],["Used by","Classic TCP, because IP gives no feedback","ATM ABR, and TCP with ECN"]],"",[26,37,37])+p("<b>Explicit Congestion Notification (ECN)</b>")+d_ecn()
      +ol("Two bits in the IP <b>Type of Service</b> field are used. The sender sets them to say “I support ECN” (ECT).","A router that is getting congested changes them to <b>CE</b> (congestion experienced) instead of dropping the packet.","The receiver sees CE and sets <b>ECE = 1</b> in its TCP ACK.","The sender <b>halves cwnd</b>, as if a packet was lost, and sets <b>CWR = 1</b> in its next segment.")+p("<b>Benefit:</b> the sender slows down <b>before</b> packets are lost. ECN was question 3a of your CIE-1 (October 2026)."))
    h+=mem(p("Up slowly by <b>+1</b>, down sharply to <b>half</b>. Timeout is serious, so back to <b>1</b>. Three duplicates is mild, so <b>half + 3</b>."))+end()
    # ---------------- 2.11
    h+=topic("2.11","Fast retransmit","6–8")
    h+=idea(p("If the receiver asks for the same thing <b>three more times</b>, do not wait for the timer. Send it now."))
    h+=q("Fast retransmit with pseudocode",4,"6–8","What is fast retransmit? Describe the pseudocode of a simplified TCP sender that incorporates fast retransmit.")
    h+=ans(p("<b>Fast retransmit</b> means resending a missing segment <b>before its timer expires</b>, as soon as three duplicate ACKs arrive.")+d_fast()+ol("Segments 1 to 6 are sent. Segment 3 is lost.","Every later segment makes the receiver repeat <b>ACK 2</b>. This is a duplicate ACK.","After <b>3 duplicate ACKs</b> the sender knows segment 3 is lost, because later ones did arrive.","It resends segment 3 at once.")
      +code("<b>event: ACK received, value y</b>\n  if y &gt; SendBase:\n      SendBase = y\n      if there are unACKed segments: start timer\n  else:                       <i>a duplicate ACK</i>\n      count duplicates for y\n      if count == 3:          <i>fast retransmit</i>\n          resend segment with sequence number y")+p("<b>Why it helps:</b> the timeout period can be long. <b>Why 3?</b> One or two duplicates may only mean that packets arrived in a different order."))
    h+=sub("The two ways TCP finds out about a loss")+tbl(["Point","Timeout","3 duplicate ACKs"],[["What it means","Nothing is getting through","One segment is lost, later ones are arriving"],["How fast","Slow: waits for the whole timer","Fast: usually before the timer ends"],["What TCP does","Resends the oldest unACKed segment, cwnd = 1 MSS","Fast retransmit, then fast recovery (cwnd is halved)"]],"",[22,38,40])+end()
    # ---------------- last page
    h+=onepage("Unit 2 formulas and numbers",tbl(["For","Formula"],[["EstimatedRTT","0.875 × old + 0.125 × sample"],["DevRTT","0.75 × old + 0.25 × |sample − new EstimatedRTT|"],["Timeout","EstimatedRTT + 4 × DevRTT"],["Next sequence number","this sequence number + bytes of data"],["ACK number","next byte expected"],["Receive window","RcvBuffer − (LastByteRcvd − LastByteRead)"],["Largest window","Go-Back-N: 2<sup>m</sup> − 1 &emsp; Selective Repeat: 2<sup>m−1</sup>"],["Timeout event","ssthresh = cwnd / 2, cwnd = 1 MSS"],["3 duplicate ACKs","ssthresh = cwnd / 2, cwnd = ssthresh + 3 MSS"],["Headers","UDP 8 bytes &emsp; TCP 20 to 60 bytes"]],"tight",[30,70])
      +sub("Test yourself: cover the right side")+tbl(["Question","Answer"],[["What identifies a UDP socket? A TCP socket?","2 values. 4 values."],["Packets 0 to 4 sent, 2 is lost. How many resent in GBN and SR?","GBN 3, SR 1"],["What does ACK 5 mean in Go-Back-N?","Everything up to 5 has arrived"],["Seq = 500, 100 bytes. ACK number?","600"],["rwnd protects whom? cwnd protects whom?","The receiver. The network."],["cwnd = 16 and a timeout happens. New ssthresh and cwnd?","8 and 1 MSS"],["cwnd = 16 and 3 duplicate ACKs arrive (Reno)?","ssthresh 8, cwnd 11"],["How many messages to open and to close TCP?","3 and 4"],["Which state does the client wait in at the end?","TIME_WAIT"],["Which flag is set to open a connection?","SYN"]],"qa tight",[60,40]))
    pre=prep("Four ideas that run this whole unit",
      p("Everything in Unit 2 is about one problem: the network can <b>lose</b> packets, and two programs still want to talk reliably. Four simple tools solve it.")
      +tbl(["Tool","What it is","Like"],[["Port number","A number that says which <b>program</b> the data is for","The flat number in a building"],["ACK","“I got it.” A small reply from the receiver","A blue tick"],["Timer","If no ACK comes in time, send again","Calling again when nobody answers"],["Window","How many packets may be sent <b>before</b> waiting for an ACK","How many plates a waiter carries at once"]],"",[18,48,34])
      +p("The simplest method is <b>stop and wait</b>: send one packet, wait for its ACK, send the next. It is correct but slow, because the sender sits idle most of the time. A <b>window</b> fixes that.")+d_ideas()
      +p("Now the big question of this unit: <b>what if one packet inside the window is lost?</b> Go-Back-N sends everything again from that packet. Selective Repeat sends only the lost one. And who decides how big the window should be? The receiver (flow control) and the network (congestion control)."),"prep2")
    op=opener(2,"Transport layer",p("The network layer brings data to the right <b>computer</b>. The transport layer brings it to the right <b>program</b>, and (with TCP) makes sure it arrives complete, in order, and not too fast.")+p("This unit is the most repetitive in the paper. The same seven topics keep coming back."),["2.10","2.3","2.6","2.9","2.1","2.2","2.5"],13,13)
    return f'<div class="unit2">{op}{pre}{h}</div>'
