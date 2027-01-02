import sys,os,math,random;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit'))
from sbs import *
# Log: new-format baseline (28-35 s). Hook shape: object + impossible claim, one line. CTA: none (next Short gets one).
# Source angle: Poe's own 1836 text against the 1857 insider account.
L=[("This “robot” kept beating people at chess.","This robot kept beating people at chess."),
("It was built around 1770.","It was built around seventeen seventy."),
("The showman opened its doors. Just gears.",None),
("Edgar Allan Poe smelled a trick.",None),
("A pure machine, he wrote, would always win.",None),
("This one sometimes lost.",None),
("Bad logic. Real chess computers lose too.",None),
("But he was right. There was a man.",None),
("Poe thought he played from inside the dummy. Nope.",None),
("In 1857, the owner's son explained it.","In eighteen fifty seven, the owner's son explained it."),
("The player sat in the cabinet, on a sliding seat.",None),
("When one side was shown, he slid to the other.",None),
("Then he worked the arm from below. By candlelight.",None)]
IV,RD='#F3E4C4','#C8473B'
def board(c,x,y,w,t=0):   # edge-on board slab, top at y
    rrect(c,x,y,w,24,5,'#F3E4C4',6);[(c.rectangle(x+4+i*(w-8)/8,y+4,(w-8)/8,16),c.set_source_rgb(*rgb('#8E3B2E')),c.fill()) for i in range(0,8,2)]
def showman(c,x,y,s,f=1,**k): person(c,x,y,s,f,coat='#5B3A78',legs='#E9E2D2',hat='tricorne',trim='#F3D27A',**k)
def hall(c,a='#7C2F3E',b='#8F3B4B',fl='#C99A5E',y=1290):
    c.set_source_rgb(*rgb(a));c.paint();[(c.rectangle(i*120,0,60,y),c.set_source_rgb(*rgb(b)),c.fill()) for i in range(9)];c.rectangle(-10,y,W+20,H);fs(c,fl)

def A(c,t,q):   # frame one: the wooden hand is already over the board; then pull out to the room
    b=q.S[1];hall(c);k=ease((t-b)/.5) if t>b else 0;z=1.22-.3*k
    for m in(-1,1): poly(c,[(540+m*560,-10),(540+m*(330+60*k),-10),(540+m*(440+30*k),620),(540+m*560,1290)],'#C9983F',8)
    c.save();c.translate(540,1010-20*k);c.scale(z,z);c.translate(-540,-900)
    hit=q.when('beating')+.1;u=min(1,max(0,(t-.05)/max(.3,hit-.1)));dn=t>=hit;hx=300-120*ease(u);hy=-120+ (0 if not dn else 62)-math.sin(u*math.pi)*40*(0 if dn else 1)
    c.save();c.translate(0,0 if not(dn and t<hit+.14) else 7)
    chessdummy(c,500,900,1,(hx-60,hy),t,look=math.sin(t*2.2) if not dn else .9,hold='rook')
    board(c,330,886,520);[chessman(c,x,888,.72,kd,cl) for x,kd,cl in((370,'pawn',IV),(440,'bishop',IV),(570,'pawn',RD))]
    kr=0 if not dn else min(1.45,(t-hit)*7);chessman(c,770,888,.8,'king',RD,kr)
    chesscab(c,230,930,620,290,0,0,t);c.restore()
    if t>=hit and t<hit+.5:
        for i in range(7): an=-math.pi*(.1+.8*i/6);r=90+150*ease((t-hit)/.4);line(c,[(690+r*math.cos(an),850+r*math.sin(an)),(690+(r+40)*math.cos(an),850+(r+40)*math.sin(an))],9,YEL)
    c.restore()
    if k>0:
        for x,f,co in((40+75*k,1,'#3E6E9A'),(1040-75*k,-1,'#4E8060')): person(c,x,1390,1.15*k+.001,f,coat=co,legs='#E9E2D2',hat='tricorne',mouth='open',arm=(60,-330),arm2=(-60,-300))
    headline(c,'CHECKMATE' if t<b and dn else('YOUR MOVE' if t<b else 'AROUND 1770'),(t-hit if dn else t+.4) if t<b else t-b,y=300,size=220,fill=WHITE if t>=b or not dn else YEL)
