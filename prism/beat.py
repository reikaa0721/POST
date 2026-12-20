"""ISLE / POST 2050, Edition 02.
'Prism', an electro-funk study in G minor. Original synthesis and foley.
Run from project root with Python 3.12, numpy and scipy.
"""
import numpy as np
from scipy import signal as sg, io, ndimage
from functools import lru_cache
rng=np.random.default_rng(205002)
s=48000
master=np.zeros((s*120,2),'f')
music,send=[np.zeros_like(master) for _ in range(2)]
duck=np.ones(s*120,'f')
def time(d):return np.arange(round(s*d),dtype='f')/s
def decay(t,d):return np.exp(-t/d)
def ex(t,d,a=.001):return decay(t,d)*(1-decay(t,a))
def h(m):return 440*2**((m-69)/12)
def sn(x):return np.sin(2*np.pi*x)
def fl(w,c=5000,b='low',order=2):
    return sg.sosfilt(sg.butter(order,c,b,fs=s,output='sos'),w).astype('f')
def hiss(t,a=1200,b=7200):
    w=fl(rng.standard_normal(len(t)),(a,b),'band')
    return w/w.std()
def put(pos,w,vol,pan=0,space=.13,bus=master,fade=.006):
    i=round(s*pos)
    if i<0:w=w[-i:];i=0
    if i>=len(master):return
    w=w[:len(master)-i]*vol
    l=min(len(w),round(s*fade))
    if l:w[-l:]*=np.linspace(1,0,l)
    cut=slice(i,i+len(w))
    for j,g in enumerate([(1-pan)**.5,(1+pan)**.5]):
        bus[cut,j]+=w*g
        if space:send[cut,j]+=w*(space*g)
def click(pos,v=.12,p=0,f=800):
    x=time(.091)
    w=sn(f*x-.6*decay(x,.004))*ex(x,.012,.00015)+hiss(x,1000,9000)*ex(x,.003,.0002)
    put(pos,w,v,p,.1)
def swish(pos,d,v=.035,p=0):
    # Physical filter crossing with its attack landing on pos
    x=time(d*1.4);b=np.minimum(1,x/d)**2*np.exp(-np.maximum(0,x-d)*13/d)
    for j in [-1,1]:
        w=(hiss(x,160,630)+hiss(x,720,2120)*.62+hiss(x,2100,12400)*.52*b)*b
        put(pos-d,w,v,j*.47+p*.5,.25)
def lift(pos,d,v=.04):
    swish(pos,d,v)
    x=time(d);y=x/d
    for i in (-1,1):
        for f in [98,196,294,392,587,784]:
            w=sn(f*d/(np.log(4))*4**(y-1)*(1+i*.003))*y**3
            put(pos-d,w,.46*v,i*.62,.21,fade=.03)
def drum(pos,v=.64):
    # 49 Hz kick and transient
    x=time(.39)
    w=sn(48.98*x-1.92*decay(x,.026)-.8*decay(x,.0025))+.29*sn(97.96*x)*decay(x,.07)
    w+=hiss(x,1700,5200)*.25*ex(x,.004,.0001)
    put(pos,np.tanh(w*1.68)*ex(x,.129,.0006),v,0,.028,fade=.07)
    g=1-min(1,v/.65)*.76*decay(x,.094)
    i=round(pos*s);duck[i:i+len(x)]=np.minimum(duck[i:i+len(x)],g)
def clap(pos,v=.38):
    x=time(.42)
    for i in (-1,1):
        w=hiss(x,710,2740)*.53+hiss(x,3100,12000)*.33+hiss(x,360,730)*.3
        env=ex(x,.053)
        for a in [.006,.014,.023,.034]:env+=np.where(x>a,np.exp(-(x-a)/.006),0)*.61
        put(pos-.015+i*.002,np.tanh(w*env*1.9),v*.56,.8*i,.27)
    put(pos,sn(191*x-.85*decay(x,.018))*ex(x,.062)+.4*sn(344*x)*ex(x,.03),v*.9,0,.15)
def hi(pos,v,d=.021,p=0):
    x=time(d*7)
    w=hiss(x,7200,13400)+.23*hiss(x,3600,6150)
    for f in [3891,7212,3311,4602,5740]:w+=.09*sn(x*f)
    put(pos,w*ex(x,d,.0008),v,p,.13)
