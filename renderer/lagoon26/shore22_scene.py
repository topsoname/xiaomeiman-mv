"""Late sun caught on the existing water crests, under the held portrait.
Append after SoftPalm01. No changes to the foreground rig, lettering or camera.
"""
from copy import copy
from math import sqrt
import numpy as np
from paper import S,sk,op,lerp
from kindwind import WIND
import lead6_tide as tide
import homebay as bay
from voyage_whale import pathxy

START,END=205.8,214.2
SAMPLE=np.linspace(237.,1683.,273)
KNOTS=np.arange(-800.,801.,200.)
def smooth(x,a,b):
 p=np.clip((x-a)/(b-a),0.,1.)
 return p*p*(3.-2.*p)
def angle(xr,d,clock):
 scale=16.+.193*d
 p=xr/scale-1.408*clock+1.87*d*.0271
 field=.49*np.cos(p)+.323*np.cos(1.74*p+.781*clock+.11*d)+.196*np.cos(3.11*p-.22*clock+.8)
 return smooth(field,-.055,.704)
def tracer(v,q,path,d,k):
 if not 35.<d<238.:return
 # Existing dark bands have a pair of equally sampled edges. Read their
 # projected upper edge in the same camera so a glint sits on the swell.
 u=q.u
 pts=path.getPoints()
 xx,yy=np.array([(p.x(),p.y())for p in pts[:len(pts)//2]]).T
 x=SAMPLE
 y=np.interp(x,xx,yy)
 xr=x-q.sx
 span=sqrt(q.r*q.r-(q.h-q.sy)**2)
 # The gust reaches the left side first. Use the very same wind curve as
 # the girl's hair and sailor knot. Small ripples travel over a slow swell.
 gust=np.interp(xr,KNOTS,[WIND(q.t-.135-.00067*z-(193.-d)*.00063)for z in KNOTS])
 edge=(1.-smooth(np.abs(xr),span*.63,span*1.21))*(.747+.253*smooth(np.abs(xr),.0,252.))
 energy=.506+.663*gust
 wave=angle(xr,d,u)
 w=wave*energy*edge
 late=S(d,166.,224.)
 slope=S(d,47.,203.)
 tint=0xffffdf90
 width=lerp(3.6,7.91,slope)
 peak=lerp(1.,1.16,slope)
 def strip(tint,g,rise,incision,shade):
  field=(1.-.26*late)*w*g
  a=np.stack([x,y+rise*field],axis=1)
  b=np.stack([x,y-incision*field],axis=1)
  image=pathxy(np.r_[a,b[::-1]],True)
  v.path(image,tint,.0,k*shade)
 strip(tint,peak,width*.66,width*.94,.592)
 strip(0xfffff6d8,peak,width*.14,width*.57,.768)

def disc(v,q,k):
 h=q.h
 # Mirror the centre and radius in the actual shoreline, then distribute
 # the reflected tint across a small spread of effective surface slopes.
 yy=2.*h-q.sy
 key=[(.0,.32),(.52,.232),(.684,.191),(.809,.118),(.978,.037),(1.121,.0)]
 warm=0xffffa363
 p=sk.Paint(AntiAlias=True)
 scale=key[-1][0]
 p.setShader(sk.GradientShader.MakeRadial((q.sx,yy),q.r*scale,[op(warm,w*k) for x,w in key],[x/scale for x,w in key]))
 v.c.drawRect(sk.Rect.MakeLTRB(-4.,h,1926.,1088.),p)

def cloud(v,q,base):
 # Keep a clear interval under the audience-right palm as she breathes
 # out. Only the small floating dash high above the cloud touched it.
 layer=copy(v)
 def bar(x,y,n,theta,c,w,a=1.):
  if x==-395. and y==-47. and n==101.:
   a*=1.-S(q.t,START,206.7)
  return v.bar(x,y,n,theta,c,w,a)
 layer.bar=bar
 return base(layer,q)

def install():
 if getattr(bay,'_shore22',False):return
 if not getattr(bay,'_lead6_tide',False):
  raise RuntimeError('shore22_scene requires lead6_tide first')
 lip,surface,vapour=tide.lip,tide.surface,bay.vapour
 def crest(v,q,path,d,k):
  lip(v,q,path,d,k)
  if START<q.t<END:
   # Let the last breath of air pass before the final frame.
   scale=.934*(1.-.61*S(q.t,212.812,214.186))
   tracer(v,q,path,d,k*S(q.t,START,207.15)*scale)
 def reflection(v,q,k):
  surface(v,q,k)
  if START<q.t<END:disc(v,q,k*S(q.t,START,207.15))
 def air(v,q):
  return cloud(v,q,vapour) if START<q.t<END else vapour(v,q)
 tide.lip=crest
 tide.surface=reflection
 bay.vapour=air
 bay._shore22=True
