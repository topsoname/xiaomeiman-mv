"""The turning cel. A low-contrast second tint into the silhouette
behind the hands, collar and pleated hem, using the actual depth pass.
"""
import turning
from celstage import fx,studio,VIEW,rect4,sampler
from pivot import S
from vane_turn import BEGIN,END
light=fx.replace('void main(){',r"""
uniform float strength;
float coverage(ivec2 i,vec4 m,vec2 d) {
  vec4 o=texelFetch(formTex,i+ivec2(round(d*density)),0);
  float gap=o.x-m.x;
  float separation=smoothstep(5.,24.,gap);
  float layer=step(.51,abs(round(o.y)-round(m.y)));
  return o.w*separation*layer;
}
vec3 shade(ivec2 i,vec4 m,vec3 c){
  float id=m.y;
  // Skip the facial artwork, the interior linework and the dark shoes.
  if(id>59. || m.z<.3 || id==4. || id==8.)return c;
  bool dress=id==12.||id==41.||id==47.;
  bool silk=id>=48.&&id<=53.;
  bool skin=id==2.||id==6.||(id>=20.&&id<36.);
  vec2 dir=vec2(-.53,-.848);
  float occlusion=.24*coverage(i,m,5.7*dir)+.51*coverage(i,m,12.31*dir)+
                  .25*coverage(i,m,15.6*dir);
  float farLayer=(1.-smoothstep(-95.,36.,m.x));
  vec3 shade;
  if(skin){
    shade=vec3(.033,.096,.119)*occlusion+vec3(.01,.037,.054)*farLayer;
  }else if(silk){
    shade=vec3(.096,.102,.044)*occlusion;
  }else if(dress){
    shade=vec3(.022,.038,.047)*occlusion;
  }else{
    shade=vec3(.071,.079,.069)*occlusion+vec3(.048,.039,.017)*farLayer;
  }
  float ink=smoothstep(.153,.81,c.r);
  return max(vec3(0.),c-strength*shade*(ink+.17*(1.-ink)));
}
void main(){""")
light=light.replace('ink=mix(c,indigo,min(1.,outline));','c.rgb=shade(i,m,c.rgb);ink=mix(c,indigo,min(1.,outline));')
def install():
 if getattr(turning,'_vane_light',False):return
 turning._vane_light=True
 orig=turning.draw
 def draw(v):
  if not BEGIN<v.t<END:return orig(v)
  s=turning.Dance(v.t-BEGIN)
  actor=turning.ready(s)
  engine=studio()
  shader,_=engine.contours(light)
  shader['strength'].value=S(s.t,.093,.39)*(1.-S(s.t,1.964,2.134))
  img=engine.image(actor,4.18,contours=light)
  x,y,m=s.position
  with v.at(x-474*m,y-1528*m,m):
   v.c.drawImageRect(img,rect4(*VIEW),sampler('best'))
 turning.draw=draw
