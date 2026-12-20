from core import Post,replay
p=Post()
for arg in ['Light field','Originals']:
 try:p.act('share',arg)
 except ValueError:pass
 else:raise AssertionError()
assert replay(54).gain==.32 and replay(55).gain==.85
assert replay(71).selected==[('Breakwater','photo'),('Surf.wav','audio')]
assert replay(76).result=={'Pulse':'120 BPM','Prism':'5 colors'}
assert replay(79).result['Guard']=='Safe levels'
assert replay(86).surface=='Studio wall'
assert not replay(90).outbound
assert replay(91).outbound==['Light field']
assert not replay(108).outbound
print('Model tests passed')
