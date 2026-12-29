"""Use the five lobes of the travelling pin as the edge of a soft wipe."""
from functools import lru_cache
from dataclasses import dataclass,replace
from math import radians,cos,sin
from paper import sk, S
import calico36 as cel
from indicate import xy
@dataclass(frozen=True)
class Lens:
 height:float=.158
 curve:float=.0
 angle:float=.0
 speed:float=1.
 offset:float=71.
 soft:float=155.
 shear:float=.134
 feather:float=1.142
 take:float=12.8
 give:float=10.5
 bias:float=.525
 warm:float=.0
 tail:float=1.
 start:float=7410.38
 end:float=7444.32
 def pull(self,**kw):return replace(self,**kw)
A=Lens()
book={'O':None,
 'A':A,
 'B':A.pull(height=.217,curve=.18,angle=-7.,offset=52.,soft=85.,shear=.031,feather=1.18,give=9.,take=14.36,bias=.771),
 'C':A.pull(height=.12,curve=.218,angle=6.,soft=221.,shear=.194,give=13.,take=10.44),
 'D':A.pull(height=.185,curve=-.12,angle=5.,offset=31.,soft=108.,shear=.11,give=11.,take=15.11,bias=.831,tail=.75),
 'E':A.pull(height=.234,curve=.058,angle=-6.,offset=168.,soft=218.,shear=.108,feather=1.37,give=12.,take=11.03,bias=.82),
 'F':A.pull(height=.025,curve=-.08,angle=6.,offset=151.,soft=210.,shear=.03,give=11.8,take=13.)}
book.update({
 'G':A.pull(height=.174,curve=.13,angle=5.,offset=201.,soft=124.,shear=.065,give=11.38,take=9.46,bias=.851,feather=1.31),
 'H':A.pull(height=.139,curve=-.118,angle=-1.,offset=209.,soft=226.,shear=.195,give=13.,take=9.46,bias=.86,feather=1.26),
 'I':A.pull(height=.174,curve=-.048,angle=3.,offset=293.,soft=107.,shear=.092,give=11.37,take=11.13,bias=.795,feather=1.44),
 'J':A.pull(height=.183,curve=.047,angle=4.,offset=271.,soft=199.,shear=.09,give=10.85,take=11.77,bias=.771,feather=1.42),
 'K':A.pull(height=.209,curve=.127,angle=-7.,offset=165.,soft=173.,shear=.164,give=14.,take=8.87,bias=.588,feather=1.55),
 'L':A.pull(height=.143,curve=.127,angle=14.,offset=236.,soft=232.,shear=.164,give=13.,take=10.37,bias=.7,feather=1.58)})
Z=A.pull(height=.156,curve=-.038,angle=1.,offset=195.,soft=276.,shear=.171,give=14.6,take=11.7,bias=.74,feather=1.34,speed=.848,start=7409.7,end=7443.68)
book.update({
 'a':Z,
 'b':Z.pull(height=.117,soft=345.,give=15.74,shear=.149,speed=.883,start=7409.18),
 'c':Z.pull(height=.099,soft=295.,give=14.74,angle=-7.,offset=153.,speed=.814,start=7409.08,curve=.111,bias=.69),
 'd':Z.pull(height=.132,soft=276.,give=14.73,angle=4.,offset=186.,speed=.779,start=7408.97,bias=.91),
 'e':Z.pull(height=.142,soft=295.,give=16.,angle=9.,offset=172.,speed=.772,start=7408.84,bias=.675,curve=.158),
 'f':Z.pull(height=.117,soft=321.,give=15.19,angle=9.,offset=182.,speed=.811,start=7409.13,bias=.767,curve=.041)})
C=book['c']
book.update({
 'g':C.pull(height=.117,curve=.062,angle=3.,speed=.836,start=7409.43,soft=321.,give=15.2),
 'h':C.pull(height=.14,curve=.152,angle=-5.,speed=.794,start=7409.03,offset=193.,soft=276.,give=14.05),
 'i':C.pull(height=.15,curve=.192,angle=8.,speed=.791,start=7409.19,offset=142.,soft=268.,give=14.62),
 'j':C.pull(height=.158,curve=.074,angle=6.,speed=.83,start=7408.91,offset=187.,soft=273.,give=15.52),
 'k':C.pull(height=.124,curve=.084,angle=1.,speed=.826,start=7409.25,offset=191.,soft=287.,give=15.15,bias=.824),
 'l':C.pull(height=.098,curve=.061,angle=-2.,speed=.842,start=7409.18,offset=135.,soft=318.,give=15.7,shear=.108)})
