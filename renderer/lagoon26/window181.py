"""Carry the little flower with the paper while a window glances off the coating."""
from pathlib import Path
import json,hashlib
from paper import sk,pm,N,R,U,C,L,D,WH,mix,S,sat,np,lru_cache,xywh,sampler
from brises import wash
import yearbook
home=Path(__file__).absolute().parent
versions=[None,('A',.238,.66,.3),('B',.185,.82,.84),('C',.171,.71,.67),('D',.22,.9,1.),('E',.13,.6,.64)]
choice=2
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(5)
def data(letter):
 if letter!='B':raise ValueError('Only the published window reflection is included.')
 base=home/'blender'/'LongPane181'
 if letter=='B':assert sha(base.with_suffix('.json'))=='c8264e0d8bdb5e99cf5378e0782152cc132edebbe025ab9e385ed8393ff4b449'
 report=json.loads(base.with_suffix('.json').read_text('utf-8'))
 table=base.with_suffix('.npz')
 assert sha(table) == report['table']
 assert report['samples']==4 and report['frames']==[11830,12090] and report['camera']<1.e-6
 with np.load(table) as z:a=z['arc'].astype('f8')
 assert a.shape==(1041,25) and np.isfinite(a).all()
 return a
def light(t,k):
 a=data(k)
 ff=min(len(a)-1.0001,max(.0,(t*60.-11830.)*4.))
 j=int(ff);u=ff-j
 return a[j]+(a[j+1]-a[j])*u
def project(v,z,s):
 a,b,c,d,e,f,g,h,i=z
 v.c.concat(sk.Matrix.MakeAll(a,b,c*s,d,e,f*s,g/s,h/s,i))
def shade(v,s,ax,ay,bx,by,stops):
 return sk.GradientShader.MakeLinear([(s*ax,s*ay),(s*bx,s*by)],
       [int(col&0xffffff)|(min(255,round(255.*alpha))<<24) for _,col,alpha in stops],
       [t for t,_,_ in stops])
def gleam(v,s,direction,shine):
 # Local-space clipped window with narrow sash. Never touch the margin, stamp
 # or the illustration outside the paper. The material has a much rougher
 # return next to the long edge, where the protective layer rolls over.
 x,y,u,b,c,j=direction
 if j<-(abs(x)*.9965+abs(y)*1.065)-.026:return
 x=.5*(x+b);y=.5*(y+c)
 lo=u-.021;hi=j+.021
 blue=0xffdff1ff
 pale=0xfffffff4
 glint=shade(v,s,x*lo,y*lo,x*hi,y*hi,
    [(.0,pale,.0),(.071,pale,.54*shine),(.114,pale,.6*shine),(.193,pale,.0),
     (.275,blue,.0),(.378,pale,.81*shine),(.878,blue,.69*shine),(.944,blue,shine),(1.,blue,.0)])
 v.c.drawRect(xywh(0.,-.068*s,1.984*s,1.984*s),sk.Paint(Shader=glint,AntiAlias=True))
def edge_color(v,s,finish):
 # Illuminate a thin edge of the dry mount from the top left.
 mount=shade(v,s,-1.,-.72,1.,1.14,
    [(0.,WH,.87*finish),(.55,C,.0),(.96,L,.316*finish),(1.,L,.49*finish)])
 q=xywh(.0,.0,2.142*s,2.282*s)
 v.c.drawRoundRect(q,3.,3.,sk.Paint(Shader=mount,AntiAlias=True))
def trim(v,s,z,edge):
 # Project the desk shadow separately; the moving edge of the sheet
 # softens its cast as it lifts.
 with v.at():
  project(v,z[9:18],s)
  p=sk.Paint(pm(N,.094+.077*edge))
  p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,.0152*s,True))
  v.c.drawRoundRect(xywh(.0,.0,2.142*s,2.282*s),3.,3.,p)
 with v.at():
  project(v,z[:9],s)
  v.sq(.0084*s*edge,.0172*s*edge,2.142*s,2.282*s,mix(C,N,.58),4.,edge,4.14)
def varnish(v,t,k):
 alpha=S(t,197.226,197.567)*(1.-S(t,201.136,201.429))
 if alpha<=.0:return
 x,y,s,r=yearbook.layout(t)
 i=min(248,max(0,round((t-197.25)*60.)))
 window,shine,finish,edge=k
 z=light(t,window)
 with wash(v,alpha):
  with v.at(x,y,1.,r):
   trim(v,s,z,edge)
   project(v,z[:9],s)
   v.sq(.0,.0,2.142*s,2.282*s,C,3.)
   edge_color(v,s,finish)
   v.c.drawImageRect(yearbook.frame(i),xywh(.0,-.068*s,1.993*s,1.993*s),sampler('best'))
   v.sq(.0,-.068*s,1.994*s,1.993*s,N,.0,.841,1.68)
   gleam(v,s,z[18:24],shine)
   # Felt liner pressed down into the mount. Light comes from above left.
   v.line(-.99*s,-1.057*s,.99*s,-1.057*s,D,1.84,.532*finish)
   v.line(-.99*s,-1.057*s,-.99*s,.918*s,D,1.84,.532*finish)
   v.line(-.992*s,.936*s,.998*s,.936*s,WH,2.75,.962*finish)
   v.line(1.003*s,-1.065*s,1.003*s,.93*s,WH,2.75,.962*finish)
   v.sq(.0,.0,2.142*s,2.282*s,N,3.,1.,5.1)
   v.line(-.905*s,1.037*s,.559*s,1.037*s,N,2.53)
   v.flower(.809*s,s*1.034,15.,R,C,-11.)
def install():
 if getattr(yearbook,'_veranda181',False):return
 yearbook._veranda181=True
 old=yearbook.printcard
 def act(v,t):
  if not choice:return old(v,t)
  return varnish(v,t,versions[choice])
 yearbook.printcard=act
