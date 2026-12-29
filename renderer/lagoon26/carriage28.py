"""Keep the day eye and the wink on the *same* moving stand.
The cut changes the eyelash drawing at 51.434; the camera starts its
dolly earlier. Neither side of a motion-blurred exposure may reset it."""
import rested,viewline as view
def install():
 if hasattr(rested,'_carriage28'):return
 old=rested.shore
 rested._carriage28=old
 def follow(v,u,h):
  t=v.t
  if not 51.264<t<51.435:return old(v,u,h)
  x,y,w,j,k=view.flow(view.cue,t)
  assert abs(h-view.scale(t))<.00001
  ang=view.case(t)[3]*k
  with v.at(x,y,w,ang):
   rested.gesture(v,u)
 rested.shore=follow
