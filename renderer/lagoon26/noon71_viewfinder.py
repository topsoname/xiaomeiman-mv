"""Finish the reflection on the same face as the incoming viewfinder.
Install after brightsalt39, using the GoldRim06 plate and its exposure.
The release of the squeeze and the timing of the wink stay on the base cel.
"""
import numpy as np
import viewline as face
import irisfield28 as field

S=face.S
LIVE=face.live
LENS=field.Lens()
U=872./94.
FOLD=(np.array([(650.,456.),(672.,433.),(714.,418.),(743.,445.)])-[697.,444.])*U

# Coordinates registered to the posed portrait (not the unposed frame PNG).
BROW=((652.7,393.32),(669.,368.79,699.,359.64,734.,364.98),
      (704.,369.15,666.,380.62,652.7,395.43),
      (652.06,396.13,651.8,394.7,652.7,393.32),())

class Portrait:
    """Carry the existing powder39 brush onto the brow and cheek beneath it."""
    def __init__(self,v,t,d):
        self.v=v
        self.n=t*60.
        self.w=face.flow(d,t)[2]
        z=face.case(t)[2]
        self.scale=U*field.lens(t,d,z,self.w,LENS)*z/self.w
        self.rouge=0
    def __getattr__(self,k):
        return getattr(self.v,k)
    def curve(self,path,ink,sw=0.,a=1.):
        if ink==face.N and len(path)==5:
            # Screen-space arc. The tail starts to lift before the lids.
            tx=S(self.n,3102.1,3109.82)
            ty=S(self.n,3100.42,3110.66)
            def bind(start,end):
                line=[]
                for x,y,b,h in zip(start[::2],start[1::2],end[::2],end[1::2]):
                    tip=max(0.,min(1.,(b-652.)/82.))
                    lift=(4.+7.5*tip)*4.*ty*(1.-ty)
                    line.extend([x+(self.scale*(b-697.)-x)*tx,
                                 y+(self.scale*(h-444.)-y)*ty-lift/self.w])
                return tuple(line)
            path=[bind(p,q) for p,q in zip(path,BROW)]
            a*=1.-S(self.n,3108.86,3114.6)
        return self.v.curve(path,ink,sw,a)
    def poly(self,pts,c,sw=0.,a=1.,close=False):
        if c==face.R and len(pts)==52:
            i=self.rouge
            self.rouge+=1
            k=S(self.n,3108.6,3115.1)
            if k>0.:
                x=704.14+i*13.24-697.
                A=(x,32.32+.15*i)
                E=(x-13.51,50.87+.16*i)
                t=np.linspace(0.,1.,26)
                mid=(1.-t[:,None])*A+t[:,None]*E
                half=1.2+.46*np.sin(t*np.pi)**.27
                r=half[:,None]*(np.array([18.5,12.2])/22.17)
                r[[0,-1]]*=.35
                q=np.vstack((mid+r,(mid-r)[::-1]))*self.scale
                pts=(1.-k)*pts+k*q
                a+=(1.-a)*k
        return self.v.poly(pts,c,sw,a,close)

class Rim:
    """Weight the inside of the lash. Its outside and all four tips stay together."""
    def __init__(self,v,n):
        self.v=v
        self.fold=S(n,3112.7,3117.65)*(1.-S(n,3118.2,3123.3))
        self.gain=.41*S(n,3109.,3116.7)*(1.-S(n,3118.,3123.))
    def __getattr__(self,k):
        return getattr(self.v,k)
    def poly(self,pts,c,sw=0.,a=1.,close=False):
        if self.gain>0. and c==face.N and len(pts)==262:
            outer=np.array(pts[:131])
            inner=np.array(pts[131:][::-1])
            delta=inner-outer
            w=np.linalg.norm(delta,axis=1)
            t=np.linspace(0.,1.,131)
            goal=U*(13.4*np.sin(t*np.pi*.815)**1.28+1.32*t*t)*np.clip((1.-t)/.177,0.,1.)**.58
            extra=self.gain*np.clip((goal-w)/np.maximum(w,.005),0.,1.67)
            inner+=delta*extra[:,None]
            pts=np.concatenate([outer,inner[::-1]])
        elif self.fold>0. and c==face.N and len(pts)==170:
            # The short skin fold gathers toward the centre on the blink.
            # Follow its existing arc. Keep both tapered ends inside the bangs.
            g=self.fold
            p=np.asarray(pts[:85])
            q=np.asarray(pts[85:][::-1])
            t=np.linspace(0.,1.,85)
            u=.331*g+(1.-.593*g)*t
            mid=np.stack([np.interp(u,t,x) for x in (.5*(p+q)).T],axis=1)
            tangent=np.gradient(mid,axis=0)
            normal=tangent[:,::-1]*[-1.,1.]
            normal/=np.maximum(1.e-9,np.linalg.norm(normal,axis=1,keepdims=True))
            old=.5*(p-q)
            radius=np.linalg.norm(old,axis=1,keepdims=True)
            side=1. if old[:,1].sum()>=0. else -1.
            half=(1.-g)*old+g*.83*radius*side*normal
            pts=np.vstack((mid+half,(mid-half)[::-1]))
        return self.v.poly(pts,c,sw,a,close)

