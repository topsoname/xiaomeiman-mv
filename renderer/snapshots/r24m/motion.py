"""Local character animation for 小美满.

All control points are in the supplied cel's own coordinates. A small spring
lattice is bound to the tips of the fabric and hair. The displacement is solved
analytically, so parallel renders, reverse previews and arbitrary seeks agree.
Faces are inked on the premultiplied cel *before* the scene's tint and opacity.
"""
from functools import lru_cache
from math import cos, sin, tau
import cv2
import numpy as np
import skia as sk

from motion_eyes import animate_face
from acting_curves import MOUTH
from acting_ink import LAUGH,SMALL
from acting_body import rig as perform

# There is already a pool of render workers. Extra OpenCV threads compete with it.
cv2.setNumThreads(1)
F = np.float32
BEAT = 77 / 60
_SIZES = {
    **dict.fromkeys(('iris','finder','frame','floss','hug','tear','jump',
                     'crown','clip','peace','still'), (1254,1254)),
    **dict.fromkeys(('lean','wind','snooze','touch','print','swim','mooncat'),
                    (1536,1024)),
    **dict.fromkeys(('sail','together'), (1024,1536)),
    'lunar': (1364,1153),
    'aeronaut': (1128,1394),
}


def _ease(a,b,v):
    u = np.clip((v-a)/(b-a),0,1)
    return u*u*(3-2*u)


class _Field:
    """An attached local lattice, storing its sine and cosine normal modes."""
    def __init__(self, bounds, size, step, headroom=0):
        x,y,r,b = bounds
        if not y: y=-headroom
        w,h = r-x,b-y
        self.rect = x,y,w,h
        self.sl = np.s_[y+headroom:b+headroom,x:r]
        self.dims = w,h
        nx,ny = max(4,round(w/step)),max(4,round(h/step))
        xx = (np.arange(nx,dtype=F)+.5)*w/nx+x-.5
        yy = (np.arange(ny,dtype=F)+.5)*h/ny+y-.5
        self.x,self.y = X,Y = np.meshgrid(xx,yy)
        self.low = np.empty((ny,nx,2), F)
        # C1 falloff away from the attachment. Two extra grid cells at rest
        # ensure the bicubic map is exactly identity at every interior join.
        gap = 1.65*step
        width,height = size
        self.edge = np.ones_like(X)
        for d, free in ((X-x,x<=0),(Y-y,y<=0),(r-1-X,r>=width),(b-1-Y,b>=height)):
            if not free: self.edge *= _ease(gap,gap+step*3.5,d)
        # A cut-off sleeve or scarf can slide along its frame edge, never
        # expose the empty area outside the bitmap.
        self.edge_x = self.edge*_ease(0,step*5,np.minimum(X,width-X))
        self.edge_y = self.edge*_ease(0,step*5,np.minimum(Y+headroom,height-Y))
        self.freq = []
        self.maps = []
        self.keyed = []

    def wave(self,hz,phase,dx,dy):
        # Backward sampling. Scale the two axes separately at the frame edge.
        v = -np.stack((self.edge_x*dx,self.edge_y*dy),axis=2)
        if np.ndim(phase): phase=phase[...,None]
        self.freq.append(hz*tau)
        self.maps.extend((v*np.cos(phase),v*np.sin(phase)))

    def pose(self,track,dx,dy):
        # A scalar pose channel is baked once onto the lattice. Adjacent
        # layers can add a pivot, a cheek lift and a gust without resampling.
        self.keyed.append(track)
        self.maps.append(-np.stack((self.edge_x*dx,self.edge_y*dy),axis=2))

    def bake(self):
        self.maps = np.array(self.maps,dtype=F).reshape(len(self.maps),-1)
        self.coef = np.empty(len(self.maps),F)
        x,y,w,h = self.rect
        self.base = np.empty((h,w,2),F)
        self.base[:,:,0] = np.arange(x,x+w,dtype=F)[None,:]
        self.base[:,:,1] = np.arange(y,y+h,dtype=F)[:,None]
        del self.edge,self.edge_x,self.edge_y,self.x,self.y

    def evaluate(self,t,work):
        for i,f in enumerate(self.freq):
            self.coef[2*i] = sin(f*t)
            self.coef[2*i+1] = cos(f*t)
        k=2*len(self.freq)
        for i,track in enumerate(self.keyed):
            self.coef[k+i]=track(t)
        np.einsum('a,ab->b',self.coef,self.maps,out=self.low.ravel(),optimize=False)
        w,h = self.dims
        high = work[:w*h].reshape(h,w,2)
        cv2.resize(self.low,(w,h),dst=high,interpolation=cv2.INTER_CUBIC)
        high += self.base
        return high


