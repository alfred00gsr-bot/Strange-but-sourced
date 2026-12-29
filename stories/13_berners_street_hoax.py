import sys,os,math,random;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit'))
from sbs import *
L=[("Imagine sending half of London to someone else's house.",None),
("In November 1810, somebody did.","In November, eighteen ten, somebody did."),
("At 5 AM, a chimney sweep knocked on the door.","At five A M, a chimney sweep knocked on the door."),
("Mrs._Tottenham hadn't called one. Then more came.","Missus Totnum hadn't called one. Then more came."),
("Then coal wagons. Wedding cakes. Six men carrying an organ.",None),
("An undertaker, with a coffin made to measure.",None),
("Even the Lord Mayor came.",None),
("They'd all been sent letters. All fake.",None),
("By some counts, four thousand.",None),
("The street was jammed until after dark.",None),
("The prime suspect? A writer, Theodore Hook.",None),
("Legend says he bet a guinea he'd make her house famous.",None),
("He was never charged. Years later, he wrote a novel.",None),
("In it, a character says:",None),
("I am the man. I did it.","I am the man. I did it!"),
("If there was a bet, he won.",None)]
def zoom(c,k,x=540,y=950): c.translate(x,y);c.scale(k,k);c.translate(-x,-y)
def street(c,glass='#BFE0EA',opened=False,pave='#A9A29A'):
    townhouse(c,-10,1180,1.18,'',col='#B9A07E',door='#7A2F3A',glass=glass);townhouse(c,1090,1180,1.18,'',col='#A87A6A',door='#34507A',glass=glass)
    townhouse(c,540,1180,1.18,glass=glass,opened=opened);ground(c,pave,1180)
    c.rectangle(-10,1290,W+20,14);fs(c,'#D8D2C6',4);c.rectangle(-10,1304,W+20,700);fs(c,'#7B7670',0)
def mrs(c,x,y,s,f=1,**k):
    person(c,x,y,s,f,dress='#8B6BB0',hat='wig',hair='#D9D6D2',**k)
    c.save();c.translate(x,y);c.scale(f*s,s);c.new_path();c.arc(-8,-378,72,math.pi*.92,math.pi*1.8);c.close_path();fs(c,'#FFF9EE');c.restore()
def sweep(c,x,y,s,f=1,**k):
    c.save();c.translate(x,y);c.scale(f*s,s);line(c,[(84,-40),(96,-520)],16);line(c,[(84,-40),(96,-520)],7,'#8A5A33')
    for i in range(9): a=math.pi*(1+i/8);line(c,[(96,-520),(96+58*math.cos(a),-520+58*math.sin(a))],8)
    c.restore();person(c,x,y,s,f,coat='#3C3A44',legs='#2E2C34',hat='cap',hatcol='#26252C',trim='#6A6672',arm=(90,-240),**k)
def porter(c,x,y,s,f,i=0,**k): person(c,x,y,s,f,coat=('#B5495B','#3E6E9A','#8A6A3C','#4E8060')[i%4],hat=('cap','short','tophat','tricorne')[i%4],hatcol='#4A3428',must=i%3==0,**k)
def bang(c,s,x,y,t,size=130,fill=WHITE,rot=0): text(c,s,x,y,size,fill,scale=pop(t,.2),rot=rot+math.sin(t*30)*.02*max(0,1-t))

def A(c,t,q):   # close on the door, deliveries leaning in from every edge
    c.set_source_rgb(*rgb('#C9835F'));c.paint();c.set_source_rgba(0,0,0,.09)
    for r in range(40):
        for k in range(8): c.rectangle(-20+k*160+(r%2)*80,20+r*50,100,14);c.fill()
    sh=math.sin(t*60)*5*max(0,1-(t%.8)*3)
    c.save();c.translate(540+sh,0);c.new_path();c.arc(0,640,250,math.pi,2*math.pi);c.close_path();fs(c,'#F6E3A8',12);[line(c,[(0,640),(240*math.cos(a),640+240*math.sin(a))],8) for a in(-.8,-1.57,-2.34)]
    rrect(c,-250,640,500,800,10,'#2F6B57',14)
    for dx in(-205,30):
        c.rectangle(dx,960,175,240);fs(c,'#357A63',8)
    text(c,'54',0,800,210,YEL);ell(c,190,1010,24,24,YEL,8);c.restore()
    ground(c,'#EFE6D3',1330)
    e=lambda d:ease((t-d)/.55)
    pass
    c.save();c.translate(1240-e(.9)*330,1330);pipeorgan(c,0,0,.95);c.restore()
    porter(c,-160+e(1.3)*280,1400,.95,1,0,mouth='open',arm=(110,-330));porter(c,1240-e(1.6)*330,1420,.95,-1,1,mouth='open',arm=(110,-330))
    cake(c,-150+e(.5)*500,1400,1.15)
    headline(c,'KNOCK KNOCK',t-.1,y=300,size=200,rot=-.03)
