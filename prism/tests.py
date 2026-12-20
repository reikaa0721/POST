from studio import state,swatches
from model import files
assert len(state(46).visible)==4 and len(state(48).visible)==2
assert state(51).selected==list(files[::2])
assert len(state(57).palette)==2 and tuple(state(60).palette)==swatches
assert [state(t).bpm for t in (66,70,72)]==[80,100,120]
s=state(89)
s.send()
assert not s.receipts
s=state(91.6)
s.send()
assert len(s.receipts)==1 and set(s.receipts[0])=={'access','rgb','bpm','to'}
print('OK',s.receipts)
