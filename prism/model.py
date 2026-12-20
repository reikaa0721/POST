"""Local replay model. All events are seekable. Only the derived cue leaves the device."""
from dataclasses import dataclass, field
files=('Wave.jpg','Route.jpg','Surf.wav','Mia.jpg')
picks=((.14,.37),(.50,.40),(.8,.50),(.9,.50))
@dataclass
class Session:
 favourites:tuple=files[::2]
 filtered:bool=False
 selected:list=field(default_factory=list)
 palette:list=field(default_factory=list)
 bpm:int=80
 allowed:bool=False
 receipts:list=field(default_factory=list)
 @property
 def visible(self):return self.favourites if self.filtered else files
 def choose(self,item):
  assert item in self.visible
  if item not in self.selected:self.selected.append(item)
 def send(self):
  if not self.allowed or self.receipts:return
  assert len(self.palette)==4 and self.bpm==120
  self.receipts.append(dict(to='Stage 01',access='once',bpm=self.bpm,rgb=tuple(self.palette)))
def replay(t,swatches):
 s=Session(filtered=t>=47)
 for i,f in enumerate(s.favourites):
  if t>=50+i:s.choose(f)
 if files[0] in s.selected:s.palette=list(swatches[:max(0,int(t)-55)])
 if files[2] in s.selected:s.bpm=int(80+10*max(0,min(4,t-68))+.5)
 s.allowed=t>=90
 if t>=91.5:s.send()
 return s
