"""Low Water | POST music and sound design. All samples synthesized locally.
120 bpm. Run python score.py from this directory."""
import numpy as np
from scipy import signal as sg, ndimage, io
from functools import lru_cache
s=48000
pi=np.pi
r=np.random.default_rng(2050)
mix,room,beats=[np.zeros((120*s,2),np.float32) for i in range(3)]
def t(d):return np.arange(round(d*s),dtype=np.float32)/s
def noise(x):return r.standard_normal(x.shape,dtype=np.float32)
def hz(m):return 440*2**((m-69)/12)
def e(x,d):return np.exp(-x/d)
def env(x,a,d):return (1-e(x,a))*e(x,d)
def curve(x,*pts):return np.interp(x,pts[::2],pts[1::2]).astype('f')
def filt(x,c,b='low',order=2):return sg.sosfilt(sg.butter(order,c,b,fs=s,output='sos'),x).astype('f')
def norm(w):return w/max(1.e-8,np.mean(w*w)**.5)
def put(at,w,v,p=0,a=.001,d=.012,send=.27,bus=mix):
    start=int(round(at*s))
    if start>=len(bus):return
    w=w*v
    n=min(len(w),round(a*s))
    w[:n]*=np.linspace(0,1,n,dtype='f')
    n=min(len(w),round(d*s))
    if n:w[-n:]*=np.linspace(1,0,n,dtype='f')
    if start<0:w=w[-start:];start=0
    w=w[:len(bus)-start]
    sl=slice(start,start+len(w))
    for c,g in enumerate([(1-p)**.5,(1+p)**.5]):
        z=w*g
        bus[sl,c]+=z
        if send:room[sl,c]+=z*send
def tone(at,m,v,dec=.6,p=0,kind='felt',send=.62,rev=False):
    x=t(min(dec*6,5));f=hz(m);ph=x*(2*pi*f)
    if kind=='felt':
        w=np.zeros_like(x)
        for i,g in enumerate([1,.42,.2,.09,.035,.018,.01],1):
            w+=g*(np.sin(ph*(i+.00022*i**2)+.16)+.62*np.sin(ph*i*.9989))*env(x,.0025,dec/i**.68)*.68
        w+=norm(filt(noise(x),1150))*.095*env(x,.001,.018)
    elif kind=='glass':
        w=np.sin(ph+.4*e(x,.032)*np.sin(ph*2.73))*env(x,.003,dec)
        for i,g in [(2.003,.24),(3.98,.083),(5.45,.029),(6.017,.015)]:
            w+=g*np.sin(ph*i)*env(x,.001,dec*.42)
    elif kind=='ping':
        w=(np.sin(ph-5*e(x,.006))+.13*np.sin(ph*2))*env(x,.001,dec)
    elif kind=='pluck':
        w=np.sin(ph+2.1*e(x,.043)*np.sin(ph*2))*env(x,.002,dec)
    elif kind=='chip':
        w=(np.where(np.sin(ph)>.24,1.,-1.)+.15)*e(x,dec*3)
        w=filt(w,5600)[:int(s*dec)]
    if rev:put(at-len(x)/s,w[::-1],v,p,.04,.05,send)
    else:put(at,w,v,p,.0008,.014,send)
def air(at,d,v,lo,hi,a,p=0,send=.4):
    x=t(d);w=norm(filt(noise(x),[lo,hi],'band'))
    put(at,w,v,p,a,d-a,send)
def sweep(at,d,v):
    v*=.81
    for i in [-1,1]:
        air(at-d,1.7*d,v,310,5100,d,.79*i)
        air(at-d,d+.2,v*1.1,50,470,d,.38*i)
        air(at-.36*d,.46*d,v*.64,2800,10200,.36*d,.85*i)
def tick(at,v=.1,p=0,body=1400):
    x=t(.077)
    w=norm(filt(noise(x),[body,3.2*body],'band'))*e(x,.005)+np.sin(x*5.4*body)*e(x,.012)
    put(at,w,v,p,.00025,.02,.16)
