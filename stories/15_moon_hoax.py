import sys,os,math,random;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit'))
from sbs import *
L=[("In 1835, a newspaper reported beavers on the moon.","In eighteen thirty five, a newspaper reported beavers on the moon."),
("They walked upright and carried their babies in their arms.",None),
("The New York Sun ran it as serious science.",None),
("Its source? A real astronomer, John Herschel.","Its source? A real astronomer, John Hershel."),
("He'd also spotted blue goats, it said. One horn each.",None),
("Day four: people. Four feet tall. Bat wings.",None),
("Then, conveniently, the telescope set the observatory on fire.",None),
("Other papers reprinted it. Plenty of readers believed it.",None),
("The real Herschel, in South Africa, had no idea.","The real Hershel, in South Africa, had no idea."),
("A Sun writer, Richard Adams Locke, made it all up.",None),
("Satire, he said later.",None),
("The paper never retracted it.",None),
("Herschel's wife, Margaret, wrote:","Hershel's wife, Margaret, wrote:"),
("It is only a great pity that it is not true.",None),
("The beavers could not be reached for comment.",None)]
NA,NB='#1B1B45','#5B4F95'
def hersch(c,x,y,s,f=1,**k): person(c,x,y,s,f,coat='#7A3B4E',legs='#3D3A4C',hat='short',hair='#8A7F78',trim='#E9D9B0',**k)
def vign(c,x,y,r):   # eyepiece mask
    c.save();c.rectangle(-10,-10,W+20,H+20);c.new_sub_path();c.arc(x,y,max(r,1),0,2*math.pi);c.close_path();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.set_source_rgb(.05,.05,.09);c.fill();c.restore()
    for q,col,w in((26,'#17171C',66),(26,'#B98A35',48),(14,'#F0D27A',9)): c.new_path();c.arc(x,y,r+q,0,7);c.set_source_rgb(*rgb(col));c.set_line_width(w);c.stroke()
def moonball(c,x,y,r):
    ell(c,x,y,r,r,'#E9E4D0',max(4,r*.05))
    for a,b,q in((-.4,-.3,.22),(.3,-.45,.14),(.35,.2,.26),(-.25,.4,.16),(-.6,.15,.1)): ell(c,x+a*r,y+b*r,q*r,q*r,'#CFC8AE',max(2,r*.03))

def A(c,t,q):   # through the eyepiece: a beaver notices us
    m=q.when('beavers');k=.8+.2*ease(t/.6);r=250+215*k;w=q.when('moon')
    sky(c,NA,NB);stars(c,t);planet(c,800,560,62);moonland(c,1010,t)
    x=300+min(1,t/max(m-.1,.3))*240
    beaver(c,x,1190,1.32,1,walk=t*13 if t<m else None,arm=(120,-300+math.sin(t*14)*30) if t>=m else None,mouth='open' if t>=m else 'smile',blink=m<t<m+.12)
    vign(c,540,830,r)
    if t<m: headline(c,'1835',t+.2,y=230,size=230,fill=WHITE)
    else: headline(c,'MOON BEAVERS',t-m,y=230,size=190)
def B(c,t,q):   # village stroll
    a=q.S[1];b=q.when('babies',a)-.35;sky(c,NA,NB);stars(c,t);planet(c,200,520,105);dx=(t-a)*70;moonland(c,980,t,dx=dx)
    moonhut(c,1060-dx,1080,1.05,t);moonhut(c,560-dx,1040,.7,t+1);moonhut(c,1560-dx,1050,.8,t+2)
    u=t-a;beaver(c,380,1300,1.35,1,walk=t*10,baby=True,blink=t%1.7<.1);beaver(c,770+math.sin(t)*10,1330,1.05,1,walk=t*10+1.4,fur='#7E4E2B',mouth='open',arm=(110,-190),look=-3);beaver(c,140-60*(1-ease(u)),1335,.55,1,walk=t*16,fur='#B97B49')
    headline(c,'TWO FEET. NO TAIL.' if t<b else 'BABY ON BOARD',t-(a if t<b else b),y=310,size=175)
