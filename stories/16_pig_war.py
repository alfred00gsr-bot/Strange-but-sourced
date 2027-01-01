import sys,os,math,random;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit'))
from sbs import *
L=[("In 1859, America and Britain almost went to war over a pig.","In eighteen fifty nine, America and Britain almost went to war over a pig."),
("Both claimed San_Juan_Island.","Both claimed San Juan Island."),
("A British company's pig raided an American's potatoes.",None),
("Lyman Cutlar shot it.","Lyman Cutler shot it."),
("The company demanded a hundred dollars.",None),
("Cutlar said lightning was more likely.","Cutler said lightning was more likely."),
("By late August: 461 American soldiers. Five British warships.","By late August: four hundred sixty one American soldiers. Five British warships."),
("The British admiral refused to fight over a squabble about a pig.",None),
("So both sides camped there. For twelve years.",None),
("They visited each other for Christmas. And the Fourth of July.",None),
("In 1872, Germany's Kaiser ruled for America.","In eighteen seventy two, Germany's Kaiser ruled for America."),
("The Americans came to raise their flag.",None),
("The British had cut down the pole.",None),
("Total casualties: one pig.",None)]
GR,GR2='#86B75B','#6FA04A'
def cut(c,x,y,s,f=1,**k): person(c,x,y,s,f,coat='#B4573A',legs='#4B5A78',hat='short',hair='#7A4A22',trim='#F3E4BE',**k)
def strawhat(c,x,y,s,f=1): c.save();c.translate(x,y);c.scale(f*s,s);ell(c,0,-412,104,20,'#E3BE6A',6);rrect(c,-48,-470,96,60,18,'#E3BE6A',6);line(c,[(-46,-420),(46,-420)],10,'#8E2A22');c.restore()
def griffin(c,x,y,s,f=1,**k): person(c,x,y,s,f,coat='#3B5B4C',legs='#3A3542',hat='tophat',hatcol='#2A2A33',must=True,**k)
def card(c,s,x,y,w,h,z,col=WHITE,ink='#17171C',rot=0,size=100):
    if z>0: c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);rrect(c,-w/2,-h/2,w,h,14,col,9);text(c,s,0,0,size,ink,0,maxw=w*.88);c.restore()

def A(c,t,q):   # stand-off in perspective: every gun in two armies aims at one chewing pig
    g=q.when('over');sky(c,'#F29E5B','#FBE0A6');c.rectangle(-10,930,W+20,1100);fs(c,GR);z=ease((t-g)/.35) if t>g else 0
    c.save();c.translate(540,1180);k=1+.28*z;c.scale(k,k);c.translate(-540,-1180)
    pole(c,120,1000,440,210,'us',t);pole(c,760,1000,440,210,'uk',t)
    for i in range(3): soldier(c,80+i*105,1050+i*26,.62,1,'us',arm=(100,-260),mouth='flat');soldier(c,1000-i*105,1050+i*26,.62,-1,'uk',arm=(100,-260),mouth='flat')
    for i in range(2): cannon(c,150+i*55,1180+i*130,.85+i*.15,1);cannon(c,930-i*55,1180+i*130,.85+i*.15,-1)
    pig(c,530,1290,.98,1,t,potato=True,blink=t%1.3<.12,look=math.sin(t*3)*3);c.restore()
    headline(c,'1859' if t<g else 'OVER A PIG',(t+.25) if t<g else t-g,y=300,size=270 if t<g else 230,fill=WHITE if t<g else YEL)