class _Rig:
    def __init__(self,name,bind=None):
        self.name = name
        self.size = _SIZES[name]
        # Only eight pixels above this cat's ear on the original cel. Give
        # the acting track empty space above the paint. All attachment
        # points retain their unpadded coordinates and move as one.
        self.pad = 56 if name=='crown' else 0
        self.fields = []
        if bind is None:
            _bind(self,name)
            perform(self,name)
        else:
            bind(self)
        for f in self.fields: f.bake()
        n = sum(f.dims[0]*f.dims[1] for f in self.fields)
        self.work = np.empty((n,2),F)
        offset = 0
        for i,f in enumerate(self.fields):
            x,y,w,h = f.rect
            f.buf = self.work[offset:offset+w*h]
            offset += w*h
            f.joins = []
            for g in self.fields[:i]:
                u,v,ww,hh = g.rect
                x0,y0 = max(x,u),max(y,v)
                x1,y1 = min(x+w,u+ww),min(y+h,v+hh)
                if x0<x1 and y0<y1:
                    f.joins.append((g,np.s_[y0-y:y1-y,x0-x:x1-x],
                                       np.s_[y0-v:y1-v,x0-u:x1-u]))
        self.raster = np.empty((self.size[1]+self.pad,self.size[0],4),np.uint8)
        self.out = self.raster[self.pad:]
        self.inked = np.empty_like(self.out)
        self.last = None
        self.hidden = []

    def patch(self,bounds,step=10):
        f = _Field(bounds,self.size,step,self.pad)
        self.fields.append(f)
        return f

    def hair(self,bounds,root,tip,amplitude,phase=0,limit=None):
        f = self.patch(bounds)
        x,y = f.x,f.y
        y0,y1 = bounds[1],bounds[3]
        arc = np.clip((x-root)/(tip-root),0,1.12)
        tuft = (y-y0)/(y1-y0)
        a = amplitude*_ease(0,1.09,arc)
        if limit: a *= limit(x,y)
        # The top flyaways lead the body of the lock. The lowest curls
        # are heavier. They return more slowly and a little further inward.
        strands = np.sin(tuft*8.7+arc*1.4)
        a *= 1+.15*strands
        delay = .325*arc+.076*strands+.093*tuft
        natural = 2.5-1.25*arc+.15*strands
        _wind(f,arc,a,delay,natural,phase,.53,np.sign(tip-root))

    def cloth(self,bounds,root,tip,amplitude,split,phase=0,limit=None):
        f = self.patch(bounds,8)
        x,y = f.x,f.y
        arc = np.clip((x-root)/(tip-root),0,1.12)
        lower = _ease(-58,58,y-split(x))
        a = amplitude*_ease(0,1.06,arc)*(1-.14*lower)
        if limit: a *= limit(x,y)
        delay = .435*arc+.126*lower
        natural = 2.29-1.14*arc-.09*lower
        _wind(f,arc,a,delay,natural,phase-.17*lower,.58,np.sign(tip-root))

    def mouth(self,cx,cy,rx,ry,lift,tilt=0,phase=0):
        # A hinged mouth arc is used on the profiles. The large front-view
        # expressions are re-inked every frame on the untransformed cel.
        if self.name in LAUGH or self.name in SMALL:return
        # Pivot about the upper row of teeth. The cheeks lift at the laugh.
        pad = 18
        f = self.patch((cx-rx-pad,cy-ry-pad,cx+rx+pad,cy+ry+pad),3)
        x,y = (f.x-cx)/rx,(f.y-cy)/ry
        v = y-tilt*x
        keep = _ease(1,.63,abs(x))*_ease(1.14,.64,abs(v))
        hinge = _ease(-.62,.43,v)
        z = lift*keep*(hinge-.14-.28*x*x)
        spread = -x*lift*.31*keep
        if self.name=='jump':
            # Retain the exact motion at the paw under the chin, while the
            # newly inked kitten muzzle is completely clear of this joint.
            fringe=_ease(446,469,f.y)
            f.wave(BEAT*.5,phase,spread*.78*fringe,z*.78*fringe)
            f.wave(BEAT,phase+.62,spread*.27*fringe,z*.27*fringe)
            f.wave(.337,1.23+phase,spread*.34*fringe,z*.34*fringe)
            return
        track=MOUTH.get(self.name)
        if track:
            f.pose(lambda t:2.8*(track(t)-.71),spread,z)
        else:
            f.wave(BEAT*.5,phase,spread*.78,z*.78)

    def render(self,canvas,t,img,w,h,p,sampling,mirrored=False):
        sx,sy = w/self.size[0],h/self.size[1]
        def hidden(x,y,r,b):
            return canvas.quickReject(sk.Rect.MakeLTRB((x-3)*sx,(y-3)*sy,
                                                       (r+3)*sx,(b+3)*sy))
        target=sk.Rect.MakeLTRB(0,-self.pad*sy,w,h) if self.pad else sk.Rect.MakeWH(w,h)
        key = (t,img.uniqueID(),mirrored)
        # Underpainting a rim light, a tint and the original image uses the
        # same animation. Rebind only if that reveals a previously clipped part.
        if self.last==key and all(hidden(*bounds) for bounds in self.hidden):
            canvas.drawImageRect(self.cel,target,sampling,p)
            return
        self.last = None
        self.hidden.clear()
        def outside(*bounds):
            if hidden(*bounds):
                self.hidden.append(bounds)
                return True
            return False
        src = np.asarray(img)
        if self.name in LAUGH or self.name in SMALL or self.name in (
                'finder','floss','jump','lean','sail','swim','lunar','aeronaut','snooze'):
            np.copyto(self.inked,src)
            # The articulated face is inked in the head's rest coordinates.
            # Reserve the displacement margin when the camera crops an eye.
            animate_face(self.name,t,self.inked,lambda x,y,r,b:outside(x-52,y-52,r+52,b+52),mirrored)
            src=self.inked
        if self.pad:self.raster[:self.pad].fill(0)
        np.copyto(self.out,src)
        visible = {}
        for f in self.fields:
            x,y,ww,hh = f.rect
            if outside(x,y,x+ww,y+hh): continue
            visible[f] = f.evaluate(t,f.buf)
        # Assemble displacements before sampling. At an overlapping edge
        # the two maps now agree, even when the camera zooms into a curl.
        for f in reversed(visible):
            for g,a,b in f.joins:
                if g in visible: visible[f][a] += visible[g][b]-g.base[b]
        for f,field in visible.items():
            # The original BGRA already has alpha multiplied in. Filtering
            # the four channels together preserves even the finest ink tips.
            cv2.remap(src,field,None,cv2.INTER_LINEAR,dst=self.raster[f.sl],
                      borderMode=cv2.BORDER_CONSTANT)
        self.cel = sk.Image.fromarray(self.raster,img.colorType(),img.alphaType(),copy=False)
        self.last = key
        canvas.drawImageRect(self.cel,target,sampling,p)