def key(at):
    f=r.uniform(330,650);p=r.uniform(-.4,.4)
    tick(at,.17,p,f*2.7)
    tick(at+.011,.07,p,f*3.1)
    tick(at+.057,.074,p,f*4.2)
    x=t(.1);put(at,norm(filt(noise(x),[145,395],'band'))*e(x,.029),.115,p,.001,.02,.14)
def kick(at,v):
    x=t(.58)
    w=np.sin(2*pi*(48*x-3.4*e(x,.037)-.25*e(x,.0018)))*e(x,.133)+.14*noise(x)*e(x,.004)
    put(at,np.tanh(w*1.45),v,0,.0005,.05,.055,beats)
def boom(at,v):
    x=t(3.9)
    put(at,np.sin(2*pi*(36.71*x-10*e(x,.44)))*e(x,.8),v,0,.012,.5,.26,beats)
    for p in [-.5,.5]:
        put(at,norm(filt(noise(x),[65,420],'band'))*e(x,.43),v*.28,p,.009,.8,.67,beats)
def snare(at,v):
    x=t(.69)
    w=(norm(filt(noise(x),[1100,10200],'band'))*.51+norm(filt(noise(x),[260,1300],'band'))*.35)*e(x,.099)
    w+=np.sin(2*pi*(184*x-.92*e(x,.014)))*e(x,.065)
    put(at,w,v,.08,.001,.03,.48,beats)
    for i in range(3):
        put(at+i*.009-.017,norm(filt(noise(x),[850,5300],'band'))*e(x,.012),v*.57,.25*(-1)**i,.001,.08,.42,beats)
def hat(at,v,tail=.025,p=-.22):
    x=t(tail*6)
    put(at,norm(filt(noise(x),7300,'high'))*e(x,tail),v,p,.0006,.03,.24,beats)
def bass(at,m,d,v):
    x=t(d+.15);ph=2*pi*x*hz(m)
    w=np.sin(ph)+.22*np.sin(ph*2)+.12*np.sin(ph*3+.25)+.05*np.sin(ph*4)*e(x,.34)
    put(at,w,v,0,.052,.23,.045)
