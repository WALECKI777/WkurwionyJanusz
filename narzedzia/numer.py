import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;S=4410;BAR=16*S;rg=np.random.default_rng(7)
fl=lambda x,f,t,o=2:sosfilt(butter(o,f,t,fs=R,output='sos'),x,axis=0)
def buf(b):return np.zeros((b*BAR+3*R,2))
def add(o,p,x,g=1,pan=0):
    p=int(p)
    if x.ndim==1:x=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)
    n=min(len(x),len(o)-p);o[p:p+n]+=x[:n]*g
def zwin(o,b):n=b*BAR;r=o[:n].copy();t=o[n:];r[:len(t)]+=t[:n];return r   # ogon wraca na poczatek petli
def tt(d):return np.arange(int(d*R))/R
def ld(f):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).astype(float)
ir=rg.normal(size=(int(.9*R),2))*np.exp(-np.arange(int(.9*R))/R*6)[:,None];ir/=np.sqrt((ir**2).sum(0))
def rev(x,g):return np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)*g
def pump(n,d=.72):  # sidechain co cwierc
    t=(np.arange(n)%(4*S))/(4*S);return (1-d*np.exp(-t*7))[:,None]
# ---- perkusja
t=tt(.36);ph=2*np.pi*np.cumsum(47+230*np.exp(-t*44)+40*np.exp(-t*12))/R
KICK=np.tanh(np.sin(ph)*np.exp(-t*7.5)*3.4)*np.minimum(1,(.36-t)/.05)+.6*fl(rg.normal(size=len(t)),2200,'high')*np.exp(-t*150)
KICK=KICK+.55*fl(np.tanh(KICK*6),[700,3800],'band')
def hat(d,f=8500):x=tt(d*3);return fl(rg.normal(size=len(x)),f,'high',4)*np.exp(-x/d)
def tom(f):x=tt(.16);return np.tanh(2*np.sin(2*np.pi*np.cumsum(f*(1+.7*np.exp(-x*45)))/R)*np.exp(-x*24))
def klap():
    x=tt(.25);e=sum(np.where(x>=d,np.exp(-(x-d)*k),0) for d,k in((0,190),(.011,190),(.022,20)));return fl(rg.normal(size=len(x)),[900,6500],'band')*e
def baza():
    o=buf(16);k=buf(16)
    for b in range(16):
        fill=b in(7,15)
        for q in range(4):
            if not(b==15 and q==3):add(k,(b*16+q*4)*S,KICK,.95)
        for s in range(16):
            p=(b*16+s)*S
            add(o,p,hat(.024),[.5,.3,.42,.34][s%4]*rg.uniform(.8,1.1),.25 if s%2 else -.25)
            if s%4==2:add(o,p,hat(.085,6500),.95)
            if s in(4,12):add(o,p,klap(),1.15)
            if s in(3,6,11,14):add(o,p,tom({3:150,6:118,11:175,14:132}[s]),.42,{3:-.5,6:.4,11:.55,14:-.35}[s])
            if s in(7,9,15):add(o,p,fl(tom(420),700,'high'),.45,.5 if s==9 else -.5)
            if fill and s>=8:add(o,p,klap(),.4+.09*(s-8))
    r=fl(rev(k,1.),[38,105],'band')*2.6;n=len(o)
    r=np.tanh(r*1.6)*.55*pump(n,.95)
    return zwin(k*.92+r+o*pump(n,.25),16)
# ---- hook: hoover z remizy
nt=lambda s,b=220:b*2**(s/12)
def saw(f,n,ph0):  # polyblep
    dt=f/R;p=(ph0+np.cumsum(np.broadcast_to(dt,n)))%1;d=np.broadcast_to(dt,n);y=2*p-1
    a=p<d;q=p[a]/d[a];y=y.copy();y[a]-=q+q-q*q-1;c=p>1-d;q=(p[c]-1)/d[c];y[c]-=q*q+q+q+1;return y
def hoover(f,d):
    n=int(d*R);x=np.arange(n)/R;bend=2**(-(4*np.exp(-x*70))/12)*(1+.006*np.sin(2*np.pi*6.2*x));o=np.zeros((n,2))
    for c,pn in((-.17,-1),(-.07,-.5),(0,0),(.08,.5),(.18,1)):
        y=saw(f*bend*2**(c/12),n,rg.uniform());o+=np.stack([y*(1-max(0,pn)*.8),y*(1+min(0,pn)*.8)],1)*.26
    o+=np.sign(np.sin(2*np.pi*np.cumsum(f/2*bend)/R))[:,None]*.16
    e=np.minimum(1,x/.003)*np.minimum(1,(d-x)/.012)*(.62+.38*np.exp(-x*16));return np.tanh(o*1.7)*e[:,None]
