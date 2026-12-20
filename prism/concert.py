"""POST 2050, handoff and show. Projected light sculpture and generative crowd."""
import skia as s, numpy as np
from functools import lru_cache
from math import *
from pathlib import Path
R=s.Rect.MakeXYWH
black=0x090912
white=0xffffff
pink=0xff5387
blue=0x5551ff
green=0x25e8b1
lime=0xccff32
orange=0xff6934
cyan=0x66faff
def ease(x):
 x=max(0,min(x,1));return x*x*(3-2*x)
def col(k,a=1):return int(max(0,min(255,255*a)))*0x1000000+k
def ink(k,a=1,w=0):
 p=s.Paint(Color=col(k,a),AntiAlias=True)
 if w:p.setStyle(s.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(s.Paint.kButt_Cap)
 return p
def grad(x,y,u,v,cs,a=1,w=0):
 p=ink(white,1,w);p.setShader(s.GradientShader.MakeLinear([(x,y),(u,v)],[col(k,a) if isinstance(k,int) else col(k[0],a*k[1]) for k in cs]));return p
def poly(c,x,y,p,close=False):
 pa=s.Path();pa.addPoly(list(zip(x.tolist(),y.tolist())),close);c.drawPath(pa,p)
def points(c,x,y,k,a,w):
 c.drawPoints(s.Canvas.PointMode.kPoints_PointMode,list(zip(x.tolist(),y.tolist())),ink(k,a,w))
@lru_cache(None)
def light(k):
 f=s.Surface(256,256);c=f.getCanvas();c.clear(0)
 p=ink(k);p.setShader(s.GradientShader.MakeRadial((128,128),128,[col(k,a) for a in [1,.78,.48,.24,.1,.03,0]]))
 c.drawPaint(p);return f.makeImageSnapshot()
sm=s.SamplingOptions(s.FilterMode.kLinear)
def spot(c,x,y,w,h,k,a=1):
 c.drawImageRect(light(k),R(x-w,y-h,2*w,2*h),s.SamplingOptions(),ink(white,a))
face=s.Typeface.MakeFromFile(str(Path(__file__).with_name('i800.ttf')))
def text(c,x,y,value,size,k,a=1):
 f=s.Font(face,size);f.setSubpixel(True);f.setHinting(s.FontHinting.kNone)
 width=f.measureText(value)
 c.drawString(value,x-width/2,y,f,ink(k,a))
def rr(c,w,h,r,p,y=0):
 c.drawRoundRect(R(-w/2,y-h/2,w,h),r,r,p)
def watch(c,t):
 u=t-94
 c.clear(col(0xf7f7fa))
 x=ease((u-1.9)/1.15)
 show=ease(u*2.6)
 d=1+.055*cos(2.2*u)+.20*(1-show)
 spot(c,960,952,575,67,0x252134,.27*(1-x))
 a=1-ease((u-1.85)/.6)
 if a:
  text(c,960,218-55*(1-show),'From your wrist.',156,black,show*a)
 c.save()
 c.translate(960,618+105*(1-show)-56*x);c.rotate(-14+4.7*u)
 z=d*(1+3.6*x**3);c.scale(z,z)
 # Perforated silicone strap, tangent edges and crown
 f=1-x
 g=grad(-240,-100,260,120,[0x121217,0x181926,0x484956,0x111119,0x080810,0x353641])
 rr(c,408,651,155,g,8)
 rr(c,399,643,155,ink(0x10101c),8)
 rr(c,375,622,157,ink(0xf7f7fa),8)
 for i in range(7):
  rr(c,258,5,3,ink(black,.67),299+i*4)
  rr(c,245,4,2,ink(0x343540),-291-i*3)
 c.scale(1,.82+.08*sin(u*1.5)+.18*x)
 rr(c,640,637,184,grad(-299,-200,266,108,[0x36383f,0x90919d,0x070817,0x393a42,0x8b8d95,0x04040b]),37*f)
 rr(c,633,636,185,grad(-309,150,350,60,[0xd5d9de,0xb0b4bf,0x47495a,0xc3c5c8,0x41424b,0x101120,0x81838e,0x292b33]),25*f)
 rr(c,638,638,187,grad(-280,230,265,-288,[0x12131a,0x9294a1,white,0x515264,0xb5bac4,white,0x3d4148]),7*f)
 rr(c,630,630,183,grad(-210,-305,210,305,[0xf2f2f3,0x4c4f56,white,0x858792,0xb6b8c4]))
 rr(c,615,615,175,grad(-160,290,255,-290,[0x131621,0x2d3140,0x101225,0x5f6474,0x232329]))
 rr(c,607,607,171,ink(0x080810))
 rr(c,577,577,163,grad(-200,-262,150,275,[0x1d1f32,0x0b0b15,0x08080f]))
 c.save();c.translate(326,-87)
 rr(c,26,102,11,grad(0,-48,0,51,[0x141221,0xaaaac0,0x5a5966,0x393947,0x24242e,0xd2d6df,0x14141e]))
 for i in range(29):c.drawLine(-9,-41+i*3,11,-41+i*3,ink(black,.53,1.4))
 c.restore()
 text(c,0,-168,'LOW WATER',29,white)
 spot(c,0,0,272,178,blue,.63)
 v=np.linspace(-1,1,160);ph=t*3.14159
 p=grad(-245,0,246,0,[green,cyan,blue,pink,orange,lime],.99,3.3)
 for j in range(28):
  h=j/27;Y=np.cos(pi*.5*v)*(sin(h*3+ph)*26+np.sin(6*v+ph+3*h)*74+np.cos(v*9-4*h+.7*ph)*39)
  poly(c,v*232,Y,p)
 rr(c,251,72,36,ink(green),177)
 text(c,0,189,'On stage',30,black)
 if u>1.1:
  b=ease((u-1.1)/1.25)
  rr(c,251+202*b,72+192*b,36+22*b,ink(green,1-b,3),177)
 c.restore()
def portal(c,t):
 u=t-97
 c.clear(col(0x080810))
 spot(c,960,540,1290,890,0x270852,.75)
 c.save();c.translate(960,540)
 for j in reversed(range(32)):
  z=(j/32-u*.43)%1
  r=381+1360*(1-z)**3-56*ease(u/3)
  a=ease((1-z)*7)
  c.save();c.rotate(120*z+21*u+14*sin(u*3))
  rr(c,r*2.61,r*1.48,r*.48,ink(white,.16*a,2))
  rr(c,r*2.61,r*1.48,r*.48,grad(-r,-r,r,r,[cyan,blue,pink,orange,green],a,1+26*(1-z)**3))
  c.restore()
 c.restore()
 b=ease(u*2.1);end=ease((u-2.33)*1.5)
 spot(c,960,540,875,563,0x070710,1)
 spot(c,960,540,729,198,0x070710,.88)
 c.save();c.translate(960,540)
 z=(.72+.28*b)*(1+4*end**3);c.scale(z,z)
 text(c,0,47,'To the stage.',120,white,b*(1-end))
 c.restore()
 c.drawColor(col(0xf6faff,ease((u-2.71)*3.5)))
rng=np.random.default_rng(429)
D=rng.random((2500,4))
def sculpture(c,t,beat):
 u=t-100
 a=ease((u-1.36)/1.23);b=ease((u-3.46)/1.1);d=ease((u-5.49)/1.35)
 theta=np.linspace(-1,1,146)[None,:]
 U=np.linspace(-1,1,38)[:,None]
 ph=t*3.14159
 # A displaced ribbon bends into a blooming toroidal helix
 x0=theta*795+51*U
 y0=241*np.cos(theta*1.52)*np.sin(theta*5.8+U*1.3+ph)+95*np.cos(theta*1.52)*np.sin(theta*12-1.8*U-ph*.54)+34*U
 z0=124*U+98*np.sin(theta*7.7-ph)
 ang=theta*pi+u*.83
 z1=(145*np.sin(theta*pi*4+U*2+ph)+29*U)
 r=240+66*U+((.31+.69*b)*67)*np.cos(theta*pi*(3+2*b)+U*2+ph)
 x1=r*np.cos(ang)
 y1=r*np.sin(ang)
 x2=851*theta+34*U
 y2=(127+55*U)*np.cos(theta*8-2*U-ph)+U*41+99*np.cos(theta*4+4*U+ph)
 z2=191*np.sin(theta*9+U*2.2-ph)
 X=(1-d)*((1-a)*x0+a*x1)+d*x2
 Y=(1-d)*((1-a)*y0+a*y1)+d*y2
 Z=(1-d)*((1-a)*z0+a*z1)+d*z2
 yaw=.17*sin(u*1.5)+1.15*sin(pi*b)
 tilt=.14*cos(u*2)
 X,Z=X*cos(yaw)-Z*sin(yaw),X*sin(yaw)+Z*cos(yaw)
 Y,Z=Y*cos(tilt)-Z*sin(tilt),Y*sin(tilt)+Z*cos(tilt)
 M=1600/(1600+Z)*(1+.095*beat)
 X=960+X*M*(1-.106*a*(1-d))
 Y=409+Y*M*.82
 glow=grad(315,0,1660,0,[green,cyan,blue,pink,orange],.085,24)
 for j in range(0,len(X),14):poly(c,X[j],Y[j],glow)
 p=grad(318+290*a*(1-d),0,1600-280*a*(1-d),0,[green,cyan,0x86aaff,0xd691ff,pink,0xff945c,lime],.94,2.85)
 for j in range(len(X)):poly(c,X[j],Y[j],p)
 for j,k in enumerate((white,lime,cyan,pink)):
  x,y,z,w=D[j*415:j*415+415].T;row=(x*37).astype(int);q=(y*145).astype(int)
  r=(z-.5)*(144+161*beat)
  points(c,X[row,q]+r*np.sin(w*14+u),Y[row,q]+r*np.cos(w*14+u),k,.79,2.6+1.45*(j%2))
@lru_cache(None)
def crowdshape(i):
 # 12 poses, contained in one local path
 rr=np.random.default_rng(i*99)
 p=s.Path()
 w=rr.uniform(.92,1.14)
 p.addOval(R(-10*w,-12,20*w,25))
 p.addRect(R(-6,5,12,14))
 p.moveTo(-19,70).lineTo(-23,24).quadTo(-24,17,-8,13).lineTo(7,13).quadTo(22,16,23,24).lineTo(18,70).close()
 if i%4==1:p.addOval(R(-14,-11,28,29));p.addCircle(-8,-8,7)
 if i%4==2:p.addRoundRect(R(-11,-14,22,12),6,6)
 for sign in [-1,1]:
  if rr.random()<.52:
   A=(-1 if sign<0 else 1)*rr.uniform(.7,1.4)
   x=A*30;y=-1-rr.uniform(0,5);X=x+rr.uniform(-13,16);Y=y-rr.uniform(16,28)
   p.moveTo(12*sign,22).lineTo(x-4*sign,y).lineTo(X-3*sign,Y).lineTo(X+3*sign,Y).lineTo(x+5*sign,y+2).lineTo(22*sign,27).close()
   p.addOval(R(X-4,Y-7,8,11))
   for finger in range(3):
    p.addRoundRect(R(X+finger*2.65-3.5,Y-9-rr.uniform(0,5),2,9),1,1)
 return p
def crowd(c,t,drift):
 for row,(y,sc,k) in enumerate([(797,.71,0x34164a),(838,1.12,0x1c0b31),(896,1.81,0x0c0920),(994,3.1,0x060412)]):
  layer=ink(k)
  c.drawRect(R(-300,y+25*sc,2600,470),layer)
  for i in range(int(2470/(32*sc))):
   a,b,z,w=D[2000+row*98+i]
   cx=-241+32*sc*(i+.62*a)+drift*sc*44
   cy=y+sc*(17*(b-.5)+4*sin(pi*t*(2+row%2)+a)+4*sin(pi*t*2.0+a*5))
   c.save();c.translate(cx,cy);c.scale(sc,sc);c.rotate(3.6*sin(t*5+z*3));c.drawPath(crowdshape(int(22*w)),layer);c.restore()
@lru_cache(None)
def atmosphere():
 f=s.Surface(920,480);c=f.getCanvas();c.clear(col(0x080613));c.scale(.4,.4);c.translate(190,60)
 spot(c,474,500,974,741,0x3a19d4,.77)
 spot(c,1452,557,970,744,0x9d1359,.77)
 spot(c,926,673,947,556,0x3769dc,.75)
 return f.makeImageSnapshot()
def concert(c,t):
 u=t-100;beat=(.5+.5*cos(4*pi*u))**5
 drift=sin(u*1.23)
 c.clear(col(0x080613))
 # flight around the stage
 z=1.19-.17*ease(u*.76)+.11*sin(1.25*u)**2+.15*ease((u-6.1)*.54)
 c.save();c.translate(960+57*drift,540+21*cos(2*u));c.scale(z,z);c.translate(-960,-540)
 c.drawImageRect(atmosphere(),R(-190,-60,2300,1200),s.SamplingOptions())
 c.rotate(2.75*drift,960,540)
 # simulated truss, horizon lights
 for j in range(33):
  a=(j-16)*.087;xx=965+1180*sin(a+.08*drift);y=777-76*cos(a)
  h=104+133*sin(a*2)**2+beat*41+43*sin(j*.36+u*3)
  k=cyan if j<16 else orange
  c.drawRect(R(xx-20,y-h,40,h),grad(xx,y-h,xx,y,[(k,0),(k,.44)]))
  c.drawLine(xx,y-h,xx,y,ink(white,.57,1.54))
  if j%4==0:
   xx2=xx+666*sin(2*a+u*1.62)
   pa=s.Path().moveTo(xx,y).lineTo(xx2-110,-150).lineTo(xx2+120,-150).close()
   c.drawPath(pa,grad(xx,-150,xx,y,[(k,0),(k,.38)]))
   c.drawLine(xx,y,xx2,-150,ink(k,.62,2))
   spot(c,xx,y,135,89,k,.94)
   spot(c,xx,y,49,40,white,.79)
 for j in range(11):
  x=960+(j-5)*205+26*drift
  y=789-20*cos(j*2)
  c.drawLine(x,y,x+702*cos(j*.4+u*.93),-186,ink(lime if j%4==0 else cyan,.4+.28*beat,1.63))
 # LED risers
 for j in range(4):
  c.drawOval(R(191-23*j,696+14*j,1538+46*j,78),ink(0x191631))
  c.drawOval(R(191-23*j,696+14*j,1538+46*j,78),grad(220,753,1650,753,[cyan,blue,pink],.89,4))
 spot(c,977,753,831,87,0x73c7ff,.67)
 sculpture(c,t,beat)
 for j,k in enumerate((cyan,white,pink)):
  x,y,w,q=D[j*191:(j+1)*191].T
  points(c,x*2400-200+49*np.sin(3*w+u*2),((y-u*.087*(.25+q))%1)*970-160,k,.46,3+j)
 crowd(c,t,drift)
 c.restore()
 if u<.28:c.drawColor(col(white,1-ease(u/.28)))
def draw(c,t):
 c.save()
 if t<97:watch(c,t)
 elif t<100:portal(c,t)
 else:concert(c,t)
 c.restore()
if __name__=='__main__':
 import time
 ts=[94.8,95.8,96.6,97.6,98.9,100.6,101.6,102.6,103.6,104.2,105.8,106.65]
 f=s.Surface(1920,1080);c=f.getCanvas()
 for t in ts:
  st=time.perf_counter();draw(c,t);print(t,round((time.perf_counter()-st)*1000));f.makeImageSnapshot().resize(480,270,sm).save('show'+str(t)+'.jpg',s.kJPEG,92)
 f=s.Surface(3840,2160);c=f.getCanvas();c.scale(2,2)
 for t in [95,97.6,102.2,106.9]:
  st=time.perf_counter();draw(c,t);print(t,'4K',round((time.perf_counter()-st)*1000))