def B(c,t,q):   # the map: two channels, one vague treaty
    a=q.S[1];u=t-a;c.set_source_rgb(*rgb('#8CC3D0'));c.paint()
    for i in range(20): r=random.Random(i);x,y=r.uniform(0,W),r.uniform(420,1380);c.new_path();c.arc(x,y,22,math.pi*1.1,math.pi*1.9);c.set_source_rgb(*rgb('#A9D6DF'));c.set_line_width(7);c.stroke()
    poly(c,[(-20,420),(90,520),(140,690),(260,860),(250,1010),(330,1160),(260,1330),(-20,1420)],'#D9C48E',9);poly(c,[(1100,420),(980,480),(930,640),(960,800),(880,960),(920,1120),(860,1300),(1100,1420)],'#D9C48E',9)
    c.save();c.translate(560,900);c.scale(1+.05*math.sin(t*6),1+.05*math.sin(t*6));poly(c,[(-90,-150),(-20,-190),(60,-130),(50,-40),(110,40),(120,150),(20,170),(-50,90),(-110,20)],'#A9C97A',9);c.restore()
    c.set_dash([34,24],-t*50);k=ease((u-.1)/.5)
    for pts,col in((((360,470),(385,760),(400,960),(470,1180),(560,1370)),'#C8373B'),(((790,470),(740,720),(775,920),(745,1150),(640,1370)),'#2C3F7A')):
        line(c,pts,13,col)
    c.set_dash([])
    text(c,'VANCOUVER I.',150,1230,40,'#5E4A22',0,rot=-1.45);text(c,'MAINLAND',1000,1130,48,'#5E4A22',0,rot=-1.5)
    if u>.35: pole(c,500,880,250*pop(u-.3),170,'us',t)
    if u>.6: pole(c,610,960,250*pop(u-.55),170,'uk',t)
    headline(c,'WHOSE ISLAND?',u,y=300,size=200)
def D(c,t,q):   # dawn raid on the patch, then the shot behind smoke
    a=q.S[2];p=q.when('potatoes',a);s=q.S[3];b=q.when('shot',s);sky(c,'#F7B27A','#FCE9C2');ell(c,820,720,90,90,'#FFE08A',0);poly(c,[(-20,900),(200,760),(420,880),(700,770),(1100,900)],'#6F9A78',7);c.rectangle(-10,880,W+20,1100);fs(c,GR)
    c.rectangle(60,690,290,230);fs(c,'#9A6B3C',8);[line(c,[(62,690+i*46),(348,690+i*46)],5) for i in range(1,5)];poly(c,[(30,700),(205,570),(380,700)],'#6E4628',8);c.rectangle(165,770,90,150);fs(c,'#2B1D16' if t>=s else '#5A3820',7)
    poly(c,[(-20,1040),(1100,1040),(1100,1960),(-20,1960)],'#8A5A38',7)
    for r in range(2):
        for i in range(5): spudplant(c,90+i*225+r*80,1120+r*170-(0),.8+r*.2,t+i) if not(r==1 and 1<=i<=3) else None
    if t<b:
        x=800 if t>p else 1330-ease((t-a)/max(.3,p-a))*530
        pig(c,x,1340,1.35,-1,t,walk=t*15 if t<p else None,dig=.45+.12*math.sin(t*16) if t>=p else .1,mouth='open' if t>=p else 'smile')
        if t>=p:
            for i in range(6): f=((t-p)*1.3+i/6)%1;spud(c,600-f*330+i*30,1230-math.sin(f*math.pi)*(330+i*25),1,t*7+i)
    if t>=s: z=ease((t-s)/.25);cut(c,215,1230,1.0*(.5+.5*z),1,mouth='open',arm=(118,-285),arm2=(70,-250));strawhat(c,215,1230,1.0*(.5+.5*z));x0=215+95;line(c,[(x0-40,965),(x0+150,938)],20);line(c,[(x0-40,965),(x0+20,956)],12,'#7A4A2A')
    if t>=b:
        v=t-b
        for i in range(11): r=ease(v/.3);an=i*2*math.pi/11;ell(c,790+math.cos(an)*150*r,1220+math.sin(an)*105*r-v*40,95*r+12,82*r+10,'#F3EEE6',6)
        ell(c,790,1215-v*40,150*ease(v/.3),120*ease(v/.3),'#F3EEE6',0)
        for i in range(5): spud(c,790+(i-2)*130*ease(v/.5),1130-math.sin(min(1,v/.9)*math.pi)*240+ease(v/.9)*150,1.1,t*5+i)
        text(c,'BANG!',790,1215-v*40,150,RED,scale=pop(v))
    if t<s: headline(c,'BREAKFAST' if t>=p else 'UH OH',t-(p if t>=p else a),y=300,size=230)
    else: headline(c,'LYMAN CUTLAR',t-s,y=300,size=200,fill=WHITE)
