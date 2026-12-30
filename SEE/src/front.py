from kit import *
import kit
UN={1:"Networks and the application layer",2:"Transport layer",3:"Network layer",4:"Data-link layer",5:"LAN, Wi-Fi and the physical layer"}
COL={1:"#1D4F91",2:"#5B3A9E",3:"#0B6B5F",4:"#A0480B",5:"#A3195B"}
def html():
    theme(0); T=list(kit.TOPICS)
    cov='<section class="cover cv"><div class="c1">CS54 &ensp;Data Communication and Networking</div><h1>DCN from Zero</h1><div class="c2">All 5 units for the semester end exam. Every repeated question, answered in simple words, with every numerical solved.</div><div class="c3">'+"".join(f'<div style="border-color:{COL[u]}"><b style="color:{COL[u]}">Unit {u}</b>{UN[u]}</div>' for u in UN)+"</div></section>"
    s=('<section class="front"><h2 class="ft">Start here</h2>'+p("You do not need to know anything before opening this book. Each topic starts from zero, then gives the answer to write in the exam. The numericals sit right after the theory they belong to.")
      +sub("The paper")+p("100 marks. <b>Five units, 20 marks each.</b> Every unit gives you two full questions, and you answer <b>one</b>. Each question usually has three parts of 6 to 8 marks. So no unit can be skipped, but you do have a choice inside each unit.")
      +sub("What the labels mean")+f'<table class="plain"><tbody><tr><td style="width:150px"><span class="lv l1">MUST DO</span></td><td>asked in 10 or more of the 24 papers</td></tr><tr><td><span class="lv l2">IMPORTANT</span></td><td>asked in 6 to 9 papers</td></tr><tr><td><span class="lv l3">GOOD TO KNOW</span></td><td>asked in 3 to 5 papers</td></tr><tr><td><span class="lv l4">QUICK READ</span></td><td>asked in 1 or 2 papers</td></tr></tbody></table>'
      +p("The row of small squares under each title is one square per paper. <b>Filled = asked.</b> The darkest ones are CSE papers. Beside every question you also see how many times it came and for how many marks.")
      +sub("How to study it")+ol("Go unit by unit, 1 to 5. The first page of each unit lists which topics to do <b>first</b>.","Read <b>The idea</b>. Do not write yet, only understand it.","Study <b>Write this in the exam</b>. Draw the diagram once on rough paper without looking.","For numericals, cover the working, solve it yourself, then compare.","Finish a unit with its last page: the formulas and a 2-minute self-test.")
      +sub("If time is short")+p("Do only the “Study these first” list of every unit. In past end-sem papers those topics alone would have let you write a complete 20-mark question this often:")
      +tbl(["Unit 1","Unit 2","Unit 3","Unit 4","Unit 5"],[["<b>19 of 23</b>","13 of 13","14 of 16","16 of 17","15 of 16"]],"tight c",[20]*5)
      +p("The counts come from a compiled list of 24 papers, from August 2022 to October 2026. The original papers were not checked again. Where a paper seems to have a printing mistake, the answer says so.","small")+"</section>")
    c='<section class="front toc"><h2 class="ft">Contents</h2>'
    for u in UN:
        c+=f'<table class="plain tight ct" style="--a:{COL[u]}"><thead><tr><th colspan="4"><a href="#unit{u}">Unit {u} &ensp;{UN[u]}</a></th><th class="r">[[p:unit{u}]]</th></tr></thead><tbody>'
        c+="".join(f'<tr><td class="bx">☐</td><td class="no2">{t["id"]}</td><td><a href="#t{t["id"].replace(".","-")}">{t["title"]}</a></td><td class="pp">{t["n"]} paper{"s" if t["n"]>1 else ""}</td><td class="r">[[p:t{t["id"].replace(".","-")}]]</td></tr>' for t in T if t["id"].startswith(f"{u}."))+"</tbody></table>"
    return cov+s+c+"</section>"
