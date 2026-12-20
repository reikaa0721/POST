"""POST kinetic opening, canvas units are 1/1920 width."""
import skia as s
from math import *
from functools import lru_cache
D=0xff0B0B0F; W=0xffF7F7FA; G=0xffCCFF32; P=0xffFF5387; B=0xff5551FF; T=0xff25E8B1; O=0xffFF6934; M=0xff9EFFD3
def sat(t):return max(0,min(1,t))
def e(t,a,d=.4):
 u=sat((t-a)/d);return u*u*(3-2*u)
def pop(t,a,d=.6):
 u=sat((t-a)/d)*8;return 1-exp(-u)*(cos(u*.76)+.3*sin(u*.76))
def kick(t):return exp(-10*(t%.5))
def paint(k,w=0):
 if type(k)==int:p=s.Paint(Color=k,AntiAlias=True)
 else:p=s.Paint(Shader=k,AntiAlias=True)
 if w:p.setStyle(s.Paint.kStroke_Style);p.setStrokeCap(s.Paint.kRound_Cap);p.setStrokeWidth(w)
 return p
def grad(x,y,u,v,*cols):return s.GradientShader.MakeLinear([(x,y),(u,v)],list(cols))
def r(c,x,y,w,h,k,b=0,d=0):c.drawRoundRect(s.Rect.MakeXYWH(x,y,w,h),b,b,paint(k,d))
def l(c,x,y,u,v,k,w):c.drawLine(x,y,u,v,paint(k,w))
def o(c,x,y,b,k,d=0):c.drawCircle(x,y,b,paint(k,d))
def tr(c,x,y,q=1,a=0):c.save();c.translate(x,y);c.scale(q,q);c.rotate(a)
@lru_cache(None)
def f(size,i):
 ft=s.Font(s.Typeface.MakeFromFile("i800.ttf" if i==0 else '/usr/share/fonts/opentype/urw-base35/'+['NimbusSans-Bold','NimbusMonoPS-Bold','NimbusRoman-BoldItalic'][i]+'.otf'),size)
 ft.setSubpixel(True);ft.setHinting(s.FontHinting.kNone);return ft
def tx(c,x,y,v,size,k=D,i=0,m=.5):
 ft=f(size,i);c.drawString(v,x-m*ft.measureText(v),y,ft,paint(k))
def poly(c,p,k):c.drawPath(s.Path().addPoly(p,True),paint(k))
def pointer(c,x,y,q):
 tr(c,x,y,q)
 p=s.Path().addPoly([(0,0),(1,113),(28,88),(52,136),(78,124),(54,77),(91,72)],True)
 c.drawPath(p,paint(W,12));c.drawPath(p,paint(D));c.restore()
def bars(c,t,x,y,w,h,k,count=60):
 for j in range(count):
  u=(j+.5)/count;a=(.12+.88*sin(pi*u))*(.11+.64*abs(sin(j*.71+t*3.2)*cos(j*.12-t*3))+.23*kick(t))
  l(c,x+u*w,y-a*h,x+u*w,y+a*h,k,w/count*.64)
