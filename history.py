import skia as s
from math import sin,cos,exp,pi
from functools import lru_cache
C=lambda x: x if type(x)==int else int(x,16)+(0xff000000 if len(x)==6 else 0)
def P(v,d=0):
 p=s.Paint(AntiAlias=True)
 if isinstance(v,s.Shader): p.setShader(v)
 else:p.setColor(C(v))
 if d:p.setStyle(s.Paint.kStroke_Style);p.setStrokeWidth(d);p.setStrokeCap(s.Paint.kRound_Cap)
 return p
def grad(x,y,u,v,*colors):return s.GradientShader.MakeLinear([(x,y),(u,v)],list(map(C,colors)))
def glow(c,x,y,r,col):c.drawCircle(x,y,r,P(s.GradientShader.MakeRadial((x,y),r,[C(col),C(col)&0xffffff])))
def R(c,x,y,w,h,col,r=0,d=0):c.drawRoundRect(s.Rect.MakeXYWH(x,y,w,h),r,r,P(col,d))
def O(c,x,y,r,col):c.drawCircle(x,y,r,P(col))
def L(c,x,y,u,v,col,d=2):c.drawLine(x,y,u,v,P(col,d))
@lru_cache(None)
def font(n,z):
 f=s.Font(s.Typeface.MakeFromFile('/usr/share/fonts/opentype/urw-base35/'+['NimbusSans-Regular','NimbusSans-Bold','NimbusMonoPS-Bold','NimbusRoman-BoldItalic','URWGothic-Book'][n]+'.otf'),z)
 f.setSubpixel(True);f.setHinting(s.FontHinting.kNone)
 return f
def T(c,x,y,txt,z,v='ffffff',n=0,a=0):
 f=font(n,z);c.drawString(txt,x-a*f.measureText(txt),y,f,P(v))
def h(v):q=min(max(0,v),1);return q*q*(3-2*q)
def e(t,a,b):return h((t-a)/(b-a))
def xf(c,x,y,z,a=0):c.save();c.translate(x,y);c.scale(z,z);c.rotate(a)
def arrow(c,x,y,z):
 xf(c,x,y,z)
 p=s.Path().moveTo(0,0).lineTo(0,32).lineTo(7,24).lineTo(14,39).lineTo(20,36).lineTo(13,21).lineTo(24,21).close()
 c.drawPath(p,P('ffffff',4));c.drawPath(p,P('090e1b'));c.restore()
def crt(c,t):
 v='baffe2';b='092022'
 c.clear(C('040608'))
 z=1.78-.92*e(t,1.2,3.65)-.1*t/6+2.24*e(t,5.23,6.07)
 xf(c,960,540-103*e(t,1,4.2)+260*e(t,5.28,6),z)
 c.drawImageRect(chassis(),s.Rect.MakeXYWH(-1200,-600,2400,1500),s.SamplingOptions(s.FilterMode.kLinear))
 # indexed framebuffer
 fb=s.Surface(480,336);m=fb.getCanvas();m.clear(C(b))
 if t<1.85:
  n=int(13*e(t,.42,1.57));T(m,240-n*6,172,'HELLO, WORLD.'[:n],20,v,2)
  if t>.1 and (t>.47 or t<.34):R(m,240+n*6,158,11,17,v)
 else:
  R(m,0,0,480,21,v);T(m,23,15,'File   Edit   View   Sound      1984',13,b,2)
  q=.02+.98*e(t,1.85,2.42);xf(m,240,176,q)
  R(m,-211,-128,422,256,v);R(m,-209,-126,418,252,b)
  R(m,-206,-123,412,22,v);T(m,0,-108,'WAVE.PCM',15,b,2,.5);R(m,-202,-119,13,13,b)
  for k in range(19):
   p=s.Path()
   for i in range(197):
    x=i*2-196;u=i*.064+k*.093-t*2.3
    y=-32+k*5+sin(u)*27*cos(x*.008)+14*cos(u*2+k*.2)
    (p.lineTo if i else p.moveTo)(x,int(y))
   m.drawPath(p,P(v,1))
  T(m,-192,111,'> PLAY    8 BIT   MONO',13,v,2)
  for i in range(17):R(m,70+i*7,102,5,10,v if i<11+5*sin(t*9) else '305345')
  m.restore()
  arrow(m,342-266*e(t,3.26,5.09),233+47*e(t,3.57,5.18)-42*sin(pi*e(t,3.3,5)),.66)
 c.save();c.clipRRect(s.RRect.MakeRectXY(s.Rect.MakeXYWH(-600,-430,1200,840),78,78),True)
 c.drawImageRect(fb.makeImageSnapshot(),s.Rect.MakeXYWH(-600,-430,1200,840))
 for j in range(336):R(c,-600,-430+j*2.5,1200,.8,'43000406')
 c.drawImageRect(effects('crt'),s.Rect.MakeXYWH(-600,-430,1200,840),s.SamplingOptions(s.FilterMode.kLinear))
 c.restore()
 R(c,-600,-430,1200,840,'5b000000',78,9)
 R(c,-620,-454,1240,915,0x00040608+(int(255*(1-e(t,1.2,2.07)))<<24),89,85)
 c.restore()
 if t<1.65:R(c,0,0,1920,1080,0x00000306+(int(235*(1-e(t,.31,1.65)))<<24))
 if t<.49 and .1<t<.34:R(c,960,523,19,30,'baffe2');glow(c,969,540,54,'7abaffe2')
