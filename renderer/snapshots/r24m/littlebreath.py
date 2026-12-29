"""The inhale at the end of the sung line is followed by a short breath.
A filament is released in three packets. Each keeps its launch point in
camera space and coasts independently until it falls behind the back."""
from paper import *
from kitecalf import puppy
from indicate import xy
from skyport import window
def foam(v,t,w):
 if t<=39.74 or t>42.983:return
 h=w.scale
 cx,cy=w.xy
 with v.at():
  a,d,r=window(t)
  v.disc(a,d,r-48.)
  for j in range(14):
   s=39.807+.21*j+.069*sin(j*3.08)
   u=t-s
   if not 0<u<1.34:continue
   breath=S(u,0.,.285)*(1.-S(u,.865,1.34))*(1.-S(t,42.605,42.983))
   if breath<.003:continue
   x=cx+h*(324.+279*u+(47.+22*u)*sin(7.87*j+1.8*u))
   y=cy+h*(207.+31.*cos(13.68*j)-117*u-37.*(j%3))
   radius=h*(13.+(j%3)*5.6+3.*u)
   if j%3==2:v.dot(x,y,radius*.54*breath,C)
   else:
    v.dot(x,y,radius*breath,L,.94*breath,h*4.35)
    v.dot(x-radius*.52*breath,y-radius*.73*breath,4.7*h*breath,C)
G=2770.
@lru_cache(16)
def startpose(t):
 w=puppy(None,t)
 x,y,r=w.crown(-247.)
 return x-w.xy[0],y
def throw(t,start,w,dx,dy):
 x,y=startpose(round(start,5))
 dt=t-start
 sway=S(t,42.165,42.962)-S(start,42.165,42.962)
 return complex(w.xy[0]+x + dt*dx,y + dt*(dy+.5*G*dt)-229.*sway)
def twigs(t,w):
 pieces=(
 (-218.,-874.,.033,.193),
 (-17.,-957.,.0,.226),
 (358.,-829.,.079,.185))
 for vx,vy,start,span in pieces:
  start+=41.81
  if not start<t<start+1.16:continue
  trail=[]
  vx*=1.11
  vy*=.971
  for i,f in enumerate([0.,.361,.844]):
   k=1.-.88*f**1.24
   when=start+f*span
   if t<when:continue
   age=t-when
   speed=vy*(1.-.13*f)
   x=(vx+(.0,16.,-5.)[i])*k
   p=throw(t,when,w,x,speed)
   radius=[10.3,5.8,6.8][i]
   trail.append((p,radius,age))
  yield trail
def stream(v,t,w):
 for trail in twigs(t,w):
  for i,(p,r,d) in enumerate(trail):
   if d>.331:
    # Rejoined drops stay in the wake as the bow passes their old x.
    h=np.interp(p.real,w.upper[:,0],w.upper[:,1],left=-1000.,right=-1000.)
    if p.imag>h+r+4:continue
   if p.imag>=503.:continue
   y=w.crown(-247.)
   if i+1<len(trail):
    q=trail[i+1][0]
    k=1.-S(d,.278-.044*i,.376-.031*i)
   else:
    q=complex(y[0],y[1]+5.)
    k=1.-S(d,.080,.184)
   dr=q-p
   q=p+dr*k
   h=3.7+3.4*k
   z=complex(p.real+.72*dr.real*k,p.imag+.30*dr.imag*k)
   if k>.003:
    v.curve([xy(p),(*xy(z),*xy(q))],C,h*k**.52)
    v.dot(*xy(q),h*.5*k**.52,C)
   r*=S(d,.007,.092)
   if r>.05:
    v.dot(*xy(p),r,C)
