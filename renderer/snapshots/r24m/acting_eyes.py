"""Art-directed iris cels in the character's own paper-ink palette.

The iris moves as a rigid disc behind two separately timed cubic lids.
Glints reflect a fixed light, so the small reflected shapes travel less than
the eyeball. The cheek starts its lift a few frames after a thought change.
"""
from math import sin,cos,pi
from functools import lru_cache
from dataclasses import dataclass
import skia as sk
from acting_ink import INK,TOOTH,oval,fill,pen
from acting_curves import C,S,gaze,MOUTH,SMILE,pulse
@dataclass(frozen=True)
class EyeArt:
    lower:tuple
    pupil:tuple
    spots:tuple
    lashes:int=2

MODELS={
 ('fitting',0):EyeArt((421,217.8,432,221.2,448.3,210.8,459.1,207.6),
    (439.3,202.1,13.89,15.91,-26.5),((437.8,195.6,3.92,3.48,-12),(446.1,202.9,1.9,2.2,0),
        (442.2,210.1,5.3,3.6,-18),(435.7,207.5,1.15,1.33,18)),3),
 ('fitting',1):EyeArt((541.5,178.5,537.5,188.1,518,189.2,511.4,191.2),
    (518.5,175.4,12.79,15.72,-20),((516.35,169.7,3.4,3.7,23),(523.1,178.44,2.,2.1,4),
        (518.54,185.3,4.63,2.97,-10)),2),
 ('turning',0):EyeArt((392.8,211,404.5,214.3,415.7,203,430.45,198.05),
    (408.17,195.4,14.62,17.38,-25.8),((407.7,187.8,3.93,4.23,25),(416.6,195,2,2.31,0),
        (412.91,203.4,5.2,3.92,-19),(406.3,203.6,1.24,1.63,7)),3),
 ('turning',1):EyeArt((515.3,167.1,510.5,177.3,495.1,176.6,484,179.7),
    (489.95,165.64,13.31,16.81,-20),((488.37,157.9,3.7,3.98,-4),(495.3,167.05,2.1,1.95,0),
        (491.37,174.3,5.12,3.09,-13),(483.2,172,1.18,1.16,1)),2),
 ('lean',0):EyeArt((529,337,513,334,499,331,484,335),
       (511.1,306,14.58,36.42,28.8),((514.1,288.3,4.33,8.4,33),(513,312.8,4.95,6.25,21),(500.6,323.7,5.98,7.8,27)),0),
 ('touch',0):EyeArt((642,401,634,410,623,421,616,427),
       (609.8,390.5,12.19,36.4,-31.5),((601.5,379.5,4.4,8.85,-25.4),(612,390,1.3,2.1,-25.4),
       (620.3,402.7,3.3,8,-38),(619.5,411.6,2.4,4.1,-41)),0),
 ('print',0):EyeArt((901,378,910,387,935,400,946,408),
       (938.2,374.5,20.5,35,41.5),((951.5,363.1,6.55,7.4,27.5),(929.6,369.7,2.2,1.8,45),
       (946.4,382.6,2.8,3.7,33),(925,382.4,6.6,6.2,0),(932,391.2,5.89,9.74,-60)),0),
 ('print',1):EyeArt((1018,465,1012,464,1000,454,995,451),
       (1017.2,440.3,9.67,25.7,35),((1025,430.2,3.29,5,30),(1009.1,450.5,3.29,5.4,-17),(1012,441,1.16,1.64,21)),0),
 ('iris',0):EyeArt((371,394,399,398,423,378,454,372),
       (408.6,361.3,31.0,36.9,-24),((393.5,349.4,6,10,-36),(429.8,363.0,5.8,5.8,-4),(416.7,380.5,12.6,7,-24)),2),
 ('iris',1):EyeArt((647,328,636,341,600,337,571,342),
       (594,313,26.3,35.2,-15),((581,298,5.2,9.2,37),(606,316.8,5.5,5.5,0),(594,331.2,11.6,6.7,-9)),2),
 ('finder',0):EyeArt((389,488,409,503,467,493,482,497),
       (439.8,461.4,38.1,39.8,-4),((425,443,12,10,-35),(461,468.1,6.9,7.0,0),(444,484.8,16.3,9.8,5)),2),
 ('frame',0):EyeArt((478,446,494,458,526,451,556,450),
       (519.6,421,31.7,35.0,-13),((509,401,9.5,10.6,32),(536.6,420.6,4.9,5.6,0),(522,440.6,14.9,8.6,-9)),2),
 ('clip',0):EyeArt((459,563,494,586,517,567,550,567),
       (505.5,531.3,37.4,37.9,-18),((487,517,10.4,10,-26),(526,535,5.8,6,0),(515,556,14.8,7,1)),2),
 ('clip',1):EyeArt((779,520,755,537,719,550,691,541),
       (727,502,33.7,40.4,15),((712,487,10,7.5,-40),(742,505,7.0,6.8,0),(728,525,12,6,-19)),2),
 ('tear',0):EyeArt((314,569,337,579,384,551,417,551),
       (369.5,526,44.9,43.9,-13),((357,509,14.3,9, -33),(342.3,525.5,3.5,3.5,0),(391.4,534,7.8,7.8,0),(376.4,550.3,16.7,8.6,-14)),2),
 ('tear',1):EyeArt((673,525,648,543,590,533,561,535),
       (608.6,503.5,44.4,43.5,7),((598.9,484,14.8,9.0,-25),(581.2,497,3.8,3.8,0),(630,510,7.8,7.8,0),(611.3,525,17.7,7.8,4)),2),
 ('peace',0):EyeArt((418,499,441,510,472,482,514,479),
       (460.5,462.6,37.1,41.1,-21),((441.5,447.5,8.6,11.8,37),(480,463,6.7,6.7,1),(471.2,484.1,15.8,8.4,-20)),2),
 ('floss',0):EyeArt((664,417,696,429,730,402,765,398),
       (731.1,375.7,31.3,37.8,-17),((741,357,7.7,10.4,-26),(752,374,3,3,0),(732,390,12,9,-22)),2),
 ('floss',1):EyeArt((884.9,359.,879.,364.,866.,370.,854.,369.3),
       (861.4,335.1,17.,34.,-16.7),((866,320,5.4,9.1,-19),
       (868,339,1.5,2.2,-19),(872.3,349.1,2.25,5.,-9),(863,357.4,5.9,8.6,-11)),2),
}
# Small, intentional partial blinks are separate from the full closes.
# A smaller value keeps the eyes open even at the peak of a smile.
SQUEEZE={
 'fitting':C(116.74,.061,117.33,.05,117.81,.11,118.38,.085,118.74,.0,119.19,.105,119.46,.033,120.16,.086),
 'turning':C(179.49,.015,179.86,.079,180.32,.05,180.81,.18,181.27,.101,181.73,.04),
 'lean':C(17.26,.016,17.94,.07,18.07,0,18.61,.019,18.96,.064,19.61,.007,20.6,.02),
 'touch':C(123.75,.01,124.47,.023,124.91,.083,125.32,.148,125.79,.11,126.23,.04,126.75,.025,
           127.44,.06,128,.04,194.21,.015,194.94,.072,195.74,.15,196.47,.097,196.9,.013,197.63,.039),
 'print':C(94.59,.009,95.27,.094,95.64,.06,95.96,.081,96.19,.016,96.72,.049),
 'iris':C(7.48,.072,8.28,0,8.53,.016,9.32,.114,9.72,.045,10.31,.01,
          11.32,0,11.48,.038,12.22,.120,12.72,.047,13.3,.105,13.83,.076),
 'finder':C(13.49,.132,14.04,.055,14.61,0,15.13,.087,15.63,.17,16.13,.126,
            66.83,.11,67.54,.055,68.43,.001,69.32,.14,69.96,.052,70.32,.119,70.66,.144),
 'frame':C(52.23,.034,52.66,.002,53.09,.063,53.48,.038,54.2,.093,54.67,.055,55.03,.038),
 'tear':C(189.52,.112,189.91,.013,190.24,0,190.86,.056,191.28,.045,
          199.05,.057,199.58,.092,199.81,.025,200.07,.114,200.73,.094,201.31,.044,201.71,.068),
 'clip':C(113.74,.093,114.73,.01,115.29,.072,115.65,.051,116.08,.122,116.68,.035,117.04,.01),
 'peace':C(188,.085,188.42,.021,188.76,.158,189.1,.072,189.39,.033,189.61,.038),
 'floss':C(37.68,.014,37.98,0,38.45,.096,38.87,.026,39.2,.067),
}
# The right eye closes first in the title. That wink is held over the cut
# and continues on the one-eye camera pose in the next drawing.
WINK=C(13.088,0,13.25,1,13.98,1,14.15,0)
GLINT={
 'fitting':C(116.78,0,117.87,.20,118.22,0,118.82,0,119.107,.94,119.45,0),
 'turning':C(179.47,.56,179.82,0,180.31,.14,180.61,0,181.11,.97,181.42,0),
 'lean':C(17.28,0,17.94,0,18.29,.66,18.76,0,19.51,0,19.92,.28,20.43,0),
 'touch':C(123.88,0,124.39,.34,124.73,0,126.22,0,126.56,.68,126.93,0,196.45,0,196.81,.42,197.3,0),
 'print':C(94.94,0,95.23,.54,95.49,0,96.1,0,96.58,.23,96.85,0),
 'iris':C(7.8,0,8.27,.88,8.69,0,9.27,0,9.91,.44,10.22,0,11.97,0,12.43,.78,12.92,0),
 'finder':C(14.77,0,15.26,.90,15.53,.02,15.73,0,69.,0,69.61,.82,70.06,0),
 'frame':C(53.27,0,53.471,.78,53.599,.04,53.64,0,53.85,0,54.285,1,54.65,.15,55.01,0),
 'clip':C(114.5,0,114.98,.42,115.22,0,116.09,0,116.52,.69,116.97,0),
 'tear':C(189.58,0,190.47,.23,190.86,0,199.22,0,199.91,.24,200.31,0,200.91,0,201.17,.76,201.72,0),
 'peace':C(188.07,0,188.42,.7,188.97,0),
 'floss':C(38.39,0,38.76,.74,39.15,0),
}
def lerp(a,b,h):return a+(b-a)*h
def cubic(q,u):
    x0,y0,x1,y1,x2,y2,x3,y3=q
    a=1-u
    return (x0*a**3+3*x1*a*a*u+3*x2*a*u*u+x3*u**3,
            y0*a**3+3*y1*a*a*u+3*y2*a*u*u+y3*u**3)