def G(c,t,q):   # the bill, then the sky answers
    a=q.S[4];h=q.when('hundred',a);b=q.S[5];l=q.when('lightning',b);st=t>=b;fl=st and(t-l)%.9<.12 and t>=l
    sky(c,'#9FD0E0' if not st else('#C9CCEE' if fl else '#353A5E'),'#F1E9CC' if not st else '#6F6C94');c.rectangle(-10,1090,W+20,900);fs(c,GR if not st else '#55784A')
    if st:
        for i in range(4): x=130+i*270+math.sin(t+i)*14;[ell(c,x+d,500+e,w,w*.72,'#5A5876',0) for d,e,w in((-80,10,90),(0,-30,120),(90,10,92))]
    for i in range(-1,8): rrect(c,i*150+20,1010,26,200,6,'#A87A4E',6)
    for y in(1050,1120): rrect(c,-20,y,W+40,24,6,'#B98A5A',6)
    griffin(c,255,1340,1.3,1,mouth='open' if not st else 'flat',arm=(112,-300+math.sin(t*9)*10) if not st else None,blink=st and t%1<.1)
    cut(c,845,1340,1.3,-1,mouth='flat' if not st else 'open',arm=(88,-430) if st else None,arm2=(-60,-170));strawhat(c,845,1340,1.3,-1)
    if not st:
        k=ease((t-a)/.5);c.save();c.translate(560,600);rrect(c,-190,-120,380,90+430*k,8,'#F8F1DD',9);c.rectangle(-190,-120,380,90+430*k);c.clip();text(c,'INVOICE',0,-50,88,'#17171C',0);line(c,[(-150,5),(150,5)],6);text(c,'1 PIG, USED',0,70,62,'#5A5560',0);text(c,'$100',0,220,190,'#B3261E',0,scale=pop(t-h));c.restore()
    elif t>=l:
        y0=560;pts=[(500,y0),(585,y0),(545,770),(610,770),(500,1040),(530,840),(465,840)]
        if (t-l)%.9<.45: poly(c,pts,YEL,9)
    headline(c,'THE BILL' if not st else('"BETTER CHANCE' if t<l else 'FOR LIGHTNING"'),t-(a if not st else(b if t<l else l)),y=300,size=230 if not st else 190)
def F(c,t,q):   # the build-up: head-count ticks over, ships sail in one by one
    a=q.S[6];n=q.when('461',a);b=q.when('five',a);sky(c,'#6F8FC0','#F6D9B8')
    if t<b:
        cloud(c,240,560,1);cloud(c,850,640,.8);c.rectangle(-10,960,W+20,1000);fs(c,GR)
        pole(c,540,1000,470,270,'us',t)
        k=ease((t-n)/.8) if t>n else 0;N=int(461*k)
        for r in range(4):
            m=6+(3-r);s=.5+r*.13
            for i in range(m):
                if (r*7+i)/30<max(k,.12): soldier(c,(i+.5)*W/m,1060+r*92,s,1 if i<m/2 else -1,'us',bob=abs(math.sin(t*9+r))*10,mouth='flat',arm=(70,-180))
        headline(c,'%d SOLDIERS'%max(N,1) if t>=n else 'AUGUST 1859',t-(n if t>=n else a),y=300,size=190)
    else:
        u=t-b;waves(c,800,'#5B93B8',t,8,160,40)
        P=((210,860,.62,1),(560,845,.55,1),(890,870,.62,1),(330,1130,1.0,1),(800,1180,1.05,1))
        for i,(x,y,s,f) in enumerate(P):
            if i==3: waves(c,960,'#4480A8',t,12,190,-60)
            z=ease((u-i*.13)/.45)
            if z>0: warship(c,x-(1-z)*900,y,s,f,t+i,5+i%3)
        waves(c,1180,'#33698F',t,16,230,90);headline(c,'5 WARSHIPS',u,y=300,size=230,fill=WHITE)