class Shine:
    """Use the three reflected lights after the water has given way to ink."""
    def __init__(self,v,n):
        self.v=v
        self.mix=.45*S(n,3112.1,3117.6)
        self.ink=False
    def __getattr__(self,k):
        return getattr(self.v,k)
    def dot(self,x,y,r,c,a=1.,sw=0.):
        if r==212.9 and c==face.N:self.ink=True
        if self.ink and c==face.C:
            q=self.mix
            if x<0. and r>=48.:
                x+=q*24.
                y-=q*6.5
                r*=1.+q*.208
            elif x>0. and y<0.:
                x+=q*6.
                y+=q*11.
                r*=1.+q*.232
        return self.v.dot(x,y,r,c,a,sw)
    def oval(self,x,y,w,h,c,a=1.,sw=0.):
        if self.ink and c==face.C:
            q=self.mix
            x+=q*30.
            y-=q*28.
            w*=1.+q*.245
            h*=1.+q*.112
        return self.v.oval(x,y,w,h,c,a,sw)

def draw(v,t,d):
    # Keep viewline's original glance, reflected water and closing arc.
    n=t*60.
    u=t-face.EYE+.0145*S(t,51.85,51.991)*(1.-S(t,52.02,52.159))
    c,p,a,j,w,g=LIVE.glance(u)
    hi,lo=LIVE.edge(u,c,p,a,w)
    m=S(t,d.curve,d.seat)
    k=S(m,.044,.9)
    r=S(n,3108.5,3116.2)
    ph=S(n,3109.45,3117.15)
    pupil=S(n,3108.75,3116.94)
    shift=S(n,3109.3,3117.9)
    hi.k+=np.array([(0.,-3.8),(-2.5,-19.4),(2.45,-27.1),(0.,-4.2)])*U*r
    lo.k[1:3]+=np.array([(-1.7,-11.3),(-1.,-14.9)])*U*ph
    lo.k[[0,-1]]=hi.k[[0,-1]]
    # Begin the close just before the far curl is revealed by the aperture.
    tuck=S(n,3112.3,3118.15)*(1.-S(n,3118.18,3122.63))
    hi.k[1:3,1]+=6.25*U*tuck
    for section in (hi,lo):section.k=face.lerp(section.k,FOLD,k)
    if c<.99999:
        with v.at():
            v.clipshape(face.shape(tuple(hi.k[0]),hi.letter(),lo.letter(False),()))
            v.all(0xfffffcf4)
            y=LIVE.height(u)-23.-4.*face.event(u,1.3,.74)
            if pupil>0.:
                with v.at(g-52.*shift,y-114.*shift,1.+.348*pupil,0.,1.+.371*pupil):
                    v.c.translate(-g,-y)
                    face.reflections(Shine(v,n),t,g,y,c,d)
            else:
                face.reflections(v,t,g,y,c,d)
    LIVE.under(v,lo,c,1.)
    face.chord(Rim(v,n),m,hi,c)
    if n<3118.93:
        with face.density(v,1.-S(n,3117.49,3118.93)):
            LIVE.expression(Portrait(v,t,d),u,c,p,w,j)

def install():
    previous=face.makesmile
    if getattr(previous,'_noon71',False):return
    def act(v,t,d):
        if not 3100.4<60.*t<3126.:return previous(v,t,d)
        alpha=1.-LENS.opacity*field.old.e(t,51.788,51.89,52.064)
        if alpha>.999:return draw(v,t,d)
        with face.density(v,alpha):draw(v,t,d)
    act._noon71=True
    act._noon71_final=True
    face.makesmile=act