def _wind(f,arc,a,delay,natural,phase,damping,direction):
    """Steady response to sea breeze, gust and small travelling ripples."""
    for hz,strength,offset in ((BEAT/3,.68,.20),(.817,.265,1.91),(BEAT,.094,4.71)):
        omega = tau*hz
        r = hz/natural
        gain = 1/np.hypot(1-r*r,2*damping*r)
        lag = np.arctan2(2*damping*r,1-r*r)
        angle = phase+offset-delay*omega-lag
        amp = a*strength*gain
        f.wave(hz,angle,-.11*amp*direction,amp)
        if hz<.5:
            f.wave(hz,angle+1.19,.23*amp*direction,0)


def _bind(r,n):
    # Positions here are traced on a cel-by-cel basis. None of these fields
    # crosses an eye, a camera, a holding hand or the roots of the fringe.
    if n=='iris':
        r.hair((663,33,1254,639),685,1140,24,.20)
        r.hair((0,116,268,627),247,41,11,.96)
        r.cloth((788,739,1254,1254),877,1245,34,
                lambda x:1030-.22*(x-980),.12)
        r.mouth(556,471,76,62,4,-.31)
    elif n=='finder':
        r.hair((755,70,1254,728),790,1174,28,.39,
               lambda x,y:_ease(692,506,y)+_ease(506,692,y)*_ease(928,1030,x))
        r.hair((0,107,288,712),268,32,11,.68,lambda x,y:_ease(634,505,y)+
               _ease(505,634,y)*_ease(288,136,x))
        r.cloth((879,745,1254,1254),984,1240,25,
                lambda x:1090-.24*(x-990),.36)
    elif n=='frame':
        from rangefinder import bind
        bind(r)
        r.hair((0,0,453,754),353,77,18.7,.53,
               lambda x,y:(1.-_ease(430,541,y)*_ease(210,315,x))*
                     _ease(31,199,y)*_ease(724,537,y))
        r.hair((694,0,1254,567),795,1164,17.8,.35,
               lambda x,y:_ease(166,89,y-.57*(x-855))*
                     _ease(8,129,y)*_ease(532,354,y))
        r.cloth((834,732,1254,1254),904,1198,22.6,
                lambda x:1028-.105*(x-980),.79,
                lambda x,y:_ease(788,931,y)*_ease(1251,1143,y))
        r.mouth(615,551,68,47,4,-.10,1.25)
    elif n=='floss':
        r.hair((0,0,581,758),519,57,23.4,.47,
                lambda x,y:_ease(12.,206.,y)*_ease(743.,540.,y))
        from sugarcloth import bind
        bind(r)
        r.mouth(871,467,26,32,2,.16,.30)
    elif n=='lean':
        r.hair((803,31,1343,574),836,1243,26,.24,
               lambda x,y:_ease(536,435,y))
        r.hair((215,45,492,387),479,285,10,.56,
               lambda x,y:_ease(330,232,y))
        r.cloth((943,485,1536,977),1057,1494,33,
                lambda x:803-.166*(x-1119),.28,
                lambda x,y:_ease(659,708,y)+_ease(708,659,y)*_ease(1214,1342,x))
    elif n=='wind':
        r.hair((655,16,1536,642),718,1469,41,.51)
        r.hair((183,0,529,284),483,230,14,.52,
               lambda x,y:_ease(222,131,y))
        r.cloth((752,564,1536,1024),876,1496,32,
                lambda x:888-.126*(x-989),.53,
                lambda x,y:1-_ease(1110,963,x)*_ease(837,719,y))
        r.mouth(275,339,52,42,3,.28,1.37)
    elif n=='hug':
        r.hair((786,23,1254,620),816,1180,21,.19)
        r.hair((0,89,264,593),251,34,10,.96,
               lambda x,y:1-_ease(78,125,x)*_ease(431,479,y))
        r.cloth((788,756,1254,1226),880,1234,27,
                lambda x:1043-.12*(x-823),.38,
                lambda x,y:1-_ease(1140,1040,x)*_ease(922,833,y))
        r.mouth(551,549,72,52,5,-.37,.53)
        r.mouth(336,608,49,47,3,-.43,1.10)
        _cat_hug(r)
    elif n=='peace':
        r.hair((726,0,1254,635),788,1208,20,.24,
               lambda x,y:_ease(637,530,y))
        r.hair((0,73,302,517),255,46,11,.97,
               lambda x,y:_ease(494,361,y))
        r.cloth((755,749,1254,1254),891,1211,24,
                lambda x:1114-.28*(x-1011),.46,
                lambda x,y:_ease(832,1000,x)*_ease(801,924,y))
        r.mouth(626,588,106,86,5.5,-.28,.56)
        f=r.patch((28,440,426,934),6)
        u=_ease(795,501,f.y)*_ease(373,268,f.x)*_ease(48,128,f.x)
        f.wave(.8,-1.25*u,6*u,-2.4*u)
        f.wave(1.35,.18-1.24*u,2*u,-1.3*u)
    elif n=='still':
        r.hair((754,45,1254,738),813,1126,14,.47)
        r.hair((0,95,397,812),348,103,10,.73)
        r.cloth((785,720,1254,1254),878,1197,26,
                lambda x:1033-.283*(x-903),.22,
                lambda x,y:_ease(844,1008,x))
        # The clasped hands lift as the singer takes the last breath.
        f=r.patch((98,546,1177,1254),11)
        u=_ease(616,888,f.y)*_ease(1237,997,f.y)
        chest=_ease(110,333,f.x)*_ease(1140,930,f.x)*u
        f.wave(.33,-.84-.002*f.y,chest*(f.x-597)*.002,-2*chest)
        f.wave(.685,-1.9,.22*chest,-.53*chest)
        r.mouth(612,644,59,27,.75,-.10,.38)
    elif n=='tear':
        r.hair((738,157,1254,844),768,1197,16,.28)
        r.hair((0,195,265,876),233,27,7,.93)
        r.cloth((742,838,1254,1254),838,1184,22,
                lambda x:1156-.191*(x-942),.12)
        r.mouth(504,677,74,29,1,-.32,1.74)
    elif n=='snooze':
        r.hair((928,0,1536,506),984,1406,9,.27,
               lambda x,y:_ease(424,337,y))
        r.cloth((1069,681,1536,1024),1182,1507,7,
                lambda x:922-.088*(x-1234),.47)
        _cat_sleep(r)
    elif n=='aeronaut':
        from rideface import wind
        wind(r)
    elif n=='lunar':
        from moonwatch import wind
        wind(r)
    elif n=='together':
        r.hair((544,64,955,388),590,846,9,.37)
        r.cloth((555,363,916,591),611,796,13,
                lambda x:486-.135*(x-739),.30,
                lambda x,y:_ease(578,556,y)*_ease(393,431,y))
        r.cloth((764,638,966,839),809,898,10,
                lambda x:741+.17*(x-833),.58)
        f=r.patch((633,895,958,1210),7)
        u=_ease(942,1114,f.y)
        f.wave(.363,-.78*u,u*37,-u*4)
        f.wave(.843,.88-1.62*u,u*u*12,-u*u*3)
    elif n=='sail':
        _flight(r)
    elif n=='swim':
        _swimming(r)
    elif n=='mooncat':
        _mooncat(r)
    elif n=='print':
        r.hair((133,17,737,588),679,247,21,.83,
               lambda x,y:_ease(564,464,y))
        r.hair((1045,44,1300,598),1095,1246,10,.48,
               lambda x,y:1-_ease(1117,1186,x)*_ease(375,454,y))
        # Only the loose front tie remains. Its tip exits under the frame.
        # The sleeve and the two stripes on the back must stay planted.
    elif n=='clip':
        r.hair((752,26,1254,774),801,1173,25,.17)
        r.hair((0,443,244,754),212,57,9,.53,
               lambda x,y:_ease(177,72,x)*_ease(470,598,y))
        r.cloth((874,771,1254,1254),983,1231,25,
                lambda x:1102-.25*(x-1067),.42)
        r.mouth(648,680,57,25,2,-.26,.64)
    elif n=='crown':
        r.hair((85,387,471,830),411,187,10,.63,
               lambda x,y:_ease(492,593,y))
        r.hair((786,417,1057,845),850,1002,8,.31,
               lambda x,y:_ease(511,611,y))
        r.cloth((894,886,1254,1254),1030,1216,16,
                lambda x:1130-.23*(x-1060),.16,lambda x,y:_ease(962,1017,y))
        r.mouth(656,673,94,81,7,-.12,.62)
        f=r.patch((232,119,466,413),5)
        u=_ease(414,349,f.x)*_ease(372,290,f.y)
        f.wave(.67,-1.5*u,-2.8*u,-6*u)
        f.wave(1.13,1.04-1.62*u,1.3*u,-2.9*u)
        f=r.patch((345,0,774,183),5)
        u=_ease(153,49,f.y)*_ease(516,432,f.x)
        w=_ease(118,22,f.y)*_ease(532,637,f.x)*_ease(736,655,f.x+.28*(f.y-52))
        f.wave(.59,-1.18,3*u-4*w,-1.3*u)
        f.wave(1.25,-.12,1.6*u+1.9*w,-2.1*w)
    elif n=='touch':
        r.hair((812,0,1482,583),871,1345,22,.23,
               lambda x,y:_ease(540,463,y))
        r.hair((287,93,526,461),478,365,6,.65,
               lambda x,y:_ease(422,368,y))
        # The cloth moves down from the cape along the stripe. Keep
        # the fold tied to the shoulder while the point rises slightly.
        r.cloth((966,516,1320,827),1035,1256,7.2,
                lambda x:681+.264*(x-1143),.24,
                lambda x,y:_ease(582,659,y))
        f = r.patch((55,552,302,941),6)
        u = _ease(841,623,f.y)*_ease(277,211,f.x)
        f.wave(.428,-.92*u,u*13,-u*4)
        f.wave(.873,.42-1.82*u,u*u*5,-u*u*3)
        f = r.patch((193,348,422,590),5)
        u = _ease(562,404,f.y)*_ease(412,338,f.x)
        f.wave(.484,1.57,-2.3*u,-1.2*u)
        f.wave(1.17,-.92,1.4*u,1.1*u)
    elif n=='jump':
        r.cloth((572,279,1072,761),648,945,24,
                lambda x:548-.213*(x-793),.45,
                lambda x,y:_ease(377,446,y)*_ease(684,606,y)*_ease(990,944,x))
        r.mouth(408,392,65,83,6,.16,.61)
        # An arcing, delayed flick of the dark tail tip.
        f = r.patch((828,216,1254,844),9)
        bend = 85*_ease(380,520,f.y)*_ease(702,567,f.y)
        u = _ease(768,395,f.y)*_ease(840,940,f.x-bend)
        f.wave(.502,-1.21*u,-31*u,-11*u)
        f.wave(.965,1.37-1.71*u,-8*u,6*u)
        # The extended paw flexes at the shoulder.
        f = r.patch((0,109,376,582),6)
        u = _ease(575,228,f.y)*_ease(324,214,f.x)
        f.wave(.518,-.89*u,(f.y-554)*.049*u,-(f.x-276)*.049*u)
        f.wave(.96,1.27,-3*u,4*u)
        # Hind paws kick at different phases, both hips stay weighted.
        f = r.patch((474,725,1186,1246),8)
        u = _ease(661,970,f.x)*_ease(793,953,f.y)
        split = _ease(1042,940,f.y-.28*(f.x-838))
        f.wave(.482,-.5*u+1.21*split,-8*u,21*u)
        f.wave(.914,.68-1.02*u+split,-5*u,7*u)


