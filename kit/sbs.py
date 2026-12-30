"""Strange But Sourced drawing kit: 1080x1920 flat cartoon style, Kokoro am_michael voice."""
import cairocffi as C, math, random, subprocess, json, os, re
import numpy as np
W,H,FPS=1080,1920,30
INK=(.06,.06,.08);YEL='#FFC928';RED='#FF6B57';WHITE='#FFFFFF';SKIN='#F5CBA7'
def rgb(c):
    if isinstance(c,tuple): return c
    c=c.lstrip('#');return tuple(int(c[i:i+2],16)/255 for i in(0,2,4))
def ease(x): x=min(1,max(0,x));return 1-(1-x)**3
def pop(t,d=.32):
    x=min(1,max(0,t/d));return 0 if x<=0 else 1+2.2*(x-1)**3+1.2*(x-1)**2
def fs(c,fill,lw=6):
    if fill is not None: c.set_source_rgb(*rgb(fill));c.fill_preserve()
    if lw: c.set_source_rgb(*INK);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    c.new_path()
def poly(c,p,fill,lw=6):
    c.new_path();[c.line_to(*q) for q in p];c.close_path();fs(c,fill,lw)
def rrect(c,x,y,w,h,r,fill,lw=6):
    c.new_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path();fs(c,fill,lw)
def ell(c,x,y,rx,ry,fill,lw=6):
    c.new_path();c.save();c.translate(x,y);c.scale(rx,ry);c.arc(0,0,1,0,2*math.pi);c.restore();fs(c,fill,lw)
def line(c,pts,w,col=INK):
    c.new_path();[c.line_to(*p) for p in pts];c.set_source_rgb(*rgb(col));c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
def limb(c,pts,w,col): line(c,pts,w+12);line(c,pts,w,col)
def text(c,s,x,y,size,fill=WHITE,stroke=None,font='Anton',scale=1,rot=0,maxw=1000,bold=False):
    if scale<=0: return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(scale,scale)
    c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(size)
    e=c.text_extents(s)
    if e[2]>maxw: c.set_font_size(size*maxw/e[2]);e=c.text_extents(s)
    c.new_path();c.move_to(-e[2]/2-e[0],size*.38);c.text_path(s)
    if stroke is None: stroke=size*.17
    if stroke: c.set_source_rgb(*INK);c.set_line_width(stroke);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve()
    c.set_source_rgb(*rgb(fill));c.fill();c.restore()
def headline(c,s,t,y=470,size=190,fill=YEL,rot=0): text(c,s,W/2,y,size,fill,scale=pop(t),rot=rot,maxw=960)
def sky(c,a,b):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*rgb(a));g.add_color_stop_rgb(.65,*rgb(b));c.set_source(g);c.paint()
def ground(c,col,y=1180): c.rectangle(-10,y,W+20,H-y+20);fs(c,col)
def cloud(c,x,y,s=1):
    c.set_source_rgb(1,1,1)
    for dx,dy,r in((-70,0,42),(0,-28,64),(68,0,44)): c.arc(x+dx*s,y+dy*s,r*s,0,7);c.fill()
    c.rectangle(x-72*s,y-5*s,142*s,47*s);c.fill()
def mountain(c,x,y,w,h,col):
    poly(c,[(x-w/2,y),(x,y-h),(x+w/2,y)],col);k=.32
    poly(c,[(x,y-h),(x+w/2*k,y-h+h*k),(x+w*.06,y-h*(1-k)-h*.05),(x,y-h*(1-k)+h*.08),(x-w*.07,y-h*(1-k)-h*.05),(x-w/2*k,y-h+h*k)],WHITE)
def tree(c,x,y,s=1,col='#2B6B52'):
    c.rectangle(x-14*s,y-50*s,28*s,60*s);fs(c,'#6E4628')
    for i in range(3): ww=(115-26*i)*s;yy=y-40*s-i*82*s;poly(c,[(x-ww,yy),(x,yy-135*s),(x+ww,yy)],col)
