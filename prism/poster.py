import studio as a,skia as s
surface=s.Surface(1920,1080);a.c=c=surface.getCanvas()
a.wall(25.33)
a.box(960,540,1220,484,242,a.B)
a.mark(622,540,241,0)
a.text('POST',1114,535,244,a.F)
surface.makeImageSnapshot().save('poster.jpg',s.kJPEG,93)
