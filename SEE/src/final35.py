"""Final 35: the seven most likely questions of each unit, with their past-paper numbers. build.py final"""
import json,os,re
from kit import *
import final35_a as A, final35_b as B
from front import UN,COL
ST=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/final35_stats.json"))
P=ST["papers"]; YR=lambda p:re.search(r"20\d\d",p)[0]; CSE=lambda p:"(CSE" in p and "AI&ML" not in p
MO=dict(Jan=1,Feb=2,Apr=4,Jun=6,Jul=7,Aug=8,Sep=9,Oct=10); KEY=lambda p:(YR(p),MO[re.search(r"(Jan|Feb|Apr|Jun|Jul|Aug|Sep|Oct)",p)[0]],not CSE(p),p)
ORD=sorted(P,key=KEY)
def strip(seen):
    d=D(352,36,"timeline"); x=0; y0=None
    for p in ORD:
        if y0 and YR(p)!=y0: x+=9
        if YR(p)!=y0: d.text(x,29,YR(p),11,600,GREY,"start"); y0=YR(p)
        on=p in seen; d.rect(x+.7,1,11.6,15,(C.A if CSE(p) else C.M) if on else WHITE,None if on else "#C9D0DA",3,1.2); x+=14.9
    return d.out(cls="l tl")
def head(n,u,k,title,s):
    a=len(s["see"]); c=len(s["cse"]); pc_=round(100*a/len(P)); last=s["last"].replace("Supp","Supplementary")
    return (f'<header class="fh"><div class="thl"><span class="tn">Question {n}</span><span class="un2">Unit {u} &middot; {k} of 7</span></div><h2>{title}</h2><div class="stat"><div class="big"><b>{pc_}%</b><span>of past end-sem papers<br>asked this: <b>{a} of {len(P)}</b></span></div>'
            f'<div class="rt2">{strip(s["see"])}<p>CSE papers <b>{c} of {sum(map(CSE,P))}</b> &middot; usually <b>{s["lo"]}–{s["hi"]} marks</b> &middot; last seen <b>{last}</b></p></div></div></header>')