def B(c,t,q):   # the inspection: doors swing one after another, showman with a candle
    a=q.S[2];j=q.when('just',a);hall(c,'#2F4A5A','#36566A','#8A6A48')
    l=ease((t-a-.1)/.45);r=ease((t-a-.75)/.45)
    def ins(c): ell(c,720,1170,120,34,RD,6);[line(c,[(560+i*130,790),(560+i*130,830)],8,'#D9A93F') for i in range(3)]
    chessdummy(c,500,800,.72,(150,-22),t,look=-.8);chesscab(c,140,830,800,440,l,r,t*(1 if t>=a+.4 else 0),ins)
    showman(c,945,1420,1.28,-1,mouth='smile',arm=(150,-330+math.sin(t*5)*12),blink=t%1.3<.1);candleflame(c,945-192,985+math.sin(t*5)*15,1.0,t)
    headline(c,'LOOK INSIDE' if t<j else 'NOBODY HERE',t-(a if t<j else j),y=300,size=210,fill=WHITE if t<j else YEL)
def P(c,t,q):   # Poe's study at night; his own sentence on the page
    a=q.S[3];b=q.S[4];c.set_source_rgb(*rgb('#1F2440'));c.paint()
    rrect(c,90,500,300,420,10,'#3F4F86',12);line(c,[(240,500),(240,920)],9);line(c,[(90,710),(390,710)],9);ell(c,305,600,44,44,'#F4EBC8',0)
    for i in range(3):
        c.rectangle(640,560+i*150,420,18);fs(c,'#6E4628',6)
        for k in range(8): h=80+((i*5+k*7)%5)*10;c.rectangle(652+k*49,560+i*150-h,40,h);fs(c,('#8E3B2E','#4E8060','#C9983F','#5B3A78')[(i+k)%4],5)
    if t<b:
        lean=ease((t-a)/.4);person(c,500-40*lean,1500,1.85,1,coat='#22252F',legs='#22252F',hat='short',hair='#1B1718',mouth='flat',must=True,trim='#5A5866',arm=(110,-330),arm2=(-70,-170));X,Y=500-40*lean,1500-368*1.85
        ell(c,X-75,Y-10,34,64,'#1B1718',0);line(c,[(X+5,Y-58),(X+38,Y-44)],9);line(c,[(X+60,Y-58),(X+92,Y-44)][::-1],9);ell(c,X+74,Y-11,40,40,None,9)
        poly(c,[(X-32,Y+105),(X+30,Y+132),(X-32,Y+160)],'#F6F1E6',5);poly(c,[(X+92,Y+105),(X+30,Y+132),(X+92,Y+160)],'#F6F1E6',5)
        c.rectangle(-10,1230,W+20,900);fs(c,'#5A3820',9);candleflame(c,880,1230,1.5,t);headline(c,'E. A. POE, 1836',t-a,y=300,size=190,fill=WHITE)
    else:
        u=t-b;c.save();c.translate(540,880);c.rotate(-.035);z=.75+.25*ease(u/.3);c.scale(z,z);rrect(c,-430,-360,860,720,10,'#F4E9CF',10)
        text(c,'SOUTHERN LITERARY MESSENGER, APRIL 1836',0,-300,34,'#6B5A44',0,font='Inter',bold=True,maxw=780);line(c,[(-380,-262),(380,-262)],5)
        w=q.when('always',b)
        if t>=w-.1: c.rectangle(-330,72,660*ease((t-w+.1)/.35),124);c.set_source_rgb(*rgb('#FFD95A'));c.fill()
        for i,(s,z2) in enumerate((('“WERE THE MACHINE',92),('A PURE MACHINE...',92),('IT WOULD',112),('ALWAYS WIN.”',124))): text(c,s,0,-185+i*(106 if i<3 else 106.5),z2,'#2A211B',0,maxw=780)
        line(c,[(-380,250),(380,250)],4);text(c,'his own words, shortened',0,300,34,'#6B5A44',0,font='Inter',bold=True);c.restore();headline(c,'HIS ARGUMENT',u,y=300,size=200,fill=WHITE)