_=None
P1=[[0,_,0,3,_,7,_,7,8,_,7,_,5,3,2,_],[0,_,0,3,_,7,_,7,12,_,11,_,8,7,5,_],[5,_,5,8,_,12,_,12,10,_,8,_,7,5,3,_],[7,_,7,8,7,5,_,3,2,_,2,_,-1,_,2,_]]
P2=[[12,_,12,12,_,10,_,8,7,_,7,7,_,5,_,3],[8,_,8,8,_,7,_,5,3,_,3,3,_,2,_,0],[5,_,5,7,8,_,5,_,7,_,7,8,10,_,7,_],[11,_,11,12,_,11,_,8,7,_,7,_,7,7,7,7]]
def hook():
    o=buf(32);b_=buf(32);form=P1+P1+P2+P1+P2+P2+P1+P2;root={0:0,1:0,2:5,3:-5}
    for b,bar in enumerate(form):
        for s,v in enumerate(bar):
            if v is None:continue
            l=1;
            while s+l<16 and bar[s+l] is None:l+=1
            d=min(l,2)*.1*.92;p=(b*16+s)*S;add(o,p,hoover(nt(v,440),d),.5)
            if b>=16:add(o,p,hoover(nt(v+(4 if v in(3,8,10) else 3),440),d),.26)
            if b>=24:add(o,p,hoover(nt(v,880),d),.2)
        rr=root[b%4]
        for s in(2,6,10,14):
            for c in(0,3 if rr!=-5 else 4,7):add(b_,(b*16+s)*S,hoover(nt(rr+c,220),.09),.2)
        for s in range(16):
            if s%4:x=tt(.1);add(b_,(b*16+s)*S,np.tanh(3*np.sin(2*np.pi*nt(rr,55)*x))*np.exp(-x*9)*np.minimum(1,(.1-x)/.01),.34)
    o=fl(o,300,'high');d=np.zeros_like(o);k=3*S;d[k:]+=o[:-k,::-1]*.3;d[2*k:]+=o[:-2*k]*.14;o=o+fl(d,900,'high')+rev(o,.16)
    b_=np.concatenate([fl(b_,45,'high')]);return zwin((o*.62+b_*.7)*pump(len(o),.62),32)
# ---- kurwica i bossowie: kwas
def kwas():
    pat=[0,0,12,0,1,0,0,13,0,0,3,0,1,0,12,1];acc=[1,0,1,0,1,0,0,1,0,1,1,0,1,0,1,1];n=16*BAR
    y=np.zeros(n);cut=np.zeros(n)
    for b in range(16):
        for s in range(16):
            p=(b*16+s)*S;v=pat[s]+(5 if b%8 in(4,5) else 1 if b%8==7 else 0);x=np.arange(S)/R
            y[p:p+S]=saw(np.full(S,nt(v,110)),S,0)*np.minimum(1,x/.002)*np.minimum(1,(.1-x)/.008)
            op=.35+.65*np.sin(np.pi*(b%8+s/16)/8);cut[p:p+S]=260+(900+3600*op*(1.4 if acc[s] else .7))*np.exp(-x*(17 if acc[s] else 30))
    out=np.zeros(n);l=bd=0.;f=2*np.sin(np.pi*np.minimum(cut,6500)/(2*R));q=.17
    for i in range(n):
        for _k in(0,1):
            h=y[i]-l-q*bd;bd+=f[i]*h;l+=f[i]*bd
        out[i]=l
    a=np.tanh(out*2.4);a=np.tanh(fl(a,140,'high')*1.8)
    o=buf(16);o[:n]+=np.stack([a,a],1)*.42
    for b in range(16):
        for s in range(0,16,2):add(o,(b*16+s)*S,hat(.13,6000),.13,.2)
        if b%4==3:  # syrena w gore
            x=tt(1.55);f0=600*2**(x/1.55*1.6)*(1+.05*np.sin(2*np.pi*10*x));add(o,b*BAR,np.tanh(2*np.sin(2*np.pi*np.cumsum(f0)/R))*np.minimum(1,x*3)*np.minimum(1,(1.55-x)/.05),.13)
        if b%8==0:x=tt(1.6);add(o,b*BAR,fl(rg.normal(size=len(x)),4000,'high')*np.exp(-x*3),.35)
    o+=rev(o,.12);return zwin(o*pump(len(o),.6),16)