def P(c,t,q):   # press room: pages fly off the press
    a=q.S[2];s=q.when('serious',a);c.set_source_rgb(*rgb('#C98F4E'));c.paint()
    for i in range(12): c.rectangle(i*100-20,0,8,1180);c.set_source_rgb(*rgb('#B87F42'));c.fill()
    ground(c,'#6E4628',1180)
    for i in range(9):
        f=((t-a)*.55+i/9)%1;x=240+f*1000;y=690-math.sin(f*2.6)*270+f*330;gazette(c,x,y,150,190,'THE SUN','MOON!',f*5+i,.9)
    j=math.sin(t*12)*14;rrect(c,40,700,70,520,8,'#4A3A34',8);rrect(c,360,700,70,520,8,'#4A3A34',8);rrect(c,20,660,430,70,10,'#5C4840',8);line(c,[(235,730),(235,840+j)],40);line(c,[(235,730),(235,840+j)],26,'#9AA0AC');rrect(c,120,840+j,230,60,8,'#3A2D28',8);rrect(c,60,960,350,60,8,'#8A5A33',8);line(c,[(235,770),(430,740+j*3)],22);line(c,[(235,770),(430,740+j*3)],10,'#C9983F')
    z=pop(t-a-.1);art=lambda c:(moonball(c,0,10,95),beaver(c,160,110,.5,-1),beaver(c,-160,110,.5,1))
    gazette(c,640,850,600,760,'THE SUN','GREAT ASTRONOMICAL DISCOVERIES',.03,z,art)
    if t>=s:
        z=pop(t-s);c.save();c.translate(700,1130);c.rotate(-.12);c.scale(max(z,.01),max(z,.01));rrect(c,-270,-62,540,124,14,'#2F6B57',9);text(c,'SERIOUS SCIENCE',0,0,84,WHITE,12,maxw=490);c.restore()
    headline(c,'NEW YORK, AUGUST',t-a,y=300,size=175,fill=WHITE)
def D(c,t,q):   # gilt portrait on a dark wall, plaque
    a=q.S[3];n=q.when('john',a);c.set_source_rgb(*rgb('#214C50'));c.paint()
    for i in range(14):
        for k in range(8): text(c,'*',60+k*140+(i%2)*70,120+i*110,60,'#2A5B5F',0)
    k=ease((t-a)/.4);c.save();c.translate(540,0);c.rotate(math.sin((t-a)*5)*.03*math.exp(-(t-a)*1.5));line(c,[(-150,500),(0,430),(150,500)],7);c.translate(0,-60*(1-k))
    rrect(c,-330,490,660,680,16,'#D9A93C',12);rrect(c,-280,540,560,580,8,'#1B1B45',9);c.save();c.rectangle(-276,544,552,572);c.clip()
    c.translate(-540,0);stars(c,t,50);moonball(c,720,650,58);hersch(c,520,1560,1.75,1,mouth='flat',blink=t%1.6<.1,arm=(110,-300));c.restore();c.restore()
    line(c,[(700,1040),(790,900)],40);line(c,[(700,1040),(790,900)],26,'#C9983F')
    if t>=n: z=pop(t-n);c.save();c.translate(540,1220);c.scale(z,z);rrect(c,-300,-62,600,124,12,YEL,9);text(c,'JOHN HERSCHEL',0,0,96,'#17171C',0,maxw=540);c.restore()
    headline(c,'REAL ASTRONOMER',t-a,y=310,size=175)
def G(c,t,q):   # telescope sweeps up, beam opens onto goats
    a=q.S[4];b=q.when('blue',a)
    if t<b:
        sky(c,'#10183A','#33508A');stars(c,t);moonball(c,890,560,100);ground(c,'#3B4A3A',1200);u=t-a
        bigscope(c,430,1290,1.25,-.1-.65*ease(u/.9));hersch(c,130,1340,.62,1,arm=(90,-330),mouth='open');line(c,[(800,800),(800,1210)],5,WHITE) if 0 else None
        headline(c,'24-FOOT LENS',u-.35,y=300,size=200,fill=WHITE)
    else:
        sky(c,NA,'#8C5F9E');stars(c,t);planet(c,860,540,80);moonland(c,960,t,'#C9BCDD','#ABA0CB')
        for i,(x,y,s,f) in enumerate(((250,1030,.62,1),(860,1050,.7,-1),(420,1300,1.25,1),(860,1320,.85,-1))):
            z=ease((t-b+.1-i*.12)/.35);h=abs(math.sin(t*6+i*1.3))*(70 if i!=2 else 34);moongoat(c,x,y-h+(1-z)*900,s,f,t+i)
        headline(c,'ONE HORN. VERY BLUE.',t-b,y=300,size=165,fill='#A9BFE4')
