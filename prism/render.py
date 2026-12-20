import sys,av,time,numpy as np,skia as s,studio
W,fps,start,end,file=sys.argv[1:];W=int(W);H=W*9//16;fps=int(fps)
a=np.empty((H,W,4),np.uint8)
surface=s.Surface(a,colorType=s.ColorType.kBGRA_8888_ColorType);studio.c=c=surface.getCanvas()
c.scale(W/1920,W/1920)
raw=av.VideoFrame.from_numpy_buffer(a,format='bgra')
rf=av.video.reformatter.VideoReformatter()
st=time.time()
with av.open(file,'w') as o:
 v=o.add_stream('libx264',rate=fps);v.width=W;v.height=H;v.pix_fmt='yuv420p'
 v.options={'preset':'ultrafast','crf':'15' if W>=1920 else '18','threads':'2','x264-params':f'keyint={fps}:min-keyint={fps}:scenecut=0:colorprim=bt709:transfer=bt709:colormatrix=bt709'}
 for i in range(round(float(start)*fps),round(float(end)*fps)):
  c.save();studio.draw(i/fps);c.restore()
  fr=rf.reformat(raw,format='yuv420p',dst_colorspace='ITU709',interpolation='FAST_BILINEAR')
  for p in v.encode(fr):o.mux(p)
  if i%(fps*2)==0:print(i/fps,round(time.time()-st,1),flush=True)
 for p in v.encode(None):o.mux(p)
