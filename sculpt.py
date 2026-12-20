import numpy as np, skia, ctypes as ct, os, subprocess
here=os.path.dirname(os.path.abspath(__file__))
lib=here+'/torus.so'
if not os.path.exists(lib) or os.path.getmtime(lib)<os.path.getmtime(here+'/sculpt.cpp'):
    subprocess.run(['g++','-O3','-ffast-math','-march=native','-shared','-fPIC','sculpt.cpp','-o',lib],cwd=here,check=True)
torus=ct.CDLL(lib).torus
torus.argtypes=[ct.c_int,ct.c_int,ct.c_void_p,ct.c_float,ct.c_float]
torus.restype=None
def draw(c,t):
    sc=min(2,max(.45,c.getTotalMatrix().getScaleX()*1.3))
    w,h=round(1920*sc),round(1080*sc)
    pixels=np.zeros((h,w,4),dtype=np.uint8)
    torus(w,h,pixels.ctypes.data,t,sc)
    im=skia.Image.fromarray(pixels,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType,copy=False)
    c.drawImageRect(im,skia.Rect.MakeWH(1920,1080),skia.SamplingOptions(skia.FilterMode.kLinear))
if __name__=='__main__':
    import time
    for i in range(7):
        s=skia.Surface(960,540)
        c=s.getCanvas();c.clear(0xffefeee9);c.scale(.5,.5)
        start=time.time();draw(c,i)
        print(i,time.time()-start)
        s.makeImageSnapshot().save(f'/workspace/sc{i}.jpg',skia.kJPEG,94)
    s=skia.Surface(3840,2160);c=s.getCanvas();c.scale(2,2)
    for i in (0,4):
        start=time.time();draw(c,i);print('4k:',time.time()-start)
