import sys,os,json,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit'))
from sbs import *
L=[("This couple never got a wedding anniversary.",None),
("They married on February 30. And it was a real date.","They married on February thirtieth. And it was a real date."),
("In 1700, Sweden's calendar ran behind most of Europe.","In seventeen hundred, Sweden's calendar ran behind most of Europe."),
("Other countries just jumped ahead.",None),
("Sweden's plan? Skip every leap day for 40 years.","Sweden's plan? Skip every leap day for forty years."),
("They skipped one. Then a huge war broke out.",None),
("And they forgot to skip the next two.",None),
("Now Sweden matched nobody.",None),
("So the king gave up, and went back to the old calendar.",None),
("But he owed it a day.",None),
("So in 1712, February got a 30th.","So in seventeen twelve, February got a thirtieth."),
("And in the town of Ystad, a clerk named Sven got married on it.","And in the town of Oostahd, a clerk named Sven got married on it."),
("It's still there, in the church book.",None),
("In 1753, Sweden finally switched. By just jumping ahead.","In seventeen fifty three, Sweden finally switched. By just jumping ahead.")]
SRC='Riksarkivet via Tøndering · timeanddate · Snopes'
D='/tmp/f30';os.makedirs(D,exist_ok=True)
if not os.path.exists(D+'/t.json'): json.dump(voice(L,D+'/v.wav'),open(D+'/t.json','w'))
T=json.load(open(D+'/t.json'));S=[x[0] for x in T];DUR=round(T[-1][1]+1.0,2)
CAP=[q for x in T for q in chunks(x[2],x[0],x[1])]
def when(w,after=0): return next(a for a,b,s in CAP if a>=after-.01 and w.lower() in s.lower())
def couple(c,t,y=1200,s=1.0):
    b=abs(math.sin(t*3))*6
    person(c,400,y,s,1,coat='#4A5C8C',legs='#E9E3D2',arm=(92,-200),bob=b,blink=t%2.7<.12)
    person(c,680,y,s,-1,dress='#F7F1E6',hat='bride',hair='#B9732F',arm=(92,-200),bob=b,blink=(t+1)%3.1<.12)
    for dx,dy,k in((-24,0,RED),(24,0,YEL),(0,-22,'#F39AB0'),(0,20,'#F39AB0')): ell(c,540+dx,y-205*s+dy-b,21,21,k,5)
def church(c):
    c.rectangle(560,700,440,480);fs(c,'#E9D9BD');poly(c,[(530,700),(780,520),(1030,700)],'#C7392F')
    c.rectangle(90,690,230,490);fs(c,'#E9D9BD');poly(c,[(60,690),(205,500),(350,690)],'#C7392F');line(c,[(205,500),(205,440)],10);line(c,[(182,462),(228,462)],10)
    for x in(640,900): rrect(c,x-30,800,60,130,28,'#3C3A55')
    rrect(c,165,760,80,120,38,'#3C3A55')
def A(c,t):
    sky(c,'#6DB4EA','#CDEBFA');cloud(c,820+t*8,300);church(c);ground(c,'#79B85E');couple(c,t)
    q=S[1]
    if t<q: headline(c,'NO ANNIVERSARY',t-.15,y=320,size=170)
    else: headline(c,'FEBRUARY 30',t-when('February 30'),y=320,size=200,fill=YEL if t<when('real') else RED)
def B(c,t):
    sky(c,'#5AA0CC','#8CC8E0');u=t-S[2];j=ease((t-S[3]-.5)/.5)
    headline(c,'JANUARY 1700' if t<S[3] else 'JUST JUMP',(u if t<S[3] else t-S[3]),y=330,size=165)
    ground(c,'#6A9A5A')
    calpage(c,285,790,400,'SWEDEN','1',pop(u-.35),-.03,'#2F66B0',sub='JANUARY')
    hop=math.sin(j*math.pi)*150
    calpage(c,795,790-hop,400,'FRANCE','11',pop(u-.7),.03,'#D8443C',sub='JANUARY')
    if u>1.3 and t<S[3]: text(c,'10 DAYS BEHIND',W/2,1110,100,RED,scale=pop(u-1.3))
YS=[1700+4*i for i in range(11)]
def Cc(c,t):
    burst(c,540,760,'#3A6EA8','#437BB8',t);u=t-S[4]
    headline(c,"SWEDEN'S PLAN",u,y=330,size=165);k=when('Skip',S[4])
    for i,y in enumerate(YS):
        r,q=divmod(i,3);x=235+q*305 if r<3 else 388+q*305;yy=560+r*190
        z=pop(u-.15-i*.04);c.save();c.translate(x,yy);c.scale(max(z,.001),max(z,.001));rrect(c,-125,-72,250,144,18,WHITE);text(c,str(y),0,0,96,'#17171C',0);c.restore()
        m=pop(t-k-.25-i*.13)
        if m>0:
            for sgn in(1,-1): c.save();c.translate(x,yy);c.scale(m,m);line(c,[(-88,-50*sgn),(88,50*sgn)],17);line(c,[(-88,-50*sgn),(88,50*sgn)],8,RED);c.restore()