def _cat_hug(r):
    f = r.patch((0,615,176,965),5)
    u = _ease(895,679,f.y)*_ease(142,76,f.x)
    # Keep the tip inside the frame. The tail initially almost touches x=0.
    f.wave(0,1.5707963,4*u,0)
    f.wave(.474,1.24-.78*u,8*u,-5*u)
    f.wave(.964,.81-1.66*u,3*u,2*u)
    f = r.patch((54,404,259,632),4)
    u = _ease(565,470,f.y)*_ease(243,182,f.x)*_ease(74,126,f.x)
    f.wave(.56,-1.47,-3.7*u,-1.9*u)
    f.wave(1.23,.93,1.5*u,1.3*u)


def _cat_sleep(r):
    f = r.patch((0,390,612,857),6)
    x,y = f.x,f.y
    u = _ease(507,253,x)*_ease(803,572,y)
    ear = _ease(632,467,y)*_ease(182,275,x)*_ease(511,404,x)
    f.wave(.352,-.52,1.55*u,-5*u)
    f.wave(.354,1.87,-2.2*ear,-2.7*ear)
    f.wave(.919,-2.17,.92*ear,1.4*ear)
    # Tail curls into the paw and rises a fraction after the back.
    u = _ease(180,362,x)*_ease(503,379,x)*_ease(726,793,y)
    f.wave(.352,-1.64,-2*u,3*u)
    f.wave(.668,-1.25,1.5*u,u)