def person(c,x,y,s=1,face=1,coat='#2B4390',legs='#5A6078',hat='tricorne',hair='#5B3A21',mouth='smile',must=False,walk=None,arm=None,arm2=None,dress=None,blink=False,trim=YEL,hatcol='#22252F',bob=0):
    """feet at (x,y); about 490px tall at s=1. face 1=right, -1=left. arm=(dx,dy) hand target."""
    c.save();c.translate(x,y);c.scale(face*s,s)
    sw=0 if walk is None else math.sin(walk)*34
    if dress:
        poly(c,[(-52,-300),(52,-300),(118,-8),(-118,-8)],dress)
    else:
        for d,o in((-sw,-24),(sw,24)):
            limb(c,[(o*.8,-130),(o+d,-22)],34,legs);ell(c,o+d+10,-12,34,16,'#1B1718')
    c.translate(0,-bob)
    if arm2 is None: arm2=(-78,-160)
    limb(c,[(-46,-285),(-76,-225),arm2],30,dress or coat);ell(c,arm2[0],arm2[1],17,17,SKIN,5)
    if not dress:
        poly(c,[(-52,-312),(52,-312),(68,-115),(-68,-115)],coat)
        for i in range(3): ell(c,22,-280+i*36,6,6,trim,3)
        c.rectangle(-65,-176,130,18);fs(c,'#17171C',3);c.rectangle(4,-180,24,26);fs(c,trim,4)
    else: poly(c,[(-52,-312),(52,-312),(46,-200),(-46,-200)],dress)
    if arm is None: arm=(78,-165)
    limb(c,[(38,-285),((38+arm[0])/2+18,(-285+arm[1])/2+22),arm],30,dress or coat);ell(c,arm[0],arm[1],18,18,SKIN,5)
    if hat in('bride','wig'):
        ell(c,-14,-368,66,72,hair)
    ell(c,0,-368,60,60,SKIN)
    if hat=='bride':
        c.new_path();c.arc(0,-374,62,math.pi*1.02,math.pi*1.92);c.close_path();fs(c,hair)
        poly(c,[(-34,-425),(-44,-470),(-18,-446),(0,-482),(18,-446),(44,-470),(34,-425)],YEL)
    elif hat=='wig':
        c.new_path();c.arc(0,-374,62,math.pi*1.0,math.pi*1.85);c.close_path();fs(c,hair)
    elif hat=='tricorne':
        c.new_path();c.move_to(-92,-402);c.curve_to(-60,-392,60,-392,96,-408);c.curve_to(74,-470,40,-462,6,-476);c.curve_to(-34,-462,-74,-470,-92,-402);c.close_path();fs(c,hatcol)
        line(c,[(-72,-414),(0,-406),(76,-418)],7,trim)
    elif hat=='crown':
        ell(c,-30,-352,40,62,hair);ell(c,0,-368,58,58,SKIN)
        poly(c,[(-52,-408),(-62,-478),(-28,-446),(0,-494),(28,-446),(62,-478),(52,-408)],YEL)
        for q in(-30,0,30): ell(c,q,-424,7,7,RED,3)
    elif hat=='helmet':
        c.new_path();c.arc(0,-380,66,math.pi,2*math.pi);c.close_path();fs(c,hatcol);rrect(c,-74,-392,148,20,8,hatcol,5);line(c,[(34,-380),(34,-345)],10,hatcol)
    elif hat=='tophat':
        rrect(c,-46,-530,92,112,8,hatcol);rrect(c,-80,-424,160,20,9,hatcol);c.rectangle(-46,-448,92,20);fs(c,trim,3)
    elif hat=='cap':
        ell(c,-6,-418,74,30,hatcol);line(c,[(-50,-432),(-86,-476)],9,trim)
    elif hat=='short':
        c.new_path();c.arc(0,-374,63,math.pi*1.02,math.pi*1.95);c.close_path();fs(c,hair)
    for ex in(12,40):
        if blink: line(c,[(ex-8,-374),(ex+8,-374)],5)
        else: c.arc(ex,-374,7,0,7);c.set_source_rgb(*INK);c.fill()
    c.new_path()
    if mouth=='smile': c.arc(26,-350,16,.2,math.pi-.2)
    elif mouth=='sad': c.arc_negative(26,-326,16,-.2,math.pi+.2)
    elif mouth=='flat': c.move_to(12,-340);c.line_to(42,-340)
    if mouth in('smile','sad','flat'): c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    if mouth=='open': ell(c,28,-336,12,14,'#7A2222',4)
    if must: ell(c,14,-350,16,8,'#4A2C1A',3);ell(c,40,-350,16,8,'#4A2C1A',3)
    c.restore()
