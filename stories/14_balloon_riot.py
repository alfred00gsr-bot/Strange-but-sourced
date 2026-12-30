import sys,os,math,random;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit'))
from sbs import *
L=[("50,000 people came to watch a balloon. They tore it to shreds.","Fifty thousand people came to watch a balloon. They tore it to shreds."),
("Leicester, England. July 1864.","Lester, England. July, eighteen sixty four."),
("The pilot, Henry Coxwell, was a star.",None),
("Then a rumor: this wasn't his big new balloon. It was a small one.",None),
("He called that a cruel libel.",None),
("The crowd broke in anyway. On duty? Eight policemen.",None),
("People piled into the basket. Someone threw a bottle into the balloon.",None),
("So he warned them: back off, or I let the gas out.",None),
("They didn't. So he did.",None),
("The mob ripped it up, and burned the basket.",None),
("Scraps were sold in the street.",None),
("Police got him out. The town clerk took him in.",None),
("The locals got a nickname: Balloonatics.","The locals got a nickname. Balloona-ticks."),
("Two years earlier, Coxwell had set an altitude record.",None),
("Turns out, the danger was on the ground.",None)]
RD,CR='#D9503F','#F6E7C1'
def cox(c,x,y,s,f=1,**k): person(c,x,y,s,f,coat='#2F5D62',legs='#4A4654',hat='cap',hatcol='#1F3B40',must=True,**k)
def bobby(c,x,y,s,f=1,**k): person(c,x,y,s,f,coat='#22335C',legs='#1D2743',hat='tophat',hatcol='#191C28',trim='#C9D0DC',**k)
def shreds(c,t,n,y0,y1,seed=3,v=1):
    r=random.Random(seed)
    for i in range(n):
        x,p,s=r.uniform(0,W),r.random(),r.uniform(18,46);y=y0+((p+t*.22*v)%1)*(y1-y0);a=t*3+i
        c.save();c.translate(x+math.sin(t*2+i)*40,y);c.rotate(a);poly(c,[(-s,-s*.5),(s*.4,-s*.8),(s,s*.3),(0,s*.2),(-s*.6,s*.8)],RD if i%2 else CR,5);c.restore()
def bubble(c,x,y,w,h,tx,ty,s=1):
    if s<=0:return
    c.save();c.translate(tx,ty);c.scale(s,s);c.translate(-tx,-ty);poly(c,[(x-30,y+h/2-14),(tx,ty),(x+40,y+h/2-14)],WHITE,8);rrect(c,x-w/2,y-h/2,w,h,46,WHITE,8);c.rectangle(x-24,y+h/2-24,58,16);c.set_source_rgb(1,1,1);c.fill();c.restore()

def A(c,t,q):   # huge field; balloon rises out of the crowd, then gets a rip
    sky(c,'#5FB0E5','#E9F4EE');cloud(c,170,560,.8);cloud(c,930,700,.7);w=q.when('they tore')
    c.rectangle(-10,1010,W+20,900);fs(c,'#7DB65C')
    sh=0 if t<w else math.sin(t*50)*7
    gasballoon(c,540+sh,770,270,1,RD,CR,t,basket=False)
    if t>=w:
        k=ease((t-w)/.45)
        poly(c,[(540+sh-18,520),(560+sh+45*k,600),(520+sh+20*k,680),(575+sh+70*k,790),(530+sh,520+430*k),(490+sh-40*k,760),(515+sh-25*k,660),(480+sh-30*k,600)],'#17171C',8);shreds(c,t-w+.3,16,430,1250,v=1.6)
    crowd(c,1090,3,t,'happy' if t<w else 'angry',.42,.17,arms=True)
    if t<w: headline(c,'50,000',t+.15,y=270,size=270)
    else: headline(c,'RIIIP!',t-w,y=270,size=270,fill=RED,rot=-.05)
def B(c,t,q):   # poster on a brick wall
    c.set_source_rgb(*rgb('#8D5A48'));c.paint();c.set_source_rgba(0,0,0,.13)
    for r in range(42):
        for k in range(8): c.rectangle(-20+k*160+(r%2)*80,r*48,146,8);c.rectangle(-20+k*160+(r%2)*80,r*48,8,48);c.fill()
    u=t-q.S[1];z=1+.25*(1-ease(u/.35));c.save();c.translate(540,790);c.rotate(-.03);c.scale(z,z)
    rrect(c,-350,-540,700,1080,8,'#F3E4BE',10);rrect(c,-322,-512,644,1024,4,None,5)
    text(c,'LEICESTER',0,-415,165,'#8E2A22',0,maxw=590);gasballoon(c,0,-165,130,1,RD,CR,t);text(c,'GRAND FETE',0,275,120,'#17171C',0,maxw=560)
    text(c,'JULY 11, 1864',0,410,118,'#8E2A22',0,scale=pop(u-.75),maxw=580);c.restore()
