"""Keep a single gaze through the exchange, with no double exposure
of clouds behind the cheek. The flower is still the existing tracking point."""
from breeze6_stage import *
A=66.631
B=67.136
def change(v,t,x,y,r):
 v.all(0xff000000+sum(round(channel(t))<<j for j,channel in snap.CHANNELS))
 v.dot(x,y,r,L)
 if t<67.004:bay.air(v,t,1.-S(t,66.702,67.004))
 incoming=S(t,66.945,67.121)
 if incoming>.0:
  with v.at():
   v.disc(x,y,r)
   with bay.wash(v,incoming):
    snap.cloud(v,1637.+43.*(t-67.),628.,226.,C)
 if t>66.986:
  with v.at():
   v.disc(x,y,r)
   with bay.wash(v,S(t,66.986,67.121)):snap.cloud(v,1056.+36.*(t-67.),749.,226.,C)
 if t<67.009:
  with bay.wash(v,1.-S(t,66.655,67.009)):
   bay.letters(v,t)
   bay.current(v,t)
   bay.seeds(v,t)
 with v.at():
  margin=371.*(1.-S(t,66.631,67.143))
  margin+=77.*breath(t,66.681,66.967,67.093)
  v.disc(x,y,r+margin)
  old=1.-S(t,66.654,67.247)
  if t<67.123:
   with bay.wash(v,1.-S(t,67.052,67.123)):
    snap.develop(v,snap.profile,t,old,False)
  snap.develop(v,snap.picture,t,S(t,67.054,67.503),True)
 if t>66.769:
  z=snap.registry(t)[2]
  with v.at():
   v.disc(x,y,r)
   snap.breeze(v,t,z)
  snap.petals(v,t,z)
def draw(v,old):
 before=snap.change
 try:
  snap.change=change
  return old(v)
 finally:snap.change=before
def install():mount('cloud',A,B,draw)