def K(c,t,q):   # stern cabin: the admiral reads his orders and declines
    a=q.S[7];r=q.when('refused',a);b=q.when('squabble',a);c.set_source_rgb(*rgb('#6B3F2A'));c.paint();[line(c,[(0,y),(W,y)],5,'#58321F') for y in range(60,1500,110)]
    sw=math.sin(t*1.5)*12
    for i in range(3):
        x=95+i*310;rrect(c,x,520,270,360,26,'#A8D8E8',13);c.save();rrect(c,x,520,270,360,26,None,0);c.rectangle(x+6,526,258,348);c.clip();c.rectangle(x-10,760+sw,300,200);c.set_source_rgb(*rgb('#4480A8'));c.fill()
        if i==2: warship(c,x+140,790+sw,.33,1,t)
        c.restore();line(c,[(x+135,522),(x+135,878)],10,'#E9C04A');line(c,[(x+4,700),(x+266,700)],10,'#E9C04A')
    c.save();c.translate(540,420);c.rotate(math.sin(t*1.5)*.12);line(c,[(0,-20),(0,60)],6);rrect(c,-30,60,60,70,10,'#FFE08A',6);c.restore()
    person(c,540,1440,1.45,1,coat='#26345F',legs='#F0EBDD',hat='short',hair='#C9C6C2',mouth='flat' if t<r else 'open',arm=(98,-330) if t<r else(130,-250),arm2=(-60,-240) if t<r else(-130,-250),trim=YEL,blink=t%1.7<.1)
    c.save();c.translate(540,1440);c.scale(1.45,1.45);c.new_path();c.move_to(-98,-408);c.curve_to(-70,-500,70,-500,98,-408);c.curve_to(40,-430,-40,-430,-98,-408);c.close_path();fs(c,'#1B2340',6);line(c,[(-86,-418),(0,-434),(86,-418)],7,YEL);ell(c,28,-446,13,13,'#F6F1E6',4)
    for m in(-1,1): rrect(c,m*52-28,-322,56,18,8,YEL,5)
    c.restore();c.rectangle(-10,1210,W+20,900);fs(c,'#8A5A33',9);c.rectangle(-10,1210,W+20,34);fs(c,'#A86F3D',6)
    if t<r: c.save();c.translate(600,1040);c.rotate(-.06);rrect(c,-120,-85,240,170,6,'#F8F1DD',7);text(c,'ORDERS',0,-35,54,'#8E2A22',0);[line(c,[(-85,10+i*28),(85,10+i*28)],6,'#B7AC92') for i in range(3)];c.restore()
    else:
        v=ease((t-r)/.3)
        for m in(-1,1): c.save();c.translate(540+m*(60+130*v),1085);c.rotate(m*.35*v);poly(c,[(-62,-85),(62,-85),(62,85),(40 if m>0 else 62,85),(-62,85),(-62+18*(m>0),20),(-62,-30)],'#F8F1DD',7);[line(c,[(-36,-40+i*36),(36,-40+i*36)],6,'#B7AC92') for i in range(3)];c.restore()
    if t>=b: pig(c,210,1216,.72*pop(t-b),1,t,potato=True);headline(c,'"A SQUABBLE ABOUT A PIG"',t-b,y=290,size=170)
    else: headline(c,'THE ADMIRAL' if t<r else 'NO.',t-(a if t<r else r),y=290,size=200 if t<r else 300,fill=WHITE if t<r else RED)