glyphs={'1':['00100','01100','00100','00100','00100','00100','11111'],'9':['01110','11011','11011','01111','00011','00011','01110'],'8':['01110','11011','11011','01110','11011','11011','01110'],'4':['00011','00111','01111','11011','11111','00011','00011']}
def crt(c,t):
 c.clear(D)
 q=1-.44*e(t,1.4,.6)
 tr(c,960,540-282*e(t,1.4,.6),q)
 pix=57
 for i,char in enumerate('1984'):
  a=e(t,.23*i+.09,.21)
  if not a:continue
  tr(c,(i-1.5)*6*pix,0,a)
  for j,row in enumerate(glyphs[char]):
   for n,bit in enumerate(row):
    if bit=='1':r(c,(n-2.5)*pix,(j-3.5)*pix,pix-1,pix-1,M)
  c.restore()
 if t<1.42:
  x=0 if t<.11 else (-1.5+min(3,int((t-.11)/.23)))*6*pix+173
  r(c,x,-64,48,126,M)
 c.restore()
 a=pop(t,1.68,.65)
 if a:
  tr(c,960,687,a*(1+.02*kick(t)))
  r(c,-634,-218,1268,436,M);r(c,-626,-210,1252,420,D)
  for j in range(6):r(c,-604,-190+13*j,1208,5,M)
  r(c,-216,-205,432,96,D);tx(c,0,-129,'SEA.PCM',84,M,1)
  for j in range(72):
   h=int(12*(.15+.85*abs(sin(j*.15+t*4)*sin(j*.44-t*5))))
   if j/72>e(t,1.76,.87):h=0
   r(c,-576+j*16,13-h*8,11,10+h*16,M)
  r(c,-578,131,1156*e(t,2.32,1.17),17,M);c.restore()
 if t>2.47:
  a=pop(t,2.47,.56);tr(c,960+700*(1-a),709+310*(1-a),a*(1+9*e(t,3.57,.43)))
  o(c,0,0,133,D);o(c,0,0,133,M,9)
  for y in range(-9,10):
   for x in range(15-abs(y)*3//2):
    r(c,-68+11*x,11*y,11,11,M)
  c.restore()
 for j in range(0,1080,9):r(c,0,j,1920,3,0x44000000)
def window(c,x,y,w,h,name):
 b=0xffc3c6cf
 r(c,x+24,y+25,w,h,0x44111323);r(c,x,y,w,h,D);r(c,x,y,w-7,h-7,W);r(c,x+7,y+7,w-14,h-14,b)
 r(c,x+15,y+15,w-30,81,0xff19178d);tx(c,x+40,y+71,name,42,W,0,0)
 r(c,x+w-96,y+24,66,61,b);tx(c,x+w-63,y+76,'×',59)
def web(c,t):
 c.clear(0xff199B9D)
 tr(c,960,540,(1+.49*(1-e(t,0,.57))+.042*t))
 window(c,-692,-403,1384,806,'Wave Explorer   -   index.htm')
 r(c,-664,-288,1328,660,W)
 r(c,-662,-285,1324,87,0xfffadb57)
 tx(c,0,-225,'www.surf-club.example',48,D,1)
 tr(c,-365,63,1,-17)
 K=0xff1811AD
 o(c,0,0,177,K)
 for j in range(6):
  a=pi*(j/6+t*.3);c.drawOval(s.Rect.MakeLTRB(-174*abs(cos(a)),-174,174*abs(cos(a)),174),paint(T,4))
 for j in range(-4,5):
  y=j*36;h=sqrt(177**2-y*y);l(c,-h,y,h,y,T,4)
 o(c,0,0,177,K,7)
 c.drawOval(s.Rect.MakeXYWH(-227,-60,454,120),paint(P,18));c.restore()
 tx(c,221,75,'1998',279,D,2)
 tx(c,228,210,'Download sound',72,K,0)
 l(c,-47,227,503,227,K,6)
 pointer(c,374+482*(1-e(t,.55,.9)),195+323*(1-e(t,.55,.9)),1-.2*sin(pi*e(t,1.4,.21)))
 c.restore()
 for j in range(8):
  b=pop(t,1.51+j*.143,.54)
  if b<.005:continue
  tr(c,385+166*j,300+j*68,b,0)
  window(c,-340,-145,680,290,'Receiving sea.wav')
  r(c,-300,-16,600,90,D);r(c,-294,-10,588,78,W)
  for a in range(int(15*e(t,1.65+.143*j,.55))):r(c,-286+39*a,-6,31,70,0xff20149f)
  c.restore()
 if t>3.22:
  a=e(t,3.22,.45)
  tr(c,960,540,1+4.2*e(t,3.7,.3))
  r(c,-398*a,-119*a,796*a,238*a,G,120)
  tx(c,0,36*a,'100%',max(1,int(110*a)),D)
  c.restore()
def phone(c,t):
 c.clear(G)
 a=e(t,1.45,.73);b=e(t,3.55,.45)
 tr(c,960-2120*a,540,1+1.6*a)
 tx(c,-341,129,'2014',360)
 c.restore()
 tr(c,960+552*(1-a),540+52*a,(1+.79*a+3*b)*pop(t,0,.65),12-12*a)
 r(c,-249,-509,498,1018,D,77);r(c,-243,-503,486,1006,0xff949698,74)
 r(c,-238,-498,476,996,D,71);r(c,-219,-394,438,785,W,8)
 l(c,-38,-449,38,-449,0xff444444,9);o(c,0,445,36,0xff666669,4)
 tx(c,0,-330,'Mia',35)
 r(c,-190,-285,292,87,0xffe6e6e8,40);tx(c,-43,-227,'Play this.',37)
 r(c,-181,-164,370,178,B,48)
 bars(c,t,-69,-78,226,68,W,36)
 if t<2.45:poly(c,[(-136,-112),(-136,-44),(-85,-78)],W)
 else:
  for j in [-140,-115]:r(c,j,-107,14,55,W,4)
  o(c,-117,-78,208*e(t,2.45,.67),0x44ffffff,7)
 r(c,-173,286,343,71,0xffcdcdcd,42,3);tx(c,-43,331,'Message',24,0xffaaaabb)
 c.restore()
 o(c,748,452+795*(1-e(t,1.98,.46))+925*e(t,2.46,.55),67,0x66010103)
 o(c,748,452+795*(1-e(t,1.98,.46))+925*e(t,2.46,.55),62,W,4)
def orb(c,t,x,y,q):
 tr(c,x,y,q,t*27)
 for i in range(88):
  a=2*pi*i/88;v=151+47*sin(5*a+4*t)+39*cos(3*a-2*t)+38*kick(t)
  l(c,98*cos(a),98*sin(a),v*cos(a),v*sin(a),[T,B,P,O,G][i//18],9)
 c.restore()
def ai(c,t):
 c.clear(D)
 g=grad(367,0,1553,0,T,B,P,O,G)
 tr(c,960,540-832*e(t,1.03,.5),1+.035*t)
 tx(c,0,116,'2026',412,g)
 c.restore()
 bars(c,t,520,824-490*e(t,1.03,.5)-465*e(t,2.87,.5),880,105,g)
 if t>1.1:
  a=e(t,1.1,.47);b=e(t,2.87,.5)
  tr(c,960,600+640*(1-a)-1198*b,1)
  r(c,-756,-113,1512,226,0xff1f1f26,118)
  tx(c,-657,39,'Remix the sea.'[:int(14*e(t,1.45,1))],117,W,0,0)
  o(c,633,0,85,W);l(c,633,34,633,-38,D,14);l(c,595,0,633,-38,D,14);l(c,671,0,633,-38,D,14)
  c.restore()
  pointer(c,1589+366*(1-e(t,2.24,.56)),614+550*(1-e(t,2.24,.56))+722*b,1)
  orb(c,t,960,540+690*(1-b),1.31*b)
def tile(c,n,t):
 bg=[B,P,T,G,O,W][n%6];fg=[W,D,D,D,D,D][n%6]
 r(c,-280,-172,560,344,bg,44)
 n%=7
 if n==0:bars(c,t,-218,0,436,149,fg,32)
 if n==1:
  for j in range(14):
   a=pi*j/7+t;l(c,42*cos(a),42*sin(a),139*cos(a),139*sin(a),fg,24)
 if n==2:
  for j in range(-4,5):o(c,j*25,0,126-abs(j)*4,fg,9)
 if n==3:tx(c,0,87,'Aa',241,fg)
 if n==4:
  for j in range(-2,3):poly(c,[(j*87-69,97),(j*87+15,97),(j*87+71,-97),(j*87-13,-97)],fg)
 if n==5:
  l(c,-66,69,-66,-68,fg,28);l(c,-66,-68,90,-106,fg,38);l(c,90,-106,90,35,fg,28);o(c,-97,72,45,fg);o(c,59,38,45,fg)
 if n==6:
  for j in range(4):
   x=-168+j*112
   r(c,x-13,-121,26,242,fg,14);o(c,x,71*sin(j*3+t*3),42,fg)
def space(c,t):
 c.clear(D)
 a=e(t,.04,.61);b=e(t,1.65,.68)
 orb(c,t+4,960+523*(a-b),540,1.31+3.3*e(t,1.9,.7)-4.61*e(t,2.5,.5))
 tr(c,392,540,max(.01,a)*(1-b)+.001);tx(c,0,99,'2040',267,W);c.restore()
 if t<1.99:return
 v=e(t,5.9,2.1)
 for i in range(25):
  z=(i*.618+t*.39)%1
  if z<.03 and v==0:continue
  angle=i*2.4+t*.34
  a=e(t,2+i*.026,.65)
  x=(i*17%25)%5-2;y=(i*17%25)//5-2
  tr(c,960,540,1,-11*v)
  tr(c,cos(angle)*(459+650*z)*(1-v)+x*576*v,sin(angle)*(244+385*z)*(1-v)+y*361*v,a*((.23+.91*z*z)*e(z,.03,.21)*(1-e(z,.87,.13))*(1-v)+v),(-34+72*sin(angle))*(1-v))
  tile(c,i,t);c.restore();c.restore()
 tr(c,960,540,max(.002,pop(t,3.28,.7)*(1-e(t,5.95,.51))))
 r(c,-745,-237,1490,474,D,180);tx(c,0,150,'2050',426,W);c.restore()
def draw(c,t):
 c.save()
 if t<4:crt(c,t)
 elif t<8:web(c,t-4)
 elif t<12:phone(c,t-8)
 elif t<16:ai(c,t-12)
 else:space(c,t-16)
 c.restore()
if __name__=='__main__':
 a=s.Surface(1440,1212);c=a.getCanvas()
 for i in range(24):
  c.save();c.translate(i%4*360,i//4*202);c.clipRect(s.Rect.MakeWH(360,202));c.scale(.1875,.1875);draw(c,i+.66);c.restore()
 a.makeImageSnapshot().save('eras.jpg',s.kJPEG,95)