def D(c,t,q):   # the dummy tips its own king
    a=q.S[5];k=q.when('lost',a);burst(c,540,820,'#3A6F8A','#427C99',t);kr=ease((t-k)/.35) if t>k else 0
    chessdummy(c,470,1020,1.1,(240,-60+30*kr),t,look=.9);board(c,120,1040,840);rrect(c,60,1062,960,260,10,'#9A5B33',9)
    chessman(c,690,1040,1.25,'king',IV,-1.45*kr);[chessman(c,x,1040,1.05,kd,RD) for x,kd in((810,'rook'),(900,'bishop'))];chessman(c,180,1040,1.05,'pawn',IV)
    headline(c,'IT LOST?' if t>=k else 'BUT...',t-(k if t>=k else a),y=300,size=250)
def crt(c,x,y,s,f,t,lose):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-60,-40,120,50,8,'#B9B4A4',7);rrect(c,-190,-340,380,310,26,'#DAD5C4',9);rrect(c,-152,-306,304,226,18,'#123A2E' if not lose else '#1B2A5A',8);G='#7CF0A0' if not lose else '#A9C4FF'
    for m in(-1,1):
        if lose: line(c,[(m*56-20,-238),(m*56+20,-198)],13,G);line(c,[(m*56+20,-238),(m*56-20,-198)],13,G)
        else: line(c,[(m*56-22,-206),(m*56,-234),(m*56+22,-206)],13,G)
    c.new_path();(c.arc(0,-100,42,math.pi*1.2,math.pi*1.8) if lose else c.arc(0,-168,46,.3,math.pi-.3));c.set_source_rgb(*rgb(G));c.set_line_width(13);c.stroke();ell(c,150,-56,8,8,RED if lose else '#6BE08A',4);c.restore()
def E(c,t,q):   # two beige computers at a club table
    a=q.S[6];k=q.when('lose',a);sky(c,'#F2B84B','#F8DC9A');[line(c,[(0,y),(W,y)],3,'#E5A93C') for y in range(40,1100,70)];[line(c,[(x,0),(x,1100)],3,'#E5A93C') for x in range(20,1100,70)]
    u=t>=k;rrect(c,-20,1080,W+40,60,8,'#7A4A2A',9);c.rectangle(-10,1140,W+20,900);fs(c,'#4E6E8A',0);[rrect(c,x,1140,50,260,6,'#6E4628',8) for x in(110,920)]
    crt(c,235,1075+(8*math.sin(t*20) if u else 0),1.05,1,t,u);crt(c,845,1075-(abs(math.sin(t*9))*26 if u else 0),1.05,-1,t,False);board(c,400,1056,280);chessman(c,470,1056,1.35,'king',IV,-1.45*ease((t-k)/.3) if u else 0);chessman(c,620,1056,1.35,'king',RD)
    headline(c,'BAD LOGIC' if not u else 'GAME OVER',t-(k if u else a),y=300,size=230,fill=RED if not u else WHITE)
def F(c,t,q):   # Poe's theory drawn as a blueprint, then struck out
    a=q.S[7];b=q.S[8];n=q.when('nope',b);c.set_source_rgb(*rgb('#1F4E8C'));c.paint();c.set_source_rgba(1,1,1,.13)
    for i in range(28): c.rectangle(i*40,0,2,H);c.rectangle(0,i*70,W,2);c.fill()
    if t<b:
        m=q.when('man',a+.3);z=pop(t-m) if t>m else 0;chessdummy(c,540,900,1.05,(200,-30),t,look=math.sin(t*3));chesscab(c,140,930,800,330,0,0,t)
        if z>0: c.save();c.translate(540,790);c.scale(z,z);text(c,'?',0,0,520,YEL,46);c.restore()
        headline(c,'HE WAS RIGHT' if t<m else 'A MAN. WHERE?',t-(a if t<m else m),y=300,size=200)
    else:
        u=t-b;c.save();c.push_group();chessdummy(c,540,965,1.22,(185,-30),t,look=0);c.pop_group_to_source();c.paint_with_alpha(.5)
        c.restore();y=960+(1-ease(u/.5))*330;c.save();c.rectangle(0,0,W,978);c.clip();chessplayer(c,505,y-8,1.3,1,(66,-96),t=t,hand2=(40,-60));c.restore();chesscab(c,140,978,800,300,0,0,t)
        if t<n: line(c,[(150,640),(330,690)],9,WHITE);poly(c,[(345,694),(312,668),(308,706)],WHITE,0);text(c,'POE SAYS',160,590,70,WHITE,10)
        if t>=n:
            k=ease((t-n)/.18);[line(c,[(x0,540),(x0+(x1-x0)*k,540+620*k)],w,cl) for w,cl in((58,INK),(40,RED)) for x0,x1 in((230,850),(850,230))];headline(c,'NOPE',t-n,y=300,size=270,fill=RED)
        else: headline(c,'POE’S THEORY',u,y=300,size=200,fill=WHITE)
