"""Orthographic silhouette and handle alignment for the revolving hairpin.
Six conic sections, evaluated from Blender. Match the five individual petal
axes and the button fitted on the original keys. Only a lobe's centre and
ellipse are keyed. Paint is rebuilt from these shapes at every frame.
"""
import numpy as np
def geometry(m):
 r=np.asarray(m,dtype=float)
 k=np.array([[.354,.474,.155]]*5+[[.218,.216,.126]])
 d=r[:,:2,3]*np.array([100.,-100.])
 d=d-d[-1]
 basis=r[:,:2,:3]*k[:,None,:]*np.array([100.,-100.])[None,:,None]
 cov=basis@basis.transpose(0,2,1)
 vals,vecs=np.linalg.eigh(cov)
 # In an orthographic camera the 2x2 covariance describes the exact rim.
 matrix=(vecs*np.sqrt(vals)[:,None,:])@vecs.transpose(0,2,1)
 return np.concatenate([d,matrix[:,0,:],matrix[:,1,1:]],axis=1)
def extract(pts):
 e=np.zeros((6,2,2))
 e[:,0,0]=pts[:,2];e[:,0,1]=e[:,1,0]=pts[:,3];e[:,1,1]=pts[:,4]
 vals,vecs=np.linalg.eigh(e)
 return vals,np.rad2deg(np.arctan2(vecs[:,1,0],vecs[:,0,0]))
def ellipse(pts):
 x,y,u,v,w=pts.T
 return np.stack([np.stack([u,v],axis=-1),np.stack([v,w],axis=-1)],axis=1)
def tips(pts):
 d=pts[:5,:2]
 e=ellipse(pts)[:5]
 u=d.copy()
 for i in range(8):
  dot=(e@u[...,None])
  u=d+(e@(dot/np.linalg.norm(dot,axis=1,keepdims=True))).reshape(5,2)
 a=np.rad2deg(np.arctan2(u[:,1],u[:,0]))
 a=np.where(a<-95.,a+360.,a)
 return np.stack([np.linalg.norm(u,axis=1),a],axis=1).ravel().tolist()
