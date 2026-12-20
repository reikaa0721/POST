import skia as s,numpy as np
from math import *
from functools import lru_cache
ink='10262B'; snow='FAFAF4'; mint='91F2DE'; fire='FF905B'; deep='08181F'; gray='546769'
def sat(a):return max(0,min(1,a))
def e(t,a,d=1):
 u=sat((t-a)/d);return u*u*(3-2*u)
def sp(t,a,d=1):
 u=8*sat((t-a)/d);return 1-exp(-u)*(cos(u*.65)+.9*sin(u*.65))
def co(k,a=1):return (round(255*sat(a))<<24)+int(k,16)
def pen(k,a=1,w=0):
 p=s.Paint(Color=co(k,a),AntiAlias=True)
 if w:p.setStyle(s.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(s.Paint.kRound_Cap);p.setStrokeJoin(s.Paint.kRound_Join)
 return p
R=s.Rect.MakeXYWH
def box(x,y,w,h,r,k,a=1,b=0):c.drawRoundRect(R(x,y,w,h),r,r,pen(k,a,b))
def dot(x,y,r,k,a=1,b=0):c.drawCircle(x,y,r,pen(k,a,b))
def line(x,y,X,Y,k,a=1,b=1):c.drawLine(x,y,X,Y,pen(k,a,b))
def grad(x,y,X,Y,*cs):
 p=pen(ink);p.setShader(s.GradientShader.MakeLinear([(x,y),(X,Y)],cs));return p
def glow(x,y,r,k,a=1,sy=1):
 c.save();c.translate(x,y);c.scale(1,sy)
 p=pen(k);p.setShader(s.GradientShader.MakeRadial((0,0),r,[co(k,a),co(k,a*.3),co(k,0)]));c.drawCircle(0,0,r,p);c.restore()
def bg(dark=False):
 c.drawPaint(grad(0,0,1550,1120,*map(co,['06141A','153742','09181D'] if dark else ['C4D6D6','FBF9F1','EFDAC8'])))
fonts=[s.Typeface.MakeFromFile('/usr/share/fonts/'+x) for x in ['opentype/urw-base35/NimbusSans-Regular.otf','truetype/dejavu/DejaVuSansMono.ttf','opentype/urw-base35/NimbusSans-Bold.otf']]
@lru_cache(None)
def font(z,i):
 f=s.Font(fonts[i],z);f.setSubpixel(True);f.setHinting(s.FontHinting.kNone);f.setEdging(s.Font.Edging.kAntiAlias);return f
def txt(x,y,v,z=32,k=ink,a=1,m=0,f=0):
 ft=font(z,f);c.drawString(v,x-ft.measureText(v)*m,y,ft,pen(k,a))
def cap(x,y,v,k=ink,a=1,m=0,z=21):txt(x,y,v,z,k,a,m,1)
def zoom(x,y,q=1,dx=0,dy=0):
 c.save();c.translate(x+dx,y+dy);c.scale(q,q);c.translate(-x,-y)
def logo(x,y,q,k,a=1):
 zoom(x,y,q)
 for j in range(3):line(x+j*13,y,x+10+j*13,y-12-7*j,k,a,7)
 c.restore()
def pill(x,y,v,k=ink,fg=snow,a=1,w=235):
 box(x-w/2,y-32,w,64,32,k,a);txt(x,y+9,v,26,fg,a,.5)
def cursor(x,y,t):
 dot(x,y,25+50*t,fire,1-t,2);dot(x,y,17,ink,.4);dot(x,y,12,snow);dot(x,y,8,fire)
def header(v,n,d=False):
 k=snow if d else ink
 logo(86,92,1,k);cap(145,91,'POST   /   '+v,k);cap(1830,91,n,k,1,1)
def img(f):return s.Image.MakeFromEncoded(s.Data.MakeFromFileName(f))
home=img('set.png');sea=img('coast.png')
def pic(i,x,y,w,h,r=0,a=1):
 im,src=(home,R(5,4+540*(i-4),960,530)) if i>=4 else (sea,R(2+836*(i%2),3+470*(i//2),831,464))
 rect=R(x,y,w,h);c.save()
 if r:c.clipRRect(s.RRect.MakeRectXY(rect,r,r),True)
 c.drawImageRect(im,src,rect,s.SamplingOptions(s.FilterMode.kLinear),pen(ink,a));c.restore()
def photo(i,q=1):
 pic(i,960-970*q,540-540*q,1940*q,1080*q)
rng=np.random.default_rng(77)
dust=rng.random((2900,4))
def spark(x,y,k,a,w):
 c.drawPoints(s.Canvas.PointMode.kPoints_PointMode,list(zip(x.tolist(),y.tolist())),pen(k,a,w))
def path(x,y,p):
 pa=s.Path();pa.addPoly(list(zip(x.tolist(),y.tolist())),False);c.drawPath(pa,p)
def wave(x,y,w,h,t,a=1,n=64,shine=False):
 # projected sheet of luminous filaments
 u=np.linspace(-1,1,201);v=np.linspace(-1,1,n)[:,None]
 phase=t*1.64;z=1/(1+.16*v)
 X=x+w*.44*z*(u+.11*v)
 amp=(.76+.24*cos(phase))*np.cos(u*pi/2)**1.25
 Y=y+h*z*(.12*v+amp*(.56*np.sin(5*u+phase+v*2)+.27*np.cos(9*u-v*3+phase*.7)+.1*np.sin(13*u+v+phase)))
 if shine:
  glow(x,y,w*.52,'0ADFD5',.38*a,h/w*1.9)
  for j in range(0,n,4):path(X[j],Y[j],pen('80FFFE',a*.055,16))
 p=grad(x-w*.46,y,x+w*.44,y,co('54BEE8',a*.42),co(mint,a*.84),co(snow,a),co('FFBF75',a*.85),co(fire,a*.46));p.setStrokeWidth(max(1,w/1050));p.setStyle(s.Paint.kStroke_Style)
 for j in range(n):path(X[j],Y[j],p)
 if n<10:return
 for j in range(3):
  d=dust[j*610:j*610+610];i=(d[:,1]*n).astype(int);l=(d[:,0]*200).astype(int)
  spark(X[i,l],Y[i,l]-h*(d[:,2]-.45)*(.25+.17*np.cos(d[:,3]*16+t)),[mint,snow,'FFC982'][j],a*.76,(j+2)*w/1300)
def flight(t):
 bg(True);u=t-24;turn=.23*sin(u*.74);cam=u*.39+e(t,29,3)*2.4
 x,y,z,m=dust.T;z=(z*5-cam)%5+.015
 X=(x-.5)*2.6;Y=(y-.5)*2
 X+=.16*np.sin(z+cam);Y+=.11*np.cos(z*.8+cam)
 X,Y=(X*cos(turn)-Y*sin(turn))/z,(Y*cos(turn)+X*sin(turn))/z
 x=960+X*1600;y=540+Y*1600
 glow(960,540,830,'40929E',.46)
 for j in range(6):
  ok=(z>j*.78)&(z<(j+1)*.78)&(abs(X)<.66)&(abs(Y)<.4)
  spark(x[ok],y[ok],mint,.68-j*.09,7/(1+j))
 for i in np.argsort(-z[:95]):
  if abs(X[i])>1.1 or abs(Y[i])>.8 or z[i]<.1:continue
  q=.97/z[i];a=e(5-z[i],0,.6)*(.4+.6*m[i])*e(z[i],.09,.45)*(1-e(u,6,1.6))
  zoom(x[i],y[i],q);c.rotate(degrees(turn),x[i],y[i])
  if i%4==0:pic(i//4%4,x[i]-170,y[i]-95,340,190,17,a)
  elif i%4==1:
   box(x[i]-165,y[i]-65,330,130,19,'437078',a*.5);wave(x[i],y[i],310,51,t,a,9)
  else:
   line(x[i],y[i],x[i]+100,y[i],snow,a);cap(x[i],y[i]-16,['','', '37°01′ N','AUDIO   /   04'][i%4],snow,a)
  c.restore()
 glow(960,540,650,deep,.86)
 a=e(u,.35)*e(5.6-u,0,.7)
 txt(960,564,'Beyond the frame.',100,snow,a,.5)
 cap(960,420,'2 0 3 5    —    2 0 4 9',mint,a,.5,26)
 v=e(u,5,3)
 for j in range(12):
  dot(960,540,100+1700*((u/3+j/12)%1)**3,mint,v*.4,2)
 glow(960,540,100+2350*v,snow,v);c.drawColor(co(snow,e(u,7.2,.8)))
def word(t,q=1,closing=False):
 a=e(t,3.8,1.55);k=snow if closing else ink
 zoom(960,484,q)
 if not closing and t<6:
  import sculpt
  z=e(t,2.9,2.05)
  zoom(960,540,1-.75*z,-123*z,-56*z)
  sculpt.draw(c,t);c.restore()
  if t>4.85:
   c.drawPaint(grad(0,0,1550,1120,*[co(l,e(t,4.85,1.1)) for l in ['C4D6D6','FBF9F1','EFDAC8']]))
 # custom geometric lettering
 for i in range(4):
  b=e(t,(3.8 if closing else 4.55)+abs(i-1)*.15,1.15)
  if i==1:b=e(t,4.9,1.05) if not closing else a
  if not b:continue
  c.save();c.translate(590+i*247,484+(1-b)*62)
  p=pen(k,b,35);p.setStrokeCap(s.Paint.kButt_Cap)
  if i==0:c.drawPath(s.Path().moveTo(-72,110).lineTo(-72,-91).lineTo(11,-91).cubicTo(110,-91,110,37,11,37).lineTo(-72,37),p)
  if i==1:dot(0,0,94,k,b,35)
  if i==2:c.drawPath(s.Path().moveTo(72,-45).cubicTo(62,-119,-76,-108,-73,-46).cubicTo(-70,20,81,-19,78,47).cubicTo(75,109,-69,119,-80,40),p)
  if i==3:c.drawPath(s.Path().moveTo(-94,-90).lineTo(94,-90).moveTo(0,-90).lineTo(0,110),p)
  c.restore()
 c.restore()
def brand(t):
 bg();u=t-32
 word(u)
 a=e(u,6,1.3)
 txt(960,721-18*a,'Computing, reimagined.',55,ink,a,.5)
 logo(838,950,.8,ink,a);cap(886,950,'ISLE SYSTEMS',ink,a)
 cap(960,142,'2  0  5  0',ink,e(u,4),.5,24)
def end(t):
 bg(True);u=t-108;v=e(u,0,3.85)
 glow(960,490,650,'079CA7',.36*(1-v))
 for j in range(7):
  d=dust[j*400:j*400+400];x,y,z,m=d.T
  b=2*pi*x+t*.28;r=93+33*(z-.5)
  X=837+r*np.cos(b);Y=484+r*np.sin(b)
  k=np.minimum(1,v*(1.74-.74*m))**2
  spark((1-k)*(960+2200*(x-.5))+k*X,(1-k)*(500+235*np.sin(9*x+t*2+z*3)+(y-.5)*360)+k*Y,[mint,snow,'FFC394'][j%3],1-e(u,4,.8),j+1)
 word(u,1,True)
 a=e(u,6.35,1.2)
 txt(960,718-18*a,'Beyond the screen. Into your life.',54,snow,a,.5)
 cap(960,928,'2  0  5  0',mint,e(u,8.25),.5,27)
 c.drawColor(co('000000',e(u,11.3,.7)))
def draw(t):
 if t<24:
  import history
  history.draw(c,t)
 elif t<32:flight(t)
 elif t<44:brand(t)
 elif t<64:generate(t)
 elif t<72:atlas(t)
 elif t<80:agents(t)
 elif t<87:room(t)
 elif t<94:permissions(t)
 elif t<108:show(t)
 else:end(t)
from core import replay,jobs
def audio(x,y,w,t,k=ink,n=47):
 for i in range(n):
  h=5+abs(sin(i*.74+t*3)+cos(i*.32+t))*19*sin(pi*i/n)
  line(x+i*w/n,y-h,x+i*w/n,y+h,k,.92,4)
def generate(t):
 p=replay(t);u=t-44
 bg()
 v=e(u,3.9,1.2)
 a=e(u,0,.65)
 if u<5.1:
  glow(960,566,650,'FFAE63',.26*(1-v))
  audio(780,356,360,t,ink)
  cap(960,868,'08:14   /   STUDIO     +     LISTENING',ink,1-v,.5)
  c.drawPaint(grad(0,0,1550,1120,*[co(l,v) for l in ['C4D6D6','FBF9F1','EFDAC8']]))
 q=e(u,12.5,2)
 if q<1:
  header('INTENT','08:14   /   STUDIO') if u>5.1 else None
  text=p.prompt[:int(sat((u-.3)/3.4)*len(p.prompt))]
  txt(960,573-350*v,text,86-24*v,ink,a,.5)
  if u<4:dot(990+font(86,0).measureText(text)*.5,540,8,fire)
  for i,(x,y,w,h) in enumerate([(155,304,480,472),(660,304,1105,472),(155,800,480,126),(660,800,1105,126)]):
   b=sp(u,4.65+i*.57,1.65)
   if b<.001:continue
   zoom(x+w/2,y+h/2,.68+.32*b,0,(1-b)*165)
   box(x,y+14,w,h,38,ink,b*.065);box(x,y,w,h,38,deep if i==1 else snow,b)
   cap(x+40,y+50 if i<2 else y+70,p.layout[i].upper(),mint if i==1 else ink,b)
   if i==1 and q==0:wave(x+w/2,555,w*.97,110+85*e(u,11,1.25),t,sat(b),54,True)
   if i==0:
    pic(0,x+28,y+80,424,235,24,b)
    txt(x+37,y+383,'Algarve',47,ink,b);cap(x+40,y+430,'JUN 2048   /   6 ITEMS',gray,b)
   if i==2:
    for j,l in enumerate(['093B42','368A89','91E3CC','FFBC86','FF8358']):dot(x+195+52*j,y+63,24,l,b)
   if i==3:
    r=.32+(p.gain-.32)*e(u,11,1.2);xx=x+213+730*r
    line(x+213,y+64,x+943,y+64,ink,b*.12,10);line(x+213,y+64,xx,y+64,ink,b,10);dot(xx,y+64,18,fire,b);cap(x+1050,y+72,f'{r:.0%}',ink,b,1,25)
   c.restore()
  if 9<u<12.8:
   b=e(u,9,1.7);cursor(xx+280*(1-b),864+260*(1-b),e(u,10.8,.6))
 if q:
  x=1212-252*q;y=540;w=1105+828*q;h=472+610*q
  b=e(u,6.4,.74)
  box(x-w/2,y-h/2,w,h,38*(1-q),deep,1 if q else 0)
  c.save();c.clipRRect(s.RRect.MakeRectXY(R(x-w/2,y-h/2,w,h),38,38),True)
  wave(x,y+15,w*.97,(110+85*e(u,11,1.25)+155*q),t,b,54,True)
  c.restore()
  if q>.97:
   q=e(u,14.32,.6)
   cap(100,95,'LIVE PREVIEW   /   01',mint,q)
   txt(960,953,'An interface shaped by your idea.',54,snow,q,.5)
  if u>18.8:
   c.drawColor(co(deep,e(u,18.8,1.2)))
def atlas(t):
 u=t-64;p=replay(t);bg(True)
 b=e(u,3.65,1.9);a=e(u,0,1)
 # camera around the time and location cluster
 pts=[]
 for i in range(36):
  th=i*2.4+.35*u;z=1/(1+.37*sin(th));r=360+105*(i%7)
  pts.append((960+r*cos(th)*z,560+sin(th*.52+i)*r*.54*z,z))
 for i,(x,y,z) in enumerate(pts):
  for j in [1,6]:
   X,Y,_=pts[(i+j)%36];line(x,y,X,Y,mint,.14*a,1.25)
  dot(x,y,4*z,mint,a*.55)
 for i in [1,2,3,5,4,0]:
  th=i*pi/3+.098*(u-3);z=.76/(1+.18*sin(th))
  x=960+640*sin(th);y=519-235*cos(th)
  if i in [0,4]:
   x+=( [630,1435][i//4]-x)*b;y+=(546-y)*b;z+=([1.97,1.45][i//4]-z)*b
  else:z*=1-.99*b
  line(960,555,x,y,mint,a*.52,1.5)
  zoom(x,y,z*(.5+.5*a));box(x-195,y-113,390,226,20,deep,a)
  if i<4:pic(i,x-190,y-108,380,216,16,a)
  elif i==4:audio(x-145,y,290,t,mint)
  else:txt(x,y+6,'“Keep that sound.”',30,snow,a,.5)
  cap(x,y+149,p.records[i][0],snow,a,.5,24);c.restore()
 if b<.99:pill(960,559,'Algarve   /   2048',snow,ink,1-b,300)
 c.drawRect(R(0,0,1920,245),grad(0,0,0,245,co(deep),co(deep,0)))
 header('MEMORY ATLAS','LOCAL   /   06',True)
 txt(960,994,'One place. Every connection.' if not p.selected else 'Sea spray  +  field recording',54,snow,a,.5)
 c.drawColor(co(deep,e(u,7.3,.7)))
def agents(t):
 u=t-72;p=replay(t);bg(True)
 a=e(u,0,.77);v=e(u,5.4,1.25)
 header('ORCHESTRA','ON DEVICE   /   03',True)
 txt(960,229,'Three agents. One performance.',71,snow,a,.5)
 zoom(960,567,1+.055*e(u,0,8))
 for i,(x,y,X,Y) in enumerate([(390,433,730,433),(390,711,730,711),(730,433,1140,572),(730,711,1140,572),(1140,572,1550,572)]):
  pathx=np.linspace(x,X,90);py=y+(Y-y)*(1-np.cos(np.linspace(0,pi,90)))*.5
  path(pathx,py,pen(mint,a*.27,2))
  for j in range(4):
   w=(u-[.75,1,3,3.5,5.4][i]-.39*j)/1.2
   if 0<w<1:
    xx=x+(X-x)*w;yy=y+(Y-y)*(.5-.5*cos(w*pi))
    glow(xx,yy,45,mint,.6);dot(xx,yy,6,snow)
 pic(0,163,641,247,140,22,a)
 audio(178,432,216,t,mint,32)
 for i,(x,y) in enumerate([(730,433),(730,711),(1140,572)]):
  b=e(u,.22+i*.24,.72);k=[mint,'FBB884','AEC1FF'][i]
  zoom(x,y,.4+.6*b);glow(x,y,154,k,b*.2);dot(x,y,87,deep,b);dot(x,y,87,k,b,2)
  for j in range(14):
   c.save();c.rotate(t*45+j*180/14,x,y)
   rect=R(x-63,y-12-6*i,126,24+12*i)
   c.drawRoundRect(rect,[55,6,0][i],[55,6,0][i],pen(k,b*.74,1.6));c.restore()
  dot(x,y,12,k,b);c.restore()
  name,task,res=jobs[i]
  txt(x,y+133,name,35,snow,b,.5);cap(x,y+170,p.result.get(name,task),k,b,.5,22)
 box(1379,440,345,265,38,deep,a);box(1379,440,345,265,38,mint,a*.32,1)
 cap(1550,580,'·  '*int(1+t*3%4),mint,a*(1-v),.5,33)
 wave(1550,565,333,90,t,v,22);cap(1550,761,'READY' if v==1 else 'LIGHT FIELD',mint,a,.5)
 c.restore()
 c.drawColor(co(snow,e(u,7.55,.45)))
def room(t):
 p=replay(t);u=t-80;v=e(u,1.1,2.85);q=1.24-.235*e(u,0,7)
 zoom(1120,680,q)
 photo(4)
 x=1204-108*v;y=906-495*v;w=78+582*v
 glow(x,y,w*.68,'FFFADC',.68,.59)
 for i in range(3):
  r=25+((u*.66+i/3)%1)*170
  c.drawOval(R(1204-r,909-r*.28,2*r,.56*r),pen(snow,(1-r/195)*(1-v),2))
 c.save();c.translate(x,y);c.skew(-.15*(1-v),.02);c.scale(1,.28+.72*v)
 box(-w/2,-w*.296,w,w*.592,w*.053,deep,.8*v)
 wave(0,0,w,w*.22,t,1,50,True)
 cap(0,w*.232,'LOW WATER   /   01',snow,e(u,3.7),.5)
 c.restore();c.restore()
 c.drawRect(R(0,670,1920,410),grad(0,670,0,1080,co(deep,0),co(deep,.79)))
 cap(97,867,p.surface.upper()+'   /   16:40',snow)
 txt(93,966,'Your work moves with you.',72,snow,e(u,.1))
 c.drawColor(co(snow,1-e(u,0,.6)))
def permissions(t):
 p=replay(t);u=t-87;b=e(u,4,.7);bg()
 header('PERMISSIONS','COVE STAGE   /   19:00')
 txt(960,256,'Share the show. Keep the memories.',79,ink,1,.5)
 box(320,365,1280,495,45,snow,.87)
 for j,l in enumerate(['Light field','Photos & voices','Access ends']):
  y=462+j*112
  if j:line(377,y-65,1543,y-65,ink,.16)
  dot(410,y-12,10,['10998B',fire,gray][j]);txt(453,y,l,39)
  txt(1500,y,[('Live at Cove Stage' if p.outbound else 'Cove Stage only'),'On this device','After one show'][j],36,ink,1,1)
 pill(1310,780,'Granted' if p.grant else 'Allow once',mint if p.grant else ink,ink if p.grant else snow,1,392)
 cap(409,787,'19:00   /   GRANT LOGGED' if p.grant else 'AWAITING YOUR APPROVAL',gray)
 v=e(u,1.8,2);cursor(1410+320*(1-v),792+315*(1-v)+390*e(u,4.45,1),e(u,4,.63))
def show(t):
 u=t-94
 if t<100:
  zoom(320,870,1+.135*e(u,0,6));photo(5)
  for j in range(4):
   r=47+260*((u*.35+j/4)%1)
   c.drawOval(R(277-r,894-r*.22,2*r,.44*r),pen('FFEAB3',(1-r/307)*.89,2.5))
  glow(279,895,170,'FFF3B5',.53+.21*sin(t*pi*2),.6)
  c.restore()
  c.drawRect(R(0,0,1050,1080),grad(0,0,1050,0,co('422414',.54),co(ink,0)))
  a=e(u,.3,1)*e(6-u,0,1)
  cap(114,243,'19:02   /   QUIET',snow,a);txt(107,369,'And when it’s time,',81,snow,a)
  txt(107,470,'let go.',81,snow,e(u,2,1)*a)
 else:
  u=t-100;v=e(u,0,2.5);q=1.135-.13*e(u,0,8)
  zoom(960,575,q);photo(6)
  glow(969,560,580,'FFBD78',.42*v,.146)
  glow(962,378,710,'063038',.55*v,.54)
  for j in range(97):
   x=982+395*cos(j*2.4)
   if abs(x-958)<100:continue
   y=751+35*sin(j*2.4);h=(170+132*(1+cos(t*2.5+j*.32)))*v
   g=(.67+.33*sin(j+4*t))*v;col=mint if x<960 else 'FFDA99'
   glow(x,y,49,col,g*.38,.16)
   c.drawRect(R(x,y-h,1.7,h),grad(x,y-h,x,y,co(snow,0),co(col,.81*g)))
   dot(x,y,2.7,snow,g)
   if j%6==0:glow(x,y-118,53,col,g*.09,3.2)
  wave(963,353,630+772*v,55+161*v,t,e(u,0,.56),99,True)
  c.restore()
  c.drawColor(co(deep,e(u,7.12,.88)))