def A2(c,t,q):  # date card: calendar over rooftops
    sky(c,'#2C3357','#6C6A93');u=t-q.S[1];townhouse(c,540,1330,1.18,glass='#F2C75C' if u>1.2 else '#39406A');townhouse(c,-10,1330,1.18,'',col='#8D7C74',glass='#39406A');townhouse(c,1090,1330,1.18,'',col='#84675F',glass='#39406A');ground(c,'#6F6A78',1330)
    ell(c,880,300,70,70,'#F8EFC8');calpage(c,540,400,420,'NOVEMBER','1810',pop(u-.05),-.05)
def B(c,t,q):   # dawn, sweeps
    sky(c,'#3D4470','#D9917A');m=t>=q.S[3];u=t-q.S[2]
    c.save();zoom(c,1.22-.14*ease((t-q.S[2])/5) if not m else 1.0,540,1150);street(c,'#5A5F86',opened=m)
    if m:
        mrs(c,540,1178,.68,-1,mouth='open',arm=(110,-330));mo=q.when('then',q.S[3])
        for i in range(12):
            sd=-1 if i%2 else 1;k=ease((t-mo+.25-i*.05)/.6);row=i//2;tx=540-sd*(190+(row%3)*140+(row//3)*60);x=(-150 if sd>0 else W+150)*(1-k)+tx*k
            if t>mo-.3: sweep(c,x,1200+(row//3)*105,.62+.08*(row//3),sd,mouth='smile',walk=t*12 if k<.98 else None)
        sweep(c,390,1225,.72,1,mouth='flat')
    else: sweep(c,-140+ease(u/1.6)*540,1225,.8,1,mouth='flat',walk=t*9 if u<1 else None)
    c.restore();w=q.when('knocked',q.S[2])
    if not m:
        if t<w: headline(c,'5:00 AM',u,y=350,size=220)
        else: bang(c,'KNOCK!',540,350,t-w,210,WHITE,-.04)
    elif t<q.when('then',q.S[3]): headline(c,'NOT ORDERED',t-q.S[3],y=350,size=190,fill=RED)
    else: headline(c,'MORE SWEEPS',t-q.when('then',q.S[3]),y=350,size=190)
def Cc(c,t,q):  # side-scrolling parade
    sky(c,'#8CC8E0','#E6F3F0');a=q.S[4];b=q.when('wedding',a);d=q.when('six',a);off=(t*260)%1100
    for i in range(-1,4): townhouse(c,i*550-off*.5,1130,1.0,'',col=('#C9835F','#B9A07E')[i%2],door=('#7A2F3A','#34507A')[i%2])
    ground(c,'#A9A29A',1130);c.rectangle(-10,1240,W+20,700);fs(c,'#7B7670',5);bob=abs(math.sin(t*9))*8
    if t<b:
        x=-300+ease((t-a)/.7)*760;cart(c,x-60,1300,1.35,t,label='COAL');porter(c,x+390,1300,.95,1,2,walk=t*10,arm=(-60,-200));headline(c,'COAL',t-a,y=350,size=230,fill=WHITE)
    elif t<d:
        for i in range(3):
            x=-200+ease((t-b)/.6)*(980-i*330);person(c,x,1310,1,1,coat='#F4EFE4',legs='#6B7A94',hat='short',trim='#C9BFA8',walk=t*10+i,arm=(80,-425),arm2=(-60,-425),mouth='open',must=i==1);cake(c,x+10,858-bob,.95)
        headline(c,'CAKES',t-b,y=350,size=230,fill='#F7B6C2')
    else:
        x=-420+ease((t-d)/.8)*960
        for i in range(3): porter(c,x-250+i*235+20,1235,.78,1,i+1,walk=t*10+i,arm=(40,-330),arm2=(-40,-330))
        line(c,[(x-400,985-bob),(x+400,985-bob)],34);line(c,[(x-400,985-bob),(x+400,985-bob)],20,'#8A5A33');pipeorgan(c,x,975-bob,.95)
        for i in range(3): porter(c,x-330+i*330,1330,.8,1,i,walk=t*10+i+1.5,arm=(50,-425),arm2=(-50,-425),mouth='open')
        headline(c,'AN ORGAN?!',t-d,y=330,size=200)
def D(c,t,q):   # from inside the hall, looking out
    c.set_source_rgb(*rgb('#5E7F8C'));c.paint();u=t-q.S[5]
    for i in range(9): c.rectangle(i*130-20,0,46,1230);c.set_source_rgb(*rgb('#567583'));c.fill()
    c.rectangle(220,470,640,760);fs(c,'#EFE6D3',12);c.save();c.rectangle(270,520,540,710);c.clip_preserve();c.set_source_rgb(*rgb('#CFE6EC'));c.fill();townhouse(c,540,1190,1.0,'',col='#B9A07E',door='#34507A');c.restore();c.rectangle(270,520,540,710);fs(c,None,8)
    ground(c,'#8A5A33',1230);
    for i in range(6): line(c,[(i*216,1230),(i*216-(540-i*216)*.4,1920)],5,'#6E4628')
    k=ease(u/.6);x=1000-k*340
    c.save();c.translate(410,1225);c.scale(max(.01,pop(u-.25)),max(.01,pop(u-.25)));poly(c,[(-62,0),(-105,-330),(-55,-450),(55,-450),(105,-330),(62,0)],'#A86F3D',8);poly(c,[(-44,-24),(-80,-326),(-42,-424),(42,-424),(80,-326),(44,-24)],None,5);rrect(c,-54,-320,108,64,8,'#E9C04A',5);text(c,'MRS. T',0,-288,40,'#17171C',0,maxw=90);c.restore()
    person(c,x,1250,1.05,-1,coat='#25242B',legs='#3A3842',hat='tophat',hatcol='#1C1B21',trim='#5A5866',mouth='flat',arm=(120,-330))
    mrs(c,150,1370,1.0,1,mouth='open',arm=(80,-400),arm2=(-90,-380))
    headline(c,'MADE TO MEASURE',t-q.S[5],y=330,size=165)
def E(c,t,q):   # Lord Mayor in his carriage
    burst(c,540,800,'#3F6FA8','#4A7DB9',t);u=t-q.S[6];x=1500-ease(u/.6)*960;j=math.sin(t*16)*5
    c.save();c.translate(x,j);line(c,[(-280,1110),(-1300,1080)],30);line(c,[(-280,1110),(-1300,1080)],17,'#5A3820');ell(c,-230,1190,100,100,'#5A3820',9);ell(c,-230,1190,72,72,'#F0C94A',6);ell(c,250,1175,115,115,'#5A3820',9);ell(c,250,1175,84,84,'#F0C94A',6)
    for q0,cy,r in((-230,1190,72),(250,1175,84)):
        for k in range(4): a=-t*4+k*math.pi/4;line(c,[(q0-r*math.cos(a),cy-r*math.sin(a)),(q0+r*math.cos(a),cy+r*math.sin(a))],9,'#5A3820')
    c.new_path();c.move_to(-330,720);c.curve_to(-300,1190,-170,1130,0,1140);c.curve_to(200,1140,320,1160,340,720);c.close_path();fs(c,'#B5303A',10);c.rectangle(-355,690,720,40);fs(c,YEL,8);rrect(c,-165,745,330,250,16,'#22252F',9)
    c.save();c.rectangle(-165,560,330,435);c.clip();person(c,0,1290,1.05,-1,coat='#B5303A',hat='tricorne',hatcol='#22252F',trim=YEL,mouth='flat',hair='#EDEAE4');line(c,[(-46,970),(0,1000),(46,970)],14);line(c,[(-46,970),(0,1000),(46,970)],7,YEL);c.restore()
    rrect(c,-120,1025,240,76,10,YEL,6);text(c,'LORD MAYOR',0,1063,50,'#17171C',0,maxw=210);c.restore()
    headline(c,'EVEN HIM',u,y=360,size=230,fill=WHITE)
_r=random.Random(8);_E=[(_r.uniform(40,1040),_r.uniform(-1200,0),_r.uniform(620,900),_r.uniform(.5,.85),_r.uniform(-1,1)) for _ in range(80)]
def F(c,t,q):   # letter storm
    u=t-q.S[7];n=t>=q.S[8];sky(c,'#5B3F78' if not n else '#7A2F4A','#8F6AAA' if not n else '#B5495B')
    for i,(x,y0,v,s,r) in enumerate(_E[:80 if n else 26]): envelope(c,x+math.sin(t*2+i)*24,(y0+v*u*1.3)%2100-100,s,r+math.sin(t*3+i)*.3)
    if not n:
        rrect(c,170,560,740,560,20,'#FFF6DF',10);text(c,'MRS. TOTTENHAM REQUESTS',540,640,78,'#17171C',0,maxw=640);text(c,'MR. ______ WILL CALL UPON HER',540,725,78,'#17171C',0,maxw=640)
        for i in range(3): line(c,[(240,820+i*62),(240+(600 if i<2 else 340)*ease(u*1.6-i*.3)+1,820+i*62)],9,'#A08D72')
        f=q.when('fake',q.S[7])
        c.save();c.translate(540,910);c.rotate(-.2);z=pop(t-f,.25)
        if z>0: c.scale(z,z);rrect(c,-270,-115,540,230,20,None,20);c.set_source_rgb(*rgb(RED));c.set_line_width(14);c.rectangle(-262,-107,524,214);c.stroke();text(c,'FAKE',0,0,210,RED)
        c.restore();headline(c,'THE LETTERS',u,y=370,size=190)
    else:
        g=q.when('four',q.S[8]);text(c,'1,000',540,640,300,YEL,scale=pop(t-q.S[8]));text(c,'4,000?',540,1000,380,WHITE,scale=pop(t-g))
def G(c,t,q):   # night jam
    sky(c,'#141A38','#3A3F6E');ell(c,930,150,60,60,'#F8EFC8');street(c,'#F2C75C',opened=True,pave='#6B6878');mrs(c,540,1178,.68,1 if math.sin(t*5)>0 else -1,mouth='open',arm=(100,-420),arm2=(-100,-420))
    cart(c,150,1235,.85,0,label='COAL');pipeorgan(c,920,1235,.75)
    for i in range(8): porter(c,40+i*145+math.sin(t*5+i*2)*9,1290+(i%2)*22,.6,1 if i%2 else -1,i,mouth='open' if (i+int(t*3))%2 else 'flat',arm=(90,-360) if i%3==0 else None)
    cake(c,320,1375,.62);sweep(c,700,1385,.68,-1,mouth='open');person(c,480,1390,.7,1,coat='#25242B',hat='tophat',hatcol='#1C1B21',trim='#5A5866',mouth='flat');envelope(c,860,1340,.7,.2)
    headline(c,'GRIDLOCK',t-q.S[9],y=330,size=230,fill=RED)
def Hk(c,t,q):  # Hook at the window opposite
    c.set_source_rgb(*rgb('#8D6A58'));c.paint();c.set_source_rgba(0,0,0,.09)
    for r in range(40):
        for k in range(8): c.rectangle(-20+k*160+(r%2)*80,20+r*50,100,14);c.fill()
    m=t>=q.S[11];c.rectangle(200,500,680,720);fs(c,'#EFE6D3',12);c.rectangle(245,545,590,630);fs(c,'#F4C968' if not m else '#E9B04F',8)
    c.save();c.rectangle(245,545,590,630);c.clip();person(c,500,1480,1.65,1,coat='#2F6E73',legs='#333333',hat='short',hair='#6B3E1F',mouth='smile',trim=YEL,arm=(105,-300) if not m else (95,-330),blink=t%2.5<.12)
    c.restore()
    for g,p in((-1,250),(1,830)): poly(c,[(p,545),(p-g*120,545),(p-g*40,1175),(p,1175)],'#A63B4A')
    c.rectangle(180,1175,720,50);fs(c,'#EFE6D3',10)
    if not m:
        line(c,[(690,985),(960,1085)],50);line(c,[(690,985),(960,1085)],36,'#C9983F');ell(c,962,1086,20,34,'#CFE6EC',7);headline(c,'THEODORE HOOK',t-q.S[10],y=350,size=180)
    else:
        z=max(.01,abs(math.cos((t-q.S[11])*3)));c.save();c.translate(720,800-abs(math.sin((t-q.S[11])*3))*110);c.scale(z,1);ell(c,0,0,88,88,'#F0C02E',9);ell(c,0,0,66,66,'#FFD75E',5);text(c,'1',0,0,90,'#8A5F10',0);c.restore();headline(c,'THE LEGEND',t-q.S[11],y=350,size=190,fill=WHITE)
def I(c,t,q):   # the novel
    n=t>=q.S[13];sky(c,'#1E3A3A','#3F6E66');w=q.when('novel',q.S[12])
    if not n:
        c.rectangle(-10,1120,W+20,900);fs(c,'#6E4628')
        if t<w: 
            z=pop(t-q.S[12]);c.save();c.translate(540,820);c.rotate(-.06);c.scale(max(z,.01),max(z,.01));rrect(c,-380,-200,760,400,20,'#F8ECD0',10);text(c,'NEVER',0,-85,170,RED,0);text(c,'CHARGED',0,90,170,'#17171C',0);c.restore()
        else:
            z=pop(t-w);c.save();c.translate(540,830);c.rotate(.04);c.scale(max(z,.01),max(z,.01));rrect(c,-245,-330,510,680,16,'#F4EBD6',10);rrect(c,-265,-340,500,680,16,'#7A2F4A',10);rrect(c,-230,-305,430,610,8,None,5);text(c,'GILBERT',-15,-190,120,YEL,0);text(c,'GURNEY',-15,-65,120,YEL,0);text(c,'A NOVEL',-15,60,56,WHITE,0);text(c,'BY T. HOOK',-15,215,62,WHITE,0);c.restore()
            headline(c,'YEARS LATER',t-w,y=350,size=175)
    else:
        i1=q.S[14];d=q.when('did it',q.S[14])
        c.save();c.translate(540,1230);poly(c,[(0,0),(-500,-40),(-500,-640),(0,-590)],'#FBF4E2',9);poly(c,[(0,0),(500,-40),(500,-640),(0,-590)],'#F4EBD6',9);
        for sd in(-1,1):
            for k in range(9): y=-520+k*55;(sd<0 or k>8) and line(c,[(sd*60,y+0),(sd*(430 if k%4 else 330),y-22)],8,'#CDBFA2')
        c.restore();text(c,'"I AM',785,800,150,'#17171C',0,scale=pop(t-i1),rot=-.05);text(c,'THE MAN."',785,945,115,'#17171C',0,scale=pop(t-i1-.15),rot=-.05,maxw=390);text(c,'"I DID IT."',785,1090,125,RED,0,scale=pop(t-d),rot=-.05,maxw=400);headline(c,'CONFESSION?',t-q.S[13],y=400,size=200)
def J(c,t,q):   # quiet street, bunting-free, plaque pops
    sky(c,'#6DB4EA','#E3F3F7');cloud(c,200+t*3,330,.8);u=t-q.S[15];w=q.when('won',q.S[15]);street(c)
    mrs(c,270,1270,.85,1,mouth='flat',arm=(80,-190),blink=t%1.9<.12);sweep(c,1240-ease((t-w+.7)/.7)*380,1270,.82,-1,mouth='smile',walk=t*10 if t<w-.05 else None)
    c.set_source_rgb(1,1,1);ell(c,540,520,1,1,WHITE,0);z=pop(u-.1,.4)
    if z>0: c.save();c.translate(540,560);c.scale(z,z);ell(c,0,0,215,215,'#2F6B57',12);ell(c,0,0,190,190,None,6);text(c,'54',0,-45,190,YEL,0);text(c,'BERNERS ST',0,90,68,WHITE,0,maxw=310);c.restore()
    if t>=w: bang(c,'KNOCK!',850,790,t-w,140,YEL,.06)
st=Story('berners',L,[(0,A),(1,A2),(2,B),(4,Cc),(5,D),(6,E),(7,F),(9,G),(10,Hk),(12,I),(15,J)],'Atlas Obscura · Museum of Hoaxes · Wikipedia (Times, 1810)',9,pops=(3,8,11,14))
if __name__=='__main__': st.run(sys.argv)