def light(c,x,y,k,ang=0):
    if k<.001:return
    c.save()
    c.translate(x,y); c.scale(k,k)
    c.rotate(ang)
    fill(c,0xFFFFFBEF,(0,-1),(.056,-.136,.126,-.077,.797,0),
                    (.13,.063,.08,.112,0,1),(-.055,.13,-.09,.05,-.797,0),(-.148,-.08,-.058,-.132,0,-1))
    c.restore()
def lower_ink(c,lower,weight):
    # Follow the actual lower edge of the aperture. The two short marks
    # and the iris stay on that edge even in a nearly shut eye.
    a,b=.109,.949
    def along(u,scale):
        x,y=cubic(lower,u)
        z=1.-u
        w=scale*(b-a)/3.
        return tuple(p+3*w*((row[1]-row[0])*z*z+2*u*z*(row[2]-row[1])+(row[3]-row[2])*u*u)
                     for p,row in zip((x,y),(lower[::2],lower[1::2])))
    m=along(a,1.)
    k=along(b,-1.)
    v=.59*weight
    fill(c,INK,cubic(lower,a),(m[0],m[1]-.87*v,k[0],k[1]-1.08*v,*cubic(lower,b)),
           (k[0],k[1]+.39*v,m[0],m[1]+.32*v,*cubic(lower,a)))