def rim(pos,v=.16,p=-.3):
    x=time(.17)
    put(pos,(sn(x*455)+sn(x*827)*.81+sn(x*1293)*.3)*ex(x,.021,.0004),v,p,.25)
    click(pos,.47*v,p,2122)
def tom(pos,m=47,v=.25,p=0):
    x=time(.31);ph=h(m)*x-decay(x,.025)
    put(pos,(sn(ph)+.19*sn(2*ph))*ex(x,.079),v,p,.16)
def key(pos):
    p=rng.uniform(-.56,.56)
    click(pos,.071,p,rng.uniform(1100,2700));click(pos+.038,.039,p,1563)
    x=time(.086)
    put(pos,hiss(x,192,529)*ex(x,.019),.09,p,.09)
def pop(pos,m,v=.2,p=0,d=.14):
    x=time(min(2.8,d*6));ph=x*h(m)-1.49*decay(x,.006)
    put(pos,(sn(ph)+.18*sn(ph*2.01)*decay(x,.041))*ex(x,d,.0016),v,p,.36)
def chip(pos,m,d,v,p=0):
    x=time(d);f=h(m)
    w=fl(np.where((x*f)%1<.28,1.,-.39),5500)
    put(pos,w*ex(x,.38,.0004),v,p,.04)
def slap(pos,m,d=.21,v=.31,p=0):
    x=time(d+.018);ph=h(m)*x-.155*decay(x,.027)
    w=sn(ph)+.35*sn(ph*2)+.18*sn(ph*3)+sn(ph*4)*.13
    for i in range(5,20):
        w+=ex(x,.55/i,.001)*sn(ph*i*(1+i*.00011)+.14)*(1.32/i)
    w=np.tanh(w*1.27)*ex(x,.48,.002)
    w+=hiss(x,650,2400)*ex(x,.009)*.1
    put(pos,w,v,p,.036,music,fade=min(.055,d*.3))
def glass(pos,m,v=.18,d=.28,p=0):
    x=time(min(4,d*6));ph=h(m)*x
    w=(sn(ph+.13*decay(x,.08)*sn(ph*2.003))+.21*sn(ph*3.98)*decay(x,.1)+.13*sn(ph*2.01)*decay(x,.17))*ex(x,d,.0016)
    put(pos,w,v,p,.49)
def stab(pos,notes,d,v=.092,sustain=False):
    # Plucked DX stabs transforming into bowed brass
    x=time(d+.04)
    for i,m in enumerate(notes):
        f=h(m);p=(i%2-.5)*1.14
        for side in [-1,1]:
            ph=x*f*(1+side*.0032)+.002*sn(4.9*x+i*.3)
            if sustain:
                w=sn(ph)+sum(sn(ph*n)/n for n in range(2,10))
                w=w*ex(x,3.2,.11)
            else:
                w=sn(ph+(.06+.39*decay(x,.044))*sn(ph*2.003))
                w+=.17*sn(ph*2)*decay(x,.15)
                w*=ex(x,.28,.003)
            put(pos+.004*i,w,v*.54,side*.51+.43*p,.38,music,fade=min(.14,d*.3))
def hook(pos,m,d,v=.18,p=0,mode=0,echo=True):
    x=time(d+.025)
    for side in [-1,1]:
        ph=x*h(m)*(1+side*.0027)-.38*decay(x,.012)+.05*sn(5.6*x)*np.minimum(x*4,1)
        bright=.26*decay(x,.114)+.06
        if mode==0:w=sn(ph+bright*sn(2*ph))+.27*sn(ph*.5)
        else:
            w=sn(ph)+.32*sn(2*ph)+.19*sn(3*ph)+.22*sn(4*ph)+.09*sn(6*ph)
            w+=.31*sn(ph*.5)
        w=np.tanh(w*1.33)*ex(x,.72,.003)
        put(pos,w,.56*v,p+.265*side,.39,music,fade=.048)
        if echo:put(pos+.375,fl(w,2550),.126*v,-p+.71*side,.38,music,fade=.071)
def beat(a,i,level=1,busy=False,drive=False):
    # Straight hats against swung sixteenths
    for k in ([0,4,8,12] if drive else [[0,3,6,10],[0,6,8,11,14],[0,3,6,8,10],[0,6,10,15]][i%4]):
        drum(a+k*.125,.66*level*(1 if k%4==0 else .87))
    for k in (4,12):clap(a+k*.125+.008,.41*level)
    for k in range(16):
        if not busy and k%2:continue
        u=.112 if k%4==2 else (.048 if k%2==0 else rng.uniform(.022,.049))
        hi(a+k*.125+.016*(k%2)+.004,level*u,.061 if k%4==2 else .016,.2 if k%2 else -.24)
    if busy:
        for k in ([3,9,15] if i%2 else [1,7,10]):
            rim(a+k*.125+.013,.078*level,.38)
        if i%4==3:clap(a+1.884,.16)