def calpage(c,x,y,w,top,big,scale=1,rot=0,col='#E8463F',bigcol='#17171C',sub=None):
    if scale<=0:return
    h=w*1.08;c.save();c.translate(x,y);c.rotate(rot);c.scale(scale,scale)
    rrect(c,-w/2,-h/2,w,h,20,WHITE);c.save();c.rectangle(-w/2,-h/2,w,h*.3);c.clip();rrect(c,-w/2,-h/2,w,h,20,col);c.restore();line(c,[(-w/2,-h*.2),(w/2,-h*.2)],6)
    for q in(-.27,.27): line(c,[(q*w,-h/2-18),(q*w,-h/2+18)],16);line(c,[(q*w,-h/2-18),(q*w,-h/2+18)],6,'#AAAABB')
    text(c,top,0,-h*.345,w*.19,WHITE,w*.03,maxw=w*.86);text(c,big,0,h*.12,w*.52,bigcol,0,maxw=w*.8)
    if sub: text(c,sub,0,h*.42,w*.1,'#555555',0,maxw=w*.85)
    c.restore()
def burst(c,x,y,a,b,t=0,n=14):
    c.set_source_rgb(*rgb(a));c.paint();c.set_source_rgb(*rgb(b))
    for i in range(n):
        q=2*math.pi*i/n+t*.12;c.move_to(x,y);c.line_to(x+2200*math.cos(q),y+2200*math.sin(q));c.line_to(x+2200*math.cos(q+math.pi/n),y+2200*math.sin(q+math.pi/n));c.close_path();c.fill()
_R=random.Random(4);_S=[(_R.random()*W,_R.random()*H,_R.uniform(4,10),_R.uniform(90,190)) for _ in range(70)]
def snow(c,t):
    c.set_source_rgba(1,1,1,.95)
    for x,y,r,v in _S: c.arc((x+math.sin(t+y)*20)%W,(y+v*t)%H,r,0,7);c.fill()
def caption(c,s): text(c,s.upper(),W/2,1455,112,WHITE,24,maxw=940)
def sources(c,s): text(c,'Sources: '+s,W/2,1565,31,WHITE,7,font='Inter',bold=True,maxw=960)

def chunks(line,t0,t1,n=17):
    """caption chunks, timed by letter count inside the spoken line; write Mrs._Name to keep words together"""
    out=[];cur=''
    for w in line.split():
        if cur and(len(cur)+1+len(w)>n or cur[-1] in'.?!'): out.append(cur);cur=w
        else: cur=(cur+' '+w).strip()
    out.append(cur)
    if len(out)>1 and len(out[-1])<8 and out[-2][-1] not in'.?!':
        ws=out[-2].split()
        if len(ws)>1: out[-1]=ws[-1]+' '+out[-1];out[-2]=' '.join(ws[:-1])
    L=[len(re.sub(r'\d',"xxxx",q))+2 for q in out];r=[];t=t0
    for q,l in zip(out,L): d=(t1-t0)*l/sum(L);r.append((t,t+d,q.rstrip('.,').replace('_',' ')));t+=d
    return r
