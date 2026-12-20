import skia as s, numpy as np
from math import *
from functools import lru_cache
B='0B0B0F';W='F7F7FA';L='CCFF32';P='FF5387';V='5551FF';M='25E8B1';O='FF6934';Y='FFC84F';A='7AE8FF';F='FFFFFF'
colors=[M,P,V,L,O,A,Y]
def sat(x):return min(1,max(0,x))
def e(x,a=0,d=.55):
 u=sat((x-a)/d);return u*u*(3-2*u)
def spring(x,a=0,d=.8):
 u=sat((x-a)/d)*8;return 1-exp(-u)*(cos(1.04*u)+.7*sin(1.04*u))
def mix(a,b,u):return a+(b-a)*u
def col(k,a=1):return (round(sat(a)*255)<<24)+int(k,16)
def pen(k,a=1,w=0):
 p=s.Paint(Color=col(k,a),AntiAlias=True)
 if w:p.setStrokeWidth(w);p.setStyle(s.Paint.kStroke_Style);p.setStrokeCap(s.Paint.kRound_Cap);p.setStrokeJoin(s.Paint.kRound_Join)
 return p
def bg(k=B):c.clear(col(k))
R=s.Rect.MakeXYWH
def box(x,y,w,h,r,k,a=1,b=0):c.drawRoundRect(R(x-w*.5,y-h*.5,w,h),r,r,pen(k,a,b))
def circle(x,y,r,k,a=1,b=0):c.drawCircle(x,y,r,pen(k,a,b))
def line(x,y,u,v,k,w=4,a=1):c.drawLine(x,y,u,v,pen(k,a,w))
def poly(pts,k,w=0,a=1):
 p=s.Path();p.addPoly(pts,not w);c.drawPath(p,pen(k,a,w))
def arc(x,y,r,b,d,k,w,a=1):c.drawArc(R(x-r,y-r,2*r,2*r),b,d,False,pen(k,a,w))
faces=[s.Typeface.MakeFromFile(f'i{i}.ttf') for i in (800,580,900)]
@lru_cache(300)
def font(z,i=0):
 f=s.Font(faces[i],z);f.setSubpixel(True);f.setHinting(s.FontHinting.kNone);return f
def tw(v,z,i=0):return font(z,i).measureText(v)
def text(v,x,y,z,k=B,a=1,i=0,j=.5):
 if a<=0:return
 ft=font(z,i);c.drawString(v,x-ft.measureText(v)*j,y+z*.355,ft,pen(k,a))
def at(x=960,y=540,q=1,r=0):
 c.save();c.translate(x,y);c.rotate(r);c.scale(q,q)
def out():c.restore()
def tag(x,y,v,z,k,fg,a=1):
 box(x,y,tw(v,z)+z*1.55,z*1.87,z,k,a);text(v,x,y,z,fg,a)
def grad(x,y,u,v,*colors):
 p=pen(B);p.setShader(s.GradientShader.MakeLinear([(x,y),(u,v)],[col(k) for k in colors]));return p
def shadow(x,y,w,h,r,a=1):
 for i in range(1,10):box(x,y+i*2+8,w+i*6,h+i*6,r+i*3,B,a*.014)
def cursor(x,y,p=0,q=1):
 at(x,y,q*(1-.18*sin(p*pi)),-12)
 if p:circle(0,0,20+105*p,V,1-p,9)
 pts=[(0,0),(5,89),(27,65),(43,100),(61,92),(45,57),(79,56),(0,0)]
 poly([(i,j+6) for i,j in pts],B,12,.18);poly(pts,F,10);poly(pts,B);out()
def tick(x,y,q=1,k=B):
 at(x,y,q);poly([(-24,0),(-6,18),(26,-18)],k,10);out()
def star(x,y,r,k,a=1):
 pts=[(x+r*cos(i*pi/5+pi/2+pi)*(.47 if i%2 else 1),y+r*sin(i*pi/5+pi/2+pi)*(.47 if i%2 else 1)) for i in range(10)];poly(pts,k,0,a)