def _mooncat(r):
    # Shoulders and ribs lift on the in-breath. The planted paws, face and
    # belly retain their contact with the crescent.
    f=r.patch((509,0,1466,763),10)
    x,y=f.x,f.y
    u=_ease(722,243,y)*_ease(574,819,x)*_ease(1420,1274,x)
    f.wave(.364,-.001*(x-920),u*(x-921)*.011,-8.2*u)
    f.wave(.728,1.81,u*(x-921)*.002,-1.25*u)
    # Both loose ends lift with the back, then rock independently.
    w=_ease(415,110,y)*_ease(598,723,x)*_ease(1281,1135,x)
    lower=_ease(817,954,x+.28*(y-214))
    f.wave(.503,.006*y-.94*lower,10*w,(-1+5*lower)*w)
    f.wave(.924,.008*y+.34*lower,2.3*w,-2.8*w)
    f=r.patch((332,132,665,475),6)
    u=_ease(369,209,f.y)*_ease(611,502,f.x)*_ease(366,458,f.x)
    f.wave(.573,.44,3.2*u,-1.1*u)
    f.wave(1.02,2.32,1.2*u,.48*u)
    f=r.patch((720,645,1211,962),8)
    u=_ease(1157,840,f.x)*_ease(703,800,f.y)
    f.wave(.386,-1.87,-5*u,3.4*u)
    f.wave(.779,-2.48,1.5*u,u)


