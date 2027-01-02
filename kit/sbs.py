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

# --- props added with story 15 ---
def moonland(c,y,t=0,a='#B9B4D6',b='#9A94C2',dx=0,crag=True):
    """lunar surface from y down, with crags and craters; dx scrolls it"""
    if crag:
        for i in range(7):
            x=(i*230-dx*.5)%1610-230;h=(210,330,150,280,370,190,260)[i];poly(c,[(x-150,y+40),(x-70,y-h*.6),(x-20,y-h),(x+30,y-h*.7),(x+150,y+40)],'#7E78AE' if i%2 else '#8C86BA',7)
    c.new_path();c.move_to(-20,y+20);c.curve_to(250,y-40,420,y+40,640,y);c.curve_to(820,y-35,960,y+25,W+20,y-10);c.line_to(W+20,H+20);c.line_to(-20,H+20);c.close_path();fs(c,a,8)
    for i,(cx,cy,r) in enumerate(((140,90,70),(430,190,100),(800,110,80),(980,260,90),(230,330,85),(650,390,110),(60,520,80),(940,560,100))):
        x=(cx-dx+200)%1500-200;ell(c,x,y+cy,r,r*.32,b,5);c.new_path();c.save();c.translate(x,y+cy+r*.07);c.scale(r*.8,r*.2);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*rgb('#837DB0'));c.fill()
def stars(c,t,n=60,y1=1200,seed=2):
    r=random.Random(seed)
    for i in range(n):
        c.new_path();c.arc(r.uniform(0,W),r.uniform(0,y1),r.uniform(2,5.5),0,7);c.set_source_rgba(1,1,1,.55+.4*math.sin(t*3+i*1.9));c.fill()
def planet(c,x,y,r):
    """Earth, seen from the moon"""
    ell(c,x,y,r,r,'#4B93D6',8);c.save();c.new_path();c.arc(x,y,r-4,0,7);c.clip()
    for q in(((-.7,-.5),(-.1,-.75),(.1,-.3),(-.2,0),(-.05,.45),(-.35,.7),(-.55,.1)),((.35,-.6),(.95,-.5),(.8,.1),(.55,.5),(.3,.05))): poly(c,[(x+a*r,y+b*r) for a,b in q],'#69B26A',5)
    c.restore()
def beaver(c,x,y,s=1,face=1,walk=None,baby=False,arm=None,arm2=None,mouth='smile',blink=False,fur='#9A6236',look=0):
    """upright tail-less moon beaver, feet at (x,y), about 330 tall"""
    c.save();c.translate(x,y);c.scale(face*s,s);sw=0 if walk is None else math.sin(walk)*26;by=0 if walk is None else -abs(math.cos(walk))*8
    for d,o in((-sw,-38),(sw,38)): ell(c,o+d+12,-12,42,17,'#5E3A22',6)
    c.translate(0,by)
    if arm2 is None: arm2=(-104,-105)
    limb(c,[(-62,-165),arm2],28,fur);ell(c,0,-108,98,104,fur,7);ell(c,14,-96,64,76,'#D9A878',0)
    for ex in(-54,50): ell(c,ex,-306,23,23,fur,6);ell(c,ex,-304,10,10,'#D9A878',0)
    ell(c,0,-246,80,74,fur,7);ell(c,26,-222,48,36,'#D9A878',5)
    if mouth=='open': ell(c,31,-192,24,22,'#7A2222',5)
    rrect(c,16,-205,15,30,3,WHITE,4);rrect(c,31,-205,15,30,3,WHITE,4);ell(c,32,-240,17,12,'#2A1B14',0)
    for ex in(-8,48):
        if blink: line(c,[(ex-9,-268),(ex+9,-268)],6)
        else: ell(c,ex,-268,9,11,INK,0);ell(c,ex+3+look,-272,3,3,WHITE,0)
    if baby:
        ell(c,46,-112,54,42,'#F2E3C4',6);ell(c,82,-142,34,32,'#B97B49',6);ell(c,62,-168,10,10,'#B97B49',5);ell(c,102,-166,10,10,'#B97B49',5);ell(c,76,-146,5,6,INK,0);ell(c,98,-146,5,6,INK,0);rrect(c,82,-132,10,12,2,WHITE,3);limb(c,[(56,-168),(18,-108),(84,-88)],28,fur)
    else:
        if arm is None: arm=(104,-105)
        limb(c,[(58,-168),arm],28,fur);ell(c,arm[0],arm[1],15,15,'#5E3A22',5)
    c.restore()
