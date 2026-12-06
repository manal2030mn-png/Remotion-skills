import cv2, numpy as np, os, json
D=os.path.dirname(os.path.abspath(__file__));O=os.path.join(D,'..','img')
os.makedirs(O,exist_ok=True)
def load(n):
    im=cv2.imread(f'{D}/{n}_cut.png',cv2.IMREAD_UNCHANGED)
    a=im[:,:,3].astype(np.float32)/255
    a=cv2.erode(a,np.ones((3,3),np.uint8))  # trim cream fringe
    im[:,:,3]=(a*255).astype(np.uint8);return im
def comps(im):
    m=(im[:,:,3]>110).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(m,8)
    big=1+np.argmax(st[1:,4]);return n,l,st,big
def fill(mask):
    m=mask.astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    ff=np.pad(m,1);cv2.floodFill(ff,None,(0,0),1);return (m|(ff[1:-1,1:-1]==0)).astype(bool)
def crop(im,mask,pad=6,solid=False):
    if solid: mask=fill(mask)
    ys,xs=np.where(mask);y0,y1,x0,x1=max(ys.min()-pad,0),ys.max()+pad,max(xs.min()-pad,0),xs.max()+pad
    c=im[y0:y1,x0:x1].copy();mm=cv2.dilate(mask[y0:y1,x0:x1].astype(np.uint8),np.ones((7,7),np.uint8))
    c[:,:,3]=(c[:,:,3]*mm).astype(np.uint8)
    if solid:
        sm=cv2.GaussianBlur(mask[y0:y1,x0:x1].astype(np.float32),(0,0),.8);c[:,:,3]=np.maximum(c[:,:,3],(sm*255).astype(np.uint8)*(sm>.5))
    return c
def save(c,name,maxw=None):
    if maxw and c.shape[1]>maxw:c=cv2.resize(c,(maxw,int(c.shape[0]*maxw/c.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{O}/{name}.png',c,[cv2.IMWRITE_PNG_COMPRESSION,9])
info={}
for n,keep in [('pistachio',6),('saffron',8),('date',5)]:
    im=load(n);N,l,st,big=comps(im)
    sc=crop(im,l==big,10);save(sc,f'scoop-{n}',900)
    # full composition (scoop + particles) for flavour cards, cropped to square-ish around content
    save(im[60:1100,420:1640],f'flav-{n}',1100)
    idx=sorted([i for i in range(1,N) if i!=big],key=lambda i:-st[i,4])[:keep]
    info[n]=[]
    for k,i in enumerate(idx):
        c=crop(im,l==i,4,True);save(c,f'p-{n}-{k}',260);info[n].append(c.shape[1::-1])
    # scoop-only recolours from pistachio
    if n=='pistachio':
        bgr=sc[:,:,:3];lab=cv2.cvtColor(bgr,cv2.COLOR_BGR2LAB).astype(np.float32)
        L=lab[...,0];m=sc[:,:,3]>0;mu=L[m].mean();sd=L[m].std()
        for name,(Lm,Ls,A,B) in {'chocolate':(78,1.05,145,152),'vanilla':(236,0.75,129,150),'strawberry':(190,0.85,158,140)}.items():
            o=lab.copy();o[...,0]=np.clip((L-mu)*Ls+Lm,0,255);o[...,1]=A+(lab[...,1]-lab[...,1][m].mean())*.3;o[...,2]=B+(lab[...,2]-lab[...,2][m].mean())*.3
            rgb=cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
            save(np.dstack([rgb,sc[:,:,3]]),f'scoop-{name}',900)
print(json.dumps(info))