def aperture(c,n,t,side,E,model,q,lower,close):
    sign=1 if q[0]<q[6] else -1
    if close>.981:return
    reflected=1.
    if n=='touch' and t>194.:
        # Her lower lid rises in answer. Hide the last thin edge of
        # iris and the second glint inside the weight of the lash.
        cheek=S(.632,.934,close)
        lower=tuple(a+(b-a)*cheek for a,b in zip(lower,q))
        reflected=S(.904,.47,close)
    pad=1.3*S(.981,.72,close)
    if n=='frame':
        cheek=S(.691,.968,close)
        lower=tuple(a+(b-a)*cheek for a,b in zip(lower,q))
        reflected=S(.915,.651,close)
        pad=1.4*S(.98,.844,close)
    p=sk.Path()
    p.moveTo(q[0],q[1]-pad)
    p.cubicTo(q[2],q[3]-pad,q[4],q[5]-pad,q[6],q[7]-pad)
    p.lineTo(*lower[6:])
    p.cubicTo(*lower[4:6],*lower[2:4],*lower[0:2])
    p.close()
    c.save()
    c.clipPath(p,True)
    x,y,rx,ry,theta=model.pupil
    dx,dy=gaze(n,t,max(rx,.49*ry)/36)
    # The eyeball rolls slightly upward through a close, remaining behind
    # the lashes instead of flattening vertically along with the lower lid.
    dy-=close*ry*.081
    dx-=.38*close*sign
    hi=GLINT[n](t)
    dilation=1.+.039*hi+.015*close
    oval(c,x+dx,y+dy,rx*dilation,ry*dilation,theta,INK)
    if close<.979:
        for j,(sx,sy,rw,rh,rot) in enumerate(model.spots):
            ax=sx+dx*.885
            ay=sy+dy*.91
            if reflected<.001:continue
            radius=(1+.067*hi*(j==0))*dilation*reflected
            oval(c,ax,ay,rw*radius,rh*radius,rot,TOOTH)
            if j==0:
                light(c,ax,ay,hi*rh*1.94,13.2*sin(3*t))
    c.restore()
    if close>.931:return
    # A few fine bottom lashes, with the lower lashline hidden by the cheek
    # at the end of a blink.
    weight=S(.94,.79,close)*E.width*(.193 if model.lashes else .31)
    if n=='frame':weight=S(.888,.746,close)*E.width*.193
    j=model.lashes
    for i in range(j):
        a=.074+i*.08
        x,y=cubic(lower,a)
        tx,ty=cubic(lower,a+.065)
        fill(c,INK,(x,y),(x-sign*weight,y+.42*weight,x-2.27*weight*sign,y+1.72*weight),
                   (x-1.94*weight*sign,y-.03*weight,tx,ty))
    if n=='frame':return lower_ink(c,lower,weight)
    a=cubic(lower,.165)
    h=cubic(lower,.392)
    m=cubic(lower,.649)
    b=cubic(lower,.966)
    fill(c,INK,(a[0],a[1]+.67*weight),
         (h[0],h[1]-.68*weight,m[0],m[1]-.79*weight,b[0],b[1]),
         (m[0],m[1]+.24*weight,h[0],h[1]+.62*weight,a[0],a[1]+.67*weight))

