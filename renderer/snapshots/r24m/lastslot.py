"""The two table prints enter behind her. The exposure framing her
has not been taken yet. Keep the same piece of paper for the answer."""
from paper import *
from prints import sheet3d
from graphics import corners,glints
from silver import perspective
from brises import wash
from imprint import angle,ROOT

def groups(v):
 t=v.t;u=t-ROOT
 spin=S(t,95.391,96.674)
 a=angle(u)*spin
 with v.at(959.,536.,.94,a):
  for i,j in ((-1,1),(1,3)):
   # The horizon and the train stay on different sides of the gap.
   k=S(t,95.298+.079*i,96.629+.059*i)
   pre=S(t,94.68,95.851)
   x=i*lerp((1168.-90.*pre) if i<0 else (938.-72.*pre),689.,k)
   y=lerp((345.-102.*pre) if i<0 else (-251.+67.*pre),42.,k)
   size=lerp(.348+.129*pre,.91,k)
   roll=lerp(i*(17.-8.*pre),i*11.,k)
   yaw=lerp(i*(22.-38.*pre),i*(-15.),k)
   tilt=-11.*(1.-k)
   params=x,y,size,roll,yaw,tilt
   sheet3d(v,j,*params)
   ps,_,_=perspective(*params,t)
   v.poly(ps,N,.0,.128*k,True)
def under(v,t):
 k=S(t,95.18,96.656)
 shade=mix(C,L,k/.29) if k<.29 else (mix(L,U,(k-.29)/.357) if k<.647 else mix(U,N,(k-.647)/.353))
 v.all(shade)
 if t<95.627:
  with wash(v,1.-S(t,95.044,95.627)):
   glints(v,960,489,1810,808,18,R,98,1.46)
def carrier(t):
 # A single emulsion edge and paper lip move together. No mark is
 # visible underneath the sleeve.
 b=S(t,95.347,96.343)
 down=(593./.94-367.)*(1.-b)
 up=268.*(1.-S(t,95.216,96.252))
 half=373.+490.*(1.-S(t,95.352,96.296))
 return half,down,up
def easel(v,t,u):
 w,down,up=carrier(t)
 ink=S(t,95.314,96.167)
 sx=2.*w+84.
 sy=914.+down+up
 y=(down-up)*.5
 v.sq(11.,15.+y,sx,sy,D,3,.22*ink)
 v.sq(0.,y,sx,sy,C,3)
 v.sq(0.,y,sx,sy,N,3,.93*ink,3)
 with v.at(0.,down):
  m=S(t,95.772,96.228)
  v.latin('07',45.-w,396,37,N,'mono',.12,m)
  v.line(131.-w,395,w-118.,395,N,3,m)
  v.flower(w-47.,395,32*m,R,C,32*u)
def position(t):
 p=res(t,94.785,96.72)
 return 749+72*ease(p),1129.,1081.+56*p,-2.*ease(p)
def portrait(t):
 # End as a three-quarter portrait. Project the hair AND print inside
 # the square as the lower lip of the sheet comes into frame.
 p=S(t,95.186,96.303)
 x,y,h,tilt=position(t)
 _,down,_=carrier(t)
 blend=.84*S(t,95.287,96.281)+.16*p
 px=lerp((x-959.)/.94,-15.,p)
 py=367.+down-26*p
 return px,py,lerp(h/.94,607.,blend),lerp(tilt,.0,p)
def shot(v,t,spin):
 w,down,up=carrier(t)
 z=S(t,95.277,96.256)
 with v.at(959.,536.,.94,spin):
  v.clip(-w,-416.-up,2.*w,746.+down+up)
  d=lerp(2.*(481.+42.*res(t,94.785,96.72))/.94,746.,z)
  v.all(P,S(t,95.301,96.262))
  v.sq(-101.06383*(1.-z),lerp(36.1702,-43.,z),d,d,P,d*.5*(1.-z))
  x,y,h,a=portrait(t)
  v.art('print',x,y,h,.5,1,a)
  if t<=96.293:return
  # A band of light crosses only the emulsion.
  x=lerp(-965.,1021.,S(t,96.293,96.698))
  v.all(C,.704*S(t,96.334,96.501))
  with v.at(0.,-43.,1.,17.):
   a=sk.Paint(AntiAlias=True)
   a.setShader(sk.GradientShader.MakeLinear([(x-462.,0.),(x+325.,0.)],[L,L,C,op(C,0.)],[.0,.189,.54,1.]))
   v.c.drawPaint(a)
  v.all(L,S(t,96.557,96.706))
def moment(v):
 t=v.t;u=t-ROOT
 if t>=96.706:
  from imprint import layout
  return layout(v,u,(0.,0.,1.,0.))
 spin=angle(u)*S(t,95.391,96.674)
 under(v,t)
 groups(v)
 if t>95.18:
  with v.at(959.,536.,.94,spin):
   with wash(v,S(t,95.18,95.49)):easel(v,t,u)
 shot(v,t,spin)
 marks=S(t,96.339,96.637)
 if marks:
  with v.at(959.,536.,.94,spin):
   corners(v,0,-43,602,602,N,66,6,marks,marks)