def J(c,t,q):   # two camps, one island, seasons rolling by
    a=q.S[8];b=q.when('twelve',a)-.05;u=max(0,t-b);yr=min(1872,1860+int(u/.085)) if t>=b else 1860;day=(u*1.3)%1 if t>=b and yr<1872 else .35
    sky(c,'#5FB0E5' if .1<day<.75 else '#2B3566','#F3E6C2' if .1<day<.75 else '#8A78A8');an=math.pi*(1-day)*1.1;ell(c,540+480*math.cos(an),980-480*math.sin(an),62,62,'#FFE08A' if .1<day<.75 else '#E9E4D0',6)
    waves(c,1010,'#4480A8',t,8,150,50);c.new_path();c.move_to(-20,1420);c.curve_to(60,960,420,1030,540,1060);c.curve_to(700,1010,1020,960,1100,1420);c.close_path();fs(c,GR,9);c.rectangle(-10,1330,W+20,600);fs(c,GR2,0)
    for m,k in((0,'us'),(1,'uk')):
        z=pop(t-a-.1-m*.25)
        if z>0:
            X=lambda x:x if m==0 else W-x
            tent(c,X(120),1170,.9*z);tent(c,X(330),1150,.8*z);pole(c,X(225) if m==0 else X(225),1160,430*z,190,k,t+m)
            for i in range(2): soldier(c,X(130+i*210),1340,.78*z,1 if m==0 else -1,k,arm=(95,-400+math.sin(t*9+i)*26) if i==1 else None,mouth='smile')
    line(c,[(540,1075),(540,1380)],9,WHITE) if t<b else None
    if t>=b: c.save();c.translate(540,545);rrect(c,-190,-95,380,190,20,WHITE,10);text(c,str(yr),0,0,175,RED if yr==1872 else '#17171C',0);c.restore()
    headline(c,'TWO CAMPS' if t<b else '12 YEARS',t-(a if t<b else b),y=300,size=230)
def X_(c,t,q):   # one log hall, two holidays: candles, then fireworks outside
    a=q.S[9];b=q.when('fourth',a)-.25
    if t<b:
        c.set_source_rgb(*rgb('#8A5A38'));c.paint();[line(c,[(0,y),(W,y)],8,'#6E4628') for y in range(40,1400,92)]
        g=C.RadialGradient(540,850,60,540,850,760);g.add_color_stop_rgba(0,1,.85,.45,.55);g.add_color_stop_rgba(1,1,.6,.2,0);c.set_source(g);c.paint()
        for i in range(9): x=i*135;y=470+abs(math.sin(i*math.pi/2))*46;line(c,[(x-68,447+(i+1)%2*46),(x,y)],12,'#3F7D4E');ell(c,x,y+14,17,17,(RED,YEL)[i%2],5)
        tree(c,540,1210,1.75,'#2F7A55');poly(c,[(540+(44 if i%2==0 else 19)*math.sin(i*math.pi/5),600-(44 if i%2==0 else 19)*math.cos(i*math.pi/5)) for i in range(10)],YEL,6)
        for i,(x,y) in enumerate(((455,1085),(590,1100),(530,1010),(480,920),(600,930),(540,820),(510,740))): ell(c,x,y,15,15,(RED,YEL,'#8FCBEB')[i%3],5)
        c.rectangle(-10,1210,W+20,900);fs(c,'#6E4628',8);j=math.sin(t*9)
        soldier(c,255,1350,1.2,1,'us',bob=abs(j)*16,arm=(140,-330+j*14),mouth='open');soldier(c,825,1350,1.2,-1,'uk',bob=abs(j)*16,arm=(140,-330-j*14),mouth='open')
        for x,m in((425,1),(655,-1)): y=950-m*j*16-abs(j)*16;rrect(c,x-26,y-36,52,66,8,'#C9983F',7);ell(c,x,y-38,32,14,WHITE,5)
        headline(c,'MERRY CHRISTMAS',t-a,y=310,size=190,fill=WHITE)
    else:
        sky(c,'#141B40','#4A3F7A');stars(c,t,50,1000,5);u=t-b
        for i,(x,y,col) in enumerate(((220,620,RED),(800,560,'#8FCBEB'),(520,760,YEL),(900,830,WHITE),(150,880,'#8FCBEB'))):
            f=((u+.45)*.9-i*.16)
            if f>0:
                f=f%1.1
                for k in range(14): an=k*2*math.pi/14;r0,r1=150*ease(f)*.55,170*ease(f);line(c,[(x+r0*math.cos(an),y+r0*math.sin(an)+f*20),(x+r1*math.cos(an),y+r1*math.sin(an)+f*30)],max(2,11*(1.1-f)),col)
        c.rectangle(-10,1180,W+20,900);fs(c,'#2F4A3F',8);pole(c,540,1230,330,210,'us',t)
        for i in range(4): soldier(c,150+i*260,1370,1.0,1 if i%2 else -1,'uk' if i%2 else 'us',bob=abs(math.sin(t*8+i))*26,arm=(92,-455),arm2=(-92,-450),mouth='open')
        headline(c,'HAPPY... 4TH?',u,y=310,size=210,fill=WHITE)
