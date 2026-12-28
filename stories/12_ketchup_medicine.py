import sys,os,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit'))
from sbs import *
L=[("Ketchup was once sold as medicine. Sort of.",None),
("In 1834, a doctor made a wild claim about tomatoes.","In eighteen thirty four, a doctor made a wild claim about tomatoes."),
("He said they could treat diarrhea and indigestion.",None),
("And he handed out recipes, including ketchup.",None),
("It was a tough sell. Some Americans thought tomatoes were poison.",None),
("Then a merchant named Archibald Miles started selling tomato pills.",None),
("They were a hit. So a rival made tomato pills too.",None),
("Miles was furious.",None),
("But there was a catch.",None),
("The pills that were tested had no tomato in them.",None),
("They were basically laxatives.",None),
("Not great for diarrhea.",None),
("By the 1850s, the craze was over.","By the eighteen fifties, the craze was over."),
("The ketchup stayed.",None)]
def doc(c,x,y,s,f,**k): person(c,x,y,s,f,coat='#30384F',legs='#6B6472',hat='tophat',hatcol='#22252F',trim='#C94A3F',must=True,**k)
def miles(c,x,y,s,f,**k): person(c,x,y,s,f,coat='#3E7A5C',legs='#6E5A48',hat='short',hair='#8B4A25',**k)
def rival(c,x,y,s,f,**k): person(c,x,y,s,f,coat='#7A4A8C',legs='#54505F',hat='tophat',hatcol='#3A2D48',**k)
def shelf(c,y):
    c.rectangle(-10,y,W+20,34);fs(c,'#8A5A33')
def A(c,t,q):
    burst(c,540,800,'#F2B33D','#F8C157',t);b=pop(t-.05,.4);so=q.when('sort')
    bottle(c,540,1230,1.75*max(b,.01),'KETCHUP',sub='TAKE 2 DAILY');
    if t<so: headline(c,'MEDICINE?',t-.2,y=340,size=220,fill=WHITE)
    else: headline(c,'...SORT OF',t-so,y=340,size=200,fill=RED)
def B(c,t,q):
    sky(c,'#6DB4EA','#D4EEF9');cloud(c,820,520,.9);tree(c,120,1190,1.2);ground(c,'#79B85E');rrect(c,250,960,420,270,14,'#A86F3D');text(c,'DR. BENNETT',460,1095,86,WHITE,15,maxw=380)
    doc(c,460,1000,1,1,arm=(110,-410),mouth='open');b=math.sin(t*4)*8;tomato(c,592,560+b,62)
    if t<q.S[2]: headline(c,'1834',t-q.S[1],y=290,size=220)
    else:
        for i,(w,k) in enumerate((('DIARRHEA','diarrhea'),('INDIGESTION','indigestion'))): text(c,w,540,190+i*130,120,YEL if i else RED,scale=pop(t-q.when(k,q.S[2])),rot=(-.03,.03)[i])
    for i in range(3): person(c,830+i*95,1290+(i%2)*30,.62,-1,coat=('#B5495B','#3E6E9A','#8A6A3C')[i],hat=('short','cap','short')[i],hatcol='#6E4628',mouth='open' if i==1 else 'flat',blink=(t+i)%2.6<.12)
def Cc(c,t,q):
    sky(c,'#F3DDB8','#FAEED6');shelf(c,1180);c.rectangle(-10,1214,W+20,800);fs(c,'#B98050')
    c.save();c.translate(380,800);c.rotate(-.05);rrect(c,-240,-300,480,600,16,'#FFF9EA');text(c,'RECIPES',0,-225,100,'#17171C',0)
    for i,w in enumerate(('SAUCE','FRIED','PICKLES','KETCHUP')):
        g=pop(t-q.S[3]-.25-i*.28)
        if i<3: text(c,w,0,-100+i*95,74,'#7A6A58',0,scale=g)
        else: text(c,w,0,205,110,RED,16,scale=pop(t-q.when('ketchup',q.S[3])))
    c.restore();bottle(c,820,1180,1.05,'KETCHUP');tomato(c,650,1130,52)
    headline(c,"DOCTOR'S ORDERS",t-q.S[3],y=310,size=160)
def D(c,t,q):
    sky(c,'#3B4A6B','#7488A8');ground(c,'#4F6B4A');p=q.when('some',q.S[4]);tomato(c,540,900+math.sin(t*3)*8,190)
    for dx in(-62,62): ell(c,540+dx,890+math.sin(t*3)*8,24,28,WHITE,5);ell(c,540+dx,896+math.sin(t*3)*8,10,10,INK,0)
    person(c,170,1230,.95,1,coat='#8A6A3C',hat='short',mouth='sad',arm=(100,-330));person(c,915,1230,.95,-1,dress='#5B7FA8',hat='wig',hair='#3A2A20',mouth='sad',arm=(100,-330))
    if t<p: headline(c,'TOUGH SELL',t-q.S[4],y=380,size=190)
    else: headline(c,'POISON?',t-p,y=380,size=250,fill='#8FD14F')