def ocean(c,t,w,hg):
 c.save();c.clipRect(s.Rect.MakeWH(w,hg))
 c.scale(w/900,hg/320)
 R(c,0,0,900,320,grad(0,0,0,256,'f49074','ffca84','fff5d8'));O(c,633,164,99,'fff6db')
 for k,col in enumerate(['83cacb','499eae','237ab2','045798','0e3c84','092756']):
  p=s.Path().moveTo(-15,340)
  for i in range(-1,101):
   x=i*9;u=x*.009+t*1.5+k*1.13
   y=178+24*k+sin(u)*23+sin(u*1.4)*12+cos(3*u)*5
   p.lineTo(x,y)
  p.lineTo(900,340).close();c.drawPath(p,P('fffce2',5));c.drawPath(p,P(col))
 c.restore()
def bevel(c,x,y,w,h,col='c4c4c4'):
 R(c,x,y,w,h,'101117');R(c,x,y,w-3,h-3,'888888');R(c,x,y,w-6,h-6,'ffffff');R(c,x+3,y+3,w-9,h-9,col)
def win(c,x,y,w,h,name):
 R(c,x+14,y+17,w,h,'25000000')
 bevel(c,x,y,w,h);R(c,x+8,y+7,w-20,45,grad(x,y,x+w,y,'051772','3e83bc'));T(c,x+20,y+39,name,24,'ffffff',1)
 bevel(c,x+w-52,y+13,35,34);T(c,x+w-37,y+37,'x',23,'000000',1,.5)
