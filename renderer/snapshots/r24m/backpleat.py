"""On the sea bench. Keep the knot on the far side of the body and
reconstruct the back of the shirt beneath the sailor collar."""
from paper import *
from stagebody import matte
INK=0xff162543
POPLIN=0xfffef1df
RIBBON=0xfffc573b
def base(v,im):
 v.c.drawImage(im,0,0)
 # Avoid both lines of piping. The new seam sits within the navy band.
 erase=shape((413.,503.),(451.,494.,506.,492.,565.,496.),
       (628.,493.),(603.,442.2),(615.,434.),(622.,376.),(924.,372.),(922.,573.),
       (629.,573.),(596.,551.),(558.,554.),(513.,559.),
       (477.,552.),(452.,537.),(413.,507.),())
 v.c.drawPath(erase,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kClear))
 # One continuous contour on the outside of the right sleeve.
 v.curve([(554.,489.),(586.,450.),(604.,439.),
          (618.,475.,593.,522.,605.7,563.6),
          (576.,584.),(550.,588.),(526.,609.),
          (488.,548.),()],POPLIN)
 v.curve([(604.2,438.4),(618.,475.,594.,522.,607.8,563.6),
      (604.1,563.6),(590.,521.,611.,479.,602.,451.),()],INK)
 v.curve([(387.,510.),(456.,489.,502.,491.,574.,494.),
       (563.,551.,538.,566.,524.,609.),(476.,608.),
       (443.,549.),(422.,533.),(387.,510.),()],POPLIN)
 # A pinched fold where the arm meets the back, tapering to the waist.
 v.curve([(563.,493.),(566.,532.,540.8,559.,523.5,610.),
          (529.2,610.),(544.2,569.,582.,525.,563.,493.),()],INK)
 v.curve([(531.,532.),(526.,548.,525.,559.,515.,581.),
         (505.,611.,485.,634.,475.,655.),
         (500.,611.,507.,578.,502.,562.),
         (497.,549.,489.,543.,478.,529.),
         (511.,555.,516.,555.,531.,532.),()],INK)
 v.curve([(576.,519.),(579.,535.,586.,548.,596.,560.),
          (578.,544.,575.,533.,576.,519.),()],INK)
 # The original corner covers the sleeve. Draw it again over the new
 # shoulder with its two piped stripes untouched, down to the bottom welt.
 with v.at():
  v.clipshape(shape((344.,416.),(479.,351.),(587.,369.),(604.,430.),
              (606.,444.),(627.,486.),(630.,492.),
              (576.,504.,514.,478.,391.,510.),(344.,523.),()))
  v.c.drawImage(im,0,0)
 v.curve([(349.,518.),(488.,471.,532.,498.,622.,490.),
          (612.,476.,602.,461.,596.,445.),
          (608.,435.),(614.,455.,619.,474.,634.,500.),
          (546.,510.,509.,479.,345.,531.),()],INK)
def lay(v,which):
 def streamer(points):
  v.curve(points,RIBBON)
  v.curve(points,INK,3.6)
 if which==1:
  streamer([(520.,519.),(616.,620.,701.,430.,798.,481.),
      (721.,485.,693.,604.,555.,578.),()])
 if which==2:
  streamer([(511.,533.),(682.,607.,678.,378.,863.,426.),
       (754.,424.,724.,566.,521.,568.),()])
  streamer([(516.,526.),(665.,617.,724.,436.,827.,530.),
       (744.,493.,688.,630.,504.,558.),()])
 if which==3:
  streamer([(521.,541.),(636.,612.,665.,412.,802.,459.),
     (721.,446.,688.,578.,533.,577.),()])
  streamer([(517.,545.),(666.,567.,682.,477.,760.,547.),
     (692.,518.,647.,609.,520.,578.),()])
 if which==4:
  streamer([(519.,537.),(664.,594.,710.,336.,870.,412.),
      (760.,388.,739.,564.,517.,574.),()])
  streamer([(517.,542.),(648.,549.,734.,426.,844.,510.),
      (744.,480.,702.,613.,517.,578.),()])
def draw(v,im,style):
 base(v,im)
 v.c.saveLayer(None,sk.Paint(BlendMode=sk.BlendMode.kDstOver))
 lay(v,style)
 v.end()
@lru_cache(maxsize=6)
def sea_collars(style=0):
 return matte(imagefile('together'),lambda v,im:draw(v,im,style))
