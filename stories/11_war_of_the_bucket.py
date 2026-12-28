import sys,os,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit'))
from sbs import *
L=[("Two Italian cities went to war over a stolen bucket.",None),
("At least, that's the legend.",None),
("In 1325, Bologna marched on Modena with a huge army.","In thirteen twenty five, Bologna marched on Modena with a huge army."),
("Around 30,000 men, against 7,000 or fewer.","Around thirty thousand men, against seven thousand or fewer."),
("Bologna should have crushed them.",None),
("Bologna lost.",None),
("And Modena took home a trophy. A wooden bucket.",None),
("So the bucket came after the battle. Not before.",None),
("The real cause? Modena had captured a castle.",None),
("But 300 years later, a poet turned it into a comedy.","But three hundred years later, a poet turned it into a comedy."),
("And the bucket became the star.",None),
("Modena still has it on display.",None),
("Bologna never got it back.",None)]
BO='#B83A3A';MO='#E0B52E'
def man(c,x,y,s,f,col,**k): person(c,x,y,s,f,coat=col,legs='#5B5560',hat='helmet',hatcol='#A9B0BD',trim='#E8E3D5',**k)
def hills(c): 
    for x,r,k in((160,330,'#8FBF6A'),(820,430,'#7FB35E')): ell(c,x,1270,r,260,k)
def A(c,t,q):
    sky(c,'#6DB4EA','#D8F0FA');cloud(c,250+t*8,560,.9);hills(c);castle(c,190,1185,.62,'#D9B9A0',BO);castle(c,890,1185,.62,'#D9D0B0',MO);ground(c,'#79B85E')
    k=math.sin(t*7)*14;man(c,330+k,1215,1,1,BO,arm=(120,-240),mouth='open');man(c,750+k,1215,1,-1,MO,arm=(120,-240),mouth='open');bucket(c,540+k,1060,.95,k*.006)
    if t<q.S[1]: headline(c,'BUCKET WAR',t-.12,y=360,size=200)
    else: headline(c,'...OR SO THEY SAY',t-q.S[1],y=360,size=170,fill=RED)
def B(c,t,q):
    sky(c,'#F6B27A','#FCE3B4');hills(c);ground(c,'#8DA653');u=t-q.S[2];m=t>=q.S[3]
    for r in range(3):
        for i in range(6):
            x=-60+i*112-r*30+min(u*32,130);man(c,x,1040+r*88,.62+.06*r,1,BO,walk=t*7+i+r,mouth='flat',must=(i+r)%2==0)
    for i in range(3): man(c,1040-i*110,1130+(i%2)*70,.7,-1,MO,mouth='sad',blink=(t+i)%2.4<.12)
    if not m: headline(c,'1325',u,y=360,size=240)
    elif t<q.S[4]:
        text(c,'30,000',300,400,190,BO,scale=pop(t-q.S[3]));text(c,'VS',560,560,90,WHITE,scale=pop(t-q.S[3]-.5));text(c,'7,000',820,400,150,YEL,scale=pop(t-q.when('against',q.S[3])))
    else: headline(c,'EASY WIN?',t-q.S[4],y=380,size=200)
def Cc(c,t,q):
    burst(c,540,800,'#9E2F35','#AF3B40',t);z=pop(t-q.S[5],.4)
    c.save();c.translate(540,760);c.rotate(-.07);c.scale(max(z,.01),max(z,.01));rrect(c,-430,-190,860,380,26,WHITE,10);text(c,'BOLOGNA: LOST',0,0,190,RED,0,maxw=780);c.restore();man(c,300,1330,.72,-1,BO,mouth='sad',walk=t*12);man(c,130,1330,.72,-1,BO,mouth='open',walk=t*12+2)
def D(c,t,q):
    burst(c,540,800,'#E8A93A','#F2B94C',t);u=t-q.S[6];b=abs(math.sin(t*6))*22
    man(c,250,1225,1,1,MO,arm=(100,-430),arm2=(-90,-420),bob=b,mouth='open');man(c,830,1225,1,-1,MO,arm=(100,-430),arm2=(-90,-420),bob=abs(math.sin(t*6+1))*22,mouth='open')
    rrect(c,390,1010,300,215,12,'#F3EDE0');text(c,'1ST',540,1120,120,'#17171C',0)
    w=q.when('wooden',q.S[6]);z=pop(t-w,.4)
    if z>0: bucket(c,540,1010,1.45*z)
    headline(c,'THE TROPHY',u,y=360,size=200,fill=WHITE)