def R(c,t,q):   # Berlin desk, seen over the map: the red line gets inked
    a=q.S[10];k=q.when('kaiser',a);r=q.when('ruled',a)-.1;c.set_source_rgb(*rgb('#2F4A3E'));c.paint();[line(c,[(i*130,0),(i*130,1200)],40,'#35544A') for i in range(9)]
    person(c,540,1260,1.5,1,coat='#33406E',hat='short',hair='#DAD7D2',mouth='flat',trim=YEL,arm=(60,-190),arm2=(-120,-190),blink=t%1.4<.1)
    c.save();c.translate(540,1260);c.scale(1.5,1.5);[ell(c,x,-345,20,34,'#E4E1DC',5) for x in(-46,58)];line(c,[(4,-352),(50,-352)],17);line(c,[(4,-352),(50,-352)],9,'#E4E1DC');c.new_path();c.arc(0,-400,66,math.pi,2*math.pi);c.close_path();fs(c,'#26262E',7);rrect(c,-74,-412,150,18,8,YEL,5);poly(c,[(-11,-464),(0,-524),(11,-464)],YEL,6);ell(c,20,-438,15,13,YEL,5)
    for m in(-1,1): rrect(c,m*54-30,-322,60,18,8,YEL,5)
    c.restore();c.rectangle(-10,1010,W+20,1000);fs(c,'#7A4A2A',9);rrect(c,110,1040,860,330,10,'#8CC3D0',10);c.save();c.rectangle(115,1045,850,320);c.clip()
    poly(c,[(100,1030),(330,1030),(300,1130),(380,1230),(330,1390),(100,1390)],'#D9C48E',7);poly(c,[(980,1030),(800,1030),(840,1150),(770,1260),(820,1390),(980,1390)],'#D9C48E',7);poly(c,[(540,1110),(600,1090),(640,1160),(690,1260),(620,1320),(550,1270),(520,1190)],'#A9C97A',7)
    z=ease((t-r)/.6) if t>r else 0;pts=[(430,1050),(440,1120),(460,1200),(470,1280),(540,1360)];n=max(1,int(z*40));p=lambda f:(lambda i,g:(pts[i][0]+(pts[i+1][0]-pts[i][0])*g,pts[i][1]+(pts[i+1][1]-pts[i][1])*g))(min(3,int(f*4)),f*4-min(3,int(f*4)))
    L_=[p(i/40) for i in range(n+1)];line(c,L_,15,'#C8373B') if z>0 else None;c.restore()
    if z>.3: pole(c,600,1210,190*pop((z-.3)*1.2),130,'us',t)
    x,y=L_[-1];line(c,[(x,y),(x-90,y-170)],20);line(c,[(x,y),(x-90,y-170)],9,'#F8F1DD')
    headline(c,'1872' if t<k else('THE KAISER' if t<r else 'USA WINS'),t-(a if t<k else(k if t<r else r)),y=300,size=230)