def web(c,t):
 u=t-6;ink='121833'
 c.clear(C('057d80'))
 z=1.86-.96*e(u,0,1.4)+.025*u+1.15*e(u,5.04,6)
 xf(c,960,540,z)
 for j in range(5):
  x=-820;y=-443+j*175
  R(c,x-43,y,54,45,'e6bf60',4);bevel(c,x-43,y+11,91,57,'ffe989')
  T(c,x,y+106,['My Files','Inbox','Music','Surf','Sites'][j],26,'ffffff',1,.5)
 bevel(c,-1130,497,2260,68);bevel(c,-1018,503,151,55);T(c,-990,541,'Menu',29,ink,1)
 for j in range(5):
  x=-855+285*j
  bevel(c,x,503,279,55);T(c,x+18,540,['Dial up','Wave.net','Inbox','Radio','Surf Club'][j],27,ink)
 win(c,-718,-361,837,730,'Mail  /  28 new');win(c,-41,-453,832,878,'Bookmarks')
 win(c,-554,-412,1108,826,'Wave.net   -   Browser 4.0')
 T(c,-529,-316,'File      Edit      View      Go      Favorites      Help',26,ink)
 bevel(c,-532,-296,114,52);T(c,-514,-261,'<  Back',24,ink,1)
 R(c,-399,-297,844,48,'ffffff');T(c,-380,-263,'http://www.wave.net/surf/',27,'000000',2)
 R(c,-532,-223,1060,581,'fffdea')
 xf(c,-514,-205,1);ocean(c,t,1024,353);c.restore()
 T(c,-475,-129,'S U R F    C L U B    /    1 9 9 8',27,ink,1)
 T(c,-485,1,'Wave.net',149,'fff9da',3);T(c,-489,-4,'Wave.net',149,'122453',3)
 for i,msg in enumerate(['Surf report','Audio archive','Guestbook']):
  x=-341+i*339;T(c,x,228,msg,44,'080ebd',3,.5);L(c,x-116,239,x+116,239,'080ebd',2)
 T(c,0,318,'*   Welcome to the coast!   *   You are visitor  000287   *',26,ink,2,.5)
 T(c,-526,393,'Connected    /    56 K',23,ink)
 if u>2.36:
  for i in range(10):
   q=e(u,2.36+i*.19,2.69+i*.19)
   if not q:continue
   xf(c,(-1)**i*(432+170*sin(i*2))*q,(300*cos(i*2.31)-93)*q,q)
   win(c,-265,-134,530,268,['Download','New mail','Live radio'][i%3])
   if i%3==0:
    T(c,-217,-15,'Receiving wave.wav ...',31,ink,1)
    for k in range(23):R(c,-219+k*19,24,16,50,'091992' if k<(u-2.36-i*.19)*15 else '999999')
   elif i%3==1:
    T(c,0,10,'You have mail!',44,ink,1,.5);bevel(c,-74,47,148,61);T(c,0,86,'Open',30,ink,1,.5)
   else:
    R(c,-244,-66,484,170,'171a22')
    for k in range(33):R(c,-227+k*14,70,10,10,'afff60');R(c,-227+k*14,69-102*abs(sin(k*.2+u*7)*cos(k*.1+u)),10,10,'afff60')
   c.restore()
 arrow(c,480-493*e(u,.46,2.3),-145+373*e(u,.57,2.28),1.58-.36*e(u,2.27,2.4))
 c.restore()
 if u>5.52:R(c,0,0,1920,1080,0x00d3eff4+(int(255*e(u,5.52,6))<<24))
def bars(c,t,x,y,w,color):
 for i in range(60):
  ht=(.013+.104*abs(sin(i*.135)*cos(i*.56))+ .021*cos(t*9+i*.74)**2)*w
  R(c,x+i*w/60,y-ht/2,w*.010,ht,color,6)
