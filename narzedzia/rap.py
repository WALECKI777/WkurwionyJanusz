"""Stacja RAP: 75 BPM, czyli pół tempa gry (150 BPM), więc wszystko dalej trafia w bit.
Odpalać z głównego folderu, potrzebuje numpy, scipy i ffmpeg. Głosy bierze z folderu podanego jako argument."""
import numpy as np,subprocess,sys
from scipy.signal import butter,sosfilt,fftconvolve
G=sys.argv[1].rstrip('/')+'/';R=44100;S=4410;BAR=16*S;rg=np.random.default_rng(5)
fl=lambda x,f,t,o=2:sosfilt(butter(o,f,t,fs=R,output='sos'),x,axis=0)
buf=lambda b:np.zeros((b*BAR+3*R,2))
def add(o,p,x,g=1,pan=0):
    p=int(p)
    if x.ndim==1:x=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)
    n=min(len(x),len(o)-p);o[p:p+n]+=x[:n]*g
def zwin(o,b):n=b*BAR;r=o[:n].copy();t=o[n:];r[:len(t)]+=t[:n];return r
tt=lambda d:np.arange(int(d*R))/R
def ld(f,tempo=1,pol=0):
    k=2**(pol/12);a=['-af',f'asetrate={int(R*k)},aresample={R},atempo={tempo/k:.4f}'] if tempo!=1 or pol else []
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R)]+(['-af',f'aresample={R},'+a[1]] if a else [])+['-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(b,np.float32).astype(float);e=np.sqrt(np.convolve(x**2,np.ones(600)/600,'same'));m=np.where(e>.07*e.max())[0];x=x[m[0]:m[-1]+800].copy();x[-400:]*=np.linspace(1,0,400);return x/np.abs(x).max()
def na(f,d,pol=0):  # dociśnij kwestię do długości d, ale bez robienia chipmunka
    x=ld(G+f+'.mp3');return ld(G+f+'.mp3',float(np.clip(len(x)/R/d,.85,1.4)),pol)
ir=rg.normal(size=(int(1.1*R),2))*np.exp(-np.arange(int(1.1*R))/R*5)[:,None];ir/=np.sqrt((ir**2).sum(0))
rev=lambda x,g:np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)*g
nt=lambda s,b=220:b*2**(s/12)
# ---- bębny i 808
t=tt(.3);KICK=np.tanh(np.sin(2*np.pi*np.cumsum(48+190*np.exp(-t*38))/R)*np.exp(-t*9)*2.6)+.4*fl(rg.normal(size=len(t)),2500,'high')*np.exp(-t*180)
def snare():
    x=tt(.34);a=np.sin(2*np.pi*np.cumsum(185+90*np.exp(-x*60))/R)*np.exp(-x*24)*.8;e=sum(np.where(x>=d,np.exp(-(x-d)*k),0) for d,k in((0,160),(.012,160),(.024,15)));return np.tanh((a+fl(rg.normal(size=len(x)),[1100,9000],'band')*e)*1.5)
SN=snare()
def hat(d=.03,f=8200):x=tt(d*4);return fl(rg.normal(size=len(x)),f,'high',4)*np.exp(-x/d)
def b808(f,d,do=None):
    x=tt(d);g=np.full(len(x),float(f))
    if do:k=int(len(x)*.55);g[k:]=f*(do/f)**np.minimum(1,np.arange(len(x)-k)/(.09*R))
    return np.tanh(np.sin(2*np.pi*np.cumsum(g+f*.9*np.exp(-x*50))/R)*2.3)*np.exp(-x*1.5)*np.minimum(1,(d-x)/.03)*np.minimum(1,x/.002)