def F(c,t,q):   # the bat people drop in
    a=q.S[5];p=q.when('people',a);f=q.when('four feet',a);b=q.when('bat',a)-.1
    sky(c,'#2A1B4F','#C9688A');stars(c,t,50,800);moonland(c,1020,t,'#D3B3C4','#B795AE')
    if t<p: calpage(c,540,820,470,'AUGUST','28',pop(t-a),-.05,sub='1835: PART FOUR')
    else:
        for i,(x,y) in enumerate(((190,790),(890,790),(540,815))):
            if t>=b: z=ease((t-b-i*.1)/.4);batfolk(c,x+math.sin(t*2+i)*24,y-(1-z)*600+math.sin(t*4+i)*14,.66,1 if x<540 else -1,t,True,i=i)
        z=ease((t-p)/.35)
        batfolk(c,330,1290+(1-z)*700,1.3,1,t,arm=(100+math.sin(t*9)*16,-250),arm2=(-95,-120));batfolk(c,730,1290+(1-z)*700,1.3,-1,t,arm=(100,-230+math.sin(t*8+1)*30),i=2)
        if f<=t<b:
            line(c,[(530,1290),(530,860)],9,WHITE);[line(c,[(505,1290-i*107),(555,1290-i*107)],8,WHITE) for i in range(5)];text(c,'4 FT',530,800,88,WHITE,scale=pop(t-f))
        headline(c,'PEOPLE?!' if t<b else 'BAT PEOPLE',t-(p if t<b else b),y=310,size=225)
def O(c,t,q):   # sunbeam through the lens
    a=q.S[6];b=q.when('observatory',a);g=t>=b;sky(c,'#F2A65A' if not g else '#D9663F','#FBE3B0');cx,cy=880,520
    for i in range(12): v=i*math.pi/6+t*.4;line(c,[(cx+110*math.cos(v),cy+110*math.sin(v)),(cx+150*math.cos(v),cy+150*math.sin(v))],14,YEL)
    ell(c,cx,cy,90,90,YEL,8);ground(c,'#7FA35C',1200)
    c.rectangle(70,900,430,320);fs(c,'#E9DFC8',9);c.new_path();c.arc(285,900,215,math.pi,2*math.pi);c.close_path();fs(c,'#8FA3B8',9);poly(c,[(285,900),(300,684),(410,720),(480,810)],'#2A2A4A',7);rrect(c,230,1050,110,170,10,'#6E4628',8)
    c.save();c.translate(330,850);c.rotate(-.55);rrect(c,-60,-34,330,68,10,'#C9983F',8);rrect(c,255,-48,34,96,8,'#E9C04A',7);c.restore()
    k=ease((t-a-.3)/.5)
    if k>0: c.new_path();c.move_to(cx-60,cy+50);c.line_to(cx-20,cy+100);c.line_to(590,715);c.line_to(560,660);c.close_path();c.set_source_rgba(1,.95,.5,.75*k);c.fill();line(c,[(330,850),(150,1010)],16,'#FFF0A0')
    if g:
        flames(c,170,1210,1.15*pop(t-b),t);flames(c,400,1215,.95*pop(t-b-.15),t+1);flames(c,285,890,.9*pop(t-b-.25),t+2)
        for i in range(6): f=(t*.5+i/6)%1;ell(c,220+f*170+i*10,660-f*330,24+f*50,20+f*44,'#5A5560',5)
    for i in range(3): hop=abs(math.sin(t*9+i))*26*g;person(c,640+i*150,1330-hop,.8,-1,coat=('#3E6E9A','#7A3B4E','#4E8060')[i],hat=('tophat','short','cap')[i],hatcol='#2A2A33',mouth='open' if g else 'smile',arm=(80,-440) if g else (70,-200),arm2=(-90,-430) if g else None)
    headline(c,'HOW CONVENIENT' if not g else 'WHOOPS',t-(a if not g else b),y=300,size=190 if not g else 260,fill=WHITE if not g else RED)