def P(c,t,q):   # Coxwell on a platform, ropes tightening, spotlighted portrait
    burst(c,540,900,'#2F7F86','#3A9098',t);u=t-q.S[2];s=q.when('star',q.S[2])
    c.save();c.translate(0,(1-ease(u/.4))*700);rrect(c,240,1080,600,170,14,'#A86F3D',8);text(c,'H. COXWELL',540,1165,110,WHITE,18,maxw=520);cox(c,540,1082,1.28,1,arm=(118,-430),mouth='smile',blink=t%2<.12);c.restore()
    gasballoon(c,215,650+math.sin(t*2)*10,110,1,RD,CR,t);gasballoon(c,880,560+math.cos(t*2)*10,85,1,'#3E6E9A',CR,t)
    headline(c,'THE PILOT' if t<s else 'THE STAR',u if t<s else t-s,y=310,size=210)
def R(c,t,q):   # whisper chain with bubbles: expected vs actual
    sky(c,'#F0C48A','#FBE9C8');a=q.S[3];b=q.when('big',a);d=q.when('small',a)
    c.rectangle(-10,1100,W+20,900);fs(c,'#8FBF63')
    for i in range(5): crowdface(c,110+i*215,1190,1.15,(3,8,6,13,16)[i],t if t>a+i*.35 else 0,'angry' if t>d else 'flat',bh=900)
    if t<b: 
        for i in range(4):
            z=pop(t-a-.1-i*.28);bubble(c,190+i*235,900-(i%2)*190,200,150,150+i*220,1060,z)
            if z>0: text(c,'PSST' if i<3 else '?!',190+i*235,900-(i%2)*190,82,'#17171C',0,scale=z)
        headline(c,'A RUMOR',t-a,y=380,size=220)
    else:
        z=pop(t-b);bubble(c,540,690,930,520,540,1060,1);c.save();c.rectangle(80,440,920,500);c.clip()
        gasballoon(c,320,640,150*max(z,.01),1,'#3E6E9A',CR,t,basket=False);text(c,'PROMISED?',320,900,66,'#17171C',0)
        if t>=d: gasballoon(c,780,730,72*pop(t-d),1,RD,CR,t,basket=False);text(c,'GOT?',780,900,66,RED,0)
        line(c,[(560,480),(560,900)],6,'#BBBBBB');c.restore();headline(c,'"TOO SMALL!"' if t>=d else 'NOT THE BIG ONE?',t-(d if t>=d else b),y=310,size=175,fill=RED if t>=d else YEL)
def Q(c,t,q):   # close-up with quote
    c.set_source_rgb(*rgb('#7A2F3A'));c.paint();u=t-q.S[4];l=q.when('cruel',q.S[4])
    for i in range(12): line(c,[(-100+i*130,0),(-300+i*130,1920)],26,'#863744')
    cox(c,330,1973,2.6,1,mouth='open' if math.sin(t*16)>0 else 'flat',arm=(110,-330))
    line(c,[(332,950),(376,972)],14);line(c,[(416,972),(460,950)],14)
    if t>=l: bubble(c,650,600,760,310,520,980,pop(t-l));text(c,'"A CRUEL',650,540,140,'#17171C',0,scale=pop(t-l),maxw=660);text(c,'LIBEL"',650,670,140,RED,0,scale=pop(t-l-.12))
    text(c,"COXWELL'S OWN WORDS",540,330,86,YEL,scale=pop(u-.1))
def F(c,t,q):   # barrier bursting; thin blue line
    sky(c,'#E9A25F','#F8DDAA');a=q.S[5];d=q.when('duty',a);e=q.when('eight',a);c.rectangle(-10,900,W+20,1100);fs(c,'#8FBF63')
    if t<d:
        k=ease((t-a-.15)/.5);crowd(c,940,3,t,'angry',.5,.2,arms=True)
        for i in range(5):
            c.save();c.translate(110+i*215,1230+k*60+(i%2)*40*k);c.rotate((i-2)*.35*k+math.sin(i)*k*.4);c.rectangle(-112,-60,224,34);fs(c,WHITE);c.rectangle(-14,-90,28,150);fs(c,WHITE);c.restore()
        headline(c,'THEY BROKE IN',t-a-.15,y=330,size=190,fill=RED)
    else:
        crowd(c,700,3,t,'angry',.42,.12,arms=True);c.rectangle(-10,1010,W+20,1000);fs(c,'#8FBF63')
        for i in range(6): c.rectangle(20+i*205,925,22,120);fs(c,WHITE)
        c.rectangle(-10,950,W+20,26);fs(c,WHITE)
        for i in range(8):
            if t>e-.35+i*.06: bobby(c,95+i*127,1225+(i%2)*24,.6,1 if i%2 else -1,mouth='sad' if i%3 else 'open',arm=(90,-330) if i%2 else None)
        headline(c,'8 vs 50,000' if t>=e else 'ON DUTY?',t-(e if t>=e else d),y=330,size=215)