G=(31,(55,58,62,65,69));E=(39,(55,58,62,65,67));B=(34,(53,57,62,65,70))
C=(36,(52,58,62,67));D=(38,(54,57,60,64));F=(41,(53,57,60,67))
prog=[G,E,B,C]
def groove(a,i,ch,v=1,long=False):
    root,notes=ch
    pat=[[(0,0,3),(3,12,.7),(6,0,2.4),(9,7,.83),(10,12,1.48),(13,7,1.64)],
         [(0,0,3),(4,12,1),(6,0,1.4),(8,0,2.73),(11,12,1),(14,7,1.55)],
         [(0,0,3),(3,12,.82),(6,7,1.49),(8,0,2.1),(11,12,1.5),(14,12,.9),(15,7,.88)],
         [(0,0,1.5),(2,12,1),(3,7,.7),(6,0,2.92),(10,0,1.55),(13,7,1.8)]][i%4]
    if long:pat=[(0,0,5.5),(6,12,1.6),(8,0,5.4),(14,7,1.5)]
    for k,j,d in pat:slap(a+k*.125+.011*(k%2),root+j,d*.125,.325*v*(.87 if j else 1))
    for k in ([2,7,10,14] if i%2 else [0,3,6,11,14]):
        stab(a+k*.125+.014*(k%2),notes,.19 if k%2 else .26,.089*v)
    if long:stab(a-.04,notes,2,.048*v,True)
mel=[[(0,79,2.4),(3,82,1.5),(6,86,3),(10,84,1.65),(13,82,2.47)],
     [(2,79,1.8),(5,77,1.9),(8,74,4.4),(14,77,1.32)],
     [(0,79,2.1),(3,82,2.2),(6,86,2.7),(10,89,1.7),(13,86,2.2)],
     [(0,84,3.5),(5,82,1.63),(8,79,5.7)]]
def melody(a,i,v=.18,style=0,trans=-12):
    for k,n,l in mel[i%4]:
        hook(a+k*.125+.013*(k%2),n+trans,l*.125,v,.11*(i%2-.5),style)
def run(a,pr,lead=True,busy=True,drive=False,style=0,v=1):
    for i,ch in enumerate(pr):
        t=a+i*2
        beat(t,i,v,busy,drive)
        groove(t,i,ch,v,drive)
        if lead:melody(t,i,.19*v,style)
def fill(a):
    for i,m in enumerate([52,52,49,46,43,38]):
        tom(a-.75+i*.125,m,.13+.022*i,.56-i*.2)
    swish(a,.32,.038)
# Cursor to cloud
chip(.105,79,.065,.28);chip(.39,82,.065,.24)
for j in range(2):
    for k,m,d in mel[j]:
        if k==0:continue
        chip(j*2+k*.125,m,d*.124,.21,-.1)
    for k in range(8):
        if j or k>3:chip(j*2+k*.25,[43,55,50,55,46,53,50,55][k]-(0 if j==0 else 4),.16,.17,.11)
    for k in [0,3,7,8,9,14]:key(j*2+.125*k+.015)
for j in [0,2,4,6]:hi(3+j*.125,.085)
swish(4,.225,.054)
for i,m in enumerate([70,74,77,82,86]):
    chip(4+i*.083,m,.081,.135,i*.23-.43)
for i in range(2):
    beat(4+2*i,i,.73)
    for k in range(8):
        ch=prog[i+2]
        chip(4+2*i+k*.25,ch[1][k%4]+12,.111,.1,.4*(-1)**k)
    groove(4+2*i,i,ch,.76)
for j in range(7):
    click(6+(.18*j),.079,rng.uniform(-.52,.52))
fill(8)
run(8,prog,True,False)
pop(8,79,.22);pop(8.13,86,.16)
for a in [9,10.25,10.75,13,14.375]:swish(a,.137,.034)
for i in range(7):
    glass(12+i*.125,[74,77,79,82,84,86,89][i],.089,.24,.6*sn(i*.23))