def G(c,t,q):   # the insider's article lands on a chess table
    a=q.S[9];e=a+.75;c.set_source_rgb(*rgb('#3C2A22'));c.paint()
    for i in range(6):
        for k in range(11): c.rectangle(i*180,k*180,180,180);c.set_source_rgb(*rgb('#D9B98A' if (i+k)%2 else '#8A4A32'));c.fill()
    d=ease((t-a)/.3);c.save();c.translate(540,860-(1-d)*500);c.rotate(.05-.2*(1-d));o=ease((t-e)/.4) if t>e else 0
    rrect(c,-290,-390,600,790,10,'#5A3820',0);rrect(c,-310,-400,600,790,10,'#EFD9A8',10);rrect(c,-280,-370,540,730,6,None,5)
    text(c,'THE CHESS',-10,-285,100,'#4A2C1A',0,maxw=480);text(c,'MONTHLY',-10,-185,100,'#4A2C1A',0,maxw=480);line(c,[(-230,-115),(210,-115)],6);text(c,'1857',-10,-50,110,RD,0)
    if o>0: c.save();c.translate(-10,185);c.scale(o,o);text(c,'THE SECRET,',0,-95,80,'#2A211B',0,maxw=460);text(c,'BY S. W. MITCHELL',0,-12,56,'#2A211B',0,maxw=460);chessman(c,-90,150,.72,'king',IV);chessman(c,0,150,.72,'pawn',RD);chessman(c,90,150,.72,'rook',IV);c.restore()
    c.restore()
    for x,y,kd,cl,s in((95,1290,'king',RD,1.3),(985,620,'rook',IV,1.3),(1000,1280,'pawn',RD,1.3)): chessman(c,x,y,s,kd,cl)
    headline(c,'1857: THE LEAK',t-a,y=300,size=200)
def ghost(c,x,y,s,f,t,al=.8,**k): c.push_group();chessplayer(c,x,y,s,f,t=t,**k);c.pop_group_to_source();c.paint_with_alpha(al)
def H_(c,t,q):   # the trick: x-ray doors, a seat on rails
    a=q.S[10];s=q.when('sliding',a)-.1;b=q.S[11];m=q.when('slid',b)-.15;c.set_source_rgb(*rgb('#2C2346'));c.paint();[(c.new_path(),c.arc(540,980,r,0,7),c.set_source_rgba(1,.8,.4,.05),c.fill()) for r in(300,450,620,800)]
    c.rectangle(-10,1290,W+20,900);fs(c,'#4A3A66',8);x0,y0,w,h=90,790,900,490;dh=h-96;LX,RX=250,690;yy=y0+dh-34;rail=lambda:(line(c,[(x0+30,yy+28),(x0+w-30,yy+28)],20),line(c,[(x0+30,yy+28),(x0+w-30,yy+28)],9,'#9AA0AC'))
    chessdummy(c,540,770,.7,(150,-20),t,look=math.sin(t*2))
    if t<b:
        px=RX if t<s else RX+(LX-RX)*(.5-.5*math.cos((t-s)*4.2));v=math.sin((t-s)*4.2) if t>s else 0
        chesscab(c,x0,y0,w,h,1,1,t,glow=1);c.save();c.rectangle(x0+10,y0+10,w-20,dh-4);c.clip();c.rectangle(x0,y0,w,h);c.set_source_rgb(*rgb('#6B4A2E'));c.fill();rail();chessplayer(c,px-30,yy,1.12,1,(96,-110),t=t,mouth='smile' if t>s else 'flat',hand2=(84,-60));c.restore()
        if t>s: y=1236;f=1 if v<0 else -1;[poly(c,[(540+f*(i*70-60),y-24),(540+f*(i*70-20),y),(540+f*(i*70-60),y+24)],YEL,6) for i in range(3)]
        headline(c,'IN THE CABINET' if t<s else 'SEAT ON RAILS',t-(a if t<s else s),y=300,size=200,fill=WHITE if t<s else YEL)
    else:
        k=ease((t-m)/.45) if t>m else 0;rr=ease((t-b)/.2)*(1-ease((t-m)/.25) if t>m else 1);ll=ease((t-m-.3)/.3) if t>m+.3 else 0;px=LX+(RX-LX)*k
        def ins(c): ell(c,690,y0+dh-30,120,30,RD,6);[line(c,[(470+i*170,y0+10),(470+i*170,y0+70)],8,'#D9A93F') for i in range(3)]
        chesscab(c,x0,y0,w,h,ll,rr,t,ins);ghost(c,px-30,yy,1.08,1,t,.82 if (k<.02 or k>.9) else .95,hand=(84,-90),hand2=(70,-40))
        bx=690 if k<.5 else 245;c.save();c.translate(bx,1332);text(c,'SHOWN',0,0,64,WHITE,10);poly(c,[(-26,-44),(0,-78),(26,-44)],WHITE,6);c.restore()
        headline(c,'NOTHING HERE...' if t<m else 'NOTHING HERE!',t-(b if t<m else m),y=300,size=200,fill=WHITE)