ROOT=[0,-4,3,-5]  # Am F C E
def baza():
    o=buf(16);k=buf(16);b_=buf(16)
    for rb in range(8):
        p0=rb*32;r=ROOT[rb%4];f=nt(r,55);f=f if f>=40 else f*2
        kk=[0,12,20] if rb%2==0 else[0,6,20,28]
        for s in kk:add(k,(p0+s)*S,KICK,.95)
        for s,d,do in((0,.95,None),(12,.62,None),(20,.75,f*2**(7/12) if rb%2 else None)):add(b_,(p0+s)*S,b808(f,d,do),.8)
        for s in(8,24):add(o,(p0+s)*S,SN,.95)
        if rb%4==3:
            for i,s in enumerate((28,29,30,30.5,31,31.5)):add(o,(p0+s)*S,SN,.3+.07*i,.3*(-1)**i)
        for s in range(0,32,2):add(o,(p0+s+(.25 if s%4 else 0))*S,hat(),.5 if s%4==0 else .3,.2)
        for s in({1:(14,),3:(6,22),5:(14,30),7:(4,14,20)}.get(rb,())):
            for j in range(6):add(o,(p0+s+j/3)*S,hat(.018),.2+.05*j,-.3)
        add(o,(p0+(18 if rb%2 else 2))*S,hat(.2,6500),.4,-.15)
    n=len(o);d=np.ones(n)
    for rb in range(8):
        for s in([0,12,20] if rb%2==0 else[0,6,20,28]):
            p=(rb*32+s)*S;q=np.arange(int(.14*R))/R;d[p:p+len(q)]*=1-.75*np.exp(-q*26)
    return zwin(k+b_*d[:,None]+o,16)
# ---- akordeon na smutno i pianinko
def akord(f,d,g=1):
    x=tt(d);o=np.zeros((len(x),2));e=np.minimum(1,x/.035)*np.minimum(1,(d-x)/.06)*(.82+.18*np.sin(2*np.pi*5.2*x+1))
    for c,pn in((-.11,-.6),(0,0),(.12,.6)):
        ph=2*np.pi*f*2**(c/12)*x+rg.uniform(0,6);y=sum(a*np.sin(h*ph) for h,a in((1,1),(2,.7),(3,.75),(4,.35),(5,.42),(6,.2),(7,.25),(9,.14),(11,.08)));o+=np.stack([y*(1-max(0,pn)),y*(1+min(0,pn))],1)*.2
    return np.tanh(o*1.1)*e[:,None]*g
def pian(f,d=1.3):
    x=tt(d);return sum(a*np.sin(2*np.pi*f*h*(1+.0004*h*h)*x)*np.exp(-x*(2.2+h*1.3)) for h,a in((1,1),(2,.55),(3,.3),(4,.18),(5,.1),(6,.06)))*np.minimum(1,x/.003)*np.minimum(1,(d-x)/.1)