def moonhut(c,x,y,s=1,t=0,smoke=True):
    """domed hut, base centre (x,y)"""
    c.save();c.translate(x,y);c.scale(s,s)
    if smoke:
        for i in range(5): f=(t*.35+i*.2)%1;ell(c,70+math.sin(f*7+i)*18,-300-f*260,18+f*34,16+f*28,'#E9E6F6',4)
    rrect(c,46,-310,48,110,8,'#6E4628');c.new_path();c.move_to(-190,0);c.curve_to(-180,-330,180,-330,190,0);c.close_path();fs(c,'#A87A4E',8)
    for r in range(3): 
        for k in range(-2,3): line(c,[(k*58+(r%2)*26-26,-60-r*66),(k*58+(r%2)*26+14,-68-r*66)],7,'#7A5432')
    c.new_path();c.move_to(-54,0);c.line_to(-54,-80);c.arc(0,-80,54,math.pi,2*math.pi);c.line_to(54,0);c.close_path();fs(c,'#3A2418',7);c.restore()
def moongoat(c,x,y,s=1,face=1,t=0):
    """blue one-horned goat, feet at (x,y)"""
    c.save();c.translate(x,y);c.scale(face*s,s);B='#6F8FC9'
    for i,q in enumerate((-86,-48,56,92)): limb(c,[(q,-120),(q+math.sin(t*9+i*1.6)*22,-6)],20,B)
    line(c,[(-120,-190),(-150,-226)],22);line(c,[(-120,-190),(-150,-226)],10,B);ell(c,0,-160,128,72,B,7);limb(c,[(98,-190),(134,-262)],44,B)
    ell(c,120,-318,16,34,B,5);poly(c,[(150,-322),(178,-440),(186,-318)],'#F0D27A',6);line(c,[(160,-352),(182,-346)],4);line(c,[(168,-388),(181,-384)],4)
    ell(c,164,-282,58,40,B,7);ell(c,206,-268,24,22,'#A9BFE4',5);poly(c,[(170,-246),(204,-248),(182,-192)],WHITE,5);ell(c,172,-292,8,9,INK,0);ell(c,214,-272,4,4,INK,0);c.restore()
def batfolk(c,x,y,s=1,face=1,t=0,fly=False,arm=None,arm2=None,mouth='open',i=0):
    """original small coppery winged moon person, feet at (x,y), about 330 tall"""
    K='#C8703A';c.save();c.translate(x,y);c.scale(face*s,s);f=math.sin(t*9+i) if fly else -.55+.06*math.sin(t*2+i)
    for m in(-1,1):
        tx,ty=m*(235 if fly else 135),-215-f*(120 if fly else 70)
        c.new_path();c.move_to(m*30,-200);c.line_to(m*120*(1 if fly else .7),ty-60);c.line_to(tx,ty);c.curve_to(tx-m*20,ty+70,tx-m*60,ty+60,tx-m*70,ty+110);c.curve_to(tx-m*100,ty+80,m*80,-110,m*30,-90);c.close_path();fs(c,'#E3A46F',7);line(c,[(m*30,-195),(tx-m*70,ty+105)],5)
    for o in(-24,24): limb(c,[(o,-90),(o+(math.sin(t*4+o)*10 if fly else 0),-10)],26,K);ell(c,o+9,-7,24,12,'#8A4A24',5)
    ell(c,0,-145,54,74,K,7);ell(c,0,-140,30,46,'#E3A46F',0)
    if arm is None: arm=(96,-250)
    if arm2 is None: arm2=(-92,-130)
    for a,o in((arm2,-40),(arm,40)): limb(c,[(o,-190),a],22,K);ell(c,a[0],a[1],13,13,'#E8BC92',5)
    for m in(-1,1): ell(c,m*50,-262,15,20,'#E8BC92',5)
    ell(c,0,-265,56,56,K,7);ell(c,10,-256,40,40,'#E8BC92',5)
    for ex in(0,30): ell(c,ex,-266,6,8,INK,0)
    if mouth=='open': ell(c,16,-236,10,7+5*abs(math.sin(t*8+i)),'#7A2222',4)
    else: c.new_path();c.arc(16,-246,13,.2,math.pi-.2);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    c.restore()