def R(c,t,q):   # row of readers, papers lower to show their faces
    a=q.S[7];p=q.when('plenty',a);c.set_source_rgb(*rgb('#3F7F8C'));c.paint();
    for i in range(3): townhouse(c,40+i*500,1140,1.02,'',col=('#B9A07E','#A87A6A','#8D9A7C')[i],door='#34507A')
    ground(c,'#9E958C',1140);c.rectangle(-10,1390,W+20,600);fs(c,'#7B7670',5)
    for i in range(4):
        x=150+i*260;d=ease((t-p-i*.08)/.3)*190 if t>=p else 0;b=math.sin(t*5+i)*5
        person(c,x,1370+(i%2)*20,1.05,1 if i%2 else -1,coat=('#B5495B','#3E6E9A','#4E8060','#7A4A8C')[i],dress=(None,'#8B6BB0',None,'#5B7FA8')[i],hat=('tophat','wig','cap','wig')[i],hair=('#5B3A21','#3A2A20')[i==3],hatcol='#2A2A33',mouth='open',arm=(100,-330+d*.9),arm2=(-100,-330+d*.9),must=i==2)
        gazette(c,x,965+(i%2)*20+d+b,238,290,('HERALD','GAZETTE','JOURNAL','TIMES')[i] and 'NEWS',('MOON!','BATS!','GOATS!','BEAVERS!')[i],(i-1.5)*.03,art=lambda c:moonball(c,0,5,40))
    if t>=p:
        for i in range(4): text(c,'!',150+i*260+90,770+math.sin(t*9+i)*10,110,YEL,scale=pop(t-p-i*.08))
    headline(c,'COPY. PASTE.' if t<p else 'SOLD.',t-(a if t<p else p),y=310,size=215)
def S(c,t,q):   # Cape: calm afternoon under a flat-topped mountain
    a=q.S[8];h=q.when('no idea',a);sky(c,'#58A9DE','#F7E7C4');cloud(c,560,590,1.5);cloud(c,360,610,1.1);cloud(c,760,612,1.1)
    poly(c,[(-40,1080),(170,690),(250,650),(820,645),(900,700),(1120,1080)],'#7D8FA0',9);[line(c,[(270+i*110,670),(235+i*118,840+(i%2)*60)],7,'#66788A') for i in range(6)];poly(c,[(-40,1090),(60,860),(210,1090)],'#8FA08C',8)
    ground(c,'#A9BE6B',1080)
    for x,y in((60,1130),(1010,1120),(940,1200)): 
        for v in(-.9,-.5,0,.5,.9): line(c,[(x,y),(x+70*math.sin(v),y-80*math.cos(v))],16);line(c,[(x,y),(x+70*math.sin(v),y-80*math.cos(v))],7,'#5F9A57')
    bigscope(c,760,1330,.85,-.95);hersch(c,330,1340,1.15,1,mouth='smile',arm=(95,-250),blink=t%1.4<.1)
    c.save();c.translate(330+112,1340-300);rrect(c,-30,-30,62,46,12,WHITE,6);c.new_path();c.arc(38,-8,14,-1.4,1.4);c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
    for i in range(2): f=(t*.7+i*.5)%1;line(c,[(-8+i*16,-42-f*40),(0+i*16,-58-f*40)],6,WHITE)
    c.restore()
    if t>=h:
        z=pop(t-h);ell(c,430,790,16*z,14*z,WHITE,6);ell(c,470,745,26*z,22*z,WHITE,6);c.save();c.translate(590,640);c.scale(max(z,.01),max(z,.01));rrect(c,-190,-80,380,160,70,WHITE,9);text(c,'NICE DAY.',0,0,95,'#17171C',0,maxw=310);c.restore()
    headline(c,'SOUTH AFRICA' if t<h else 'NO IDEA',t-(a if t<h else h),y=330,size=205)