def phone(c,t):
 u=t-12;ink='182039';blue='086dfd'
 c.clear(C('d3eff4'))
 c.drawImageRect(effects('phone'),s.Rect.MakeWH(1920,1080),s.SamplingOptions(s.FilterMode.kLinear))
 v=e(u,0,1.43);q=e(u,2.17,3);z=e(u,3.57,5.67);k=e(u,5.55,6.03)
 T(c,621-96*z,684,'20',451*v+.1,'ffffff',1,1);T(c,1299+96*z,684,'14',451*v+.1,'ffffff',1)
 xf(c,960+140*k,1320-774*e(u,-.19,.87)+24*z-96*k,1.18-.21*v+.55*z+1.8*k,-20+28*v-8*z)
 for i in range(6):R(c,-250-i*8,(-469+i*6),500+i*16,990+i*13,'0910305c',67+i*9)
 R(c,-246,-506,492,1012,grad(-246,-358,229,394,'3a4756','ffffff','9dabb4','ffffff','484f6d'),65)
 R(c,-240,-500,480,1000,'191c2d',61);O(c,0,449,34,'363849');O(c,0,449,31,'191a29')
 O(c,-87,-451,8,'363d55');R(c,-55,-457,110,10,'343949',7)
 c.save();c.clipRect(s.Rect.MakeXYWH(-222,-402,444,803))
 R(c,-223,-403,446,805,grad(0,-300,0,403,'1545b6','39c9fc','55eece'))
 for i in range(20):
  x=-155+104*(i%4);y=-304+i//4*151
  R(c,x-38,y-38,76,76,['ffc23a','fa596a','ffffff','32d770','174499','ff8051','0be3dd'][i%7],16)
  if i==3:
   R(c,x-27,y-20,54,38,'ffffff',15);O(c,x-12,y+15,9,'ffffff');O(c,x+29,y-29,16,'ff202b');T(c,x+29,y-23,'1',18,'ffffff',1,.5)
  elif i%7==2:T(c,x,y+14,'14',39,ink,1,.5)
  elif i%3==0:
   for j in range(4):L(c,x-15+j*10,y+13,x-15+j*10,y-19*sin(j+1),'ffffff',5)
  elif i%3==1:R(c,x-18,y-17,36,33,'ffffff',7,4);O(c,x,y,7,'ffffff')
  else:O(c,x,y,20,'ffffff');O(c,x+6,y,14,'c40360')
  T(c,x,y+63,['Studio','Photo','Calendar','Chat','Notes','Places','Sound','Feed','Reader','Cloud','Books','Listen','Camera','Keys','Art','Call','Map','Tide','Weather','Mail'][i],15,'ffffff',1,.5)
 if u>1.62:O(c,157,-304,63*e(u,1.62,2.4),'58ffffff')
 if q:
  xf(c,157*(1-q),-304*(1-q),q)
  R(c,-222,-402,444,803,'ffffff');R(c,-222,-402,444,96,'eff4f9');T(c,0,-335,'Mia',27,ink,1,.5)
  T(c,-195,-335,'<  Chats',21,blue)
  T(c,0,-270,'SATURDAY    09:41',15,'8c8f9d',1,.5)
  R(c,-205,-244,249,60,'edf0f4',30);T(c,-183,-205,'Hear that swell?',24,ink)
  xf(c,-205,-169,1);ocean(c,0,294,128);c.restore()
  f=e(u,3.2,3.68)
  if f:
   xf(c,-203,-22+40*(1-f),f);R(c,0,0,324,88,blue,43)
   c.drawPath(s.Path().moveTo(34,29).lineTo(34,59).lineTo(58,44).close(),P('ffffff'))
   bars(c,t,78,44,211,'ffffff');c.restore()
  if u>4:
   xf(c,208,91,e(u,4,4.43));R(c,-272,0,272,62,'edf0f4',33);T(c,-247,40,'Wish I was there.',24,ink);c.restore()
  R(c,-201,320,402,53,'d2d5e2',26,2);T(c,-181,355,'Message',20,'9598a3')
  c.restore()
 T(c,0,-376,'9:41 AM',16,ink if q else 'ffffff',1,.5)
 c.restore();c.restore()
def ai(c,t):
 u=t-18;d=e(u,4,6);col='09191f';sea='73ecd4'
 c.clear(C(col))
 c.drawImageRect(effects('ai'),s.Rect.MakeWH(1920,1080),s.SamplingOptions(s.FilterMode.kLinear))
 if d<1:
  xf(c,960-1500*d,124,1)
  T(c,0,0,'A S S I S T A N T    /    2 0 2 6',24,'bee0ed',2,.5)
  c.restore()
  r=e(u,0,.97);q=e(u,1.95,2.75)
  xf(c,960+1810*d,540-214*r-72*q,2-r+1.6*d,21*d)
  R(c,-250,-70,500,140,grad(-180,0,190,0,'287efa','3760c4'),72)
  bars(c,t,-187,0,376,'ffffff');c.restore()
  xf(c,960-3100*d,529-110*q,1+1.37*d,-14*d)
  T(c,0,0,'What does it look like?'[:int(24*e(u,.67,1.96))],78,'ffffff',0,.5)
  c.restore()
  if q:
   xf(c,960+2400*d,842,1+1.23*d,17*d)
   for i,m in enumerate(['AUDIO','SPECTRUM','LIGHT']):
    x=(i-1)*270
    R(c,x-119,-32,238,64,'1545889a',35);R(c,x-119,-32,238,64,'4470cecd',35,1.5)
    O(c,x-89,0,7,sea if u>2+i*.31 else '597883');T(c,x+7,8,m,23,sea,2,.5)
   c.restore()
  if u>1.74:
   xf(c,960,634-90*d,(.65+.35*e(u,1.74,2.79))*(1+5*d))
   for jj in range(22):
    j=jj*36/21
    p=s.Path()
    for i in range(121):
     x=(i-60)*13.333;y=sin(x*.008+u*3+j*.071)*cos(x*.006-j*.018)*103+sin(x*.013-u+j*.071)*54+(j-18)*2
     (p.lineTo if i else p.moveTo)(x,y*e(u,1.74,2.72)*cos(x*.00196)**2)
    c.drawPath(p,P(grad(-800,0,800,0,'005370ff','ab8262ff','dcb0ffff','ae3afed7','003afed7'),2.7))
   c.restore()
  if d:R(c,0,0,1920,1080,C(col)&0xffffff | int(255*h((d-.25)/.75))<<24)