lift(16,1.8,.041)
# Spatial dispersal
for i,(root,notes) in enumerate(prog):
    a=16+i*2
    stab(a,notes,2,.066,True);slap(a,root,1.44,.28)
    if i<2:
        drum(a,.56);drum(a+.75,.4);clap(a+1,.27)
    for j in range(8):
        glass(a+j*.25,notes[(3*j)%len(notes)]+12,.088,.32,.7*sn(j*.19+i*.1))
for j in range(19):
    hi(21+j*.125,.038+j*.003,.058,rng.uniform(-.83,.83))
lift(23.7,2.73,.073)
# Color wall, cut to logo
run(24,[G,E],True,True,True,1)
for i in range(7):swish(24+i*.5,.215,.028,.83*sn(i*.32))
fill(28)
def logo(a):
    drum(a,.83)
    for dt,m in [(0,67),(.375,70),(.75,74),(1.25,84)]:
        glass(a+dt,m,.211,.72,dt*.44-.24)
        hook(a+dt,m-12,.31,.14,0,0,False)
    slap(a,31,1.38,.32)
    stab(a,G[1],2.73,.052,True)
logo(28)
for k in range(3):rim(31.25+.25*k,.121)
swish(32,.45)
# Create show, retrieve photos
run(32,[G,E],False,False,False,v=.8)
for k in [0,.144,.252,.393,.519,.712,.83,1,1.126,1.29,1.44,1.619,1.745,2.003,2.21,2.37]:key(32+k)
pop(35.5,74);pop(35.635,79,.16)
run(36,prog,True,True)
for i in range(5):
    swish(36+i*.47,.23,.034,.6*(-1)**i)
    click(36+i*.47,.12,-.35*(-1)**i,725)
for k in range(7):key(40.15+k*.14)
glass(41.5,86,.177)
fill(44)
# Memories
run(44,prog,False,False,False,v=.88)
for i,ch in enumerate(prog):
    for k in [0,3,6,10,15]:
        glass(44+i*2+k*.125,ch[1][k%len(ch[1])]+12,.103,.21,.55*sn(.14*k))
click(47,.23);pop(47,79,.26);pop(47.125,86,.21)
swish(47.37,.29,.046)
for i in [0,1]:
    click(50+i,.18);pop(50+i,76+i*3,.271);glass(50.11+i,82+i*2,.118)
glass(52,86,.234,.72);glass(52.135,91,.146,.42);drum(52,.68)
stab(52,G[1],1.8,.064,True)
slap(52,31,1.4,.25)
lift(54,1.31,.042)
# Palette
run(54,[E,B,C],False,True,False,v=.84)
for i,m in enumerate([74,77,79,84]):
    a=56+i
    click(a,.133,-.4+i*.22)
    pop(a,m,.264,-.38+i*.22,.25);glass(a+.115,m+12,.125)
    swish(a,.206,.024)
lift(60,.89,.058)
run(60,[G,E,B],True,True,True,1)
for i in range(3):
    swish(60+i*2,.31,.042)
# Strip away the clock, restart at 80 and smoothly reach 120
drum(66,.62);stab(66,G[1],5.94,.059,True)
slap(66,31,1.42,.24)
for i in range(6):glass(66+.25*i,[70,74,77,79,82,86][i],.116,.33,i*.24-.63)
for j in range(18):
    click(68+(j/18)**.73*3.85,.085,j*.06-.5,740+j*60)
for i in range(7):
    # Integral of tempo curve anchored to the 72-second downbeat.
    d=12-np.sqrt(144-12*i)
    a=72-d
    if i:drum(a,.6)
    if i:pop(a,67,.122,.01,.086)
    if i%2:rim(a,.15)
lift(72,1.27,.051)
run(72,[G,E,B],True,True,True,1)
fill(78)
# Three agents, one downbeat
run(78,[G,E,B,C],False,True,False,v=.88)
for i,ch in enumerate([G,E,B]):
    for k in range(4):
        m=ch[1][k]+12
        glass(78+2*i+.25*k,m,.123,.24,i*.46-.45)
    a=80+2*i;pop(a,[79,82,84][i],.25,i*.44-.36,.22)
    click(a,.15);swish(a,.36,.041)
glass(84.22,91,.125,.45)
swish(86,.295,.042)
# Sharing
for i,ch in enumerate(prog):
    a=86+i*2
    stab(a,ch[1],2,.052,True);slap(a,ch[0],1.4,.202)
    for k in [0,3,6]:
        hi(a+.25*k,.069,.028)
    if i!=2:drum(a,.52);rim(a+.75);rim(a+1.5)
    if i<2:melody(a,i,.143)