def voice(lines,out,model=os.environ.get('KOKORO','/home/claude/tts'),speed=1.12,gap=.14):
    """lines: [(caption, spoken or None)] -> [[start,end,caption]]"""
    import soundfile as sf;from kokoro_onnx import Kokoro
    k=Kokoro(model+'/kokoro-v1.0.onnx',model+'/voices-v1.0.bin');A=[];T=[];t=0
    for cap,sp in lines:
        a,sr=k.create(sp or cap,voice='am_michael',speed=speed,lang='en-us');i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-300):i[-1]+1400]
        T.append([t,t+len(a)/sr,cap]);A+=[a,np.zeros(int(sr*gap))];t+=len(a)/sr+gap
    sf.write(out,np.concatenate(A),sr);return T
def mix(voicef,out,dur,pops=(),chords=((57,60,64),(53,57,60),(55,59,62),(52,55,59)),beat=.5):
    """original plucked bed + pops, under the voice"""
    import soundfile as sf
    sr=48000;n=int(dur*sr);b=np.zeros(n+sr)
    def add(t,f,a,d):
        i=int(t*sr)
        if i>=n:return
        q=np.arange(int(.6*sr))/sr;s=a*np.exp(-q*d)*(np.sin(2*np.pi*f*q)+.35*np.sin(4*np.pi*f*q)*np.exp(-q*6));e=min(len(b),i+len(s));b[i:e]+=s[:e-i]
    for j in range(int(dur/beat*2)):
        ch=chords[(j//16)%len(chords)];t=j*beat/2
        if j%4==0: add(t,440*2**((ch[0]-12-69)/12),.075,5)
        if j%4==2 or j%8==5: [add(t,440*2**((m-69)/12),.028,9) for m in ch]
    for t in pops:
        i=int(t*sr);q=np.arange(int(.09*sr))/sr;s=.13*np.exp(-q*45)*np.sin(2*np.pi*(380*q+2600*q*q));b[i:i+len(s)]+=s
    sf.write('/tmp/bed.wav',b[:n],sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i',voicef,'-i','/tmp/bed.wav','-filter_complex',f'[0]aresample=48000,apad[a];[a][1]amix=2:normalize=0,atrim=0:{dur},loudnorm=I=-15.5:TP=-1.5:LRA=7,aresample=48000,afade=t=out:st={dur-.3:.2f}:d=0.3','-ac','1','-c:a','pcm_s16le',out],check=True)
def frame(draw,t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);draw(c,t);return s
def _part(a):
    draw,t0,n,out=a;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(bytes(frame(draw,t0+i/FPS).get_data()))
    p.stdin.close();assert p.wait()==0
def render(draw,dur,audio,out,jobs=2):
    from multiprocessing import get_context
    N=round(dur*FPS);k=N//jobs+1;P=[(draw,i*k/FPS,min(k,N-i*k),f'/tmp/p{i}.mp4') for i in range(jobs)]
    with get_context('fork').Pool(jobs) as pool: pool.map(_part,P)
    open('/tmp/l.txt','w').write(''.join(f"file '/tmp/p{i}.mp4'\n" for i in range(jobs)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/l.txt','-i',audio,'-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],check=True)

def bucket(c,x,y,s=1,rot=0):
    """wooden bucket, base centre at (x,y)"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.new_path();c.arc(0,-150,92,math.pi,2*math.pi);c.set_source_rgb(*INK);c.set_line_width(18);c.stroke_preserve();c.set_source_rgb(*rgb('#9AA0AC'));c.set_line_width(8);c.stroke()
    poly(c,[(-100,-150),(100,-150),(78,0),(-78,0)],'#A86F3D')
    for q in(-50,0,50): line(c,[(q,-146),(q*.8,-4)],4)
    for yy,w in((-118,96),(-36,84)): c.rectangle(-w,yy,2*w,18);fs(c,'#9AA0AC',5)
    ell(c,0,-150,100,20,'#6E4628');c.restore()
def castle(c,x,y,s=1,col='#C9C2B4',flag=RED):
    c.save();c.translate(x,y);c.scale(s,s)
    c.rectangle(-190,-260,380,260);fs(c,col)
    for q in range(5): c.rectangle(-190+q*84,-300,44,42);fs(c,col)
    for q in(-230,150):
        c.rectangle(q,-380,90,380);fs(c,col)
        for i in range(2): c.rectangle(q+i*56,-420,34,42);fs(c,col)
        rrect(c,q+30,-310,30,70,14,'#3C3A55',5)
    c.new_path();c.move_to(-55,0);c.line_to(-55,-110);c.arc(0,-110,55,math.pi,2*math.pi);c.line_to(55,0);c.close_path();fs(c,'#5A3820')
    line(c,[(0,-300),(0,-470)],8);poly(c,[(4,-470),(110,-435),(4,-400)],flag);c.restore()
def tomato(c,x,y,r):
    ell(c,x,y,r*1.08,r*.95,'#E5402F');c.save();c.translate(x,y-r*.8)
    for i in range(5): q=math.pi*(.1+.2*i);poly(c,[(-r*.12,0),(math.cos(q)*r*.6,math.sin(q)*r*.32-r*.08),(r*.12,0)],'#4C9A4B',4)
    line(c,[(0,0),(r*.08,-r*.32)],9,'#356E36');c.restore()
def bottle(c,x,y,s=1,label='',col='#E5402F',sub=None):
    """bottle, base centre at (x,y), 420px tall"""
    c.save();c.translate(x,y);c.scale(s,s)
    rrect(c,-42,-420,84,60,10,'#F4F0E6');rrect(c,-34,-364,68,90,8,col);rrect(c,-110,-300,220,300,46,col);rrect(c,-100,-225,200,150,10,'#F8ECD0')
    text(c,label,0,-165 if sub else -150,60,'#17171C',0,maxw=180)
    if sub: text(c,sub,0,-110,34,'#8A3A2A',0,maxw=175)
    c.restore()
class Story:
    """lines: [(caption, spoken or None)]; scenes: [(line index, draw(c,t,story))]. Times: st.S[i]; st.when('word',from_time)."""
    def __init__(self,name,lines,scenes,src,src_from,pops=()):
        self.d='/tmp/sbs_'+name;os.makedirs(self.d,exist_ok=True);import hashlib
        key=hashlib.md5(json.dumps(lines).encode()).hexdigest()[:8];tj=f'{self.d}/{key}.json';self.v=f'{self.d}/{key}.wav'
        if not os.path.exists(tj): T=voice(lines,self.v);json.dump(T,open(tj,'w'))
        T=json.load(open(tj));self.S=[x[0] for x in T];self.dur=round(T[-1][1]+1,2);self.cap=[q for x in T for q in chunks(x[2],x[0],x[1])]
        self.scenes=[(self.S[i],f) for i,f in scenes];self.src=src;self.sf=self.S[src_from];self.pops=[self.S[i]+.1 for i in pops]
    def when(self,w,after=0): return next(a for a,b,s in self.cap if a>=after-.01 and w.lower() in s.lower())
    def draw(self,c,t):
        [f for s,f in self.scenes if s-.05<=t][-1](c,t,self);caption(c,[s for a,b,s in self.cap if a<=t+.001][-1])
        if t>=self.sf: sources(c,self.src)
    def run(self,argv):
        print('duration',self.dur,'lines',[round(x,1) for x in self.S])
        if 'full' in argv:
            mix(self.v,self.d+'/a.wav',self.dur,pops=[s+.1 for s,_ in self.scenes]+self.pops);render(self.draw,self.dur,self.d+'/a.wav',argv[-1])
        else:
            E=self.S[1:]+[self.dur];ts=[]
            for a,b in zip(self.S,E): ts+=[a+(b-a)*.82]
            for f in os.listdir(self.d):
                if f.endswith('.png'): os.remove(f'{self.d}/{f}')
            for i,t in enumerate(ts): frame(self.draw,t).write_to_png(f'{self.d}/k{i:02d}.png')
            n=(len(ts)+1)//2;subprocess.run(['ffmpeg','-v','error','-y','-i',self.d+'/k%02d.png','-vf',f'scale=300:-1,tile={n}x2','-frames:v','1',self.d+'/sheet.png']);print(self.d+'/sheet.png')

# --- props added with story 13 (after Story so older stories are unaffected) ---
def win(c,x,y,w,h,glass='#BFE0EA'):
    """sash window, top-left at (x,y)"""
    c.rectangle(x,y,w,h);fs(c,glass);line(c,[(x+w/2,y),(x+w/2,y+h)],6,'#F6F1E6');line(c,[(x,y+h/2),(x+w,y+h/2)],6,'#F6F1E6');c.rectangle(x,y,w,h);fs(c,None,8);c.rectangle(x-8,y+h,w+16,16);fs(c,'#EFE6D3',5)
def townhouse(c,x,y,s=1,num='54',col='#C9835F',door='#2F6B57',glass='#BFE0EA',opened=False,step=True):
    """Georgian terrace house, base centre at (x,y), 460 wide, 660 tall"""
    c.save();c.translate(x,y);c.scale(s,s);c.rectangle(-230,-640,460,640);fs(c,col)
    c.set_source_rgba(0,0,0,.10)
    for r in range(18):
        for k in range(6): c.rectangle(-222+k*80+(r%2)*36,-628+r*35,44,8);c.fill()
    c.rectangle(-244,-672,488,36);fs(c,'#EFE6D3');c.rectangle(-230,-350,460,16);fs(c,'#EFE6D3',5)
    for q in(-190,-45,100): win(c,q,-580,90,170,glass)
    for q in(-200,112): win(c,q,-270,88,150,glass)
    c.new_path();c.arc(0,-250,72,math.pi,2*math.pi);c.close_path();fs(c,'#F6E3A8' if opened else glass);line(c,[(0,-250),(0,-318)],5)
    c.rectangle(-72,-250,144,250);fs(c,'#33251F' if opened else door)
    if not opened:
        for dx in(-54,8):
            for yy,hh in((-160,60),(-80,62)): c.rectangle(dx,yy,46,hh);fs(c,None,4)
        text(c,num,0,-205,58,YEL,9);ell(c,54,-112,8,8,YEL,4)
    if step: c.rectangle(-95,-14,190,20);fs(c,'#EFE6D3',5)
    c.restore()
def envelope(c,x,y,s=1,rot=0,seal=RED):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rrect(c,-90,-58,180,116,8,'#FFF6DF');line(c,[(-86,-54),(0,14),(86,-54)],5);ell(c,0,14,19,19,seal,5);c.restore()
def cake(c,x,y,s=1):
    """tiered wedding cake, base centre at (x,y)"""
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,130,18,'#C9D0DC')
    for w,yy,h in((105,-80,80),(74,-150,70),(44,-210,60)):
        rrect(c,-w,yy,2*w,h,10,'#FFFDF6')
        for i in range(int(w/22)): c.new_path();c.arc(-w+22+i*44 if w>44 else -22+i*44,yy+6,20,0,math.pi);c.close_path();fs(c,'#F7B6C2',4)
    ell(c,0,-226,17,17,RED,5);c.restore()
def pipeorgan(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-180,-330,360,330,14,'#7A4A2A')
    for i in range(9):
        h=150+abs(4-i)*-18+70;q=-150+i*37.5;rrect(c,q-14,-350-(h-150),28,h+20,12,'#E9C04A',5);c.rectangle(q-6,-165,12,16);fs(c,'#17171C',0)
    c.rectangle(-190,-130,380,26);fs(c,'#F8F4EA')
    for i in range(14): c.rectangle(-178+i*27,-130,9,15);c.set_source_rgb(*INK);c.fill()
    c.restore()
def cart(c,x,y,s=1,t=0,load='#2A2A31',col='#8A5A33',label=''):
    """goods wagon heaped with a load, wheels on (x,y)"""
    c.save();c.translate(x,y);c.scale(s,s)
    for i,(q,r) in enumerate(((-150,50),(-90,66),(-20,78),(55,70),(125,54),(-50,60),(90,60))): ell(c,q,-215-(i%3)*12,r,r*.8,load)
    poly(c,[(-230,-215),(230,-215),(200,-80),(-200,-80)],col);text(c,label,0,-148,80,WHITE,14,maxw=340)
    for q in(-125,125):
        ell(c,q,-62,62,62,'#5A3820');ell(c,q,-62,44,44,'#D9B98A',5)
        for k in range(4): a=t*5+k*math.pi/4;line(c,[(q-44*math.cos(a),-62-44*math.sin(a)),(q+44*math.cos(a),-62+44*math.sin(a))],7,'#5A3820')
    c.restore()

# --- props added with story 14 ---
def gasballoon(c,x,y,r,fill=1.0,a='#D9503F',b='#F6E7C1',t=0,label='',ropes=True,basket=True,sag=0):
    """gas balloon, envelope centre at (x,y), radius r; fill 1 = full, 0 = limp heap on y+r*1.45"""
    f=max(.05,fill);by=y+r*1.45;cy=by-(by-y)*f;w=r*(1+.35*(1-f));h=r*1.08*f+r*.12*(1-f)
    wob=(1-f)*math.sin(t*9)*r*.05
    def path():
        c.new_path();c.move_to(x-r*.13,by);c.curve_to(x-r*.35,cy+h*1.0,x-w*1.02,cy+h*.75,x-w,cy);c.curve_to(x-w,cy-h*1.32+wob,x+w,cy-h*1.32-wob,x+w,cy);c.curve_to(x+w*1.02,cy+h*.75,x+r*.35,cy+h*1.0,x+r*.13,by);c.close_path()
    c.save();path();c.clip();c.set_source_rgb(*rgb(b));c.paint()
    for k in range(-3,4,2):
        u0,u1=(k-.5)/3.5,(k+.5)/3.5;c.new_path();c.move_to(x+u0*r*.2,by);c.curve_to(x+u0*w*1.5,cy+h*.7,x+u0*w*1.6,cy-h*.6,x,cy-h*1.05);c.curve_to(x+u1*w*1.6,cy-h*.6,x+u1*w*1.5,cy+h*.7,x+u1*r*.2,by);c.close_path();c.set_source_rgb(*rgb(a));c.fill()
    c.set_source_rgba(0,0,0,.13);c.new_path();c.arc(x+w*1.0,cy+h*.25,w*.95,0,7);c.fill()
    c.set_source_rgba(.06,.06,.08,.35);c.set_line_width(max(2,r*.012))
    for k in range(-6,7): c.new_path();c.move_to(x+k*r*.02,cy-h);c.curve_to(x+k*w*.24,cy-h*.5,x+k*w*.24,cy+h*.5,x+k*r*.03,by);c.stroke()
    for k in range(-3,4): c.new_path();c.move_to(x-w,cy+k*h*.27);c.curve_to(x-w*.4,cy+k*h*.27+h*.16,x+w*.4,cy+k*h*.27+h*.16,x+w,cy+k*h*.27);c.stroke()
    c.restore();path();c.set_source_rgb(*INK);c.set_line_width(max(5,r*.035));c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    if label and f>.6: text(c,label,x,cy-h*.02,r*.36,WHITE,r*.07,maxw=w*1.6)
    if basket:
        if ropes:
            for k in(-1,-.35,.35,1): line(c,[(x+k*r*.2,by-r*.02),(x+k*r*.3,by+r*.5)],max(4,r*.025))
        gbasket(c,x,by+r*.82,r/300)
def gbasket(c,x,y,s=1,rot=0,burn=0):
    """wicker car, base centre at (x,y), 200 wide, 110 tall"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);poly(c,[(-104,-110),(104,-110),(88,0),(-88,0)],'#B98046' if not burn else '#5A3A28')
    c.save();c.new_path();[c.line_to(*q) for q in((-104,-110),(104,-110),(88,0),(-88,0))];c.clip()
    for i in range(4):
        for k in range(-5,6): line(c,[(k*22+(i%2)*11,-96+i*28),(k*22+(i%2)*11+10,-84+i*28)],5,'#7A4E27' if not burn else '#2A1B14')
    c.restore();rrect(c,-112,-122,224,22,10,'#8A5A33' if not burn else '#3A261B');c.restore()
def flames(c,x,y,s=1,t=0):
    """cartoon fire, base centre at (x,y)"""
    for col,k in(('#F0652F',1),('#FFB52E',.68),('#FFF0A0',.36)):
        c.new_path();c.move_to(x-120*s*k,y)
        for i in range(5):
            px=x+(-120+i*48+24)*s*k;hh=(150+70*math.sin(t*11+i*2.1)+(60 if i==2 else 0))*s*k
            c.line_to(px,y-hh);c.line_to(px+24*s*k,y-hh*.42)
        c.line_to(x+120*s*k,y);c.close_path();fs(c,col,6 if k==1 else 0)
_CC=('#B5495B','#3E6E9A','#8A6A3C','#4E8060','#6B5A86','#4A4A58','#A8663A');_SK=('#F5CBA7','#EDBd95'.upper(),'#E3B088')
def crowdface(c,x,y,s,i,t=0,mood='happy',arms=False,bh=170):
    """cheap bust for crowds, chin near (x,y); bh = how far the body runs down"""
    b=abs(math.sin(t*(6 if mood=='angry' else 3)+i*1.7))*12*s;y-=b;co=_CC[i%7]
    c.save();c.translate(x,y);c.scale(s,s)
    if arms and i%2==0: q=math.sin(t*8+i)*14;limb(c,[(44,60),(70,-10),(62+q,-90)],20,co);ell(c,62+q,-94,15,15,SKIN,5)
    c.new_path();hw=72+min(46,max(0,bh-170)*.5);c.move_to(-hw,bh);c.line_to(-hw,420 if bh>170 else 170);c.line_to(-72,150);c.curve_to(-74,40,-40,26,0,26);c.curve_to(40,26,74,40,72,150);c.line_to(hw,420 if bh>170 else 170);c.line_to(hw,bh);c.close_path();fs(c,co)
    if bh>170:
        line(c,[(0,44),(0,bh)],5);line(c,[(-50,120),(-64,330)],5);line(c,[(50,120),(64,330)],5)
        for j in range(4): ell(c,14,90+j*62,6,6,'#F0D9A0',3)
    h=i%4
    if h==2: ell(c,0,-24,62,62,'#8FB6D6');line(c,[(-30,34),(0,48),(30,34)],9,'#F6F1E6')
    ell(c,0,-14,44,46,_SK[i%3])
    if h==0: rrect(c,-34,-128,68,78,6,'#2A2A33');rrect(c,-58,-58,116,15,7,'#2A2A33')
    elif h==1: ell(c,-4,-50,54,20,'#5C4632')
    elif h==2: c.new_path();c.arc(0,-30,42,math.pi*1.02,math.pi*1.98);c.close_path();fs(c,'#5B3A21')
    else: c.new_path();c.arc(0,-46,34,math.pi,2*math.pi);c.close_path();fs(c,'#6E4B33');rrect(c,-52,-52,104,12,6,'#6E4B33')
    for e in(-15,15): ell(c,e,-16,5,6,INK,0)
    if mood=='angry': line(c,[(-26,-32),(-8,-25)],6);line(c,[(26,-32),(8,-25)],6);ell(c,0,10,13,10+3*math.sin(t*9+i),'#7A2222',4)
    elif mood=='happy': c.new_path();c.arc(0,2,13,.2,math.pi-.2);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    else: line(c,[(-9,12),(9,12)],5)
    c.restore()
def crowd(c,y0,rows,t=0,mood='happy',s0=.45,ds=.16,arms=False,seed=0,dx=0):
    """rows of busts from back (y0) to front, filling the width"""
    y=y0
    for r in range(rows):
        s=s0+ds*r;st=int(150*s);n=W//st+3
        for i in range(n): crowdface(c,-st+(i+.5*(r%2))*st+dx*s,y,s,(i*5+r*3+seed)%84,t,mood,arms,1500 if r==rows-1 else 170)
        y+=int(150*s)