def draw(c,t):
 c.save()
 if t<6:crt(c,t)
 elif t<12:web(c,t)
 elif t<18:phone(c,t)
 else:ai(c,t)
 c.restore()
def tester():
 import time
 surf=s.Surface(1920,1080);c=surf.getCanvas()
 for t in [.2,1.3,2.3,4.8,5.95,6.1,8,10.7,12.5,13.8,15.5,17.3,18,19.7,21.7,23.5]:
  a=time.process_time()
  for i in range(4):draw(c,t)
  print(t,round((time.process_time()-a)*250))
  surf.makeImageSnapshot().resize(480,270,s.SamplingOptions(s.FilterMode.kLinear)).save('his'+str(t)+'.png',s.kPNG)

@lru_cache(None)
def chassis():
 b='092022'
 frame=s.Surface(2400,1500);c=frame.getCanvas();c.clear(C('040608'));c.translate(1200,600)
 glow(c,0,0,1140,'769c9897')
 R(c,-711,-535,1422,1136,grad(-645,-535,264,627,'57595c','21232a','080d11'),76)
 R(c,-704,-532,1408,1118,grad(-635,-535,483,609,'b9bcb6','9c9d95','474e50'),66)
 R(c,-656,-487,1312,954,grad(0,-487,0,467,'151818','454749','b4b6ae'),89)
 R(c,-632,-463,1264,905,'121615',95)
 T(c,-594,546,'T I D E   /   8',28,'242627',1);O(c,580,535,7,'aaffd7');glow(c,580,535,21,'9c79ff9c')
 for j in range(19):R(c,234+15*j,511,6,45,'303332',3)
 xf(c,0,640,1)
 c.concat(s.Matrix.MakeAll(1,0,0,0,.65,0,0,-.0007,1))
 R(c,-740,-23,1480,494,'777974',27)
 for j in range(4):
  for i,key in enumerate([' 1234567890-=',' QWERTYUIOP[]',' ASDFGHJKL;  ',' ZXCVBNM,./  '][j]):
   x=-678+i*97+28*j;y=j*98+9
   R(c,x,y,93,98,'393937',12);R(c,x,y,93,80,'999b96',12);R(c,x+5,y,83,67,'c1c1b9',10);T(c,x+19,y+33,key,26,b,1)
 c.restore()
 return frame.makeImageSnapshot()

@lru_cache(None)
def effects(key):
 frame=s.Surface(600,420) if key=='crt' else s.Surface(960,540)
 c=frame.getCanvas();c.clear(0);c.scale(.5,.5)
 if key=='crt':glow(c,460,160,701,'2899ffff')
 if key=='phone':R(c,0,0,1920,1080,grad(300,0,1620,1080,'7bd2f6','e3f7ff','ffd4bb'))
 if key=='ai':
  c.clear(C('09191f'));glow(c,960,444,876,'2b00afdc')
 return frame.makeImageSnapshot()
if __name__=='__main__':tester()
