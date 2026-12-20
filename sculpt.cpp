#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
namespace {
struct V{
 float x,y,z;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(float d)const{return {x*d,y*d,z*d};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V norm()const{return *this*(1.f/sqrtf(dot(*this)+1e-10f));}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 V rx(float a)const{return {x,y*cosf(a)-z*sinf(a),y*sinf(a)+z*cosf(a)};}
 V ry(float a)const{return {x*cosf(a)-z*sinf(a),y,x*sinf(a)+z*cosf(a)};}
 V rz(float a)const{return {x*cosf(a)-y*sinf(a),y*cosf(a)+x*sinf(a),z};}
};
float sat(float f){return min(1.f,max(0.f,f));}
float smooth(float f){float t=sat(f);return t*t*(3.f-2.f*t);}
float sq(float f){return f*f;}
float strip(float a,float center,float width,float blur){return smooth((width+blur-fabsf(a-center))/(2*blur));}
V mix(V a,V b,float w){return a+(b-a)*w;}
struct Vertex{V p,col;};
void tri(Vertex a,Vertex b,Vertex d,int w,int h,float* depth,unsigned char* rgba){
 V p=a.p, q=b.p-p, r=d.p-p;
 float den=q.x*r.y-q.y*r.x;
 if(fabsf(den)<1e-7)return;
 int l=max(0,(int)ceilf(min({p.x,b.p.x,d.p.x}))),t=max(0,(int)ceilf(min({p.y,b.p.y,d.p.y})));
 int e=min(w-1,(int)floorf(max({p.x,b.p.x,d.p.x}))),f=min(h-1,(int)floorf(max({p.y,b.p.y,d.p.y})));
 if(e<l||f<t)return;
 float s=r.y/den,u=-q.y/den,v=-r.x/den,g=q.x/den;
 V c=b.col-a.col,m=d.col-a.col;
 for(int y=t;y<=f;y++){
  for(int x=l;x<=e;x++){
   float j=(x-p.x)*s+(y-p.y)*v,k=(x-p.x)*u+(y-p.y)*g;
   if(j<-.00002f||k<-.00002f||j+k>1.00002f)continue;
   int i=y*w+x;float z=p.z+q.z*j+r.z*k;
   if(z<=depth[i])continue;
   depth[i]=z; V col=a.col+c*j+m*k;
   unsigned char* o=rgba+i*4;
   o[0]=col.x;o[1]=col.y;o[2]=col.z;o[3]=255;
  }
 }
}
}
extern "C" void torus(int w,int h,unsigned char* rgba,float t,float sc){
 constexpr float tau=2*M_PI;
 const int NU=640,NV=512;
 float a=smooth(1-t/4.2f), scale=sc*317*(1+3.55f*a*a);
 float cx=(w-1)*.5f+scale*(.53f*a),cy=(h-1)*.5f+scale*(.58f*a);
 float yaw=.12f*sin(t*1.2f)+.24f*a,pitch=-.36f-.64f*a+.14f*sinf(t),roll=.37f*t+.65f*a;
 vector<Vertex> mesh(NU*NV);vector<float> depth(w*h,-100);
 auto at=[&](int i,int j)->Vertex& {return mesh[((i+NU)%NU)*NV+(j+NV+((i<0||i>=NU)?NV/2:0))%NV];};
 for(int i=0;i<NU;i++){
  float u=tau*i/NU;
  float R=1+.055f*sin(3*u+.4f*t);
  float wave=.21f*cos(3*u-.3f*t);
  float ang=u*1.5f+.32f*sin(u*2+.7f*t)+.35f*t;
  float rw=.49f+.045f*cos(3*u+t),rh=.29f+.04f*sin(2*u-t);
  for(int j=0;j<NV;j++){
   float v=tau*j/NV;
   V q=V{rw*cosf(v),0,rh*sinf(v)}.ry(ang);
   V p=V{R+q.x,0,wave+q.z}.rz(u).rz(roll).rx(pitch).ry(yaw);
   at(i,j).p=p;
  }
 }
 for(int i=0;i<NU;i++)for(int j=0;j<NV;j++){
  Vertex& ver=at(i,j); V p=ver.p, du=at(i+1,j).p-at(i-1,j).p,dv=at(i,j+1).p-at(i,j-1).p;
  float f=scale*6/(6-p.z); if(fabsf(p.x*f+cx-w*.5f)>w*.5f+128||fabsf(p.y*f+cy-h*.5f)>h*.5f+128)continue;
  V n=du.cross(dv).norm();
  V view=(V{0,0,6}-p).norm();float facing=n.dot(view);if(facing<-.05f)continue;
  float v=tau*j/NV;
  float rib=.50f+.50f*sin(v*32),groove=smooth((rib-.5f)*2);
  float zone=smooth((cos(v*2+.5f)+.32f)*5);
  n=(n+dv.norm()*(zone*(.084f*cos(v*32)+.035f*cos(v*64)))).norm();
  float fres=sq(sq(1-sat(n.dot(view))));
  V refl=n*(2*n.dot(view))-view;
  float x=refl.x,y=refl.y,z=refl.z;
  float env=y*.78f+x*.42f-z*.25f;
  float silver=smooth((-env+.21f)*1.45f);
  float light=strip(env,-.42f,.11f,.058f)+strip(env,-.03f,.035f,.023f)*.68f+strip(env,.56f,.11f,.12f);
  float side=strip(x-.3f*y,.54f,.18f,.09f);
  float rim=strip(x+.4f*y,-.78f,.075f,.036f);
  float caustic=(.5f+.5f*cosf(17*(p.y+p.x*.52f)+z*3+v*2))*sat(z);
  float enamel=smooth((sin(v*2+.65f)+.27f)*9);
  V c=mix({9,27,33},{99,172,173},silver);
  c=c+V{27,65,68}*caustic;
  c=mix(c,V{39,51,57}+V{168,166,162}*silver,enamel*.86f);
  c=c*(.69f+.31f*sat(.67f-.32f*p.y+.4f*p.z));
  c=mix(c,{241,247,243},sat(side*.79f));
  c=mix(c,{159,226,226},rim);
  c=mix(c,{251,253,251},sat(light));
  float thin=strip(env,.40f,.029f,.024f);
  c=mix(c,{255,161,87},thin*sat(.4f-x));
  float r=35*sinf(11*facing+v*4+p.z);
  c=c+V{r,0,-r}*(sat(silver+side)*.71f);
  c=c*(1-.21f*zone*groove);
  c=mix(c,{250,249,237},fres*.8f);
  c=c+V{59,72,70}*strip(facing,.15f,.045f,.042f);
  c=mix(c,{249,136,72},strip(cosf(v*2+.5f),-.35f,.034f,.019f)*(.52f+.44f*silver));
  ver.col={255*sat(c.x/255),255*sat(c.y/255),255*sat(c.z/255)};
 }
 for(auto& vert:mesh){
  V p=vert.p;float factor=scale*6/(6-p.z);vert.p={p.x*factor+cx,p.y*factor+cy,p.z};
 }
 for(int i=0;i<NU;i++)for(int j=0;j<NV;j++){
  auto a=at(i,j),b=at(i+1,j),c=at(i+1,j+1),d=at(i,j+1);
  if(a.p.x< -128||a.p.x>w+128||a.p.y< -128||a.p.y>h+128)continue;
  if((b.p-a.p).cross((d.p-a.p)).z>0)
  tri(a,b,d,w,h,depth.data(),rgba);
  if((d.p-c.p).cross((b.p-c.p)).z>0)tri(c,d,b,w,h,depth.data(),rgba);
 }
}
