"""The launch passes from a paper sea, over two real card edges, and
back into a print. Cast the moving superstructure onto both bent sheets
from the same camera as the lamp. The keels still have water reflections."""
from paper import *
import accordions as sheets, lampboat, seafold
import ferrycast57 as ferry
import leaflight31 as leaf
import cv2, numpy as np
pick=2
def launch(t):
    x,y,z,yaw,tilt,roll=seafold.rock(t)
    b=lampboat.Board(t,yaw,tilt)
    points,_,_,_,wins=ferry.geometry(t,b)
    assert wins[0]==289 and len(points)==396
    rim=points@np.array(b.A).T
    q=b.D-rim[:,2]
    s,c=sin(radians(roll)),cos(radians(roll))
    xy=(rim[:,:2]*(b.D/q[:,None]))@np.array([[c,s],[-s,c]])*z+[x,y]
    depth=(2138.+192.*(1.-z))*(q/b.D)
    return np.column_stack([(xy-ferry.origin)*(depth[:,None]/ferry.focal),depth])
def face(t,o,j,ray):
    sh=leaf.meshed(j,leaf.rig.options[13],t)
    if sh is None:
        border=polygon([sheets.xy(x)for x in o.corners(-2.92)])
        border.close()
        return border,None
    border=leaf.curl.flatpath(leaf.curl.front(o,sh)[0])
    xy,z,n=leaf.curl.altitude(sh)
    P=np.column_stack([xy,z])-2.92*n
    # Project the true generator of the folded edge along the chosen
    # ray. The coordinate x - (dx/dz)*z is constant along this ray.
    local=ray@o.faces
    normal=sh[1]
    slope=(normal@local[:2])/local[2]
    u=P[:,:2]@normal-P[:,2]*slope
    idx=np.argsort(u)
    return border,(normal,slope,u[idx],P[idx,2])
def cast(pts,ray,o=None,surface=None,depth=2305.):
    if o is None:d=depth-pts[:,2]
    else:
        P=(pts-o.O)@o.faces
        local=ray@o.faces
        a=-2.92
        if surface is not None:
            n,k,grid,height=surface
            a=np.interp(P[:,:2]@n-k*P[:,2],grid,height)
        d=(a-P[:,2])/local[2]
    surface=pts+d[:,None]*ray
    return np.ascontiguousarray(ferry.origin+ferry.focal*surface[:,:2]/surface[:,2:],np.float32),d
def silhouette(P):
    path=sk.Path()
    # Keep the gaps under both decks, the mast and the flag cleft.
    for a,b in [(0,210),(210,273),(273,281),(281,289),(337,361),(361,396)]:
        q=P[a:b]
        if a!=361:q=cv2.convexHull(q,clockwise=False).reshape(-1,2)
        elif cv2.contourArea(q,oriented=True)<0.:q=q[::-1]
        shape=polygon(q.tolist());shape.close();path.addPath(shape)
    return path
def shade(v,q,d,gain,bias=1.):
    h=np.median(d)
    if h<.01 or gain<.00025:return
    shadow=silhouette(q)
    sigma=h*(.035 if pick==2 else .024 if pick==1 else .042)
    for w,p in ((1.,.69),(.487,.31)):
        sigma0=max(.6,w*sigma)
        shade=sk.Paint(pm(0xff2a4464,gain*p*bias))
        shade.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,sigma0))
        v.c.drawPath(shadow,shade)
def light(v,t):
    h=S(t,191.769,191.998)*(1.-S(t,192.538,192.812))
    if not pick or h<.002:return
    pts=launch(t)
    ray=np.array([(.074,.134,1.),(.052,.139,1.),(.029,.114,1.)][pick-1])
    strength=h*(.24 if pick==1 else .164 if pick==2 else .121)
    sheets_now=[sheets.left(t),sheets.right(t)]
    cache=[]
    for j,o in enumerate(sheets_now):
        border,surface=face(t,o,j,ray)
        cache.append((border,surface,o))
    with v.at():
        for edge,_,o in cache:
            m=v.c.getTotalMatrix()
            v.c.translate(*sheets.xy(sheets.EYE))
            v.c.concat(o.film(-2.92))
            v.disc(0.,0.,sheets.SIZE-.6,True)
            v.c.setMatrix(m)
        for edge,surface,o in cache:
            if o.O[2]>2590.:continue
            with v.at():
                v.clipshape(edge)
                q,d=cast(pts,ray,o,surface)
                shade(v,q,d,strength)
        for edge,_,o in cache:v.clipshape(edge,True)
        q,d=cast(pts,ray)
        shade(v,q,d,strength,.704)
def install():
    before=seafold.bow
    if getattr(before,'_paperdraft57',False):return
    def bridge(v,t):
        light(v,t)
        return before(v,t)
    bridge._paperdraft57=True
    seafold.bow=bridge