CH=[(0,3,7),(-4,0,3),(-5,0,3),(-5,-1,2)]
ME=[[(0,12,4),(4,15,2),(6,14,2),(8,12,6),(16,10,4),(20,12,2),(22,10,2),(24,7,7)],[(0,8,4),(4,12,2),(6,10,2),(8,8,6),(16,7,4),(20,8,2),(22,7,2),(24,5,7)],[(0,7,4),(4,10,2),(6,12,2),(8,15,6),(16,14,4),(20,12,2),(22,10,2),(24,12,7)],[(0,11,4),(4,14,2),(6,12,2),(8,11,6),(16,8,4),(20,11,4),(24,16,3),(27,14,2),(29,11,3)]]
def hook():
    o=buf(32);p=buf(32)
    for rb in range(16):
        q=rb*32;c=CH[rb%4]
        for s in(0,6,12,16,22,28):
            for j,v in enumerate(c):add(p,(q+s)*S+j*200,pian(nt(v,220)),.24,(j-1)*.3)
            add(p,(q+s)*S,pian(nt(c[0],110)),.18)
        for s,v,l in ME[rb%4]:
            add(o,(q+s)*S,akord(nt(v,220),l*.1),.62)
            if rb>=8:add(o,(q+s)*S,akord(nt(v,440),l*.1),.2)
        if rb>=8:
            for s in range(0,32,4):add(p,(q+s+2)*S,pian(nt(c[(s//4)%3]+24,220),.8),.11,.5*(-1)**(s//4))
    o=fl(o,[220,6000],'band');d=np.zeros_like(o);k=6*S;d[k:]+=o[:-k,::-1]*.22
    m=o+d+rev(o,.16)+fl(p,120,'high')+rev(p,.2);return zwin(m,32)
# ---- boss i kurwica: blacha z remizy i syrena
def kwas():
    o=buf(16)
    def blacha(f,d):
        x=tt(d);y=np.zeros((len(x),2))
        for c in(-.12,0,.13):
            ph=(f*2**(c/12)*x+rg.uniform())%1;y+=np.stack([2*ph-1]*2,1)*(1+np.array([-c,c])*3)*.3
        return np.tanh(fl(y,2600,'low')*2.2)*(np.minimum(1,x/.012)*np.minimum(1,(d-x)/.04)*(.6+.4*np.exp(-x*9)))[:,None]
    for rb in range(8):
        q=rb*32;c=CH[rb%4]
        for s,l in((0,3),(3,1.5),(6,4),(16,3),(19,1.5),(22,2),(26,4)):
            for v in c:add(o,(q+s)*S,blacha(nt(v,110),l*.1),.4)
            add(o,(q+s)*S,blacha(nt(c[0],55),l*.1),.5)
        for i in range(24):add(o,(q+i*4/3)*S,hat(.02),.26 if i%3 else .5,.35*(-1)**i)
        if rb%2:x=tt(1.4);add(o,(q+18)*S,np.sin(2*np.pi*np.cumsum(780+260*np.sign(np.sin(2*np.pi*2.5*x)))/R)*np.minimum(1,x*6)*np.minimum(1,(1.4-x)/.1),.12)
    o+=rev(o,.14);return zwin(o,16)
# ---- Janusz nawija. a = linijka od raz, b = dobicie na trzy
ZW=[('janusz_co_sie_wleczesz',1.45,'janusz_na_prawy',1.0),('janusz_masz_dlugie',1.4,'janusz_pomagam_kurwa',1.1),('janusz_kto_mi_mruga',1.2,'janusz_nie_ma_kurwa',.9),('janusz_zjezdzaj_helmut',1.5,'janusz_moj_kurwa',.75),
    ('janusz_nikt_nie_wyprzedzi',1.5,'janusz_swiece_przykladem',1.05),('janusz_szef_mnie_zabije',1.5,'janusz_wzialem_wolne',.8),('janusz_kulfa_kufel_kulawa',1.5,'janusz_to_kurwa',.75),('janusz_zablokuj_mnie',1.5,None,0)]
def wokal():
    o=buf(16);ec=buf(16);mic=lambda x:np.tanh(fl(x,[170,7500],'band')*2.3)
    ku=ld(G+'janusz_o_kurwa.mp3');gl=ld('g/janusz_gleboka_kurwa.mp3')
    for rb,(a,da,b,db) in enumerate(ZW):
        q=rb*32
        x=mic(na(a,da));add(o,q*S,x,.8);add(o,q*S+700,mic(na(a,da,-5)),.3,.5)
        if b:
            y=mic(na(b,db));add(o,(q+16)*S,y,.85);z=mic(na(b,db,-5));add(o,(q+16)*S+500,z,.34,-.5);add(ec,(q+16)*S,y[-int(.45*R):],0);add(ec,(q+16)*S+max(0,len(y)-int(.42*R)),y[-int(.42*R):],.6)
        if rb in(1,5):add(o,(q+28)*S,mic(ku),.45,.4)
    add(o,(7*32+16)*S,np.tanh(gl*1.5),.75)
    d=np.zeros_like(o)
    for j,g in((1,.5),(2,.3),(3,.16)):k=j*4*S;d[k:]+=ec[:-k,::-1 if j%2 else 1]*g
    return zwin(o+fl(d,600,'high')+rev(o,.1),16)
W=dict(baza=baza(),hook=hook(),kwas=kwas(),wokal=wokal());rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);CEL=dict(baza=-13.5,hook=-18.5,kwas=-18.5,wokal=-17.5)
for n,x in W.items():
    x=np.tanh(x*10**((CEL[n]-rms(x))/20)*1.05);W[n]=x;y=np.vstack([x,x[:int(.9*R)]]);y=(y.clip(-.98,.98)*32767).astype('<i2')
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(R),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','128k',f'rap_{n}.mp3'],input=y.tobytes(),check=True)
    sp=np.abs(np.fft.rfft(x.mean(1)[:16*BAR]))**2;f=np.fft.rfftfreq(16*BAR,1/R);print(n,'rms %.1f peak %.2f'%(rms(x),abs(x).max()),['%d%%'%(100*sp[(f>=a)&(f<b)].sum()/sp.sum()) for a,b in[(20,60),(60,120),(120,300),(300,1000),(1000,3000),(3000,8000),(8000,16000)]])
