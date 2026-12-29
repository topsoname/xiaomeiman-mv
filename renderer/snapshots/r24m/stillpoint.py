"""Continuous portrait from the droplet to the photograph. Only the
subjects move. The exposure continues onto the very same paper."""
from paper import *
from indicate import xy
import lightarms as ca
import softportrait as face
import nestpose as n
from deckcoat import Wear
def field(v,t):
 # The initial, light paper circle comes from the last wave. It settles
 # at a fixed size before either ear appears. Warm only on contact.
 v.dot(960.,554.,467.,mix(X,P,S(t,205.642,207.314)))
def actor(v,t):
 f=ca.Scoop(t)
 q=f.q
 Wear(q).coat(v)
 face.head().act(v,q)
 ca.Fur(f).paint(v)
def exposure(v):
 t=v.t
 field(v,t)
 p,k=n.track(t)
 with v.at(*xy(p),k):actor(v,t)

@lru_cache(1)
def shutter_plate():
 # Record the final exposure as geometry. Reuse the very same pose, not
 # the playback frame before it, each time the photograph is turned.
 r=sk.PictureRecorder()
 c=r.beginRecording(sk.Rect.MakeLTRB(-1024.,-1024.,3072.,3072.))
 exposure(Paper(c,n.SHUTTER,1.))
 return r.finishRecordingAsPicture()
def drawing(v):
 if abs(v.t-n.SHUTTER)<1.e-9:v.c.drawPicture(shutter_plate())
 else:exposure(v)
def picture(v,x,y,side):
 with v.at(x,y,side/1136.):
  v.clip(-568.,-568.,1136.,1136.)
  v.all(C)
  v.c.translate(-960.,-515.)
  v.c.drawPicture(shutter_plate())