def html():
    U={1:A.unit1(),2:A.unit2(),3:A.unit3(),4:B.unit4(),5:B.unit5()}; n=0; body=""; IDX=[]
    for u,L in U.items():
        theme(u); assert len(L)==7,(u,len(L)); body+=f'<div class="unit{u}">'
        L=sorted(L,key=lambda q_:(-len(ST["q"][q_[0]]["see"]),-len(ST["q"][q_[0]]["cse"])))
        for k,it in enumerate(L,1):
            n+=1; key,title,forms,idea_,ans_,tip=it[:6]; sums=it[6] if len(it)>6 else ""; s=ST["q"][key]; IDX.append((n,u,title,s))
            f_="".join(f'<li><span>{t}</span><b>{c}&times;</b></li>' for t,c in forms)
            body+=(f'<section class="topic snug fq" id="f{n}">'+head(n,u,k,title,s)+f'<div class="forms"><div class="lb">How it is asked</div><ul>{f_}</ul></div>'+idea(p(idea_),"In simple words")+ans(ans_)+sums+(mem(p(tip),"Do not forget") if tip else "")+"</section>")
        body+="</div>"
    theme(0)
    cov=('<section class="cover cv"><div class="c1">CS54 &ensp;Data Communication and Networking</div><h1 class="h1s">Final 35</h1><div class="c2">7 questions per unit, picked by the past papers and not by guessing. Each one shows how often it came, for how many marks, and the answer to write.</div><div class="c3">'
         +"".join(f'<div style="border-color:{COL[u]}"><b style="color:{COL[u]}">Unit {u}</b>{UN[u]}</div>' for u in UN)+"</div></section>")
    st=('<section class="front st"><h2 class="ft">What the past papers say</h2>'+p("I went through 21 past end-sem papers, from August 2022 to June 2026, and picked the 7 questions per unit that gave the most marks.".replace("I went through 21 past end-sem papers, from August 2022 to June 2026, and picked","These 35 come from 21 past end-sem papers, August 2022 to June 2026. They are"))
      +tbl(["","Unit 1","Unit 2","Unit 3","Unit 4","Unit 5","Total"],[["Marks you could attempt with only these 35","18","20","17","19","19","<b>93 of 100</b>"],["Same, in a fair test","15","19.5","16","17","18","<b>86 of 100</b>"],["How many of the 7 came in one paper, average","3.6","4.5","4.4","4.1","4.7",""],["Fewest that ever came","2","3","3","3","4",""]],"tight c",[34,10,10,10,10,10,16])
      +ul("<b>In all 10 papers where every unit is on the list, 19 to 23 of these 35 questions came.</b>","The “fair test” picks the 7 questions without looking at the paper being tested. Trust that number more than the first one.","In 82 of 85 choices you could have answered at least two of the three parts.")
      +trap(p("<b>No question is 100% certain.</b> The highest here is CRC, asked in 19 of 21 papers. What is reliable is the group: every unit has always had at least two of its seven questions in the paper."),"Read this once")
      +sub("How this gets you 60 to 70 marks")+p("These 35 let you attempt about 86 marks. If your answers earn 75 to 80% of that, you get <b>64 to 69</b>. So the marks depend on writing them well:")
      +ol("Each unit gives two questions and you answer one. <b>Choose the one where you know more parts.</b>","Answer all five units and every part. A blank part is a sure zero.","Draw the diagram first, then numbered points, then a table or an example.","In sums, write the formula and the substitution line.")
      +sub("How to study it")+ol("First do <b>questions 1 to 4 of every unit</b>, the most asked ones. Then 5 to 7.","For each question: read, close the page, draw the diagram and write the points from memory.","Do every sum once with the answer covered.","Read the last page (all formulas) just before the exam.")
      +p("Counts come from a compiled list of 24 papers (21 end-sem and 3 CIE). The original papers were not checked again. Parts a, b, c are counted as equal.","small")+"</section>")
    R=sorted(IDX,key=lambda t:(-len(t[3]["see"]),t[0])); bar=lambda s,u:f'<span class="bar"><span style="width:{100*len(s["see"])/len(P):.0f}%;background:{COL[u]}"></span></span>'
    c='<section class="front toc"><h2 class="ft">The hit list</h2>'+p("Most asked first. Tick each one when you can write it without looking. Colours: "+", ".join(f'<b style="color:{COL[u]}">Unit {u}</b>' for u in UN)+". On the question pages, <b>one square = one past paper</b>: filled means it was asked, dark means a CSE paper.")+'<table class="plain tight ct hl"><thead><tr><th></th><th>Q</th><th>Question</th><th></th><th class="r2">Papers</th><th class="r2">CSE</th><th class="r2">Marks</th><th class="r">Page</th></tr></thead><tbody>'
    c+="".join(f'<tr><td class="bx">☐</td><td class="no2" style="--a:{COL[u]}">{i}</td><td><a href="#f{i}">{t}</a></td><td>{bar(s,u)}</td><td class="r2"><b>{len(s["see"])}</b>/21</td><td class="r2">{len(s["cse"])}/11</td><td class="r2">{s["lo"]}–{s["hi"]}</td><td class="r">[[p:f{i}]]</td></tr>' for i,u,t,s in R)+"</tbody></table>"
    c+="</section>"
    fs=('<section class="front"><h2 class="ft">All formulas for the sums</h2>'
      +tbl(["For","Formula"],[["Mesh links","n(n − 1) / 2, ports per device n − 1"],["HTTP time","non-persistent (n + 1)(2 RTT + t), persistent 2 RTT + n RTT + (n + 1) t"],["EstimatedRTT","0.875 × old + 0.125 × sample"],["DevRTT","0.75 × old + 0.25 × |sample − EstimatedRTT| (new one here, see Q10)"],["Timeout","EstimatedRTT + 4 × DevRTT"],["cwnd","ssthresh = cwnd/2 on any loss. Then cwnd = 1 (timeout) or ssthresh + 3 (3 dup ACKs)"],["UDP checksum","add 16-bit words, add the carry back, flip every bit"],["Largest window","Go-Back-N 2<sup>m</sup> − 1, Selective Repeat 2<sup>m−1</sup>"],["IP block","2<sup>32 − n</sup> addresses, usable = that − 2, slash = 32 − power"],["Classes","A 0–127, B 128–191, C 192–223, D 224–239, E 240–255"],["Fragments","data = MTU − 20 (multiple of 8), offset = first byte ÷ 8, last = first + data − 1"],["IPv4 header","HLEN × 4 bytes, at least 20"],["Bellman-Ford","D<sub>xy</sub> = min { D<sub>xy</sub> , c<sub>xz</sub> + D<sub>zy</sub> }"],["RIP, OSPF","RIP: 15 hops, 16 = infinity, UDP 520. OSPF: add the costs, protocol 89"],["CRC","add (divisor bits − 1) zeros, XOR divide, codeword = data + remainder"],["Hamming distance","detect s: d<sub>min</sub> = s + 1, correct t: d<sub>min</sub> = 2t + 1"],["Stuffing","byte: ESC before FLAG and ESC. Bit: 0 after five 1s"],["CSMA/CD frame","bandwidth × 2 × T<sub>p</sub>, T<sub>p</sub> = distance / speed"],["Nyquist","2 × B × log<sub>2</sub> L"],["Shannon","B × log<sub>2</sub>(1 + SNR), SNR = 10<sup>dB/10</sup>, log<sub>2</sub> x = log x ÷ 0.301"],["Decibel","10 log(P<sub>2</sub>/P<sub>1</sub>), P<sub>2</sub> = P<sub>1</sub> × 10<sup>dB/10</sup>, SNR from volts = (V<sub>s</sub>/V<sub>n</sub>)<sup>2</sup>"],["Delay","propagation = distance ÷ speed, transmission = bits ÷ bandwidth"],["PCM","f<sub>s</sub> = 2 f<sub>max</sub>, n<sub>b</sub> = log<sub>2</sub> L, bit rate = f<sub>s</sub> n<sub>b</sub>, SNR<sub>dB</sub> = 6.02 n<sub>b</sub> + 1.76"]],"tight",[21,79])
      +tbl(["Port","Protocol","Port","Protocol","Header","Size"],[["20, 21","FTP data, control","<b>110, 143</b>","POP3, IMAP","<b>UDP</b>","8 bytes"],["25","SMTP","<b>520</b>","RIP","<b>TCP, IPv4</b>","20 to 60 bytes"],["53","DNS","<b>80, 443</b>","HTTP, HTTPS","<b>Ethernet frame</b>","64 to 1518 bytes"]],"tight",[10,22,14,18,18,18])+"</section>")
    return cov+st+c+"</section>"*0+body+fs