def K(c,t,q):   # Locke by candlelight, ideas hanging over the desk
    a=q.S[9];n=q.when('richard',a);m=q.when('made',a);s=q.S[10];c.set_source_rgb(*rgb('#2B2233'));c.paint()
    g=C.RadialGradient(860,930,30,700,900,760);g.add_color_stop_rgba(0,1,.8,.4,.75);g.add_color_stop_rgba(1,1,.6,.2,0);c.set_source(g);c.paint()
    person(c,420,1450,1.45,1,coat='#3F6B52',hat='short',hair='#4A2F1E',mouth='smile',arm=(140,-300+math.sin(t*18)*8),blink=t%1.5<.1)
    c.rectangle(-10,1120,W+20,800);fs(c,'#7A4A2A',9);c.rectangle(-10,1120,W+20,36);fs(c,'#96602F',7)
    poly(c,[(470,1112),(760,1112),(720,1070),(510,1070)],'#F8F1DD',7);x,y=623,1012+math.sin(t*18)*11;line(c,[(x,y+60),(x+70,y-110)],8);poly(c,[(x+20,y+20),(x+40,y-120),(x+110,y-210),(x+100,y-80)],WHITE,6)
    rrect(c,850,980,50,140,8,'#F4EBD6',7);ell(c,875,1122,80,18,'#C9983F',7);flames(c,875,975,.28,t)
    for i in range(3):
        z=pop(t-m-i*.14) if t<s else 1
        if z>0:
            c.save();c.translate(675+(i-1)*245,720-(i==1)*60+math.sin(t*3+i)*8);c.scale(z,z);ell(c,0,0,118,108,'#4A4080',8)
            [lambda:beaver(c,0,85,.52,1),lambda:batfolk(c,0,80,.5,1,t),lambda:moongoat(c,-14,92,.48,1,t)][i]();c.restore()
    if t>=s: headline(c,'"SATIRE"',t-s,y=330,size=240,fill=WHITE)
    elif t>=n: headline(c,'RICHARD ADAMS LOCKE',t-n,y=330,size=165)
    else: headline(c,'WHO DID IT?',t-a,y=330,size=210)
def N(c,t,q):   # empty corrections box, tumbleweed cricket
    a=q.S[11];c.set_source_rgb(*rgb('#F1E7CC'));c.paint();u=t-a
    for k in(0,2):
        for j in range(30): line(c,[(50+k*350,470+j*42),(50+k*350+(230 if j%6 else 150),470+j*42)],12,'#D3C7A6')
    line(c,[(330,430),(330,1390)],6,'#B7AC92');line(c,[(752,430),(752,1390)],6,'#B7AC92')
    rrect(c,255,480,570,740,6,'#FBF6E6',10);text(c,'CORRECTIONS',540,560,105,'#17171C',0,maxw=500);line(c,[(300,625),(780,625)],7)
    for i in range(5): v=i*math.pi/8;line(c,[(818,636),(818-190*math.cos(v),636+190*math.sin(v))],4,'#A9A08A')
    for r in(60,110,160): c.new_path();[c.line_to(818-r*math.cos(i*math.pi/8),636+r*math.sin(i*math.pi/8)) for i in range(5)];c.set_source_rgb(*rgb('#A9A08A'));c.set_line_width(4);c.stroke()
    y=860+math.sin(t*3)*22;line(c,[(690,700),(690,y)],4,'#8A8270');ell(c,690,y+22,26,24,'#3A3442',5);ell(c,682,y+18,5,5,WHITE,0);ell(c,698,y+18,5,5,WHITE,0)
    for i in range(4): v=.5+i*.25;[line(c,[(690+m*20,y+22),(690+m*52,y+4+i*14)],5) for m in(-1,1)]
    text(c,'(EMPTY)',500,1080,110,'#B7AC92',0,scale=pop(u-.35),maxw=380);headline(c,'NOPE',u-.1,y=300,size=230,fill=RED)
