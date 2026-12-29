"""The print, the singing blade, the girl, then her flower.
Install after jetty+floatlight+postmarks below frame 3780, over base after."""
def parts():
 import breeze6_draft as lift,breeze6_bank as leaf,breeze6_pearl as pin,breeze6_cloud as sky
 return tuple((m.A,m.B,m)for m in (lift,leaf,pin,sky))
def install():
 for a,b,m in parts():m.install()