def Dd(c,t):
    w=when('huge',S[5]);sky(c,'#5C719E','#B9C8E2')
    mountain(c,180,1180,560,520,'#7F8FB5');mountain(c,900,1180,640,620,'#6F7FA6');mountain(c,540,1180,420,330,'#A2B3D3');ground(c,'#EDF4FD')
    tree(c,985,1190,.9);sh=math.sin(t*50)*5*max(0,1-(t-w)*1.4) if t>w else 0;c.save();c.translate(sh,0)
    # cannon
    c.save();c.translate(690,1100);c.rotate(-.22);rrect(c,-20,-42,290,84,36,'#3E434F');rrect(c,240,-52,40,104,10,'#3E434F');c.restore()
    ell(c,730,1130,72,72,'#8A5A33');ell(c,730,1130,20,20,'#5A3820')
    for a in range(6): q=a*math.pi/3;line(c,[(730+20*math.cos(q),1130+20*math.sin(q)),(730+66*math.cos(q),1130+66*math.sin(q))],8)
    if t>w:
        f=(t-w)%1.5
        for i in range(5): c.set_source_rgba(1,1,1,max(0,.9-f*.7));c.arc(1000+f*60*i*.5,1020-i*24-f*70,34+f*50+i*5,0,7);c.fill()
    person(c,300,1200,1.0,1,coat='#2D55A5',legs='#E2C14A',arm=(100,-255) if t>w else None,mouth='open' if t>w else 'smile')
    person(c,500,1210,1.0,1,coat='#2D55A5',legs='#E2C14A',must=True,mouth='flat')
    c.restore();snow(c,t)
    if t<w: headline(c,'1700: SKIPPED',t-S[5],y=400,size=165)
    elif t<S[6]: headline(c,'WAR!',t-w,y=400,size=280,fill=RED)
    else:
        for i,y in enumerate((1704,1708)):
            g=t-S[6]-.35-i*.55;calpage(c,320+i*440,400,300,'LEAP DAY',str(y),pop(g),(-.05,.05)[i],'#2F66B0')
            text(c,'OOPS',320+i*440,585,115,RED,scale=pop(g-.35),rot=-.14)
def Ee(c,t):
    burst(c,540,760,'#4B3A6B','#574578',t);u=t-S[7];headline(c,'MATCHED NOBODY',u-.5,y=330,size=165)
    for i,(n,d,k) in enumerate((('RUSSIA','9','#3F8B5F'),('SWEDEN','10','#2F66B0'),('FRANCE','20','#D8443C'))):
        calpage(c,200+i*340,760+(-50 if i==1 else 0),300,n,d,pop(u-.08-i*.12),(-.04,0,.04)[i],k,sub='MARCH 1711')
    for i in(0,1): text(c,'≠',370+i*340,1010,150,RED,scale=pop(u-.6-i*.15),font='Inter',bold=True)
def F(c,t):
    sky(c,'#F6B27A','#FBDDA6');c.rectangle(-10,560,1100,630);fs(c,'#B9604E')
    for x in(110,970): c.rectangle(x-45,520,90,670);fs(c,'#EAD9BC');c.rectangle(x-65,500,130,50);fs(c,'#EAD9BC')
    ground(c,'#7A3E48');rrect(c,210,700,240,480,30,'#8C2F3A');rrect(c,245,740,170,440,20,'#C84B50')
    o=t>S[9];person(c,340,1210,1.08,1,coat='#2B4C9A',legs='#E2C14A',hat='crown',hair='#8B5A2B',arm=(110,-250),mouth='sad' if o else 'flat',blink=t%2.3<.12)
    calpage(c,710,890,400,'OLD CALENDAR','29',pop(t-when('went back',S[8])),.04,'#8A6A3C',sub='FEBRUARY')
    if not o: headline(c,'I GIVE UP',t-S[8]-.2,y=370)
    else: headline(c,'OWED: 1 DAY',t-S[9]-.1,y=370,fill=RED)
def G(c,t):
    burst(c,540,800,'#E8463F','#F05A4F',t);u=t-S[10];headline(c,'1712',u,y=270,size=210)
    rrect(c,90,440,900,770,28,WHITE);c.save();c.rectangle(80,430,920,150);c.clip();rrect(c,90,440,900,770,28,'#2F66B0');c.restore();line(c,[(90,580),(990,580)],6);text(c,'FEBRUARY',540,510,105,WHITE,16)
    for i,d in enumerate('MTWTFSS'): text(c,d,160+i*127,630,46,'#888888',0)
    p=when('30th',S[10])
    for d in range(1,30): r,q=divmod(d+2,7);text(c,str(d),160+q*127,715+r*104,66,'#17171C',0)
    r,q=divmod(32,7);z=pop(t-p);x,y=160+q*127,715+r*104
    if z>0: ell(c,x,y,82*z,82*z,YEL);text(c,'30',x,y,98,RED,14,scale=z)