def M(c,t,q):   # Margaret's letter fills with her words
    a=q.S[12];b=q.S[13];g=q.when('pity',b);n=q.when('not true',b)
    c.set_source_rgb(*rgb('#8C5A6A'));c.paint();
    for i in range(10): c.rectangle(i*120,0,56,1180);c.set_source_rgb(*rgb('#955F71'));c.fill()
    if t<b:
        c.rectangle(610,520,360,430);fs(c,'#8FCBEB',11);c.save();c.rectangle(610,520,360,430);c.clip();poly(c,[(590,900),(690,720),(900,715),(1000,900)],'#7D8FA0',7);c.rectangle(600,890,400,80);fs(c,'#A9BE6B',6);c.restore();line(c,[(790,520),(790,950)],9,WHITE);line(c,[(610,735),(970,735)],9,WHITE)
        person(c,400,1420,1.5,1,dress='#3E7C86',hat='wig',hair='#6B4326',mouth='smile',arm=(135,-262+math.sin(t*16)*7),blink=t%1.3<.1);c.rectangle(-10,1130,W+20,800);fs(c,'#6E4628',9);poly(c,[(470,1122),(780,1122),(740,1080),(510,1080)],'#F8F1DD',7);x,y=602,1040+math.sin(t*16)*9;line(c,[(x,y+48),(x+60,y-90)],7);poly(c,[(x+16,y+20),(x+34,y-100),(x+92,y-180),(x+84,y-60)],WHITE,6);headline(c,'MARGARET HERSCHEL',t-a,y=330,size=170,fill=WHITE)
    else:
        k=ease((t-b)/.3);c.save();c.translate(540,850+(1-k)*500);c.rotate(-.025);rrect(c,-410,-420,820,820,8,'#F8F1DD',10)
        text(c,'"IT IS ONLY',0,-280,125,'#17171C',0,scale=pop(t-b));text(c,'A GREAT PITY',0,-105,160,'#8E2A22',0,scale=pop(t-g+.25),maxw=720);text(c,'THAT IT IS',0,70,125,'#17171C',0,scale=pop(t-n+.3));text(c,'NOT TRUE."',0,250,180,'#17171C',0,scale=pop(t-n),maxw=720);c.restore();headline(c,'1836',t-b,y=310,size=190)
def Z(c,t,q):   # reporters at the hut; door shuts
    a=q.S[14];k=q.when('reached',a);sky(c,NA,NB);stars(c,t);planet(c,850,560,120);moonland(c,1000,t);moonhut(c,540,1290,2.0,t,smoke=False)
    sh=ease((t-k)/.2)
    if sh<1: c.save();c.rectangle(432,1020,216,270);c.clip();beaver(c,530,1290,.78,1,look=2);c.restore()
    if sh>0:
        c.save();c.new_path();c.move_to(432,1290);c.line_to(432,1130);c.arc(540,1130,108,math.pi,2*math.pi);c.line_to(648,1290);c.close_path();c.clip_preserve();c.set_source_rgb(*rgb('#6E4628'));c.rectangle(432,1000,216*sh,300);c.fill();c.restore()
        if sh>=1:
            c.new_path();c.move_to(432,1290);c.line_to(432,1130);c.arc(540,1130,108,math.pi,2*math.pi);c.line_to(648,1290);c.close_path();fs(c,'#6E4628',10);ell(c,620,1180,10,10,YEL,5);j=math.sin((t-k)*14)*.12*math.exp(-(t-k)*2.5);c.save();c.translate(540,1075);c.rotate(j);line(c,[(-70,25),(0,-25),(70,25)],6);rrect(c,-120,20,240,120,10,'#F8F1DD',8);text(c,'NO',0,52,54,'#17171C',0);text(c,'COMMENT',0,106,54,RED,0,maxw=210);c.restore()
    headline(c,'NO COMMENT' if t>=k else 'ANYONE HOME?',t-(k if t>=k else a),y=310,size=205)
st=Story('moon',L,[(0,A),(1,B),(2,P),(3,D),(4,G),(5,F),(6,O),(7,R),(8,S),(9,K),(11,N),(12,M),(14,Z)],'The Sun, 1835 · Clements Library · Linda Hall Library',8,pops=(10,13))
if __name__=='__main__': st.run(sys.argv)