def bigscope(c,x,y,s=1,ang=-.7,col='#C9983F'):
    """giant telescope on a timber frame, base centre (x,y)"""
    c.save();c.translate(x,y);c.scale(s,s)
    for a,b in((-170,-20),(170,20)): line(c,[(a,0),(b,-330)],34);line(c,[(a,0),(b,-330)],20,'#7A4A2A')
    line(c,[(-108,-120),(108,-120)],28);line(c,[(-108,-120),(108,-120)],15,'#7A4A2A')
    c.translate(0,-330);c.rotate(ang);rrect(c,-250,-52,320,104,12,'#A87A2F',8);rrect(c,40,-72,330,144,12,col,8);rrect(c,350,-88,46,176,12,'#E9C04A',8);rrect(c,-300,-30,60,60,10,'#5A5866',7);rrect(c,60,-72,22,144,4,'#E9C04A',5);ell(c,396,0,16,80,'#CFE6EC',7);c.restore()
def gazette(c,x,y,w,h,title,head,rot=0,scale=1,art=None):
    """newspaper front page centred at (x,y); art(c) draws in a box centred at 0,0"""
    if scale<=0:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(scale,scale);rrect(c,-w/2+14,-h/2+14,w,h,8,'#CDBFA2',7);rrect(c,-w/2,-h/2,w,h,8,'#F8F1DD',9)
    text(c,title,0,-h*.41,h*.115,'#17171C',0,maxw=w*.86);line(c,[(-w*.44,-h*.335),(w*.44,-h*.335)],6);line(c,[(-w*.44,-h*.32),(w*.44,-h*.32)],3);text(c,head,0,-h*.24,h*.1,'#8E2A22',0,maxw=w*.86)
    for k in range(3):
        for j in range(5): line(c,[(-w*.43+k*w*.3,h*.24+j*h*.045),(-w*.43+k*w*.3+w*(.25 if j<4 else .15),h*.24+j*h*.045)],6,'#B7AC92')
    if art: c.save();c.rectangle(-w*.43,-h*.16,w*.86,h*.36);c.clip_preserve();c.set_source_rgb(*rgb('#3A376A'));c.fill();art(c);c.restore();c.rectangle(-w*.43,-h*.16,w*.86,h*.36);fs(c,None,6)
    c.restore()