# ---- Janusz na mikrofonie
def wokal():
    G='g/janusz_';o=buf(16);N=lambda x:x/np.abs(x).max()
    np_=N(ld(G+'na_prawy.mp3'));ku=N(ld(G+'kurwaaa.mp3'));gl=N(ld(G+'gleboka_kurwa.mp3'));dl=N(ld(G+'masz_dlugie.mp3'))
    i=np.argmax(np.abs(ku)>.12);ku=ku[i:];kur=ku[:int(.095*R)]*np.minimum(1,(.095-tt(.095)[:int(.095*R)])/.01)
    def st(x,r):return np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
    gr=lambda x:np.tanh(fl(x,[260,5200],'band')*3.2)
    for b in(0,4):add(o,(b*16+4)*S,gr(np_),.62)
    for b in(2,6):add(o,(b*16+4)*S,gr(dl[:int(1.15*R)]),.55)
    for b in(1,3,5):
        for s in(10,13):add(o,(b*16+s)*S,gr(kur),.4,.4 if s==10 else -.4)
    for s in range(12):add(o,(7*16+s)*S,gr(st(kur,1+s*.05)),.3+.03*s,.3*(-1)**s)
    add(o,(7*16+12)*S,gr(ku[:int(.4*R)]),.6)
    for b in range(8,15):
        for s in((2,6,10,14) if b%2==0 else(2,5,7,10,13)):add(o,(b*16+s)*S,gr(st(kur,.8 if s%4 else 1)),.36,.35*(1 if s%4 else -1))
        if b in(9,13):add(o,(b*16+8)*S,gr(np_[:int(.8*R)]),.4)
    add(o,(15*16)*S,np.tanh(gl*1.6),.62)
    d=np.zeros_like(o);k=3*S
    for j,g in((1,.32),(2,.18),(3,.1)):d[j*k:]+=o[:-j*k,::-1 if j%2 else 1]*g
    o=o+fl(d,700,'high')+rev(o,.14);return zwin(o*pump(len(o),.35),16)
import wave
W=dict(baza=baza(),hook=hook(),kwas=kwas(),wokal=wokal())
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
CEL=dict(baza=-13.5,hook=-16.5,kwas=-17.5,wokal=-19)
for n,x in W.items():
    x*=10**((CEL[n]-rms(x))/20);x[:]=np.tanh(x*1.0) ;W[n]=x
    y=np.vstack([x,x[:int(.9*R)]]);y=(y.clip(-.98,.98)*32767).astype('<i2')
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','128k',f'm_{n}.mp3'],input=y.tobytes(),check=True)
    sp=np.abs(np.fft.rfft(x.mean(1)[:16*BAR]))**2;f=np.fft.rfftfreq(16*BAR,1/R);pas=[(20,60),(60,120),(120,300),(300,1000),(1000,3000),(3000,8000),(8000,16000)]
    print(n,'rms %.1f peak %.2f'%(rms(x),abs(x).max()),['%d%%'%(100*sp[(f>=a)&(f<b)].sum()/sp.sum()) for a,b in pas])
T=lambda x,b:np.tile(x,(4,1))[:b*BAR]
s=[W['baza'][:4*BAR]*1,(T(W['baza'],16)+T(W['hook'],16)*.9),(T(W['baza'],8)+T(W['hook'],8)*.9+W['wokal'][8*BAR:16*BAR]*.9),(T(W['kwas'],8)*1.1+T(W['baza'],8)+W['wokal'][:8*BAR]*.8),(T(W['baza'],8)+W['hook'][16*BAR:24*BAR]*.9+T(W['kwas'],8)*.6+W['wokal'][8*BAR:16*BAR]*.9)]
m=np.vstack(s);subprocess.run('ffmpeg -v error -y -f f32le -ar 44100 -ac 2 -i - -af loudnorm=I=-10:TP=-1:LRA=8 -ar 44100 -b:a 256k demo.mp3'.split(),input=m.astype(np.float32).tobytes(),check=True);print(len(m)/R)