def _swimming(r):
    r.hair((548,16,1003,374),613,903,18,.41,
           lambda x,y:_ease(337,248,y))
    from stormcollar import wind
    wind(r)
    from hushsong import hinge
    hinge(r)
    # Cat's tail moves a beat after the hem.
    f=r.patch((222,418,428,701),5)
    u=_ease(635,472,f.y)*_ease(385,331,f.x)
    f.wave(.622,-1.9*u,13*u,-6*u)
    f.wave(.934,1.62-2.2*u,3*u,2*u)
    # The waist remains fixed while the two pleated edges catch separate gusts.
    f=r.patch((537,361,1269,1012),9)
    x,y=f.x,f.y
    u=_ease(779,1121,x)*_ease(396,502,y)*_ease(749,579,y)
    # The inside pleat sits against the knee. The two outer points
    # can fly free but the turned-over edge is supported by the leg.
    u*=_ease(734,598,y)
    w=_ease(695,882,y)*_ease(897,809,x)
    f.wave(.495,-.004*x-1.64,6*u+11*w,-22*u+11*w)
    f.wave(1.067,-.013*x+.008*y,4*u+5*w,-6*u+7*w)
    # The two legs and both shoes turn in depth behind the skirt now.
    # This cel carries only the upper pleats and the animated hair.