def pop(v,t,start,z,k,x=960,y=540):
 a=spring(t,start,.66)
 if a>.005:at(x,y+58*(1-a),a);text(v,0,0,z,k);out()
def burst(x,y,r,k,t,n=18,w=16):
 for j in range(n):
  u=2*pi*j/n+t;a=r*(.35+.12*sin(t*4));line(x+a*cos(u),y+a*sin(u),x+r*cos(u),y+r*sin(u),k,w)
def bars(x,y,w,h,t,k,n=19):
 for j in range(n):
  v=j/(n-1);l=(.06+.94*sin(v*pi)**.7)*(.58+.28*sin(t*8+j*1.22)+.14*cos(t*11-j*.45))*h
  box(x+(v-.5)*w,y,w/n*.68,l,w/n*.34,k)
def flower(x,y,r,k,t,n=8):
 for j in range(n):
  u=2*pi*j/n+t;circle(x+cos(u)*r*.53,y+sin(u)*r*.53,r*.29,k)
def mark(x,y,z,t=0):
 at(x,y,z/300)
 c.drawRoundRect(R(-150,-150,300,300),73,73,grad(-100,150,80,-155,'2814C9',V,'9893FF'))
 for j in reversed(range(6)):
  u=j*pi/9
  at(-54+j*14,44-j*16,1,22-j*7+sin(t)*6)
  box(0,0,68,153,34,['E2FF46','9CFD7C','44ECB9','8CEAFF','DBEEFF',F][j])
  out()
 out()
def wall(t):
 bg();u=t-24;b=e(u,1.6,1.5);z=1-.34*e(u,0,1.5)+7.5*b**3
 at(960,540,z,-11+11*b)
 c.translate(-576*(1-e(u,0,2.7)),0)
 for j in range(-4,5):
  for i in range(-4,6):
   x=i*576;y=j*361
   if c.quickReject(R(x-280,y-172,560,345)):continue
   at(x,y);a=(i+11*j)%9
   k=[B,P,L,V,A,Y,M,F,O][a]
   c.clipRRect(s.RRect.MakeRectXY(R(-280,-172,560,344),44,44),True)
   box(0,0,560,345,44,k)
   if a==0:mark(0,0,256,u)
   if a==1:burst(0,0,160,W,u*1.2,26,18)
   if a==2:text('Aa',0,0,243,B,1,2)
   if a==3:
    for jj in range(21):
     at(0,0,1,jj*5+u*17);box(0,0,376-jj*12,290-jj*10,50,A,1,4);out()
   if a==4:bars(0,0,430,305,t,B)
   if a==5:flower(0,0,178,B,t);circle(0,0,60,Y)
   if a==6:
    for j2 in range(12):circle(0,0,(21*j2+t*58)%246,B,1,10)
   if a==7:star(0,0,142,V)
   if a==8:
    for j2 in range(12):line(-360+65*j2,190,-220+65*j2,-190,B,24)
   out()
 out()
 if u>2.87:
  c.drawColor(col(B,e(u,2.87,.48)))
  for i,ch in enumerate('POST'):
   a=spring(u,3.12+.09*i,.67)
   if a>.003:
    x=960-tw('POST',400)/2+tw('POST'[:i],400)+tw(ch,400)/2
    at(x,540+194*(1-a),a);text(ch,0,0,400,F);out()
  v=e(u,5,.48);text('Computing, reimagined.',960,843-42*v,80,M,v,1)
  circle(960,540,1250*e(u,7.38,.62)**2,W)
