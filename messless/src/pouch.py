# Renders a pillow-pack wet-wipe pouch with the label artwork. usage: pouch.py label.png out.png
import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy import ndimage
lab=Image.open(sys.argv[1]).convert('RGB')
W,H=1700,1100; seal=70
# mask: rounded body with slightly pinched seal ends
m=Image.new('L',(W,H),0);dr=ImageDraw.Draw(m)
dr.rounded_rectangle([0,40,W-1,H-41],radius=60,fill=255)
mask=np.array(m)/255.
# body region excludes seals
body=np.zeros((H,W));body[40:H-40,seal:W-seal]=1
d=ndimage.distance_transform_edt(np.pad(body,1))[1:-1,1:-1]
rng=np.random.default_rng(3)
u=np.clip((np.arange(W)-seal)/(W-2*seal),0,1);v=np.clip((np.arange(H)-40)/(H-80),0,1)
fx=np.sin(np.pi*u)**0.45;fy=np.sin(np.pi*v)**0.55
h=(fy[:,None]*fx[None,:])**0.8
pin=(1-np.sin(np.pi*u)**0.35)*34
yy0=np.arange(H)[:,None]
mask=mask*((yy0>=40+pin[None,:])&(yy0<=H-41-pin[None,:]))
mask=ndimage.gaussian_filter(mask.astype(float),0.8)
# soft wrinkles near the seals and edges
noise=ndimage.gaussian_filter(rng.standard_normal((H,W)),28)*40
edge=np.exp(-d/90.)
h=h*190+noise*edge
# seals: crimped lines
xs=np.arange(W)[None,:].repeat(H,0)
sealm=(mask>0)&(body==0)
crimp=np.sin(xs*0.9)*0.7+np.sin(np.arange(H)[:,None]*0.05)*3
h=np.where(sealm,crimp+4,h)
h=ndimage.gaussian_filter(h,2.2)
gy,gx=np.gradient(h)
n=np.dstack([-gx,-gy,np.ones_like(h)*1.0]);n/=np.linalg.norm(n,axis=2,keepdims=True)
L=np.array([-.45,-.6,.66]);L/=np.linalg.norm(L)
lam=np.clip((n*L).sum(2),0,1)
V=np.array([0,0,1.]);Hh=(L+V)/np.linalg.norm(L+V)
spec=np.clip((n*Hh).sum(2),0,1)**22
# texture: label warped by bulge onto body
bw,bh=W-2*seal,H-80
labr=np.array(lab.resize((bw,bh),Image.LANCZOS)).astype(float)/255.
tex=np.zeros((H,W,3));tex[...]=np.array([42,77,74])/255.
yy,xx=np.mgrid[0:bh,0:bw]
cx,cy=(xx/bw-.5),(yy/bh-.5)
k=0.035
sx=(cx*(1-k*(cy**2*4)))+.5;sy=(cy*(1-k*(cx**2*4)))+.5
mapped=np.stack([ndimage.map_coordinates(labr[...,c],[sy*bh,sx*bw],order=1,mode='nearest') for c in range(3)],-1)
tex[40:H-40,seal:W-seal]=mapped
seal_col=np.array([40,74,71])/255.
tex=np.where(sealm[...,None],seal_col,tex)
shade=0.42+0.75*lam
col=tex*shade[...,None]+spec[...,None]*0.42
# subtle ambient occlusion at edges
col*= (0.86+0.14*np.clip(d/60,0,1))[...,None]*np.where(sealm,1,1)[...,None]
col=np.clip(col,0,1)
a=ndimage.gaussian_filter(mask,1.0)
out=np.dstack([col*255,a*255]).astype('uint8')
Image.fromarray(out,'RGBA').save(sys.argv[2])
