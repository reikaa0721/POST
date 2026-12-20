"""Local project model. The film replays the same commands as the CLI."""
from dataclasses import dataclass,field
library=[('Breakwater','photo'),('Coast road','location'),('Mia & me','people'),('Low tide','photo'),('Surf.wav','audio'),('Mia','message')]
request='Turn our coast trip into a light show.'
jobs=[('Pulse','Map the surf','120 BPM'),('Prism','Sample color','5 colors'),('Guard','Check output','Safe levels')]
@dataclass
class Post:
 prompt:str=''
 layout:list=field(default_factory=list)
 records:list=field(default_factory=list)
 gain:float=.32
 selected:list=field(default_factory=list)
 result:dict=field(default_factory=dict)
 surface:str='Studio'
 grant:bool=False
 log:list=field(default_factory=list)
 def act(self,cmd,arg=''):
  if cmd=='intent':
   self.prompt=arg
   self.layout=['Memories'] if 'trip' in arg else []
   if 'light' in arg:self.layout+=['Light field','Palette']
   if 'show' in arg:self.layout+=['Motion']
   self.records=library[:] if 'coast' in arg.lower() else []
  elif cmd=='motion':self.gain=max(0,min(1,float(arg)))
  elif cmd=='pick':self.selected=[self.records[int(i)] for i in arg.split()];self.result.clear();self.grant=False
  elif cmd=='run':
   i=int(arg)
   if i==2 and len(self.result)<2:raise ValueError('Missing inputs')
   if i<2 and not any(r[1]==['audio','photo'][i] for r in self.selected):raise ValueError('Missing source')
   self.result[jobs[i][0]]=jobs[i][2]
  elif cmd=='wall':self.surface='Studio wall'
  elif cmd=='share':
   if arg!='Light field' or 'Guard' not in self.result:raise ValueError('Only verified light output may leave this device')
   self.grant=True;self.surface='Cove Stage'
  elif cmd=='expire':self.grant=False;self.surface='Studio'
  else:raise ValueError('Unknown command')
  self.log.append((cmd,arg))
 @property
 def outbound(self):return ['Light field'] if self.grant else []
events=[(44,'intent',request),(55,'motion','.85'),(69,'pick','0 4'),(75,'run','0'),(75.5,'run','1'),(77.4,'run','2'),(82,'wall',''),(91,'share','Light field'),(108,'expire','')]
def replay(t):
 p=Post()
 for when,cmd,arg in events:
  if when<=t:p.act(cmd,arg)
 return p
if __name__=='__main__':
 p=Post()
 print('Try: intent Turn our coast trip into a light show. | motion .85 | pick 0 4 | run 0 | run 1 | run 2 | share Light field | expire')
 while True:
  try:
   cmd,_,arg=input('POST > ').partition(' ');p.act(cmd,arg);print(p,'Outbound:',p.outbound)
  except (ValueError,IndexError) as err:print(err)
  except EOFError:break