def G(c,t,q):   # overstuffed basket, bottle arcs into envelope
    sky(c,'#6CB6E2','#DCEFF2');a=q.S[6];b=q.when('someone',a);u=t-a;c.rectangle(-10,1130,W+20,900);fs(c,'#7DB65C');j=math.sin(t*14)*.03
    h=b+1.15
    gasballoon(c,540+math.sin(t*14)*5,640,285,1,RD,CR,t,basket=False)
    for k in(-1,-.35,.35,1): line(c,[(540+k*55,1050),(540+k*175,1220)],8)
    if t<b:
        for i in range(7):
            z=ease((t-a-i*.14)/.25)
            if z>0: crowdface(c,540+(i-3)*78,1110+(i%2)*34-(1-z)*300,.72,i*3+1,t,'happy' if i%2 else 'angry',arms=True)
        gbasket(c,540,1390,1.75,j);person(c,60+min(u*70,90),1390,.8,1,coat='#8A6A3C',hat='cap',hatcol='#4A3428',walk=t*12,mouth='open',arm=(100,-300));person(c,1010-min(u*70,90),1390,.8,-1,dress='#5B7FA8',hat='wig',hair='#3A2A20',mouth='open',arm=(100,-300))
        text(c,'GET IN!',540,270,190,YEL,scale=pop(u))
    else:
        for i in range(7): crowdface(c,540+(i-3)*78,1110+(i%2)*34,.72,i*3+1,t,'angry',arms=True)
        gbasket(c,540,1390,1.75,j);person(c,125,1400,.95,1,coat='#8A6A3C',hat='cap',hatcol='#4A3428',mouth='open',arm=(110,-400));k=min(1,(t-b)/(h-b));x=230+k*420;y=1000-k*400-math.sin(k*math.pi)*190
        if k<1:
            c.save();c.translate(x,y);c.rotate(t*13);rrect(c,-24,-40,48,88,14,'#3F7D4E',7);rrect(c,-10,-84,20,50,6,'#3F7D4E',7);c.restore()
        else:
            poly(c,[(650+math.cos(i*math.pi/7)*(95 if i%2 else 45),600+math.sin(i*math.pi/7)*(95 if i%2 else 45)) for i in range(14)],'#17171C',8)
            for i in range(5): f=(t*1.5+i*.2)%1;ell(c,700+f*230,570-f*170+i*12,14+f*24,12+f*20,WHITE,4)
        text(c,'A BOTTLE?!' if k<1 else 'POP!',540,270,190,WHITE if k<1 else RED,scale=pop(t-(b if k<1 else h)))
def V(c,t,q):   # ultimatum at the valve line, then the release
    a=q.S[7];b=q.S[8];g=q.when('so he',b);sky(c,'#4C5F96','#C98F86');c.rectangle(-10,1160,W+20,900);fs(c,'#5F8F55')
    f=1 if t<g else max(.12,1-(t-g)*.95)
    gasballoon(c,650,710,265,f,RD,CR,t,basket=False)
    pull=0 if t<g else min(60,(t-g)*400)
    line(c,[(600,1080),(330,880+pull)],8,'#F3E4BE');cox(c,235,1290,1.1,1,mouth='open',arm=(92,-372+pull*.9),arm2=(-90,-250))
    for i in range(3): crowdface(c,690+i*150,1290,1.05,i*4+2,t,'angry',arms=True,bh=900)
    if t>=g:
        for i in range(12): z=((t-g)*1.4+i*.083)%1;ell(c,650+math.sin(i*2.4)*(60+z*300),900-z*560,20+z*46,16+z*36,WHITE,5)
        headline(c,'HISSSSS',t-g,y=300,size=240,fill=WHITE,rot=-.04)
    elif t>=b: headline(c,'NOBODY MOVED',t-b,y=270,size=190,fill=RED)
    else:
        m=q.when('gas',a)-.35;headline(c,'BACK OFF!' if t<m else "OR IT'S OVER",t-(a+.3 if t<m else m),y=270,size=200)