@lru_cache(None)
def choir(m,side,bright):
    # Model each partial as an ensemble with both tuning variance and a bow-noise skirt.
    L=262144
    spectrum=np.zeros(L//2+1,np.complex64)
    f=hz(m)
    for i in range(1,55):
        h=f*i
        if h>13300:break
        drift=.5+h*(.006 if bright else .004)
        region=int(16*drift*L/s)+1
        k=round(h*L/s)
        a,b=max(0,k-region),min(L//2,k+region)
        q=(np.arange(a,b)*s/L-h)/drift
        level=(.36+.69*np.exp(-((h-640)/450)**2)+.32*np.exp(-((h-2400)/650)**2))/i**(.87 if bright else 1.55)
        amp=(np.exp(-.66*q*q)+.053*np.exp(-.029*q*q))*level/drift**.5
        spectrum[a:b]+=amp*np.exp(2j*pi*r.random(b-a))
    return norm(np.fft.irfft(spectrum).astype('f'))
def pad(at,notes,d,v,attack=.45,bright=False):
    x=t(d+.77)
    for j,m in enumerate(notes):
        for side in [1,-1]:
            w=np.roll(choir(m,side,bright),int(r.random()*s*4))[:len(x)]
            put(at-.17+j*.021,w,v/(len(notes)**.5*1.44),side*.77,attack,.98,.61)
def arp(at,notes,v,d=.25,kind='felt',dec=.22):
    for j,m in enumerate(notes):
        if m:
            y=at+d*j+r.uniform(-.005,.005)
            pan=.55*np.sin(j*1.44+at)
            gain=v*(1 if j%4==0 else r.uniform(.56,.91))
            tone(y,m,gain,dec,pan,kind)
            tone(y+.375,m,gain*.23,dec,-pan,kind)
def logo(at,v=1):
    for dt,m,p in [(0,62,-.22),(.332,69,.19),(.515,76,.31),(.81,78,0)]:
        tone(at+dt,m,.25*v,.57,p,'glass',.72)
        tone(at+dt,m-12,.19*v,.54,-p,'felt',.58)
        tone(at+dt+.03,m+12,.045*v,.24,-p,'glass')
    tone(at+.81,50,.25*v,.66)
# harmony, bass and keys
G=(31,[50,54,57,59,62]);D=(38,[45,52,54,57,61]);F=(30,[45,50,52,57,62]);B=(35,[47,54,57,61,62]);A=(33,[47,52,57,61,64]);E=(28,[47,52,54,55,59]);S=(33,[45,52,55,59,62])
def chords(at,sequence,d=2,v=1,strings=.0,keys=.1):
    for i,(m,notes) in enumerate(sequence):
        y=at+d*i
        pad(y,notes,d,v*.109,min(d*.46,.82))
        bass(y,m,d,v*.205)
        if strings:pad(y,[n+12 for n in notes[1:]],d,strings*.09,.81,True)
        if keys:
            for k,n in enumerate(notes[:4]):tone(y+.034*k,n,keys,.75,-.36+.21*k)
def band(at,d,v,dense=False):
    for i in range(0,d*8):
        y=at+i*.125
        if i%16 in ([0,4,8,11,14] if dense else [0,6,10]):kick(y,.42*v)
        if i%16 in ([4,12] if dense else [8]):snare(y,v*.19)
        if i%4==2:hat(y,.066*v,.079 if i%8==6 else .035)
        elif i%2==0:hat(y,.032*v,.021,.43)
        elif dense:tick(y,.024*v,.42,2400)
def line(at,notes,v=.21,d=.5):
    for i,m in enumerate(notes):
        if m:
            y=at+d*i
            tone(y,m,v,.69,.1)
            tone(y+.009,m-12,v*.62,.66,-.11,'glass')
            tone(y+.375,m,v*.235,.51,-.45,'glass')
            tone(y+.013,m+12,v*.14,.27,.46,'glass')
# Archive | one oscillator gradually acquires stereo, percussion, then space
air(0,6,.017,45,280,.9)
tone(.29,74,.122,.103,0,'chip')
tone(.84,81,.09,.075,0,'chip')
for at in [1.03,1.17,1.33,1.54,1.77,2.02,3.63,3.82,4,4.31,4.7,5.41]:key(at)
air(1.39,.54,.054,2600,7200,.13)
for i,m in enumerate([62,69,76,78,0,69,74,0,59,66,73,74,0,71,69,66]):
    if m:tone(2+i*.25,m,.115,.118,0,'chip',.12)
for i in range(4):tone(2+i, [38,38,35,35][i],.092,.39,0,'chip')
sweep(6,.65,.037)
x=t(.87)
put(6,np.sin(2*pi*(1150*x+810*x*x+22*np.sin(41*x)))*np.sign(np.sin(x*862)),.055,.21,.02,.3,.29)
air(6.39,.66,.054,710,4600,.19,-.53)
chords(6,[G,A,D],v=.55,keys=.067)
for i,ns in enumerate([[67,71,74,81],[69,73,76,83],[66,69,74,76]]):
    arp(6+i*2,ns+ns[::-1],.14,.25,'pluck',.137)
for j in range(12):
    if j%2==0:kick(6+j*.5,.26)
    else:snare(6+j*.5,.074)
    tick(6.25+j*.5,.07,r.uniform(-.8,.8))
for i in range(30):tick(10.5+i*.046,.054,r.uniform(-.8,.8),r.uniform(800,2700))
sweep(12,.88,.032)
band(12,6,.71)
chords(12,[B,G,A],v=.8)
line(12,[74,81,88,90,0,0,81,76,78,0,76,0],.145)
for j in range(3):
    at=13.28+1.57*j
    tone(at,83-j*2,.127,.104,.46,'ping')
    tone(at+.125,86-j*2,.099,.122,.46,'ping')
    air(at-.64,.43,.035,600,4400,.21,-.46)
# Agent | harmonics and a rising seed
sweep(18,.81,.063)
boom(18,.26)
chords(18,[E,F,G],v=.86,strings=.31)
for i in range(24):
    at=18+.25*i
    tick(at,.044,.6*np.sin(i),1400+700*np.sin(i))
    tone(at,[64,66,67,71,76,78,81][(i*5)%7],.106,.15,.7*np.cos(i),'glass')
band(18,6,.76)
for i in range(6):tone(24-i*.087,69+12*(i%2),.076,.51,.35*(-1)**i,'glass',rev=True)
boom(24,.32)
chords(24,[B,A,G,S],v=.96,strings=.72)
line(24,[78,0,76,0,81,0,0,0,83,0,81,78,76,0],.19)
band(24,6,.93,True)
for i in range(58):
    at=24+i*.125
    tone(at,[62,66,69,71,76,78,81,86,90][(i*3)%7+int(i/28)],.052+.001*i,.126,.72*np.sin(i*.42),'pluck')
    if i>=40:snare(at,.03+.006*(i-40))
sweep(31.22,3.9,.083)
sweep(32,.29,.048)
# Boot | liquid-glass motif
boom(32,.45)
chords(32,[D,G,B],4,1,.4,.162)
for i in range(42):
    at=32+11*r.random()
    tone(at,r.choice([74,78,81,83,88,90,93,95]),r.uniform(.019,.064),r.uniform(.08,.36),r.uniform(-1,1),'ping',.93)
air(31.8,11,.025,440,4300,3.1,-.52)
air(31.8,11,.024,410,3650,3.6,.65)
line(32,[78,0,0,0,76,0,69,0],.18)
sweep(36,1.09,.035)
logo(36,.91)
line(40,[76,0,0,74,0,69,0,0],.215)
sweep(40,.36,.025)
# Intent | close, tactile keys with a pulse
chords(44,[E,F,G,A,B,F],v=.64,keys=.112)
tone(44,81,.175,.16,.23,'ping')
for i in range(19):
    tick(44.58+i*.188,r.uniform(.013,.04),r.uniform(-.32,.32),r.uniform(530,1470))
for i in range(6):
    arp(44+i*2,[[64,66,71,76],[62,69,74,76],[62,67,71,78],[64,69,73,76],[66,71,74,78],[66,69,76,81]][i],.145,.5,'felt',.32)
for i,at in enumerate([48.8,49.22,49.58,50.12,51,52,52.33,53.16,54]):
    air(at-.18,.34,.023,770,3200,.18,.58*(-1)**i)
    tick(at,.12,.35*(-1)**i,890)
    tone(at,[78,81,83,90,88,86,83,81,78][i],.108,.12,.4*(-1)**i,'ping')
band(48,8,.61)
sweep(56,1.52,.051)
boom(56,.27)
chords(56,[G,D,B,A],v=.92,strings=.45)
line(56,[74,81,88,90,0,88,0,81,83,0,81,0,76,0,0,0],.167)
band(56,8,.93)
for y in [55.74,59.45,62.51,67.32,99.7,102.48,105.3]:
    for p in [-.79,.79]:
        air(y,3.1,.022,250,1800,.86,p)
        air(y+.33,2.3,.016,2300,6100,.66,p)
# Atlas | dispersed grains coalesce to an ostinato
sweep(64,1.83,.059)
chords(64,[E,F,G,S],v=.89,strings=.5,keys=.146)
for i in range(88):
    at=64+7.9*r.random()
    tone(at,r.choice([78,81,83,86,88,90,93,95,100]),r.uniform(.019,.081),.18,np.sin(i*1.26),'glass',.86)
boom(64,.28)
tone(68,81,.211,.34,.22,'ping')
tone(68.17,86,.16,.43,-.22,'glass')
for i in range(8):kick(68+.5*i,.21+i*.025)
sweep(72,2.46,.064)
def drive(y,seq,v):
    chords(y,seq,v=v,strings=.93*v)
    for i,(root,ns) in enumerate(seq):
        a,b,c,d,f=ns
        arp(y+i*2,[a,b+12,c,d+12,f,b,c+12,d,f+12,d,c+12,b,a,b+12,c+12,d+12],v*.122,.125,'pluck',.131)
        for k in range(8):
            m=(root+12 if k%2==0 else a)
            for p in [-.5,.5]:
                put(y+i*2+.25*k,choir(m,int(p*2),True)[:10220],v*.057,p,.035,.14)
boom(72,.27)
drive(72,[B,G,D,A,G,B,A],.95)
band(72,14,.93,True)
line(72,[78,0,81,83,0,0,81,78,76,0,0,69,73,0,76,0,74,81,88,90,0,0,88,86,81,0,76,0],.202)
for i in range(12):
    tone(72+.625*i,[74,78,81,83,86][i%5],.081,.108,.65*np.sin(i),'ping')
sweep(80,1.53,.059)
boom(80,.23)
sweep(86.42,1.67,.04)
tone(86,69,.15,.52,-.24)
# Consent | space between actions
pad(87,E[1],3.88,.057,.94)
tone(87,64,.21,1.06)
tone(87.09,71,.152,1.16,-.25)
tone(89,66,.137,1.05,.24)
tick(89.54,.092,-.25,730)
tick(91,.15,.17,830)
tone(91,74,.193,.245,0,'ping')
tone(91.16,81,.162,.445,.25,'glass')
pad(91,G[1],3,.101,.45)
bass(91,31,3,.163)
tone(94,74,.121,.69,-.47,'glass',rev=True)
# A room expands to a coast
drive(94,[F,G,S],.84)
line(94,[69,0,74,76,78,0,81,0,83,81,0,0],.215)
for i in range(11):kick(94+i*.5,.16+i*.021)
for i in range(22):snare(96.75+.125*i,.021+i*.005)
sweep(99.55,3.45,.077)
sweep(100,.27,.049)
drive(100,[D,A,B,G],1.11)
boom(100,.49)
band(100,8,1.12,True)
line(100,[74,81,88,90,0,88,0,81,83,0,86,0,81,0,78,76],.252)
for i,m in enumerate([78,81,76,73,74,78,71,69]):
    pad(100+i,[m-12,m],1,.09,.48,True)
sweep(108,1.86,.063)
boom(108,.32)
chords(108,[E,S],v=.92,strings=.77)
line(108,[79,0,78,0,76,0],.194)
for i in range(27):
    tone(108+.125*i,[74,76,81,83,86,90][(i*5)%6],.094,.13,.72*np.sin(i*.42),'glass')
sweep(111.58,2.5,.066)
boom(112,.389)
chords(112,[D],4,1.08,.49,.16)
tone(112,78,.213,1.41)
tone(112.05,81,.144,1.72,-.22,'glass')
tone(115,76,.18,.82,.22)
sweep(115,.58,.025)
logo(117,1.06)
print("synthesis done",flush=True)
# Stereo hall | sparse early reflections followed by a diffuse noise tail
for c in range(2):
    x=t(3.37)
    ir=filt(noise(x),5200)*e(x,.485)
    ir[:round(.045*s)]=0
    ir*=.75/np.sum(ir*ir)**.5
    for j in range(7):
        ir[round(r.uniform(.026,.12)*s)]=r.uniform(.07,.154)
    mix[:,c]+=sg.oaconvolve(room[:,c]*.82+room[:,1-c]*.18,ir)[:len(mix)]
    mix[:,c]=filt(mix[:,c]+beats[:,c],26,'high')
# Buffered bus gain, soft clip
level=np.sqrt(np.mean(mix.reshape(-1,480,2)**2,axis=(1,2)))
smooth=ndimage.gaussian_filter1d(level,28)
gain=np.clip((.245/(smooth+.04))**.54,.62,1.67)
gain*=curve(np.arange(len(gain))*.01,0,1,6,1,16,.96,24,.94,31,.96,32,1,40,.92,44,.84,52,.94,56,1,63,1,64,.84,68,.88,72,.97,81,1,86,.90,87,.81,93,.82,99,.96,100,1.06,107,1.06,108,1,111,.88,112,1,115,.86,117,1,120,1)
for j in range(120):
    sl=slice(j*s,(j+1)*s)
    factor=np.interp(j*100+np.arange(s)/480,np.arange(len(gain)),gain)
    mix[sl]=np.tanh(mix[sl]*factor[:,None]*.91)*.905
    if j%4==0:print(j,round(np.mean(smooth[j*100:(j+4)*100]),3),round(np.mean(gain[j*100:(j+4)*100]),3))
mix[-s:]*=np.linspace(1,0,s)[:,None]
io.wavfile.write('score.wav',s,(mix*32767).astype('int16'))