def E(c,t,q):
    sky(c,'#4B3A6B','#7A5F92');headline(c,'THE REAL ORDER',t-q.S[7],y=340,size=165)
    for i,(n,k) in enumerate((('1. BATTLE',BO),('2. BUCKET',YEL))):
        z=pop(t-q.S[7]-.3-i*.8);c.save();c.translate(540,640+i*350);c.scale(max(z,.001),max(z,.001));rrect(c,-400,-145,800,290,26,WHITE);text(c,n,-110,0,130,k,maxw=510);c.restore()
        if z>0:
            if i==0:
                for g in(1,-1): c.save();c.translate(800,640);c.rotate(g*.75);c.scale(z,z);line(c,[(0,-105),(0,60)],20);line(c,[(0,-105),(0,60)],9,'#C9D0DC');line(c,[(-34,55),(34,55)],14);line(c,[(0,60),(0,98)],14,'#6E4628');c.restore()
            else: bucket(c,800,1072,.85*z)
def F(c,t,q):
    sky(c,'#5AA0CC','#BFE3F0');mountain(c,180,1180,560,430,'#86A3B8');ell(c,560,1270,520,220,'#7FB35E');u=t-q.S[8];cap=q.when('captured',q.S[8])
    castle(c,560,1080,1.15,'#C9C2B4',BO if t<cap+.3 else YEL);ground(c,'#6FA857',1190);man(c,170,1260,.9,1,MO,arm=(100,-340),mouth='smile' if t>cap else 'flat')
    headline(c,'THE REAL CAUSE' if t<cap else 'THIS CASTLE',u if t<cap else t-cap,y=330,size=165,fill=YEL if t<cap else RED)
def G(c,t,q):
    sky(c,'#2C2340','#2C2340');star=t>=q.S[10]
    g=C.RadialGradient(540,900,60,540,900,560);g.add_color_stop_rgba(0,1,.92,.6,.85);g.add_color_stop_rgba(1,1,.92,.6,0);c.set_source(g);c.paint()
    ground(c,'#8A5A33',1180)
    for sd in(0,1):
        for i in range(3): x=(-20+i*70) if sd==0 else (W-50-i*70);rrect(c,x-20,180,90,1010,30,'#B5303A' if i%2 else '#C93C46')
    for i in range(9): c.new_path();c.arc(60+i*120,190,66,0,math.pi);c.close_path();fs(c,'#C93C46' if i%2 else '#B5303A')
    if not star:
        person(c,430,1240,1.1,1,coat='#3E4A6E',legs='#4A4452',hat='cap',hatcol='#7A2F4A',must=True,arm=(120,-270+math.sin(t*14)*8));rrect(c,570,860,260,330,10,'#F8ECD0')
        for i in range(6): line(c,[(605,915+i*42),(605+190*ease((t-q.S[9])*1.1-i*.35),915+i*42)],7,'#8A6A4A')
        headline(c,'THE COMEDY',t-q.S[9],y=430,size=170)
    else:
        b=abs(math.sin(t*7))*40;bucket(c,540,1190-b,1.75)
        for dx in(-34,34): ell(c,540+dx,1050-b,22,26,WHITE,5);ell(c,545+dx,1054-b,8,8,INK,0)
        c.new_path();c.arc(540,1092-b,30,.2,math.pi-.2);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();headline(c,'A STAR',t-q.S[10],y=430,size=220)
def Hh(c,t,q):
    sky(c,'#D8CDB8','#EFE7D6');c.rectangle(-10,1090,1100,100);fs(c,'#B9A88C');ground(c,'#7D5E48');rrect(c,340,1000,400,215,10,'#6E4628');rrect(c,370,600,340,400,12,'#CBE6EE');bucket(c,540,985,1.25);line(c,[(405,640),(405,800)],12,'#FFFFFF')
    text(c,'MODENA',540,1110,84,YEL,16);last=t>=q.S[12]
    man(c,900,1255,.95,-1,BO,mouth='sad' if last else 'flat',arm=(110,-290) if last else None);man(c,180,1255,.95,1,MO,mouth='smile',blink=t%2.2<.12)
    if last: headline(c,'NOT RETURNED',t-q.S[12],y=370,size=175,fill=RED)
    else: headline(c,'STILL THERE',t-q.S[11],y=370,size=190)
st=Story('bucket',L,[(0,A),(2,B),(5,Cc),(6,D),(7,E),(8,F),(9,G),(11,Hh)],'TheCollector · HistoryNet · Historic Mysteries',7,pops=(1,3,4,10,12))
if __name__=='__main__': st.run(sys.argv)
