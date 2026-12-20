import subprocess as sp,numpy as np,json,sys
file=sys.argv[1]
streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
for s in streams:print({k:s[k] for k in ['codec_name','width','height','pix_fmt','r_frame_rate','sample_rate','channels','duration','nb_frames','bit_rate'] if k in s},flush=True)
assert all(abs(float(s['duration'])-120)<.04 for s in streams)
assert streams[0]['nb_frames']=='2880' and streams[1]['channels']==2
def raw(args):
 return sp.check_output(['ffmpeg','-v','error','-xerror','-threads','2','-i',file]+args.split()+['-'])
a=np.frombuffer(raw('-vn -f f32le -ac 2 -ar 48000'),np.float32).reshape(-1,2)
print('audio',len(a)/48000,'s, channel RMS',np.std(a,0),'dBFS peak',20*np.log10(abs(a).max()),flush=True)
frames=np.frombuffer(raw('-an -vf scale=160:90:flags=fast_bilinear -pix_fmt gray -f rawvideo'),np.uint8).reshape(-1,90,160)
assert len(frames)==2880
d=np.abs(np.diff(frames.astype(np.int16),axis=0)).mean((1,2))
print('Strong cuts',[(round((i+1)/24,3),round(float(d[i]),1)) for i in np.where(d>22)[0]])
print('single frame flashes',np.where((d[:-1]>22)&(d[1:]>22))[0]/24)
print('black frames',np.where(frames.mean((1,2))<2)[0]/24)
