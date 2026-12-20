import skia as s,studio,sys
a=list(map(float,sys.argv[1:]));surface=s.Surface(1440,270*((len(a)+2)//3));studio.c=c=surface.getCanvas()
for i,t in enumerate(a):
 c.save();c.translate(i%3*480,i//3*270);c.clipRect(s.Rect.MakeWH(480,270));c.scale(.25,.25);studio.draw(t);c.restore()
surface.makeImageSnapshot().save('check.jpg',s.kJPEG,92)
