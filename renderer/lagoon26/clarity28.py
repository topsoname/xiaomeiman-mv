"""Atmospheric strip projected from the source, the outer ray and
the grazing plane. Keep the central beam soft enough to read at 1/4 scale."""
import gentian28 as port
from cape28 import Lantern
from paper import *
from relay import ray,pool,wavelet
from dataclasses import dataclass,replace
@lru_cache(1)
def fresnel():
 return sk.RuntimeEffect.MakeForShader(r"""
  uniform float2 o;
  uniform float2 focus;
  uniform float2 field;
  uniform float2 film;
  uniform float wear;
  half4 main(float2 xy) {
   float2 d=xy-o;
   float u=clamp(d.x/focus.x,0.,1.);
   float path=mix(field.x,field.y,u);
   float off=(d.y-focus.y*u)/path;
   float g=abs(off);
   float shade=(1.-smoothstep(film.x,1.,g));
   float center=1.-smoothstep(.0,1.,clamp(g*.91,0.,1.));
   float a=film.y*shade*(.58+.42*center);
   float scatter=mix(.16,1.,1.-u)*(1.-smoothstep(.63,1.,u));
   float3 p=mix(float3(.885,.914,1.),float3(1.,.946,.79),(.49+.5*center));
   float low=clamp(max(u-.08,.0)*.896,0.,.83);
   float bounce=exp(-13.*(off-.27)*(off-.27))*(.6+u*.3);
   p=mix(p,float3(1.,.81,.465),bounce*wear);
   a*=scatter*(.921+.174*bounce)*(1.-low*.18);
   return half4(p*a,a);
  }""")
@dataclass(frozen=True)
class Cast:
 energy:float=1.071
 penumbra:float=.586
 spread:float=.91
 water:float=.926
 shore:float=.926
 warm:float=.531
 drop:float=.17
 dusk:float=.71
 weight:float=.96
 day:float=.88
style=Cast()
def cone(v,l,day=False):
 g=style
 # At the turn the cone foreshortens; no vertical club appears for
 # a frame on the opposite edge. The halo stays on the projected lens.
 aim=abs(l.spin)
 if aim<=.078:return
 travel=(.784 if day else .972)*846.
 end=l.source+l.axis*travel
 x,y=l.pivot;a,b=l.p(*end)
 xx,yy=l.p(*(end+[.0,.0,travel*.08661+7.]))
 dx=a-x
 if abs(dx)<11.:return
 yfar=(b-yy)*g.spread
 drop=g.drop*(1.24-l.aim*.712)
 dy=b-y+drop*yfar
 # Exposure becomes a clean star just as the lens comes to us.
 m=port.mood.haze*g.energy*(.129*g.day if day else .339)*S(aim,.084,.426)
 m*= .716+.284*S(l.aim,-1.,.315)
 if m<.005:return
 fx=sk.RuntimeShaderBuilder(fresnel())
 for k,val in (('o',(x,y)),('focus',(dx,dy)),('field',(6.51,yfar)),('film',(g.penumbra,m))):
  fx.setUniform(k,tuple(map(float,val)))
 fx.setUniform('wear',float(g.warm))
 pen=sk.Paint(Shader=fx.makeShader(),AntiAlias=True)
 p=shape((x,y-7.),(a,y+dy-yfar-.12),(a,y+dy+yfar+.12),(x,y+7.),())
 with v.at():
  if l.aim>.0:
   # Upper rail passes in front of the lower part of the beam.
   v.clipshape(shape((-35.,-.13),(-22.,-.971,19.,-.971,35.,-.13),(35.,18.22),(-35.,18.22),()),True)
  v.c.drawPath(p,pen)
def waterline(v,l,k):
 if k<=.01:return
 # Short wake licking the base. The white never runs through the return
 # of the red band, and is broken by the darker core at the waterline.
 t=l.t
 a=2.731*t
 x=-9.4*cos(a)
 v.oval(x+47.,193.1,236.,6.01,D,.362*k)
 for i,(dx,w)in enumerate(((-48.,43.),(22.,19.),(42.,34.),(119.,44.))):
  dr=t*.920+i*2.741
  v.oval(dx+4.*cos(dr),193.43+2.73*sin(dr),w+8.*cos(2.117*dr),1.78+.632*sin(a+i),L,k*(.49+.259*cos(dr*2.)))
def glitter(v,q,l):
 a=port.throughtrain.dawn(v.t)if v.t<10. else (port.throughtrain.ride(v.t)if not l.wide else .644)
 k=style.water
 h=l.onwater
 light=.0 if l.wide else h
 if a<.005:return
 waterline(v,l,a)
 with v.at(0.,195.):
  pool(v,3.,15.,44.,49.,D,.256*k*a)
  pool(v,.0,25.,39.,75.,0xff183c84,.152*k*a)
  if light>.002:pool(v,l.pivot[0]*.316,111.,36.,106.,0xffffea99,.193*light*a*k)
  for i in range(20):
   f=i/19.
   pulse=i*5.49771+q.u*(2.276+.791*sin(i*2.78))
   z=.51+.483*cos(pulse)
   c=.61+.39*sin(pulse*.581+5.372)
   wing=6.72+27.11*f
   px=sin(i*2.39991+1.2889)*wing+4.29*cos(pulse)
   py=6.72+130.78*f**1.321+1.94*sin(.91*pulse)
   w=(16.+27.*z)*(1.-.226*f)+8.16*c
   stroke=2.67+3.987*f+.382*sin(.964*pulse)
   if i<4:col=D
   elif i<9:col=C if i%3 else N
   elif i<12:col=R
   elif i<16:col=C if i%3 else N
   else:col=mix(N,C,.087)
   amp=a*(.46+.539*z)*(.641 if i<4 else (.49 if col!=R else .681))*(1.-.343*f)
   wavelet(v,px,py,w*.824,stroke,col,amp*k)
   if light>.002 and i>13:
    wavelet(v,px+3.64*l.spin,py+2.87,w*.778,.782*stroke+.413,0xffffedaf,a*light*(.369+.614*c)*k)
  if light>.047:
   xx=l.pivot[0]*.463+4.43*sin(q.u*3.96)
   wavelet(v,xx,100.43,11.+17.*h,4.839,WH,.734*a*light)
   v.oval(xx-1.17,100.61,28.98*h,1.91,WH,.824*a*light)
def ground(v,l):
 port.rock(v,l)
def ride(v,q):
 if not (3.914<v.t<7.84 or 42.812<v.t<50.):return port.prior(v,q)
 x,y=q.pier
 mode='harbour' if v.t<10. else ('shore' if x==0. and y==0. else 'window')
 l=Lantern(mode,v.t)
 with v.at(x,y-188.57,1.09):
  glitter(v,q,l)
  if not l.wide and l.aim<=0.:cone(v,l,True)
  ground(v,l)
  l.tower(v)
  if not l.wide and l.aim>0.:cone(v,l,True)
  port.core(v,l,True)
 for j in range(4):
  xx=x+46.+j*31.+8.77*sin(j+4.34*q.u)
  v.bar(xx,y+52.+5.692*sin(j*4.232+q.u),32.-3.*j,.0,C if j%2 else N,2.23,.413)
def configure(g=Cast()):
 global style
 style=g
 port.mood=port.Light(haze=g.weight,pupil=g.dusk*.379+.686)
 port.cone=cone
 port.coastline.rock=ride
def install():
 port.install()
 configure()