click(90,.185);pop(90,74,.238,-.09,.12)
pop(90.14,82,.18,.12,.193)
click(91.5,.19);pop(91.5,79,.24,.01,.22);glass(91.625,86,.21,.54)
lift(94,1.53,.056)
# Moving from personal space to stage
run(94,[E,F,D],False,True,True,v=.85)
for i in range(3):
    swish(94+i*2,.6,.032,(-1)**i*.74)
    for j in range(8):
        m=[E,F,D][i][1][j%4]+12
        glass(94+2*i+.25*j,m,.116,.158,sn(.125*j)*.72)
for i in range(25):clap(96.63+i*.125,.049+i*.006)
lift(99.72,2.88,.071)
# Finale
run(100,prog,True,True,True,1,1.025)
for i in range(4):
    for k,m,l in mel[i]:
        glass(100+2*i+.125*k,m,.094,.261)
    swish(100+2*i,.49,.036)
    hi(100+2*i,.102,.177,.18)
fill(108)
run(108,[G,E],True,True,True)
for i in range(24):
    a=108+.125*i
    swish(a,.108,.038,.92*sn(.084*i))
    click(a,.105,.68*sn(.084*i),900+i*65)
lift(111.48,1.83,.069)
logo(114)
for j,m in enumerate([79,82,86,84]):
    glass(117+[0,.23,.46,.84][j],m,.232,.45,j*.17-.25)
    if j==3:
        stab(117.86,[55,58,62,67],1.4,.061,True);slap(117.85,31,.86,.184)
# Glue and ambience
print('arranged',flush=True)
for c in [0,1]:
    x=time(2.42)
    ir=hiss(x,180,7300)*ex(x,.342,.09)
    ir[:1120]=0
    ir*=.72/np.sqrt((ir**2).sum())
    for j in range(6):ir[rng.integers(1300,3900)]+=.128
    room=sg.oaconvolve(.81*send[:,c]+.19*send[:,1-c],ir)[:len(master)]
    master[:,c]+=music[:,c]*duck+room
    master[:,c]=fl(master[:,c],29,'high')
def rewind(pos,d):
    i=int(s*pos);x=time(d)
    # Nonlinear reverse resampling of the original mix, plus a pitching spool motor.
    y=x/d
    idx=(i-1-s*d*(6*y+18*y**3)).astype('i')
    w=master[idx]
    for c in range(2):
        wave=fl(fl(w[:,c],570,'high'),7300)
        phase=d*(330*y+1380*y**3+.18*sn(7*y))
        motor=sn(phase)+.49*sn(phase*2.008)+.22*sn(phase*3)
        w[:,c]=wave*.76+.092*motor+.041*hiss(x,1100,6800)
    return w*np.interp(y,[0,.051,.46,.913,1],[0,.8,1,1,0])[:,None]
master[111*s:114*s]*=np.interp(time(3),[0,.484,.505,3],[1,1,0,0])[:,None]
master[112*s:114*s]+=rewind(112,2)
def write(fname,w):
    level=np.sqrt(np.mean(w.reshape(-1,480,2)**2,axis=(1,2)))
    smooth=ndimage.gaussian_filter1d(level,22)
    gain=np.clip((.228/(smooth+.028))**.61,.65,1.8)
    for j in range(len(w)//s):
        sl=slice(j*s,(j+1)*s)
        g=np.interp(j*100+np.arange(s)/480,np.arange(len(gain)),gain)
        w[sl]=.86*np.tanh(w[sl]*g[:,None]*1.04)
    w[-s:]*=np.linspace(1,0,s)[:,None]
    io.wavfile.write(fname,s,(w*32767).astype('int16'))
    print(fname,len(w)/s,np.round(np.sqrt(np.mean(w.reshape(-1,2*s,2)**2,axis=(1,2))),2))
short=[]
for a,b in [(0,4),(20,40),(44,54),(66,74),(88,94),(100,103),(110,112),(113,120)]:
    w=master[a*s:b*s].copy()
    w[:190]*=np.linspace(0,1,190)[:,None];w[-960:]*=np.linspace(1,0,960)[:,None]
    short.append(w)
short=np.concatenate(short)
short[s*53-240:s*53]*=np.linspace(1,0,240)[:,None]
short[s*53:s*54]=rewind(103,1)
write('short.wav',short)
write('beat.wav',master)
