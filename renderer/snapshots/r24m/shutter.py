"""Accumulate real subframes during pull-downs and rapid camera moves.
A short shutter retains inked edges. Never integrate through a hard cut.
"""
from cut import *
import cv2
cv2.setNumThreads(1)
def samples(t):
 idx=bisect_right([s.start for s in shots],t)-1
 cur=shots[max(0,idx)]
 for i in (idx,idx+1):
  if i<=0 or i>=len(shots):continue
  s=shots[i]
  if s.join=='cut':continue
  p=(t-s.start)/s.span+s.lead
  if not .019<p<.981:continue
  if s.join=='film' and s.name=='snap':return (7 if 12.975<t<13.836 else 3,.189)
  if s.join=='shutter' and s.name=='windowsill':
   return (7 if .088<p<.812 else 3,.197)
  if s.join=='frameline':return (9 if 87.68<t<87.958 else 5,.187)
  if s.join=='page' and s.name=='inspect':
   return (11 if .18<p<.81 else 5,.131)
  if s.join=='redmorning':return (7 if 84.812<t<85.432 else 5,.184)
  if s.join=='daylens':return (7 if 4.194<t<4.731 else 3,.177)
  if s.join=='warmprint':return (5 if 59.402<t<60.203 else 3,.207)
  if s.join=='hem':return (7 if 116.458<t<116.916 else 3,.187)
  if s.join=='thread':return (7 if 119.993<t<120.54 else 3,.205)
  if s.join=='silvered':return (5 if 113.542<t<114.121 else 3,.188)
  if s.join=='cottonwind':return (9 if .198<p<.82 else 3,.224)
  if s.join=='flower' and s.name=='nap':return (5 if 72.33<t<72.61 else 3,.181)
  if s.join=='pawprint':return (13 if 98.22<t<98.367 else 9 if 98.144<t<98.468 else 5,.19)
  if s.join=='bottlesong':return (9 if 104.307<t<104.579 else 11 if t>=104.579 else 5,.212)
  if s.join=='melody':
   return (13 if 101.019<t<101.288 else 9 if 100.971<t<101.566 else 5,.203)
  if s.join=='handlight':return (5 if 55.015<t<55.391 else 3,.172)
  if s.join=='wink':
   if 51.542<t<52.117:return (11 if 51.637<t<51.994 else 7,.315)
   if 52.117<=t<52.405:return (5,.176)
   return (3,.163)
  if s.join=='reflection':return (7 if .18<p<.78 else 5,.189)
  if s.join=='terminal':return (9 if .23<p<.813 else 5,.202)
  if s.join in ('push','rpush','film','down','up'):
   # Pixel velocity is 6 p (1-p) times the frame span.
   return (11 if 0.15<p<0.85 else 5,.17)
  if s.join in ('reveal','back','sea','shutter','wipe','page','red','lash','blue','night','drip','flower','blink'):
   return (5,.125)
 if cur.name=='ornaments' and t>110.03:return (7 if 110.34<t<110.761 else 3,.182)
 if cur.name=='mirror':return (3,.18)
 if cur.name=='delight':return (5 if t<111.42 else 3,.178)
 if cur.name=='muddle':return (5 if 70.6<t<71.2 or 71.5<t<71.87 else 3,.19)
 if cur.name=='nap':return (3,.18)
 if cur.name=='answer':
  if t>87.366:return (1,.0)
  return (5 if 85.50<t<86.04 or 86.82<t<87.173 else 3,.195)
 # One continuous girl crosses the seam. Preserve the line at her eye
 # while allowing the background strip and the lens to move faster.
 if 7.631<t<9.706:return (3,.176)
 if 11.765<=t<12.593:return (5 if 11.924<t<12.315 else 3,.207)
 if 12.679<=t<13.564:return (5,.198)
 if 14.233<=t<14.795:return (3,.18)
 if 14.795<=t<15.316:return (5,.197)
 if 15.316<=t<15.735:return (5,.186)
 if 15.735<=t<16.46:return (3,.184)
 if 16.46<=t<18.179:return (5 if 16.617<t<17.53 else 3,.192)
 if 18.179<=t<20.446:return (5 if 18.735<=t<19.05 else 3,.186)
 # The two setups share one continuous dolly. The falling lights
 # travel farther in one exposure than the glass and the character.
 if 130.791<t<131.449:return (7 if 130.816<t<131.258 else 5,.197)
 if 132.504<t<133.983:return (5 if t<133.803 else 3,.188)
 if 133.983<=t<135.456:return (5 if 134.366<t<135.192 else 3,.198)
 if 135.456<=t<136.633:return (5 if 135.858<t<136.548 else 3,.2)
 # Use a short exposure on the travelling pin, the walking paws, the
 # cable and the red lens. The dial itself stays crisp during the hold.
 if 20.446<=t<21.274:return (5 if t<21.063 else 3,.182)
 if 21.274<=t<23.054:return (3,.181)
 if 23.054<=t<24.21:return (7 if 23.454<t<23.942 else 3,.193)
 if 24.21<=t<26.212:return (3,.178)
 if 26.212<=t<27.13:return (5,.185)
 if 27.13<=t<=29.129:return (5 if 27.129<t<27.414 or 28.331<t<28.776 else 3,.182)
 if 29.129<t<29.699:return (11 if 29.224<t<29.578 else 5,.179)
 if 29.699<=t<30.665:return (5,.193)
 if 30.665<=t<=32.606:return (7 if 31.052<t<31.834 else 3,.193)
 if 32.606<t<33.199:return (13 if 32.705<t<33.109 else 5,.173)
 if 33.199<=t<35.6:return (3,.207)
 if 35.6<=t<=36.146:return (13 if 35.732<t<35.995 else 7,.179)
 # The whale clears the clouds, the bay rolls up, three wings push off.
 if 38.875<t<41.58:
  return (5 if 39.05<t<39.65 else 3,.168)
 if 41.58<=t<42.493:return (5,.19)
 if 42.493<=t<43.723:
  # Preserve the people behind the glass and the gulls' feet as the
  # clouds bank. The rails now move more slowly than the horizon.
  fast=S(t,42.493,42.845)*(1.-S(t,43.364,43.696))
  return (9 if fast>.36 else 7,.179+.057*fast)
 if 43.723<=t<46.629:return (7 if 44.421<t<45.932 else 5,.179)
 # One slow sky from the last held vowel through the next two lines.
 if 138.808<t<141.092:return (3,.187)
 if 141.092<=t<141.97:return (5 if t<141.848 else 3,.206)
 if 141.97<=t<143.405:return (3,.184)
 if 143.405<=t<144.458:return (5,.196)
 if 144.458<=t<145.059:return (3,.182)
 if 145.059<=t<145.514:return (5,.216)
 if 145.514<=t<145.856:return (3,.192)
 if 147.633<t<148.32:
  return (11 if 147.781<t<148.042 else 7,.192)
 # Keep all sixty frames of the stopped watch, then open into the moon.
 if 151.625<t<152.099:return (11 if 151.72<t<151.967 else 7,.174)
 if 152.099<=t<153.66:return (5 if t<152.293 else 3,.184)
 if 153.66<=t<154.442:
  return (13 if 153.788<t<154.089 else 7,.181)
 if 155.144<t<155.304:return (13,.168)
 # Pull the star out of the water. The camera goes below the two shades.
 if 159.61<t<159.838:return (5,.196)
 if 159.838<=t<160.266:return (11 if 159.939<t<160.17 else 7,.177)
 if 160.266<=t<160.801:return (5,.212)
 if 160.801<=t<162.781:return (5 if 161.389<t<161.745 else 3,.206)
 if 162.781<=t<163.345:
  return (13 if 162.93<t<163.213 else 5,.171)
 # Push past the seat, follow the airborne drops and rise with the flukes.
 if 165.676<t<166.198:
  return (13 if 165.902<t<166.124 else 7,.182)
 if 166.198<=t<167.547:
  return (5 if 166.359<t<167.05 else 3,.205)
 if 168.46<=t<169.817:return (5,.19)
 if 167.547<=t<168.46:return (3,.208)
 # Recede into the small viewfinder as the lamp detaches.
 if 185.595<t<185.967:return (17 if 185.633<t<185.888 else 7,.206+.225*event(t,185.595,.334))
 if 185.967<=t<186.465:return (5,.204)
 if 186.465<=t<186.96:return (9 if t<186.87 else 5,.197)
 if 186.96<=t<187.564:return (7,.213)
 if 187.564<=t<187.775:return (5,.204)
 if 187.775<=t<188.223:return (13 if t<187.966 or t>188.006 else 7,.221)
 # A single portrait first contracts onto the moving paper, then turns
 # through the optical axis. The ferry's fastest leg is over the margin.
 if 190.752<=t<191.02:return (7 if t>190.827 else 3,.192)
 if 191.02<=t<191.491:return (15 if 191.107<t<191.354 else 7,.238)
 if 191.491<=t<192.813:return (7 if 191.787<t<192.596 else 3,.207)
 if 192.813<=t<194.13:return (3,.17)
 # The two windows change subjects on one clean exposure; the apertures
 # open past the hair and the tail on the next two quavers.
 if 194.13<=t<194.482:return (7 if 194.236<t<194.395 else 5,.193)
 if 194.482<=t<194.604:return (3,.168)
 if 194.604<=t<194.934:return (7 if t<194.873 else 5,.207)
 if 194.934<=t<195.411:
  return (13 if 195.091<t<195.332 else 7,.189)
 if 195.411<=t<197.131:return (3,.177)
 if 197.131<=t<197.759:return (9 if 197.363<t<197.674 else 5,.234)
 if 197.759<=t<199.078:
  return (5 if 198.329<t<198.534 or t>198.776 else 3,.188)
 # The match to the next view has one dry frame. Keep the drop
 # attached to the moving skin right through the close of the iris.
 if 199.091<t<200.813:
  return (5 if 199.143<t<199.706 or 200.267<t<200.373 or 200.532<t<200.647 else 3,.176)
 if 200.813<=t<201.531:
  return (9 if 200.935<t<201.357 else 5,.199)
 if 201.531<=t<201.9:return (5,.205)
 if 201.9<=t<202.207:return (7,.215)
 if 202.207<=t<202.572:return (7,.203)
 if 202.572<=t<202.99:return (5,.195)
 if 202.99<=t:
  # The wrists accelerate out of the embrace and ease into shadow.
  # They have nearly settled by the time the gulls enter on the left.
  return (5 if 205.307<t<206.566 else 3 if t<210.923 else 1,.189)
 if min(t-cur.start,cur.end-t)<.011:return (1,0)
 if cur.name=='joy':return (5 if t<188.39 or t>189.26 else 3,.192)
 if cur.name=='wet' and t<190.79:return (5 if t<189.866 or 189.995<t<190.369 else 3,.193)
 if cur.name=='currents':
  if t<145.477:return (9 if t<145.387 else 5,.212)
  if t>147.389:return (5,.18)
  return (3,.182)
 if cur.name=='stilled':
  return (7 if t>=150.625 else 5,.211)
 if cur.name=='dog':return (5 if t<60.947 or 62.211<t<62.53 else 3,.188)
 if cur.name=='foliage':return (7 if 62.824<t<63.373 else 5,.21)
 if 64.274<=t<64.745:return (5 if t<64.484 else 3,.197)
 if 66.638<t<67.648:return (3,.165)
 if cur.name=='laughs':return (3,.185)
 if cur.name=='staff':return (3,.188)
 if cur.name=='rainjar' and t<106.18:return (11,.218)
 if cur.name=='moonrise' and 128.874<t<129.359:return (5,.217)
 if cur.name=='moonrise' and t>130.227:return (5,.207)
 if cur.name=='sparkling':return (5,.216)
 if cur.name=='filmroll':
  from sixframes import step
  # Exposure follows the actual draw of the film, including the short
  # interval between the last two notes.
  n=(step(t+.00833)-step(t-.00833))*565.
  if t>91.31:return (5,.192)
  return (7 if n>13. else 5 if n>3. else 3,.212)
 if 76.193<t<77.362:return (7 if 76.514<t<77.076 else 3,.202)
 if 78.482<t<79.46:return (7 if 78.724<t<79.217 else 3,.171)
 if cur.name=='letgo':return (5 if 80.061<t<80.733 or t>81.48 else 3,.161)
 if cur.name=='dials':return (5 if t<82.544 or 82.96<t<83.917 else 3,.189)
 if 95.186<=t<96.706:return (5 if 95.502<t<96.418 else 3,.184)
 if cur.name=='missing':
  return (9 if 96.975<t<97.434 or 97.768<t<98.097 else 3,.154)
 if 184.092<t<184.846:
  if 184.172<t<184.69:return (13,.366)
  return (7,.229)
 if cur.name=='trigger':return (5 if t>185.43 else 3,.184)
 if cur.name=='focus' and t>1.298:return (5,.184)
 if cur.name=='device' and (t<2.618 or t>3.778):return (5,.175)
 if cur.name=='bloomroll':return (7 if t<92.48 or 94.21<t<94.49 else 5,.209)
 if cur.name=='eye':
  if 50.182<t<50.81 or 51.238<t<51.466 or t>52.031:return (9,.205)
 if cur.name=='awaken' and 154.38<t<155.59:return (7,.189)
 if 155.824<t<156.432:
  if 155.971<t<156.246:return (11,.215)
  return (5,.202)
 if 157.624<t<158.10:return (11 if t<157.988 else 7,.196)
 if cur.name=='linens':return (3,.192)
 if cur.name=='tram':return (5,.215)
 if cur.name=='track' and t>45.23:return (5,.21)
 if cur.name=='pinch':
  if t<36.337 or 37.192<t<37.353:return (7,.205)
  if 37.353<=t<37.663:return (13,.194)
  if 37.663<=t or 36.754<t<37.192:return (5,.182)
  return (3,.199)
 if cur.name=='sugar':
  return (5 if 38.082<t<38.403 or 38.53<t<38.69 else 3,.195)
 if cur.name=='toyship':return (7,.19) if t<158.471 else (3,.19)
 # Four moving prints. Her head passes the top-left paper corner,
 # her ankles the lower corner, on different frames.
 if 179.435<t<179.909:return (11 if t<179.747 else 7,.188)
 if 181.421<t<182.753:
  # The entire print, and the girl in its curved reflection.
  if t<181.74:return (9,.218)
  if t<182.029:return (11,.326)
  if t<182.235:return (7,.258)
  return (3,.184)
 if cur.name=='landing':return (3,.17)
 if cur.name=='revolve':
  # As the girl turns, the nearer fingertip travels up to 57 pixels
  # per exposure interval. Each sample includes all moving occluders.
  n=t*FPS
  if 10822.5<n<10874.5:
   # Keep a thin line on the cheek as the fringe crosses it. The free
   # wrist gets a little more travel in the two open, rearward poses.
   d=min(n-10822.5,10874.5-n)
   amount=.196-.057*S(d,0.,7.)
   amount+=.036*S(n,10837.,10843.)*S(n,10850.,10846.)
   amount-=.027*S(n,10849.,10851.5)*S(n,10855.,10852.)
   return (11 if 10837.5<n<10866.5 else 7,amount)
  return (5,.196)
 if cur.name=='pier' and t>164.326:return (5 if t>165.225 else 3,.235)
 # The lit disk tracks through both cuts. Expose for the print
 # corners entering and leaving the sides of the frame.
 if 171.462<t<172.455:
  return (9 if 171.701<t<172.228 else 5,.193)
 if 173.067<t<174.195:
  return (7 if t<173.737 else 5,.188)
 if cur.name=='reach':
  return (5 if t<169.817 or 170.571<t<170.835 else 3,.192)
 if cur.name=='pierce':return (5,.219)
 if cur.name=='flight':
  # The leading cloud gains almost a full character height in two frames.
  if 175.811<t<176.335:return (11 if 175.949<t<176.238 else 7,.217)
  if t<174.282 or t>175.439:return (5,.22)
  return (3,.208)
 if cur.name=='fall':
  if 176.983<t<177.412 or 178.729<t<179.171:return (7,.203)
  if 176.711<t<176.99 or 177.84<t<178.28 or 178.56<t<179.29:return (5,.21)
  return (3,.207)
 if (26.35<t<26.87 or 110.44<t<110.9 or 135.89<t<136.137 or 187.87<t<188.069):return (5,.13)
 return (1,0)

class Exposure:
 def __init__(self,w,fps=FPS,smooth=True):
  self.raw,self.surface,self.cv=setup(w)
  self.cum=np.empty(self.raw.shape,np.uint16) if smooth else None
  self.w=w;self.fps=fps;self.smooth=smooth
 def picture(self,n):
  t=n/self.fps
  m,angle=samples(t) if self.smooth else (1,0)
  if m==1:
   frame(t,self.cv,self.w);return self.raw
  for j in range(m):
   now=(n+angle*((j+.5)/m-.5))/self.fps
   frame(now,self.cv,self.w)
   if j==0:np.copyto(self.cum,self.raw,casting='safe')
   else:cv2.add(self.raw,self.cum,dst=self.cum,dtype=cv2.CV_16U)
  cv2.convertScaleAbs(self.cum,dst=self.raw,alpha=1/m)
  return self.raw