book.update({
 'm':C.pull(height=.147,curve=.108,angle=-1.5,speed=.811,start=7409.23,offset=182.,soft=291.,give=15.38,bias=.718),
 'n':C.pull(height=.178,curve=.131,angle=12.,speed=.808,start=7409.34,offset=205.,soft=286.,give=14.78,bias=.714),
 'o':C.pull(height=.148,curve=.153,angle=8.,speed=.761,start=7408.91,offset=187.,soft=278.,give=14.88,bias=.83),
 'p':C.pull(height=.105,curve=.067,angle=2.6,speed=.808,start=7409.2,offset=189.,soft=315.,give=15.24,shear=.11,bias=.742)})
pick='G'
base=cel.chosen
def select(tag):
 global pick
 pick=tag
 z=book[pick]
 if z is None:
  cel.chosen=base;return
 cel.chosen=base.tweak(soft=z.soft,offset=z.offset,feather=z.feather,hang=z.bias,warp=z.shear,
  old=z.take,new=z.give,distance=.048,start=z.start,end=z.end,after=(base.after-base.before)*z.speed+base.before)
@lru_cache(1)
def kernel():
 return sk.RuntimeEffect.MakeForShader("""
 uniform float2 origin;
 uniform float2 axis;
 uniform float2 petal;
 uniform float4 shape;
 uniform float3 atlas;
 half4 main(float2 xy){
    float2 p=xy-origin;
    p-=axis*dot(p,axis)*shape.x;
    float reach=max(length(p),0.01);
    float2 e=p/reach;
    float twist=clamp(reach*0.0016,0.,1.)*shape.z;
    float x=dot(e,petal)+twist*(petal.y*e.x-petal.x*e.y);
    x=clamp(x*inversesqrt(1.+twist*twist),-1.,1.);
    float y=x*(5.+x*x*(16.*x*x-20.));
    float lobe=shape.y*(.82*y+.18*(1.0-2.*y*y));
    float d=reach/(1.+lobe);
    float a=1.-smoothstep(atlas.x,atlas.y,d);
    return half4(a,a,a,a);
 }""")
def flower(v,t,d,old):
 tag=book[pick]
 f=60.*t
 if tag is None or f<7410.57 or f>7443.6:return original(v,t,d,old)
 origin,R,axis=cel.gate(t,d)
 # Blend the far end back into the original full gate well before the cut.
 if f>7432.:
  R+=(base.after-d.after)*S(f,7432.,7441.03)
 theta=cel.p.rise(t)[2]-93.8+tag.angle
 tilt=radians(theta)
 radius=R+(.5 if old else -.5)*d.offset
 width=d.soft*(d.feather if old else 1.)
 k=S(f,7410.75,7416.1)*S(f,7441.2,7427.37)
 # The first petal is registered to the lobe facing the light. The five
 # arcs open out and flatten once they reach the lower edge of her hair.
 mat=sk.RuntimeEffectBuilder(kernel())
 mat.setUniform('origin',xy(origin))
 mat.setUniform('petal',(cos(tilt),sin(tilt)))
 mat.setUniform('axis',xy(axis))
 mat.setUniform('shape',(d.warp/(1.+d.warp),k*tag.height,tag.curve,0.))
 mat.setUniform('atlas',(radius-.5*width,radius+.5*width,0.))
 cut=sk.Paint(BlendMode=sk.BlendMode.kDstOut if old else sk.BlendMode.kDstIn)
 cut.setShader(mat.makeShader())
 v.c.drawPaint(cut)
def install():
 global original
 if getattr(cel,'_corolla206',False):return
 original=cel.radial
 cel._corolla206=True;cel.radial=flower;select(pick)