def M(c,t,q):   # dusk, scraps flying, basket on fire
    a=q.S[9];b=q.when('burned',a);sky(c,'#2A2147','#D0603F');c.rectangle(-10,1080,W+20,900);fs(c,'#3E4A3A')
    if t<b:
        gasballoon(c,540,830,300,.3+.03*math.sin(t*20),RD,CR,t,basket=False)
        for i in range(4):
            sd=1 if i<2 else -1;x=(90,250,830,990)[i];person(c,x,1330-(i%3)*30,.95,sd,coat=('#B5495B','#3E6E9A','#4E8060','#8A6A3C')[i],hat=('cap','tophat','short','cap')[i],hatcol='#3A2F28',mouth='open',arm=(110,-330+math.sin(t*16+i)*50),arm2=(60,-250))
            p=(x+sd*105,1020+math.sin(t*16+i)*48);poly(c,[(p[0]-46,p[1]-30),(p[0]+40,p[1]-54),(p[0]+58,p[1]+30),(p[0]-8,p[1]+12),(p[0]-40,p[1]+60)],RD if i%2 else CR)
        shreds(c,t,18,380,1300,5,-1);headline(c,'SHREDDED',t-a,y=290,size=230)
    else:
        g=C.RadialGradient(540,1000,40,540,1000,640);g.add_color_stop_rgba(0,1,.7,.2,.6);g.add_color_stop_rgba(1,1,.5,.1,0);c.set_source(g);c.paint()
        for i in range(6): crowdface(c,60+i*192,960,.85,i*5+1,t,'happy',arms=True)
        flames(c,540,1250,2.0,t);gbasket(c,540,1290,1.9,0,1);flames(c,540,1330,1.1,t+2);shreds(c,t,8,350,900,7,-1);headline(c,'UP IN FLAMES',t-b,y=290,size=200,fill='#FFB52E')
def S(c,t,q):   # street stall
    sky(c,'#9CCBD8','#F1E9D2');u=t-q.S[10];townhouse(c,150,1130,.95,1 and '',col='#A87A6A',door='#34507A');townhouse(c,930,1130,.95,'',col='#B9A07E',door='#2F6B57');ground(c,'#9E958C',1130)
    person(c,540,1230,1.1,1,coat='#7A4A8C',hat='tophat',hatcol='#3A2D48',must=True,mouth='open',arm=(130,-430),arm2=(-120,-400))
    c.rectangle(150,560,780,90);fs(c,WHITE,8)
    for i in range(0,8,2): c.rectangle(150+i*97.5,560,97.5,90);fs(c,RD,5)
    line(c,[(170,650),(170,1330)],22,'#6E4628');line(c,[(910,650),(910,1330)],22,'#6E4628');c.rectangle(120,1100,840,250);fs(c,'#A86F3D',8);text(c,'BALLOON BITS',540,1250,130,YEL,22,maxw=760)
    for i in range(4):
        z=pop(u-.15-i*.18);x=235+i*203
        c.save();c.translate(x,1060);c.scale(max(z,.01),max(z,.01));poly(c,[(-70,30),(-55,-60),(0,-35),(60,-75),(75,25),(10,45)],(RD,CR)[i%2],7);rrect(c,-34,-10,68,44,6,WHITE,4);text(c,('1d','2d','3d','6d')[i],0,12,34,'#17171C',0);c.restore()
    headline(c,'SOUVENIRS!',u,y=330,size=220)