# Profile lashes on the inner corner are separate ink cuts. They follow
# the tip while the lid closes rather than pivoting around the pupil.
WINGS={
 # lid location, exposed tip relative to the end, bow, base width
 'lean':((.90,-6,0,-1.6,4.6),(.809,-7,-14,-3.9,5.3),(.735,1,-28,-4.8,3.2),(.654,16,-25,-3,2.1)),
 'touch':((.907,-13,1,-.34,3.5),(.855,-14,-15,-2.6,4.1),(.790,-7,-32,-3.92,3.4)),
 'print':((.902,7,-5,1,4.1),(.833,12,-15,-.92,4.8),(.774,17,-28,-3.5,3.6)),
}
def wing(c,n,side,q,close):
    if side or n not in WINGS:return
    k=S(.56,.02,close)
    if k<.012:return
    for u,tx,ty,bow,w in WINGS[n]:
        x,y=cubic(q,u)
        y-=2.
        a=x+(q[6]+tx-x)*k
        b=y+(q[7]+ty-y)*k
        # A bowed, tapered fan. Its root remains inside the moving lash.
        dx=(a-x);dy=(b-y)
        z=min(1,k*1.9)/max(.03,(dx*dx+dy*dy)**.5)
        xx,yy=-z*dy,z*dx
        cx,cy=x+.57*dx+bow*xx,y+.57*dy+bow*yy
        w*=k
        fill(c,INK,(x+w*xx,y+w*yy),(cx+.37*w*xx,cy+.37*w*yy,a,b),
             (cx-.47*w*xx,cy-.47*w*yy,x-w*xx,y-w*yy))

def paint(c,n,t,eye,side,close,cleared,ribbon,fringe):
    model=MODELS.get((n,side))
    if model is None:return False
    k=SQUEEZE[n](t-.018*side)
    if n=='iris' and side==1:close=max(close,WINK(t))
    top=k*.59+(1-k*.59)*close
    lid=k*.89+(1.-k*.89)*close**1.23
    q=tuple(lerp(a,b,top) for a,b in zip(eye.opened,eye.closed))
    lower=tuple(lerp(a,b,lid) for a,b in zip(model.lower,eye.closed))
    cleared()
    aperture(c,n,t,side,eye,model,q,lower,close)
    weight=1.
    if n=='touch' and t>197.388:
        from breaksmile import lashes
        q,weight=lashes(q,t)
    ribbon(c,q,weight*eye.width*(1+.055*close),eye.lashes,1,close)
    if n=='floss' and side==1 and close<.68:
        k=S(.68,.008,close)
        for u,dx,dy,d in ((.31,11,-12,4.2),(.453,6,-16,3.62)):
            bx,by=cubic(q,u)
            by-=6
            fill(c,INK,(bx-d*k,by),(bx+.62*dx*k,by+.61*dy*k,bx+dx*k,by+dy*k),
                (bx+.92*dx*k,by+.59*dy*k,bx+d*k,by+3.))
    wing(c,n,side,q,close)
    for lock in fringe:fill(c,INK,*lock)
    return True