coast=s.Image.MakeFromEncoded(s.Data.MakeFromFileName('coast.png'))
def pic(i,x,y,w,h,r):
 rr=R(x-w/2,y-h/2,w,h);c.save();c.clipRRect(s.RRect.MakeRectXY(rr,r,r),True)
 ww=min(830,464*w/h);hh=ww*h/w
 c.drawImageRect(coast,R(418+836*(i%2)-ww*.5,235+470*(i//2)-hh*.5,ww,hh),rr,s.SamplingOptions(s.FilterMode.kLinear));out()
def entry(t):
 bg(W);u=t-32
 if u<4:
  a=spring(u,0,.7);at(960,540,.76+.24*a)
  shadow(0,0,1430,216,108);box(0,0,1430,216,108,F);box(0,0,1430,216,108,V,1,7)
  mark(-587,0,144,u)
  s1='Make a light show.'[:int(18*sat((u-.38)/2.25))]
  text(s1,-455,0,103,B,1,1,0)
  if u<2.8 or int(5*u)%2:box(-446+tw(s1,103,1),0,7,113,4,V)
  circle(602,0,79,V);line(602,29,602,-29,F,10);poly([(573,-3),(602,-33),(631,-3)],F,10)
  cursor(611+270*(1-e(u,2.52,.54)),18+455*(1-e(u,2.52,.54)),e(u,3.1,.6));out()
  circle(1545,540,1800*e(u,3.38,.62)**2,L)
 else:
  bg(L if u<8 else W)
  v=e(u,7.25,.75)
  for j in range(4):
   a=spring(u,4+.5*j,1)
   if a<.01:continue
   x=960+(1 if j%2 else -1)*(610*a-540*v)
   y=540+(1 if j>1 else -1)*(290*a-270*v)
   at(x,y,a*(1-.79*v),[-13,12,10,-9][j]*(1-v))
   box(0,0,545,359,35,F);pic(j,0,0,513,327,24);out()
  if u<8:
   at(960,540,1-v);text('From',0,-76,142);text('what?',0,73,142);out()
  else:
   bg(W);a=spring(u,8,.74)
   text('Find my trip to',960,291,109,B,a)
   s1='Algarve'[:int(sat((u-8.4)/1.22)*7)]
   text(s1,960,541,234,V)
   box(982+tw(s1,234)*.5,546,9,229,5,V,1-e(u,9.9))
   for i in range(4):
    a=spring(u,9.85+i*.09,.82)
    if a>0:at(447+342*i,856+205*(1-a),a,(-1)**i*4);pic(i,0,0,320,188,26);out()
   tag(960,860,'June 2048',46,B,F,e(u,10.55))
def draw(t):
 if t<24:
  import eras
  eras.draw(c,t)
 elif t<32:wall(t)
 elif t<44:entry(t)
 elif t<54:select(t)
 elif t<66:sample(t)
 elif t<78:tempo(t)
 elif t<86:orchestra(t)
 elif t<94:share(t)
 elif t<108:
  import concert
  concert.draw(c,t)
 else:finish(t)

from model import replay,files,picks
rgb=coast.toarray(colorType=s.ColorType.kRGBA_8888_ColorType)
def pixel(x,y):
 x,y=round(418+830*(x-.5)),round(235+464*(y-.5))
 return '%02x%02x%02x'%tuple(rgb[y-6:y+6,x-6:x+6,:3].mean((0,1)).astype(int))
swatches=tuple(pixel(x,y) for x,y in picks)
def state(t):return replay(t,swatches)
def travel(t,keys):
 x,y=keys[0][1:]
 for i,(a,b,d) in enumerate(keys[1:]):
  f=keys[i][0];v=e(t,f,a-f);x=mix(x,b,v);y=mix(y,d,v)
 return x,y
def select(t):
 bg(W);u=t-44;sess=state(t);re=e(u,3.25,.85);done=e(u,7.85,.42)
 text('Algarve',189,181,126,B,1,0,0)
 text('MEMORY ATLAS   /   06.2048',194,290,37,'707075',1,1,0)
 box(1482,206,450,128,64,B if sess.filtered else F)
 star(1325,205,40,Y)
 text('Favorites',1528,205,60,F if sess.filtered else B)
 for i in [1,3,2,0]:
  name=files[i];fav=i%2==0
  a=spring(u,i*.088,.96)*(1-e(u,3,.48) if not fav else 1)
  if a<.003:continue
  x=mix(321+i*426,644+316*i,re);y=607+(1-a)*320+39*re-41*done
  b=spring(t,50+i*.5,.63)
  at(x,y,a*(1+.41*re)*(1+.032*sin(b*pi)))
  shadow(0,0,392,384,48,.6);box(0,0,392,384,48,F)
  if i==2:
   box(0,-38,368,284,38,V);bars(0,-38,316,206,t,F,28)
  else:pic([0,1,0,2][i],0,-38,368,284,38)
  if fav:star(-128,-113,39,Y)
  text(name,0,143,40)
  if name in sess.selected:
   box(0,0,393,386,49,V,1,8)
   circle(133,-119,45*b,V);tick(133,-119,.87*b,F)
  out()
 if done>0:tag(960,966-8*done,'Use both',55,V,F,done)
 x,y=travel(u,[(1.8,2030,820),(2.95,1548,234),(3.55,1548,234),(5.93,644,647),(6.28,644,647),(6.93,1254,635),(7.35,1254,635),(8.33,1008,943)])
 cursor(x,y,e(u,3,.46)+e(u,6,.49)+e(u,7,.37)+e(u,8.5,.5))
 z=e(u,8.72,1.28)**2
 if z>0:circle(962,944,1540*z,V)
def sample(t):
 u=t-54;ss=state(t)
 if u<6:
  bg(V);a=spring(u,.01,.94)
  text('Pick the colors.',960,130-200*(1-a),106,F)
  at(960,545,.41+.59*a)
  box(0,0,1124,642,55,F);pic(0,0,0,1100,618,45)
  keys=[(.9,220,280)]
  for i,(x,y) in enumerate(picks):
   key=((x-.5)*1100,(y-.5)*618)
   keys.extend([(1.97+i,*key),(2.24+i,*key)])
  x,y=travel(u,keys)
  for i,k in enumerate(ss.palette):
   xx,yy=keys[i*2+1][1:]
   circle(xx,yy,20,k);circle(xx,yy,20,F,1,6)
  z=spring(u,.7,.7)*(1-e(u,5.4,.44))
  if z>.01:
   circle(x,y,79*z,B,.19,17*z);circle(x,y,78*z,pixel(x/1100+.5,y/618+.5));circle(x,y,78*z,F,1,11*z)
   circle(x,y,9*z,F,1,4*z)
  out()
  for j,k in enumerate(swatches):
   x=682+185*j;circle(x,963,61,F,.3,6)
   if j<len(ss.palette):
    q=spring(t,56+j,.63);circle(x,963,64*q,k);circle(x,963,64*q,F,1,7)
  circle(1237,963,1790*e(u,5.56,.44)**2,swatches[-1])
 else:
  v=u-6;bg(B)
  # Expand the four sampled colors into a wave field and then into light.
  for j in range(44):
   f=j/43;phi=6*f+v*3.4;x= -1580+70*j
   z=1+.16*exp(-8*(v%.5))
   h=(505+260*sin(phi*1.7)+146*cos(phi*2.6))*z
   at(960+x,540+161*sin(phi*1.71)+66*cos(phi*3),1,16*sin(v*2))
   g=e(v,1.11+f,.88)
   def tint(a,b):
    return ''.join('%02x'%round(mix(int(a[i:i+2],16),int(b[i:i+2],16),g)) for i in (0,2,4))
   p=grad(0,-h*.5,0,h*.5,*(tint(swatches[i],k) for i,k in zip((1,3,2,0),(A,V,P,O))))
   c.drawRoundRect(R(-27,-h/2,54,h),27,27,p);out()
  if v<2:
   tag(960,540,'From a wave.',120,F,B)
  elif v<4:
   tag(960,540,'To a waveform.',119,L,B)
  else:
   a=e(v,4,.67);circle(960,540,1210*a**2,B)
   pop('Set the tempo.',v,4.3,176,F)

def tempo(t):
 bg();u=t-66;ss=state(t)
 dial=e(u,0,.45);z=e(u,7.5,.52)
 phase=(u-6)*2+(min(0,u-6)**2)/12
 punch=exp(-8*(phase%1))
 if u<8:
  at(960,540,(.55+.45*dial)*(1+.026*punch)+.51*z)
  for j in range(81):
   ang=(136+j*3.35)*pi/180;d=425+24*(j%5==0)
   k=V if j>ss.bpm-60 else M
   line(cos(ang)*369,sin(ang)*369,cos(ang)*d,sin(ang)*d,k,10,1 if j<=ss.bpm-60 else .42)
  a=(136+(ss.bpm-60)*3.35)*pi/180
  circle(400*cos(a),400*sin(a),46,F);circle(400*cos(a),400*sin(a),28,M)
  text(str(ss.bpm),0,-17,268,F)
  text('BPM',0,168,69,M)
  bars(0,359,400,182,t,F,25)
  x,y=400*cos(a),400*sin(a)
  cursor(x+10-360*(1-e(u,.85,1)),y+24+750*(1-e(u,.85,1))+740*e(u,6.26,.61),e(u,2,.42))
  out()
  circle(960,540,1260*z**3,L)
 else:
  bg(L);at(960,540,1,9*sin(u*2))
  for j in reversed(range(13)):
   v=(j+phase%1)*116
   box(0,0,v*2,v*1.5,v*.32,B,1,22)
  out()
  box(960,540,1370,375,194,B)
  at(960,540,1+.043*punch);text('Locked in.',0,0,213,L);out()

def lock(x,y,k):
 box(x,y+12,68,51,9,k);arc(x,y-14,21,180,180,k,10)
 line(x-21,y-14,x-21,y,k,10);line(x+21,y-14,x+21,y,k,10)
def orchestra(t):
 bg(W);u=t-78;ss=state(t)
 text('Agent Orchestra',960,161,131)
 for j,(name,k,txt,role) in enumerate(zip(('Pulse','Prism','Guard'),(P,A,L),(f'{ss.bpm} BPM',f'{len(ss.palette)} colors','Safe'),('Sync tempo','Mix light','Test flash rate'))):
  x=960+557*(j-1);a=spring(u,j*.14,.9)
  if a<=.01:continue
  v=e(u,2+2*j,.34)
  at(x,582+415*(1-a),a*(1+.055*sin(pi*v)),(j-1)*12*(1-a))
  box(0,0,517,566,68,k)
  if j==0:bars(0,-110,271,222,t,B,17)
  elif j==1:
   for n in range(11):
    at(0,-110,1,t*26+n*6);box(0,0,216-n*14,174-n*12,19,B,1,5);out()
  else:
   poly([(-99,-178),(0,-223),(99,-178),(82,-63),(0,6),(-82,-63),(-99,-178)],B,13)
   tick(0,-114,1.67)
  text(name,0,76,82)
  text(role,0,190,46,B,1-v,1)
  if v:tag(0,194-10*v,txt,49,B,F,v)
  out()
  if a>.5:
   z=sat((u-.4)/(1.6+2*j))
   box(x,949,486,17,9,B,.14);box(x-243*(1-z),949,486*z,17,9,B)
   if v:circle(x+242,949,42*v,B);tick(x+242,949,.82*v,F)
 circle(960,531,1150*e(u,7.48,.52)**2,V)
def share(t):
 bg(V);u=t-86;ss=state(t)
 a=spring(u,.08,.77);f=e(u,4,.36);v=e(u,5.5,.41)
 text('Your call.',960,164,155,F)
 at(960,577+500*(1-a),.84+.16*a)
 box(0,0,1406,535,80,W)
 # Shield the source recordings by default, share only a signed cue.
 pic(0,-548,-118,173,134,27)
 text('Originals',-403,-118,68,B,1,0,0)
 lock(213,-118,B);text('Only me',440,-118,55,B,1,1)
 line(-610,0,610,0,B,3,.12)
 box(-548,122,173,134,27,B);bars(-548,122,129,95,t,M,12)
 text('Light cues',-403,91,68,B,1,0,0)
 text('Stage 01    /    One show',-400,175,40,'65656F',1,1,0)
 box(479,124,219,120,63,M if ss.allowed else 'D4D4DF')
 circle(429+100*f,124,48,B if ss.allowed else F)
 out()
 tag(960,955,'Allow once',60,L if ss.allowed else '9894FE',B,1-v)
 if ss.receipts:tag(960,955,'Cues sent',62,M,B,v)
 x,y=travel(u,[(2,2090,930),(3.93,1427,707),(4.52,1427,707),(5.44,1039,977),(5.86,1039,977),(6.6,1440,1230)])
 cursor(x,y,e(u,4,.48)+e(u,5.5,.42))
 circle(960,964,1500*e(u,7.45,.55)**2,W)

@lru_cache(None)
def frame(t):
 global c
 f=s.Surface(960,540);old=c;c=f.getCanvas();c.scale(.5,.5);draw(t);c=old
 return f.makeImageSnapshot()
moments=(.27,5.8,8.5,11.6,14.9,18.2,22.9,25.5,29.8,34.6,38,43.4,46,49,51.7,57.8,61.5,63,65,67,70,72.6,76,79.9,85,89,92.9,95,98.5,101,104,107)
@lru_cache(None)
def lightness(j):
 return frame(moments[j]).toarray()[::9,::9,:3].mean()/255.
def finish(t):
 bg();u=t-108
 if u<3.5:
  # A spinning index of the film, each face is a prior composition.
  p=4*u+.77*u*u
  for j in sorted(range(floor(p)-3,floor(p)+4),key=lambda j:-abs(j-p)):
   r=j-p;q=1/(1+.29*r*r)
   at(960+1130*r*q**.55,540+82*sin(r*1.4+u*3),q*(1+.2*e(u,2.7,.72)),r*13-7)
   rect=R(-618,-348,1236,696);box(0,0,1255,714,59,colors[j%7])
   c.clipRRect(s.RRect.MakeRectXY(rect,52,52),True);thumb=frame(moments[j%32])
   c.drawImageRect(thumb,rect,s.SamplingOptions(s.FilterMode.kLinear))
   brightness=lightness(j%32)
   if brightness>.42:box(0,0,1240,700,0,'1a1432',1-.42/brightness)
   out()
 elif u<4:
  for i in (-1,1):box(960+i*56,540,70,247,18,F)
 elif u<6:
  j=min(31,int((u-4)*16))
  c.drawImageRect(frame(moments[31-j]),R(0,0,1920,1080),s.SamplingOptions(s.FilterMode.kLinear))
  box(960,540,1920,1080,0,'221A59',.53+.27*lightness(31-j))
  box(960,540,312,206,53,B,.9)
  for i in (-1,1):poly([(960+i*47-54,540),(960+i*47+42,476),(960+i*47+42,604)],F)
  for i in range(8):box(960,(i*28+u*1565)%1200,1920,4,0,W,.32)
 else:
  v=u-6
  a=spring(v,0,.68);b=e(v,.31,.63)
  if a>.002:mark(960-506*b,512-58*b,(499-247*b)*a,v)
  for j,ch in enumerate('POST'):
   x=1112-tw('POST',302)/2+tw('POST'[:j],302)+tw(ch,302)*.5
   pop(ch,v,.86+j*.138,302,F,x,452)
  f=e(v,1.68,.59);text('Beyond the screen. Into your life.',960,767-49*f,83,F,f,1)
  f=e(v,3,.45);text('ISLE    /    2050',960,941-27*f,44,M,f)