# --- props added with story 16 ---
def flag(c,x,y,w,h,kind='us',t=0,amp=.07):
    """waving flag, hoist top-left at (x,y); kind 'us' or 'uk'"""
    n=24;o=lambda u:math.sin(u*6.5-t*6)*h*amp*min(1,u*3)
    for i in range(n):
        u=i/n;c.save();c.translate(0,o(u+.5/n));c.rectangle(x+u*w,y,min(w*(1-u),2*w/n),h);c.clip();c.translate(x,y)
        if kind=='us':
            for k in range(13): c.rectangle(0,k*h/13,w,h/13+.6);c.set_source_rgb(*rgb('#C8373B' if k%2==0 else '#FFFFFF'));c.fill()
            c.rectangle(0,0,w*.42,h*7/13);c.set_source_rgb(*rgb('#2C3F7A'));c.fill();c.set_source_rgb(1,1,1)
            for r in range(5):
                for k in range(6): c.new_path();c.arc(w*(.045+k*.066),h*(.06+r*.105),max(1.2,h*.02),0,7);c.fill()
        else:
            c.rectangle(0,0,w,h);c.set_source_rgb(*rgb('#2C3F7A'));c.fill()
            for col,q in(('#FFFFFF',.2),('#C8373B',.075)):
                for a,b in(((0,0),(w,h)),((0,h),(w,0))): c.new_path();c.move_to(*a);c.line_to(*b);c.set_source_rgb(*rgb(col));c.set_line_width(h*q);c.stroke()
            for col,q in(('#FFFFFF',.32),('#C8373B',.19)): c.set_source_rgb(*rgb(col));c.rectangle(0,h/2-h*q/2,w,h*q);c.rectangle(w/2-h*q/2,0,h*q,h);c.fill()
        c.restore()
    c.new_path();[c.line_to(x+w*i/n,y+o(i/n)) for i in range(n+1)];[c.line_to(x+w*i/n,y+h+o(i/n)) for i in range(n,-1,-1)];c.close_path();fs(c,None,max(4,h*.035))
def pole(c,x,y,h,w,kind,t=0,fh=None):
    """flagpole, foot at (x,y), flag w wide flies right"""
    line(c,[(x,y),(x,y-h)],20);line(c,[(x,y),(x,y-h)],9,'#D9C8A0');ell(c,x,y-h,11,11,YEL,5);flag(c,x+6,y-h+14,w,fh or w*.6,kind,t)
def pig(c,x,y,s=1,face=1,t=0,walk=None,mouth='smile',dig=0,blink=False,potato=False,look=0,col='#514B5C'):
    """black Berkshire-style boar with white socks and snout, feet at (x,y), about 300 wide, 230 tall"""
    c.save();c.translate(x,y);c.scale(face*s,s);d2='#3F3A49';f=walk if walk is not None else 0
    for i,q in enumerate((-82,-48,46,84)):
        o=0 if walk is None else math.sin(f+i*1.7)*22
        limb(c,[(q,-80),(q+o,-20)],30,col if i%2 else d2);rrect(c,q+o-19,-26,38,26,6,'#F3EDE6',5)
    c.new_path();c.move_to(-138,-140);c.curve_to(-190,-150,-186,-206,-158,-196);c.curve_to(-136,-186,-160,-160,-178,-178);c.set_source_rgb(*INK);c.set_line_width(17);c.stroke_preserve();c.set_source_rgb(*rgb(col));c.set_line_width(7);c.stroke()
    ell(c,-10,-128,138,88,col,8)
    for i in range(7): a=-2.3+i*.27;line(c,[(-10+138*math.cos(a),-128+88*math.sin(a)),(-22+150*math.cos(a),-128+106*math.sin(a))],7)
    c.translate(112,-150);c.rotate(dig);b=math.sin(t*14)*3
    poly(c,[(-46,-52),(-64,-108),(-6,-70)],d2,7);ell(c,0,0,76,68,col,8);poly(c,[(8,-58),(34,-116),(50,-44)],col,7)
    ell(c,64,18,36,32,'#F3D9D2',7);ell(c,56,18,6,9,INK,0);ell(c,76,18,6,9,INK,0)
    for ex in(8,42):
        if blink: line(c,[(ex-9,-20),(ex+9,-20)],6,WHITE)
        else: ell(c,ex,-20,13,14,WHITE,4);ell(c,ex+3+look,-19,6,7,INK,0)
    if mouth=='smile': c.new_path();c.arc(36,40,22,.15,math.pi-.5);c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
    elif mouth=='open': ell(c,38,52,20,15+b,'#7A2222',6)
    if potato: spud(c,64,58+b,.9,.3)
    c.restore()