def _flight(r):
    r.hair((577,23,924,440),629,838,16,.15,
           lambda x,y:_ease(408,348,y))
    from stormcollar import wind
    wind(r)
    from elation import act
    act(r)
    f = r.patch((488,879,923,1165),8)
    u = _ease(518,761,f.x)*_ease(926,1010,f.y+.72*(f.x-650))
    f.wave(.50,-.31,(1056-f.y)*.058*u,(f.x-456)*.048*u)
    f.wave(.91,1.51,-3.1*u,5.6*u)
    f = r.patch((118,670,817,1073),8)
    u = _ease(684,987,f.y)*_ease(423,249,f.x)
    w = _ease(462,737,f.x)*_ease(712,851,f.y)*_ease(974,902,f.y+.72*(f.x-650))
    f.wave(.465,-.006*f.x,-17*u+8*w,4*u-10*w)
    f.wave(1.11,1.62-.008*f.x,-6*u,4*u-5*w)


@lru_cache(maxsize=2)
def _rig(name):
    return _Rig(name)


def draw_cel(v,name,img,w,h,p,sampling,mirrored=False):
    """Draw in an already transformed Paper.art frame, or decline unknown art."""
    if name=='fitting':
        from fitting import put
        put(v,w,h,p,sampling)
        return True
    if _SIZES.get(name)!=(img.width(),img.height()): return False
    if name!='crown' and v.c.quickReject(sk.Rect.MakeWH(w,h)): return True
    if name=='print':
        from paper import imagefile
        img=imagefile('proof')
    if name=='together':
        from backpleat import sea_collars
        img=sea_collars(3)
    if name=='sail':
        from bunting import plain
        img=plain()
    if name in ('aeronaut','swim'):
        from stormcollar import unloop
        img=unloop(name)
    if name=='lunar':
        from seamline import seaman
        img=seaman(4)
    if name=='touch':
        from sunday import shirt
        img=shirt(1)
    if name in ('frame','crown','peace','clip','tear'):
        from softlight import lit
        img=lit(name)
        if name=='clip':
            from barrette import recover
            img=recover()
    _rig(name).render(v.c,v.t,img,w,h,p,sampling,mirrored)
    if name=='clip':
        from barrette import move
        with v.at(0,0,w/1254.):
            move(v)
    if name=='crown':
        from crownhand import pair
        with v.at(0,0,w/1254.):
            pair(v)
    return True