def E(c,t,q):   # escape, then dark hallway: peeking through the curtain
    a=q.S[11];b=q.when('town',a)
    if t<b:
        sky(c,'#39406A','#B9707A');off=(t-a)*420;c.rectangle(-10,1150,W+20,900);fs(c,'#6F6A78')
        for i in range(5): townhouse(c,(i*560-off*.6)%2800-500,1150,1.0,'',col=('#8D7C74','#84675F')[i%2],glass='#F2C75C')
        cox(c,560,1300,1.05,1,walk=t*16,mouth='open',arm=(90,-240));bobby(c,300,1310,1.05,1,walk=t*16+1,mouth='flat',arm=(150,-240));bobby(c,840,1310,1.05,1,walk=t*16+2,mouth='flat',arm=(90,-300))
        for i in range(3): crowdface(c,-20+i*75+math.sin(t*7+i)*12,1330+i*25,.8,i*3+2,t,'angry',arms=True,bh=900)
        headline(c,'RUN!',t-a,y=320,size=280,fill=RED)
    else:
        c.set_source_rgb(*rgb('#2E3B45'));c.paint()
        for i in range(10): c.rectangle(i*120-30,0,40,1230);c.set_source_rgb(*rgb('#34434E'));c.fill()
        c.rectangle(560,480,420,560);fs(c,'#D98A5A',12);c.save();c.rectangle(560,480,420,560);c.clip()
        for i in range(4): crowdface(c,600+i*120+math.sin(t*3+i)*20,960,.9,i*3+1,t,'angry',arms=True)
        c.restore();line(c,[(770,480),(770,1040)],12,'#EFE6D3');line(c,[(560,760),(980,760)],12,'#EFE6D3')
        for p,g in((560,1),(980,-1)): poly(c,[(p-g*40,450),(p+g*120,450),(p+g*50,1080),(p-g*40,1080)],'#6E8B5B')
        ground(c,'#6E4628',1230);person(c,690,1330,1.05,1,coat='#4A3A5E',legs='#3A3542',hat='short',hair='#D9D6D2',mouth='flat',arm=(80,-420),trim=YEL)
        rrect(c,95,845,350,500,50,'#A63B4A',10);rrect(c,50,1080,95,265,40,'#8E2F3E',10);rrect(c,395,1080,95,265,40,'#8E2F3E',10);c.save();c.rectangle(60,680,420,162);c.clip();cox(c,270,1190,1.05,1,mouth='flat',blink=t%1.1<.14);c.restore()
        headline(c,'SHHH...',t-b,y=300,size=230,fill=WHITE)
def N(c,t,q):   # headline board, letters popping one at a time
    burst(c,540,720,'#F2B33D','#F8C157',t);a=q.S[12];n=q.when('balloon',a);w='BALLOONATICS'
    c.save();c.translate(0,0)
    for i,ch in enumerate(w):
        r=i//7;x=(150+i*130) if r==0 else (280+(i-7)*130);y=700+r*250+math.sin(t*4+i)*12;z=pop(t-n-i*.05)
        if z>0: ell(c,x,y,64*z,74*z,(RD,'#3E6E9A','#4E8060','#7A4A8C')[i%4],7);line(c,[(x,y+74*z),(x+math.sin(t*3+i)*10,y+150)],5);text(c,ch,x,y,100,WHITE,12,scale=z)
    c.restore()
    for i in range(6): crowdface(c,70+i*190,1270,1.0,i*5+3,t,'flat' if t<n else 'happy',bh=900)
    headline(c,'THE NICKNAME',t-a,y=380,size=185,fill=WHITE)
def Z(c,t,q):   # one continuous shot: up in the thin air, then tilt down to the mob
    a=q.S[13];b=q.S[14];k=ease((t-b-.35)/.9);D=1500*k
    sky(c,'#0E1B45' if k<.5 else '#5FB0E5','#6FA6DC' if k<.5 else '#F3E3C4')
    if k<.5:
        r=random.Random(2)
        for i in range(60): c.new_path();c.arc(r.uniform(0,W),r.uniform(0,800)-D,r.uniform(2,5),0,7);c.set_source_rgba(1,1,1,.9*(1-2*k));c.fill()
    c.save();c.translate(0,-D)
    y=680+math.sin(t*1.6)*16-min(80,(t-a)*25)
    gasballoon(c,540,y,190,1,'#3E6E9A',CR,t,basket=False)
    for m in(-1,1): line(c,[(540+m*25,y+275),(540+m*75,y+400)],6)
    cox(c,505,y+497,.5,1,mouth='smile');person(c,580,y+497,.5,-1,coat='#4A3A3A',hat='short',hair='#B9B4AE',mouth='flat',blink=True);gbasket(c,540,y+500,.85)
    for i in range(7): cloud(c,(i*190+t*14)%1300-90,1270+(i%2)*60,1.1)
    c.restore();c.save();c.translate(0,1500-D);c.rectangle(-10,900,W+20,1300);fs(c,'#7DB65C');crowd(c,760,4,t,'angry',.55,.2,arms=True,seed=4);c.restore()
    if t<b+.35: headline(c,'NEW RECORD: 1862',t-q.when('altitude',a),y=300,size=170)
    else: headline(c,'WAY SAFER UP THERE',t-b-1.0,y=380,size=170)
st=Story('balloon',L,[(0,A),(1,B),(2,P),(3,R),(4,Q),(5,F),(6,G),(7,V),(9,M),(10,S),(11,E),(12,N),(13,Z)],"Coxwell's memoir · Story of Leicester · Wikipedia",9,pops=(8,14))
if __name__=='__main__': st.run(sys.argv)