def spud(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);ell(c,0,0,34,25,'#D2A262',6);[ell(c,a,b,3.5,3.5,'#8A6232',0) for a,b in((-14,-5),(6,7),(14,-9))];c.restore()
def spudplant(c,x,y,s=1,t=0):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,4,74,22,'#6B452B',6)
    for i,a in enumerate((-1.1,-.55,0,.55,1.1)):
        a+=math.sin(t*2+i)*.05;px,py=84*math.sin(a),-92*math.cos(a)+6;line(c,[(0,0),(px,py)],13);line(c,[(0,0),(px,py)],6,'#4E8B3F')
        for k in(.6,1): ell(c,px*k,py*k,23,17,'#63A84E',5)
    ell(c,8,-96,10,10,WHITE,4);c.restore()
def cannon(c,x,y,s=1,face=1,recoil=0):
    """field gun, wheel on (x,y), points toward face"""
    c.save();c.translate(x-face*recoil*40,y);c.scale(face*s,s);line(c,[(-10,-62),(-165,-8)],34);line(c,[(-10,-62),(-165,-8)],20,'#7A4A2A')
    c.save();c.translate(0,-96);c.rotate(-.14);poly(c,[(-88,-36),(150,-25),(150,25),(-88,36)],'#4B4F5A',8);ell(c,-92,0,20,34,'#4B4F5A',7);rrect(c,138,-33,26,66,6,'#5F6470',7);c.restore()
    ell(c,0,-62,62,62,'#5A3820',7);ell(c,0,-62,45,45,'#D9B98A',5)
    for k in range(4): a=k*math.pi/4+.3;line(c,[(-45*math.cos(a),-62-45*math.sin(a)),(45*math.cos(a),-62+45*math.sin(a))],8,'#5A3820')
    ell(c,0,-62,12,12,'#9AA0AC',5);c.restore()
def warship(c,x,y,s=1,face=1,t=0,guns=6,kind='uk'):
    """three-masted steam frigate, waterline centre (x,y), about 460 long"""
    c.save();c.translate(x,y);c.scale(face*s,s);c.rotate(math.sin(t*1.7+x)*.018)
    for m,h in((-130,330),(10,390),(140,320)):
        line(c,[(m,-70),(m,-h)],14);line(c,[(m,-70),(m,-h)],6,'#9A6B3C')
        for k,(yy,w) in enumerate(((.38,74),(.62,60),(.84,42))):
            yy=-h*yy-20;nx=w*.86;c.new_path();c.move_to(m-w,yy-34);c.line_to(m+w,yy-34);c.curve_to(m+w+14,yy,m+w+8,yy+20,m+w,yy+36);c.line_to(m-w,yy+36);c.curve_to(m-w+14,yy+20,m-w+18,yy,m-w,yy-34);c.close_path();fs(c,'#F8F1DD',6)
    rrect(c,-64,-150,38,90,6,'#2A2A33',6)
    for i in range(3): f=(t*.4+i/3)%1;ell(c,-50-f*110,-170-f*90,14+f*26,12+f*20,'#6A6673',4)
    c.new_path();c.move_to(-236,-96);c.line_to(236,-84);c.line_to(300,-118);c.line_to(216,12);c.line_to(-206,12);c.close_path();fs(c,'#2F2B38',8);poly(c,[(-231,-74),(246,-64),(236,-34),(-222,-40)],'#F3EDE0',5)
    for i in range(guns): gx=-190+i*380/(guns-1);c.rectangle(gx-11,-66,22,22);fs(c,'#17171C',0);line(c,[(gx,-54),(gx,-40)],12,'#17171C')
    c.restore();flag(c,x-face*s*236-(0 if face<0 else s*84),y-s*178,s*84,s*52,kind,t);line(c,[(x-face*s*236,y-s*92),(x-face*s*236,y-s*184)],7*s+2)
