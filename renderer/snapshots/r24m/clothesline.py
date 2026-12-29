"""Projection of four wind-driven cloths. Keep the printed words readable."""
from paper import *
@lru_cache(maxsize=4)
def load(path):
 with np.load(path,allow_pickle=False) as f:
  return f['points'].astype(float),f['t'][0]
def coords(time,path=HERE/'art'/'line.npz'):
 frames,start=load(path)
 frame=min(len(frames)-1,max(0.,(time-start)*60))
 lo=int(frame);hi=min(len(frames)-1,lo+1)
 f=frame-lo
 a=frames[lo]*(1-f)+frames[hi]*f
 c=np.array([960.,540.])
 return (a[...,:2]-c)*2070/(2070+a[...,2,None])+c,a
def contour(nodes,closed=False):
 # Interpolating cubic through measured points, clamped tangent at each corner.
 p=sk.Path();p.moveTo(*nodes[0])
 for line in nodes[1:]:
  slope=np.empty_like(line)
  slope[0]=(line[1]-line[0])/3
  slope[-1]=(line[-1]-line[-2])/3
  slope[1:-1]=(line[2:]-line[:-2])/6
  a=line[:-1]+slope[:-1];b=line[1:]-slope[1:]
  for p1,p2,p3 in zip(a,b,line[1:]):p.cubicTo(*p1,*p2,*p3)
 if closed:p.close()
 return p
def strip(v,i,node,xyz,letter,k,trim=1,tag=False):
 # Woven edge. The short hem line stays the same material distance from the edge.
 top=node[0]
 boundary=contour([node[0,0],top,node[:,-1],node[-1,::-1],node[::-1,0]],True)
 v.path(boundary,C)
 if trim:
  a=node[-2]*.904+node[-1]*.096
  v.path(contour([a[0],a]),L,4.23,.79)
 if trim>=2:
  h=node[-2]*.66+node[-1]*.34
  v.path(contour([h[0],h]),J,1.4,.43)
  with v.at():
   v.clipshape(boundary)
   # Off-axis edge has narrow folds. No shadow moves across a lyric.
   for ix,direction in [(1,1),(11,-1)]:
    amount=sat(abs(xyz[5,ix,2]-xyz[5,6,2])/73)
    a=node[:9,ix];b=node[8::-1,ix+direction]
    b=a[::-1]+(b-a[::-1])*np.linspace(0,.44,len(a))[:,None]
    v.poly([*a,*b],0xffdbbd8d,0,amount*.22,True)
 if tag:
  v.flower(*node[-3,-3],13.8,R,C,i*34)
 # A letter is printed onto the active material frame. Mild shear reads as
 # fabric without narrowing the counters of the two dense Chinese characters.
 x,y=.62*node[8,6]+.38*node[9,6]
 dx=(node[8,10]-node[8,2])/224
 dy=(node[12,6]-node[4,6])/233.5
 a=atan2(dx[1],dx[0]);b=atan2(-dy[0],dy[1])
 h=.74*a+.26*b
 sx=.69+.31*max(.78,min(1.1,hypot(*dx)))
 sy=.73+.27*max(.78,min(1.1,hypot(*dy)))
 with v.at(x,y,sx,degrees(h),sy):
  v.c.skew(.29*(a-b),0)
  v.char(letter,0,0,162*k,N if i<2 else R,'m900',k)
def clips(v,top):
 for j in (2,10):
  x,y=top[j]
  dx,dy=top[j+1]-top[j-1]
  with v.at(x,y,1,degrees(atan2(dy,dx))):
   v.sq(0,0,19,69,R,4)
def hang(v,u,trim=1,path=HERE/'art'/'line.npz'):
 nodes,xyz=coords(u,path)
 for i,(letter,a) in enumerate(zip(*Q['sheet'])):
  k=arrive(v.t,a-(.21 if i<3 else .251),.36)
  strip(v,i,nodes[i],xyz[i],letter,k,trim)
 v.curve([(-100,120),(861,507,2048,78)],N,5.3)
 for i in range(4):clips(v,nodes[i,0])