def I(c,t,q):   # payoff: one cutaway, lever from candle to wooden hand
    a=q.S[12];k=q.when('by candle',a)-.05;hall(c,'#22304A','#283A58','#6E4E3A',1300);x0,y0,w,h=110,850,860,440;dh=h-96;yy=y0+dh-30
    u=(t-a)*2.6;dx=math.sin(u)*52;up=max(0,math.cos(u))*52
    chessdummy(c,500,830,.8,(230+dx*1.2,-85-up),t,look=.8,hold='pawn');board(c,330,806,560);[chessman(c,x,808,.72,kd,cl) for x,kd,cl in((380,'king',IV),(450,'pawn',IV),(800,'king',RD),(860,'rook',RD))]
    c.rectangle(x0,y0,w,h);fs(c,'#3A2418',9);c.rectangle(x0+14,y0+12,w-28,dh);g=C.RadialGradient(790,1080,30,790,1080,620);z=1 if t>=k else .25;g.add_color_stop_rgb(0,.35+.6*z,.25+.45*z,.16+.14*z);g.add_color_stop_rgb(1,.28,.18,.13);c.set_source(g);c.fill()
    for gx,gy,r,n,m in((195,950,44,9,1),(205,1060,52,10,-1),(190,1160,38,8,1.3)): gear(c,gx,gy,r,n,t*.0+m,'#A8823A',5)
    line(c,[(x0+30,yy+26),(x0+w-30,yy+26)],18);line(c,[(x0+30,yy+26),(x0+w-30,yy+26)],8,'#9AA0AC')
    hx,hy=560+dx*.8,1000-up*.6;line(c,[(hx,hy),(640+dx*.5,880),(648,740)],20);line(c,[(hx,hy),(640+dx*.5,880),(648,740)],9,YEL);ell(c,640+dx*.5,880,14,14,YEL,5)
    chessplayer(c,400,yy,1.05,1,((hx-400)/1.05,(hy-yy)/1.05),t=t,hand2=(110,-60),mouth='smile' if t>=k else 'flat')
    rrect(c,620,1120,120,16,4,IV,5);line(c,[(640,1136),(640,yy+10)],10);line(c,[(720,1136),(720,yy+10)],10);[chessman(c,x,1120,.4,kd,cl) for x,kd,cl in((642,'king',IV),(680,'pawn',IV),(716,'king',RD))]
    if t>=k: candleflame(c,835,yy+8,1.35,t)
    else: rrect(c,820,yy-64,30,72,6,'#FFF6DF',5)
    c.rectangle(x0,y0+dh+10,w,h-dh-10);fs(c,'#9A5B33',8);rrect(c,x0-26,y0-26,w+52,34,10,'#B5713F',8)
    headline(c,'THE “ROBOT”' if t<k else '1 GUY, 1 CANDLE',t-(a if t<k else k),y=300,size=210,fill=WHITE if t<k else YEL)
st=Story('chess',L,[(0,A),(2,B),(3,P),(5,D),(6,E),(7,F),(9,G),(10,H_),(12,I)],'Poe, 1836 · Mitchell, Chess Monthly, 1857 · Smithsonian',3,pops=(1,4,8,11))
if __name__=='__main__': st.run(sys.argv)