def waves(c,y,col,t=0,amp=12,wl=120,sp=60):
    c.new_path();c.move_to(-20,H+20);[c.line_to(x,y+math.sin((x+t*sp)/wl*2*math.pi)*amp) for x in range(-20,W+40,12)];c.line_to(W+20,H+20);c.close_path();fs(c,col,7)
def tent(c,x,y,s=1,col='#F3EAD3'):
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-130,0),(0,-190),(130,0)],col,8);poly(c,[(-38,0),(0,-130),(38,0)],'#5A4A3A',6);line(c,[(0,-190),(0,-212)],9);c.restore()
def soldier(c,x,y,s=1,face=1,side='us',bob=0,**k):
    """1860s infantryman: 'us' blue with kepi, 'uk' red with round forage cap"""
    us=side=='us';person(c,x,y,s,face,coat='#2F4A86' if us else '#C23B34',legs='#7F9BC4' if us else '#2A2F45',hat='short',trim=YEL if us else '#F6F1E6',bob=bob,**k)
    c.save();c.translate(x,y-bob*s);c.scale(face*s,s)
    if us: poly(c,[(-56,-402),(-44,-462),(36,-452),(60,-402)],'#22356A',6);rrect(c,40,-412,52,14,6,'#17171C',4);line(c,[(-54,-408),(58,-408)],6,YEL)
    else: rrect(c,-58,-446,116,46,14,'#22283F',6);line(c,[(-54,-412),(54,-412)],9,'#C23B34');ell(c,0,-450,11,8,'#C23B34',4)
    c.restore()

# --- props added with story 17 ---
def gear(c,x,y,r,n,a,col='#D9A93F',lw=6):
    p=[]
    for i in range(n):
        for d,q in((-.3,.84),(-.2,1.06),(.2,1.06),(.3,.84)): an=a+(i+d)*2*math.pi/n;p.append((x+r*q*math.cos(an),y+r*q*math.sin(an)))
    poly(c,p,col,lw);ell(c,x,y,r*.52,r*.52,None,lw);[line(c,[(x,y),(x+r*.52*math.cos(a+k*2.094),y+r*.52*math.sin(a+k*2.094))],lw+2) for k in range(3)];ell(c,x,y,r*.16,r*.16,'#7A5A20',lw-1)
