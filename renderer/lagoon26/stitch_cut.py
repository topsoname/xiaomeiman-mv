"""Small changes to visibility, action and handoff between 104 and 124 s.
No score, track, retiming, artwork or previous version is overwritten."""
def parts():
 import stitch_tide as a,stitch_bloom as b,stitch_silver as c,stitch_fit as d
 import stitch_silk as e,stitch_palm as f,stitch_warmth as g
 return ((a.A,a.B,a),(b.START,b.END,b),(c.START,c.END,c),(d.A,d.B,d),
         (e.A,e.B,e),(f.BEGIN,f.DONE,f),(g.BEGIN,g.END,g))
def install():
 last=101.1
 for a,b,m in parts():
  assert last<=a<b<=126.
  m.install()
  last=b
