"""The ear moves about its root. Catch the sun along one curled edge
of each lobe, in the local plane of the original five-petalled pin."""
from paper import *
from indicate import xy,turn
from relay import pool
import sorrel,kitlook as kit,notice
def spring(t,s):
 # The pale ear can flick a bit further than the one carrying the pin.
 t=t-(.031 if s<0. else .0)
 first=event(t,184.944,.158)
 rest=event(t,185.072,.182)
 pulse=event(t,185.583,.174)
 settle=event(t,185.71,.203)
 skim=event(t,185.863,.167)
 return (.413 if s<0 else -1.)*(3.33*first-1.42*rest+6.37*pulse-2.87*settle+.64*skim)
_ear=kit.earpiece
def ear(v,s,yaw,pitch,age):
 a=spring(v.t,s)
 if abs(a)<1.e-4:return _ear(v,s,yaw,pitch,age)
 p=kit.earbase(s,yaw,pitch)
 with v.at(*xy(p),1.,a):
  with v.at(*xy(-p)):_ear(v,s,yaw,pitch,age)
_clip=notice.clip
def clip(v,q):
 a=spring(v.t,-1.)
 if abs(a)<1.e-4:return _clip(v,q)
 p=kit.earbase(-1.,q.yaw,q.pitch)
 c,(bank,lean,roll)=sorrel.station(q)
 c=p+(c-p)*turn(.72*a)
 sorrel.paint(v,c,sorrel.STYLE.radius,(bank+.53*a,lean-.137*a,roll+.308*a))
def glint(v,path,light,w):
 if w<=.001:return
 def node(j):return complex(*path[j][-2:])
 def ctrl(j,i):return complex(*path[j][2*i:2*i+2])
 tip=node(2)
 for side in (0,1):
  if side==0:a,b,c=node(1),ctrl(2,0),ctrl(2,1)
  else:a,b,c=node(3),ctrl(3,1),ctrl(3,0)
  n=.283*a+.47*b+.247*tip
  d=(n*light.conjugate()).real
  bright=sat((d-.167)/.625)
  if bright<.01:continue
  v.curve([xy(a*.859+b*.079),(*xy(b*.966),*xy(c*.969),*xy(tip*.95)),
    (*xy(c*.851),*xy(b*.854),*xy(a*.859+b*.079)),()],0xffffd58b,a=.804*w*bright)
_paint=sorrel.paint
def paint(v,c,r,axes,f=None,wear=1.,border=0.):
 _paint(v,c,r,axes,f,wear,border)
 if not 182.144<v.t<186.673 or border or wear<.001:return
 t=v.t
 f=f or sorrel.STYLE
 bank,lean,roll=axes
 k=S(t,182.144,182.507)*wear
 light=turn(-116.-bank+9.3*S(t,184.03,184.773))
 a=k*(.71+.26*event(t,182.618,.597)+.281*event(t,185.489,.392))
 lobes,cs,sn=sorrel.profile(*axes,f,wear)
 with v.at(*xy(c),r,bank):
  for _,i,path,_ in lobes:glint(v,path,light,a)
  rise=f.lift*wear*.46
  x,y=xy(.075*light)
  pool(v,x,y-rise*sn,.34,.285*cs,0xffffdc81,.46*a)
  v.oval(x,y-rise*sn,.207,.207*cs,WH,.828*a)
def install():
 if getattr(sorrel,'_surf6_pin',False):return
 sorrel._surf6_pin=True
 sorrel.paint=paint
 kit.earpiece=ear
 notice.clip=clip