def chessman(c,x,y,s,kind='pawn',col='#F3E4C4',rot=0):
    """chess piece, foot centre at (x,y); pawn about 90 tall, king about 170"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);h={'pawn':58,'rook':84,'bishop':96,'king':118}[kind]
    poly(c,[(-22,-14),(22,-14),(13,-h),(-13,-h)],col,5);rrect(c,-32,-20,64,20,7,col,5);rrect(c,-21,-h-6,42,13,6,col,5)
    if kind=='pawn': ell(c,0,-h-20,19,19,col,5)
    elif kind=='rook': poly(c,[(-26,-h-4),(-26,-h-44),(-12,-h-44),(-12,-h-32),(-5,-h-32),(-5,-h-44),(7,-h-44),(7,-h-32),(13,-h-32),(13,-h-44),(26,-h-44),(26,-h-4)],col,5)
    elif kind=='bishop': ell(c,0,-h-28,18,27,col,5);line(c,[(2,-h-36),(12,-h-22)],5);ell(c,0,-h-58,6,6,col,4)
    else: poly(c,[(-18,-h-4),(-30,-h-38),(30,-h-38),(18,-h-4)],col,5);line(c,[(0,-h-40),(0,-h-64)],15);line(c,[(-11,-h-54),(11,-h-54)],15);line(c,[(0,-h-40),(0,-h-64)],6,col);line(c,[(-11,-h-54),(11,-h-54)],6,col)
    c.restore()
def chessdummy(c,x,y,s=1,hand=(190,-40),t=0,look=0,hold=None,rest=True):
    """original jointed wooden chess automaton, waist at (x,y), about 470 tall; hand = playing hand (viewer's right)"""
    W1='#D9A066';c.save();c.translate(x,y);c.scale(s,s)
    poly(c,[(-150,10),(-128,-170),(-70,-226),(70,-226),(128,-170),(150,10)],'#2F7F86',8);poly(c,[(-44,-228),(44,-228),(26,10),(-26,10)],'#F6EBD2',6)
    for m in(-1,1): line(c,[(m*48,-226),(m*32,8)],32);line(c,[(m*48,-226),(m*32,8)],20,'#F3E4C4')
    for i in range(4): ell(c,0,-176+i*46,7,7,YEL,4)
    if rest: limb(c,[(-112,-168),(-176,-70),(-96,-14)],48,'#2F7F86');ell(c,-82,-12,25,20,W1,6)
    ex,ey=(112+hand[0])/2+46,(-168+hand[1])/2+26;limb(c,[(112,-168),(ex,ey),hand],48,'#2F7F86');ell(c,ex,ey,15,15,YEL,5)
    if hold: chessman(c,hand[0]+4,hand[1]+78,.8,hold,'#F3E4C4')
    for k in range(3): ell(c,hand[0]-16+k*16,hand[1]+20,10,20,W1,5)
    ell(c,hand[0],hand[1]+2,30,24,W1,6)
    c.translate(0,-226);c.rotate(look*.06);rrect(c,-24,-26,48,40,8,'#B97F48',6);ell(c,0,-92,70,80,W1,8)
    line(c,[(-40,-50),(-36,-22)],5);line(c,[(40,-50),(36,-22)],5)
    for m in(-1,1): ell(c,m*26,-98,15,16,WHITE,5);ell(c,m*26+look*6,-98,7,8,INK,0);line(c,[(m*42,-126),(m*12,-120)],9)
    poly(c,[(-8,-88),(8,-88),(13,-66),(-13,-66)],'#C98F55',5)
    c.new_path();c.move_to(0,-62);c.curve_to(30,-70,52,-54,66,-66);c.curve_to(54,-36,24,-40,0,-50);c.curve_to(-24,-40,-54,-36,-66,-66);c.curve_to(-52,-54,-30,-70,0,-62);c.close_path();fs(c,'#3A2A22',5);line(c,[(-16,-32),(16,-32)],6)
    ell(c,0,-158,96,46,'#F6F1E6',8);ell(c,0,-192,68,38,'#F6F1E6',8);[line(c,[(-80+i*44,-142),(-46+i*40,-190)],5) for i in range(4)];ell(c,0,-164,15,18,RED,5);poly(c,[(-7,-182),(-22,-256),(0,-286),(22,-256),(7,-182)],RED,6);c.restore()
def chesscab(c,x,y,w=800,h=400,l=0,r=0,t=0,inside=None,col='#9A5B33',glow=0):
    """chess-player cabinet, top-left at (x,y). l opens the clockwork door (left third), r the double doors; inside(c) draws in the open body"""
    a=w*.34;dh=h-96;c.rectangle(x,y,w,h);fs(c,'#3A2418',9)
    c.save();c.rectangle(x+14,y+14,w-28,dh-8);c.clip();c.rectangle(x,y,w,h);c.set_source_rgb(*rgb('#6B4A2E' if glow else '#4A3022'));c.fill()
    if inside: inside(c)
    for gx,gy,gr,n,k in((.10,.30,62,10,1),(.235,.56,56,9,-1.1),(.09,.78,46,8,1.3),(.25,.20,38,7,-1.6)): gear(c,x+w*gx,y+dh*gy,gr*w/800,n,t*k*1.3,'#D9A93F' if gr>50 else '#C98A4A',5)
    c.restore();line(c,[(x+a,y+10),(x+a,y+dh)],16);line(c,[(x+a,y+10),(x+a,y+dh)],6,col)
    def door(hx,wd,o,side):
        k=math.cos(min(1,o)*math.pi*.62);e=hx+side*wd*k;sk=math.sin(min(1,o)*math.pi)*.0+abs(1-k)*16;poly(c,[(hx,y+12),(e,y+12-sk),(e,y+dh+sk),(hx,y+dh)],col,7)
        if abs(k)>.3: f=hx+side*wd*k*.14;g=hx+side*wd*k*.86;poly(c,[(f,y+44),(g,y+44),(g,y+dh-32),(f,y+dh-32)],'#B5713F' if k>0 else '#7A4628',5);ell(c,hx+side*wd*k*.93,y+dh/2,8,8,YEL,4)
    door(x+10,a-16,l,1);hw=(w-a-20)/2;door(x+a+8,hw,r,1);door(x+w-10,hw,r,-1)
    c.rectangle(x,y+dh+6,w,h-dh-6);fs(c,col,8);rrect(c,x+34,y+dh+22,w-68,h-dh-40,8,'#B5713F',6);[ell(c,x+w*q,y+dh+6+(h-dh-6)/2,11,11,YEL,5) for q in(.3,.7)]
    rrect(c,x-26,y-26,w+52,34,10,'#B5713F',8);[rrect(c,x+w*q-22,y+h,44,34,8,'#6E4628',7) for q in(.06,.94)]
def chessplayer(c,x,y,s=1,face=1,hand=(120,-150),candle=True,t=0,hand2=(70,-40),mouth='flat'):
    """hidden operator folded up on a low seat; seat centre at (x,y), about 300 tall"""
    c.save();c.translate(x,y);c.scale(face*s,s);rrect(c,-62,-10,124,26,8,RED,6)
    limb(c,[(0,-34),(112,-62),(104,18)],38,'#4B5A78');ell(c,118,20,32,14,'#1B1718',5)
    poly(c,[(-54,-16),(-48,-150),(-10,-176),(40,-166),(46,-16)],'#E9E2D2',7);poly(c,[(-54,-16),(-48,-150),(-22,-170),(-6,-16)],'#B5495B',6);poly(c,[(26,-16),(22,-168),(40,-164),(46,-16)],'#B5495B',6)
    limb(c,[(-20,-140),(20,-84),hand2],28,'#E9E2D2');ell(c,hand2[0],hand2[1],15,15,SKIN,5)
    ell(c,10,-222,54,54,SKIN,7);c.new_path();c.arc(6,-230,56,math.pi*.94,math.pi*1.86);c.close_path();fs(c,'#7A4A22',6);ell(c,-32,-214,20,30,'#7A4A22',5)
    for e in(20,46): ell(c,e,-226,6,8,INK,0)
    if mouth=='smile': c.new_path();c.arc(32,-206,14,.2,math.pi-.2);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    else: line(c,[(22,-196),(46,-196)],5)
    limb(c,[(14,-146),((14+hand[0])/2+6,(-146+hand[1])/2+30),hand],28,'#E9E2D2');ell(c,hand[0],hand[1],16,16,SKIN,5);c.restore()
def candleflame(c,x,y,s=1,t=0):
    f=math.sin(t*13)*3+math.sin(t*7.3)*3
    g=C.RadialGradient(x,y-72*s,8,x,y-72*s,190*s);g.add_color_stop_rgba(0,1,.85,.4,.6);g.add_color_stop_rgba(1,1,.7,.2,0);c.set_source(g);c.new_path();c.arc(x,y-72*s,190*s,0,7);c.fill()
    rrect(c,x-11*s,y-56*s,22*s,56*s,5*s,'#FFF6DF',5);rrect(c,x-28*s,y-6*s,56*s,14*s,6*s,'#C9983F',5);c.new_path();c.move_to(x-12*s,y-64*s);c.curve_to(x-18*s,y-88*s,x+f*s,y-92*s,x+f*s,y-118*s);c.curve_to(x+10*s,y-92*s,x+18*s,y-84*s,x+12*s,y-64*s);c.close_path();fs(c,'#FFB52E',5)