def Hh(c,t):
    if t<S[12]:
        sky(c,'#F9C98A','#FDE9C4');church(c);ground(c,'#79B85E');couple(c,t);headline(c,'YSTAD, SWEDEN',t-when('Ystad'),y=320,size=165)
        rr=__import__('random').Random(2);w=when('married',S[11])
        if t>w:
            for i in range(60):
                x=rr.random()*W;v=rr.uniform(250,520);y=-40+v*(t-w)-rr.random()*200
                c.save();c.translate(x+math.sin(t*4+i)*14,y);c.rotate(t*3+i);c.rectangle(-10,-6,20,12);c.set_source_rgb(*rgb((RED,YEL,'#FFFFFF','#6DB4EA')[i%4]));c.fill();c.restore()
    else:
        sky(c,'#3B325A','#6F5887');u=t-S[12];headline(c,'STILL THERE',u,y=370);z=ease(u/.4);c.save();c.translate(0,(1-z)*500)
        poly(c,[(70,560),(540,610),(1010,560),(1010,1170),(540,1220),(70,1170)],'#7A4A2A')
        poly(c,[(100,540),(320,535),(540,590),(540,1190),(320,1135),(100,1140)],'#F6E9C9');poly(c,[(980,540),(760,535),(540,590),(540,1190),(760,1135),(980,1140)],'#F6E9C9')
        for i in range(7): line(c,[(150,640+i*66),(480,660+i*66)],5,'#B9A67E')
        for i in(0,4,5,6): line(c,[(600,660+i*66),(930,640+i*66)],5,'#B9A67E')
        text(c,'Anno 1712',765,775,58,'#4A2C1A',0,font='IM FELL English',rot=-.05,maxw=330);text(c,'d: 30 Februarij',765,855,64,'#4A2C1A',0,font='IM FELL English',rot=-.05,maxw=300)
        m=pop(u-.6)
        if m>0: c.save();c.translate(765,812);c.rotate(-.05);c.scale(m*205,m*118);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*rgb(RED));c.set_line_width(12);c.stroke()
        c.restore()
def I(c,t):
    sky(c,'#F8B878','#FCE0AE');cloud(c,250,250);mountain(c,150,1180,500,330,'#A88BA0');ground(c,'#679F58');u=t-S[13]
    headline(c,'1753',u,y=300,size=210);j=ease((t-when('just',S[13]))/.45)
    calpage(c,560,730,430,'FEBRUARY' if j<.5 else 'MARCH','17' if j<.5 else '1',pop(u-.2)*(1-.25*math.sin(j*math.pi)),.02,'#2F66B0')
    if j>=.5: text(c,'11 DAYS GONE',560,1035,105,RED,scale=pop(t-when('just',S[13])-.35),rot=-.03)
    person(c,190,1210,.95,1,coat='#3E8E76',arm=(95,-300),mouth='open' if j>.5 else 'smile');person(c,920,1210,.95,-1,dress='#B5495B',hat='bride',hair='#5B3A21')
SC=[(S[0],A),(S[2],B),(S[4],Cc),(S[5],Dd),(S[7],Ee),(S[8],F),(S[10],G),(S[11],Hh),(S[13],I)]
def draw(c,t):
    [f for s,f in SC if s-.05<=t][-1](c,t)
    for a,b,s in CAP:
        if a<=t<b+.14: q=s
    if t<CAP[-1][1]+1: caption(c,q)
    if t>=S[11]: sources(c,SRC)
if __name__=='__main__':
    print(DUR,[round(x,1) for x in S])
    if 'full' in sys.argv:
        mix(D+'/v.wav',D+'/a.wav',DUR,pops=[s+.1 for s,_ in SC]+[when('30th',S[10])]);render(draw,DUR,D+'/a.wav',sys.argv[-1])
    else:
        ts=[S[0]+1.2,S[1]+2.4,S[2]+2.2,S[4]+3,S[5]+2.2,S[6]+1.6,S[7]+1.2,S[8]+2.6,S[9]+1,S[10]+2.6,S[11]+3,S[12]+1.3,S[13]+3.4]
        for i,t in enumerate(ts): frame(draw,t).write_to_png(f'{D}/k{i:02d}.png')
        subprocess.run(f'rm -f {D}/sheet.png; ffmpeg -v error -y -i {D}/k%02d.png -vf scale=300:-1,tile=7x2 -frames:v 1 {D}/sheet.png',shell=True)
