"""The short edition: only the topics on each unit's "Study these first" list, plus 3.9. Topic numbers match the full book."""
import re
import kit
from kit import *
import u1,u2,u3,u4,u5
MODS={1:u1,2:u2,3:u3,4:u4,5:u5}; ADD={3:["3.9"]}; COVER={1:19,2:13,3:14,4:16,5:15}     # choices fully answerable in past end-sem papers
from front import UN,COL
DROP={1:["Traffic intensity","Client-server distribution","P2P distribution","Four characteristics","Which DNS record"],2:["Receive window"],3:["ARP request"],4:["Hamming code","Burst errors"],5:["Ethernet frame","MAC address type","Data is 30 bytes","Type of address 03","Which is shorter"]}
sec=lambda h:re.split(r'(?=<section )',h)
def droprows(h,keys):
    for k in keys:
        h,n=re.subn(r'<tr><td>'+re.escape(k)+r'(?:(?!</tr>).)*</tr>','',h,flags=re.S); assert n==1,(k,n)
    return h
def once(h,a,b): assert h.count(a)==1,(h.count(a),a[:60]); return h.replace(a,b)
def fix(t,s):
    if t=="3.8":
        s=once(s,"</section>" if s.rstrip().endswith("</section>") else "",sub("If it also asks for the Bellman-Ford equation (Aug 2022)")+fm("D<sub>xy</sub> = min { D<sub>xy</sub> , c<sub>xz</sub> + D<sub>zy</sub> }",where="Keep my old distance to y, or go through neighbour z: whichever is smaller.")+u3.d_bf()+"</section>")
    if t=="3.9":
        s=once(s,"The tree and the forwarding table are the ones at the end of topic 3.7. Note <b>D</b>:","Note <b>D</b>:")
        s=once(s,'<p class="">Same graph, but start at B.</p>','<p class="li">Same graph, but start at B.</p>')
        D=dijkstra(u3.AG,"B")[-1][2]; add=cols(graph({k:(x*.62+4,y*.72) for k,(x,y) in u3.AGP.items()},u3.AG,"Shortest-path tree of B",330,156,"B",dtree(D,"B"),r=14),path_tbl(u3.AG,"B"),cls="mid")
        s=once(s,'<p class="">Note <b>D</b>:',add+'<p class="">Note <b>D</b>:')
    if t=="3.10": s=once(s,"It is distance-vector routing (topic 3.7) turned into a real protocol.","It uses <b>distance-vector routing</b>: each router tells its neighbours how far it is from every network, and each neighbour keeps the shortest way.")
    return s