def E(c,t,q):
    sky(c,'#F6B27A','#FCE3B4');shelf(c,800);r=t>=q.S[6];u=t-q.S[5]
    for i in range(5): bottle(c,130+i*205,800,.62*max(.001,pop(u-.3-i*.18)),'TOMATO',sub='PILLS')
    c.rectangle(-10,1140,W+20,60);fs(c,'#8A5A33');ground(c,'#A86F3D',1190)
    a=t>=q.S[7];miles(c,300 if not a else 330+math.sin(t*45)*5,1330,.95,1,arm=(110,-330) if a else None,mouth='open' if a else 'smile')
    rv=q.when('rival',q.S[6]) if r else 1e9
    if t>rv: rival(c,1080-ease((t-rv)/.5)*300,1330,.95,-1,mouth='smile',arm=(95,-250));bottle(c,1080-ease((t-rv)/.5)*300-100,1130,.36,'PILLS','#8A5AA8') 
    if a: headline(c,'FURIOUS',t-q.S[7],y=360,size=230,fill=RED)
    elif t>rv: headline(c,'COPYCAT!',t-rv,y=360,size=210)
    elif r: headline(c,'A HIT!',t-q.S[6],y=360,size=220)
    else: headline(c,'TOMATO PILLS',u,y=360,size=180)
def F(c,t,q):
    sky(c,'#3B325A','#6F5887');lx=t>=q.S[9];headline(c,'THE CATCH' if not lx else 'LAXATIVES' if t>=q.S[10] else 'NO TOMATO',(t-q.S[10]-.4 if t>=q.S[10] else t-q.S[9]-.8 if lx else t-q.S[8]),y=350,size=200,fill=RED if lx else YEL)
    bottle(c,330,1180,1.35,'TOMATO',sub='PILLS');x,y=740,800
    line(c,[(x+130,y+130),(x+230,y+260)],46);line(c,[(x+130,y+130),(x+230,y+260)],30,'#8A5A33');ell(c,x,y,200,200,'#DDF0F5',14)
    if lx: ell(c,x,y,130,72,'#F5F0E0');c.save();c.rectangle(x,y-80,140,160);c.clip();ell(c,x,y,130,72,'#7AA35A');c.restore();text(c,'?!',x,y,110,RED,scale=pop(t-q.S[9]-.8))
    else: ell(c,x,y,130,72,'#E5402F');ell(c,x-50,y-26,26,12,'#F7A79B',0)
    line(c,[(400,900),(x-205,y+20)],6,WHITE);
def G(c,t,q):
    sky(c,'#8CC8E0','#D8F0F5');ground(c,'#79B85E');c.rectangle(610,560,400,620);fs(c,'#E3C79A');poly(c,[(570,560),(810,400),(1050,560)],'#B5495B');rrect(c,700,860,190,320,10,'#6E4628');rrect(c,655,640,300,130,12,'#F8ECD0');text(c,'OUTHOUSE',805,705,84,'#17171C',0,maxw=260)
    f=(t-q.S[11])*1.3;person(c,-60+min(f*330,640),1230,1,1,coat='#8A6A3C',hat='short',walk=t*16,mouth='open',arm=(60,-190));headline(c,'UH OH',t-q.S[11],y=300,size=220,fill=RED)
def Hh(c,t,q):
    k=t>=q.S[13]
    if not k:
        sky(c,'#9AA4B5','#D5DAE2');shelf(c,1000);ground(c,'#7D6A5A',1190)
        for i in range(4): bottle(c,170+i*245,1000,.75,'TOMATO','#B98A80',sub='PILLS')
        c.save();c.translate(540,820);c.rotate(-.08);z=pop(t-q.S[12]-.7);c.scale(max(z,.001),max(z,.001));rrect(c,-330,-100,660,200,18,WHITE,9);text(c,'CLEARANCE',0,0,150,RED,0,maxw=590);c.restore();headline(c,'1850s',t-q.S[12],y=350,size=230)
    else:
        burst(c,540,820,'#E8463F','#F05A4F',t);bottle(c,540,1230,1.75,'KETCHUP',col='#B92A20');headline(c,'STILL HERE',t-q.S[13],y=340,size=200)
        doc(c,150,1290,.8,1,mouth='smile',arm=(100,-400))
st=Story('ketchup',L,[(0,A),(1,B),(3,Cc),(4,D),(5,E),(8,F),(11,G),(12,Hh)],'JSTOR Daily · Atlas Obscura · Mental Floss',8,pops=(2,6,7,9,10,13))
if __name__=='__main__': st.run(sys.argv)
