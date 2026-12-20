import sys,skia as s,studio,time,subprocess,numpy as np
W,fps,start,end,file=sys.argv[1:];W=int(W);H=W*9//16;fps=int(fps)
a=np.empty((H,W,4),np.uint8);surface=s.Surface(a,colorType=s.ColorType.kBGRA_8888_ColorType);c=surface.getCanvas();studio.c=c
c.scale(W/1920,W/1920)
proc=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r {fps} -i - -vf scale=out_color_matrix=bt709:flags=fast_bilinear,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -threads 2 -preset ultrafast -bf 2 -crf {14 if W>1500 else 18} {file}'.split(),stdin=-1)
start=float(start);ts=time.time()
for i in range(round(start*fps),round(float(end)*fps)):
 c.save();studio.draw(i/fps);c.restore();proc.stdin.write(a)
 if i%(fps*4)==0:print(i/fps,round(time.time()-ts,1),flush=True)
proc.stdin.close();sys.exit(proc.wait())