def html():
    O={}
    for m in MODS.values():
        def op(u,title,lead,safe,hit,tot,extra=""): O[u]=(title,lead,list(safe),hit,tot); return "<section >OPENER</section>"
        m.opener=op
    raw={u:m.html() for u,m in MODS.items()}; KEEP={u:sorted(O[u][2]+ADD.get(u,[]),key=lambda x:int(x.split(".")[1])) for u in MODS}
    allk=[t for u in MODS for t in KEEP[u]]; full=list(kit.TOPICS); left=[t for t in full if t["id"] not in allk]; kit.TOPICS[:]=[t for t in full if t["id"] in allk]
    body="";QS={}
    for u in MODS:
        theme(u); title,lead,safe,hit,tot=O[u]; n=len(KEEP[u]); hit=COVER[u]
        op_=kit.opener(u,title,lead,KEEP[u],hit,tot).split('<div class="sub big">Then these</div>')[0]+"</section>"
        op_=once(op_,f"Study these {n} first",f"The {n} topics, most asked first"); body+=f'<div class="unit{u}">{op_}'
        for s in sec(raw[u])[1:]:
            s=re.sub(r"</div>\s*$","",s) if s.rstrip().endswith("</section></div>") else s
            g=re.match(r'<section class="topic[^"]*" id="t(\d)-(\d+)"',s)
            if g:
                t=f"{g[1]}.{g[2]}"
                if t not in KEEP[u]: continue
                s=fix(t,s); k=[0]; QS[t]=[]
                def tag(m_):
                    k[0]+=1; i=f"q{t.replace('.','-')}-{k[0]}"; ti,qn=m_[4],m_[5]; a=re.match(r"asked in (\d+) papers? · (.*)",qn)
                    if a: QS[t].append((i,ti,int(a[1]),a[2],bool(m_[3])))
                    return f'<div class="q{m_[1] or ""}" id="{i}"><div class="qh"><h3>{m_[3] or ""}{ti}</h3><span class="qn">{qn}</span>'
                s=re.sub(r'<div class="q( nq)?"><div class="qh"><h3>((<span class="nt">Numerical</span>)?(.*?))</h3><span class="qn">(.*?)</span>',tag,s,flags=re.S); body+=s
            elif 'class="topic prep"' in s: body+=s
            elif "formulas and numbers" in s: body+=droprows(s,DROP[u])
        body+="</div>"
    nt,nq=len(allk),sum(map(len,QS.values())); theme(0)
    cov='<section class="cover cv"><div class="c1">CS54 &ensp;Data Communication and Networking</div><h1 class="h1s">Study These First</h1><div class="c2">'+f'The {nt} topics and {nq} questions that matter most, from all 5 units. Same answers, diagrams and solved numericals as the full book.</div><div class="c3">'+"".join(f'<div style="border-color:{COL[u]}"><b style="color:{COL[u]}">Unit {u}</b>{UN[u]}, {len(KEEP[u])} topics</div>' for u in UN)+"</div></section>"
    st=('<section class="front"><h2 class="ft">Start here</h2>'+p(f"This is the short version of <b>DCN from Zero</b>. It has {nt} topics instead of 66. Topic numbers are the same in both books, but page numbers are not.")
      +sub("Why these topics")+p("The paper has <b>5 units of 20 marks</b>. Each unit gives two full questions, and you answer one. Knowing only the topics in this book would have let you write one complete 20-mark question this often in past end-sem papers:")
      +tbl([f"Unit {u}" for u in UN],[[f"<b>{COVER[u]} of {O[u][4]}</b>" if u==1 else f"{COVER[u]} of {O[u][4]}" for u in UN]],"tight c",[20]*5)
      +p("Topic <b>3.9 (Dijkstra)</b> is added to the Unit 3 list, because it is the most asked topic of that unit: 13 of 24 papers.")
      +sub("What the labels mean")+'<table class="plain"><tbody><tr><td style="width:150px"><span class="lv l1">MUST DO</span></td><td>asked in 10 or more of the 24 papers</td></tr><tr><td><span class="lv l2">IMPORTANT</span></td><td>asked in 6 to 9 papers</td></tr><tr><td><span class="lv l3">GOOD TO KNOW</span></td><td>asked in 3 to 5 papers</td></tr></tbody></table>'
      +p("The small squares under each title: one square per paper, <b>filled = asked</b>, darkest = CSE papers.")
      +sub("How to study it")+ol("Read <b>The idea</b> first.","Study <b>Write this in the exam</b>, then draw the diagram once without looking.","For numericals, cover the working, solve it, then compare.","Finish each unit with its last page: formulas and a 2-minute self-test.")
      +sub("Not in this book")+p("When you have time, read these in the full book. The number in brackets is how many papers asked it: "+", ".join(f'<b>{t["id"]}</b> {t["title"].split(":")[0]} ({t["n"]})' for t in sorted(left,key=lambda t:-t["n"]))+".","small")
      +p("The counts come from a compiled list of 24 papers, August 2022 to October 2026. The original papers were not checked again.","small")+"</section>")
    c='<section class="front toc"><h2 class="ft">All the questions</h2>'+p("Tick each one when you can answer it without looking.")
    TT={t["id"]:t for t in kit.TOPICS}
    for u in UN:
        c+=f'<table class="plain tight ct qi" style="--a:{COL[u]}"><colgroup><col style="width:24px"><col style="width:16px"><col><col style="width:62px"><col style="width:78px"><col style="width:46px"></colgroup><thead><tr><th colspan="3"><a href="#unit{u}">Unit {u} &ensp;{UN[u]}</a></th><th class="mk">Marks</th><th class="pp">Asked in</th><th class="r">Page</th></tr></thead><tbody>'
        for t in KEEP[u]:
            a=t.replace(".","-"); c+=f'<tr class="tp"><td colspan="2" class="no2">{t}</td><td><a href="#t{a}"><b>{TT[t]["title"]}</b></a></td><td class="mk"></td><td class="pp"><b>{TT[t]["n"]} papers</b></td><td class="r">[[p:t{a}]]</td></tr>'
            c+="".join(f'<tr><td class="bx">☐</td><td colspan="2"><a href="#{i}">{ti}</a>{" <i>numerical</i>" if nu else ""}</td><td class="mk">{mk.replace(" marks","")}</td><td class="pp">{n} paper{"s" if n>1 else ""}</td><td class="r">[[p:{i}]]</td></tr>' for i,ti,n,mk,nu in QS[t])
        c+="</tbody></table>"
    print("topics",nt,"questions",nq,{u:len(KEEP[u]) for u in KEEP})
    return cov+st+c+"</section>"+body