def P(c,t,q):   # slow tilt: eager men, a folded flag... and a stump
    a=q.S[11];b=q.S[12];k=q.when('cut',b)-.15;sky(c,'#8FC4DE','#F4E8CC');[cloud(c,x+math.sin(t*.6+x)*16,y,s) for x,y,s in((180,620,.9),(860,560,1.1))]
    waves(c,930,'#4480A8',t,8,160,40)
    f=max(0,t-b)*70;warship(c,790+f,960,.55,1,t,6)
    poly(c,[(-20,1000),(300,960),(700,985),(1100,950),(1100,1960),(-20,1960)],GR,9)
    # blockhouse on the shore
    c.rectangle(60,800,210,200);fs(c,'#E9E2D2',8);c.rectangle(36,690,258,120);fs(c,'#F5F0E4',8);poly(c,[(20,690),(165,600),(310,690)],'#8A5A33',8);[line(c,[(85+i*75,735),(85+i*75,770)],12) for i in range(3)]
    if t<b:
        w=(t-a)*120;[soldier(c,x+min(w,150),1350,1.1,1,'us',walk=t*12,mouth='smile',arm=(92,-245)) for x in(60,290)]
        c.save();c.translate(440+min(w,150)-4,1068);rrect(c,-76,-46,152,92,12,'#C8373B',7);[line(c,[(-70,-24+i*24),(70,-24+i*24)],9,WHITE) for i in range(3)];rrect(c,-76,-46,62,92,12,'#2C3F7A',7);c.restore()
        headline(c,'FLAG: READY',t-a,y=300,size=220,fill=WHITE)
    else:
        for x,fc in((215,1),(850,-1)): soldier(c,x,1350,1.1,fc,'us',mouth='smile' if t<k else 'sad',arm=(95,-245) if fc>0 else None,blink=t>k and t%.8<.1)
        c.save();c.translate(312,1068);rrect(c,-76,-46,152,92,12,'#C8373B',7);[line(c,[(-70,-24+i*24),(70,-24+i*24)],9,WHITE) for i in range(3)];rrect(c,-76,-46,62,92,12,'#2C3F7A',7);c.restore()
        ell(c,545,1342,100,26,'#6B452B',6);rrect(c,508,1240,74,100,8,'#E3D2A8',8);poly(c,[(508,1246),(524,1226),(540,1244),(556,1222),(582,1246),(545,1256)],'#F3E4BE',6)
        for i in range(5): poly(c,[(440+i*52,1372),(462+i*52,1364),(470+i*52,1378)],'#E3D2A8',4)
        if t>=k:
            for i in range(9): v=(i-4)*.33-math.pi/2;r0=150+10*math.sin(t*12);line(c,[(545+r0*math.cos(v),1240+r0*math.sin(v)),(545+(r0+52)*math.cos(v),1240+(r0+52)*math.sin(v))],11,YEL)
            headline(c,'TIMBER',t-k,y=300,size=280,fill=RED)
        else: headline(c,'WAIT...',t-b,y=300,size=230,fill=WHITE)
def Z(c,t,q):   # casualty board, and the pig is doing fine upstairs
    a=q.S[13];n=q.when('one',a);burst(c,540,800,'#8FCBEB','#A5D8F1',t)
    y=1060+math.sin(t*2.2)*14;[cloud(c,x,yy,s) for x,yy,s in((290,y+10,1.9),(560,y+30,2.3),(820,y+10,1.9))]
    f=math.sin(t*7)*.25
    for m,o in((-1,-60),(1,10)):
        c.save();c.translate(500+o,y-240);c.rotate(f-.25);c.new_path();c.move_to(0,30);c.curve_to(-60,-120,-170,-170,-230,-130);c.curve_to(-200,-90,-190,-70,-150,-50);c.curve_to(-150,-20,-120,0,-90,10);c.curve_to(-60,40,-20,50,0,30);c.close_path();fs(c,WHITE,8);c.restore()
    pig(c,520,y,1.5,1,t,potato=True,blink=t%1.5<.12)
    c.new_path();c.save();c.translate(700,y-425);c.scale(95,24);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*INK);c.set_line_width(26);c.stroke_preserve();c.set_source_rgb(*rgb(YEL));c.set_line_width(14);c.stroke()
    for i in range(3): spud(c,230+i*300,1290+math.sin(t*3+i)*10,1.25,i)
    headline(c,'CASUALTIES' if t<n else 'CASUALTIES: 1',t-a if t<n else .32,y=330,size=200)
st=Story('pigwar',L,[(0,A),(1,B),(2,D),(4,G),(6,F),(7,K),(8,J),(9,X_),(10,R),(11,P),(13,Z)],'National Park Service · HistoryLink · Smithsonian',7,pops=(3,5,12))
if __name__=='__main__': st.run(sys.argv)
