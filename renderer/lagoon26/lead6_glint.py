"""One glint crosses the whale's outline and becomes the first star of the breath.
Install after oa_scene. The original reflections, spray and flight stay on their marks.
"""
START=166.638
END=167.251

def install():
 from paper import S,WH,P,C,event,mix
 import breathingsea,voyage
 import oa_crown
 from copy import copy
 if getattr(breathingsea,'_lead6_glint',False):return
 breathingsea._lead6_glint=True
 # Once the light leaves the surface, the stripe must not retain a
 # second, clipped star underneath it. Isolate those two strokes from
 # the base painting on a shallow view, preserving its canvas and glow.
 crown=oa_crown.crown
 def stripe(m):
  t=m.v.t
  if not 167.11<t<167.25:return crown(m)
  cut=S(t,167.11,167.142)*(1.-S(t,167.223,167.25))
  body=copy(m)
  body.v=copy(m.v)
  body.v.star=lambda x,y,r,c,a,*p:m.v.star(x,y,r,c,a*(1.-cut),*p)
  return crown(body)
 oa_crown.crown=stripe
 draw=breathingsea.breeze
 def glint(v,u,*args,**kw):
  result=draw(v,u,*args,**kw)
  t=v.t
  if START<t<END:
   # Rest on the projected stripe. Keep the reflected glint above the silhouette.
   m=voyage.swim_pose(None,u)
   q=S(t,166.485,167.274)
   x=-432.+285.*q
   X,Y=oa_crown.span(m,x,.211*(1.-S(t,166.933,167.27)))
   # Meet the same tangent, centre and direction as the emerging jet.
   hand=S(t,167.143,167.224)
   if hand>0.:
    px,py,_=m.crown(-147.)
    X+=(px-X)*hand
    Y+=(py-4.-Y)*hand
   launch=event(t,167.1825,.18)
   angle=23.-31.*q
   angle+=(-22.+47.*launch-angle)*S(t,167.189,167.222)
   up=S(t,START,166.828)
   power=up*(1.-S(t,167.246,END))
   r=max((16.6+3.0*up)*m.scale,27.*launch)
   ratio=1.246+.234*hand
   # A single star. Its amber rays warm the ivory back and clear to
   # pale gold in the sky. A white pin light keeps it from reading as ink.
   warm=1.-S(t,167.126,167.236)
   v.star(X,Y,r,P,power,angle,ratio)
   if warm:
    with v.at():
     v.clipshape(m.outline)
     v.star(X,Y,r,0xfffe8c3d,.966*power*warm,angle,ratio)
   v.star(X,Y,r*(.415+(12./27.-.415)*hand),mix(WH,C,hand),power,angle,ratio)
  return result
 breathingsea.breeze=glint
