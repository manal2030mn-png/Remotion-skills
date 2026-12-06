import cv2, numpy as np, sys, os
D=os.path.dirname(os.path.abspath(__file__))
def cut(name):
    im=cv2.imread(f'{D}/{name}.png')[:,:,:3]
    h,w=im.shape[:2]
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32)
    # fit poly bg on a downsampled grid using robust iterations
    s=8;sm=cv2.resize(lab,(w//s,h//s),interpolation=cv2.INTER_AREA);hh,ww=sm.shape[:2]
    yy,xx=np.mgrid[0:hh,0:ww];X=(xx/ww).ravel();Y=(yy/hh).ravel()
    A=np.stack([np.ones_like(X),X,Y,X*X,X*Y,Y*Y,X**3,X*X*Y,X*Y*Y,Y**3],1)
    P=sm.reshape(-1,3);keep=np.ones(len(P),bool)
    for it in range(6):
        coef,_,_,_=np.linalg.lstsq(A[keep],P[keep],rcond=None)
        bg=A@coef;d=P-bg
        dist=np.sqrt(.15*d[:,0]**2+d[:,1]**2+d[:,2]**2)
        keep=dist<np.percentile(dist[keep],70)+1.5
    Yf,Xf=np.mgrid[0:h,0:w];Xf=Xf/w;Yf=Yf/h
    Af=np.stack([np.ones_like(Xf),Xf,Yf,Xf*Xf,Xf*Yf,Yf*Yf,Xf**3,Xf*Xf*Yf,Xf*Yf*Yf,Yf**3],-1)
    bgf=Af@coef;d=lab-bgf
    # darkening by shadow: allow negative L with small chroma; count L only when chroma differs or strongly brighter/darker
    wL=np.where(d[...,0]<0,.03,.12)
    dist=np.sqrt(wL*d[...,0]**2+d[...,1]**2+d[...,2]**2)
    a=np.clip((dist-8)/8,0,1)
    a=cv2.GaussianBlur(a,(0,0),1.0)
    m=(a>.5).astype(np.uint8)
    n,lbl,st,cen=cv2.connectedComponentsWithStats(m,8)
    big=1+np.argmax(st[1:,cv2.CC_STAT_AREA])
    # fill holes of main scoop
    main=(lbl==big).astype(np.uint8)
    ff=main.copy();cv2.floodFill(ff,None,(0,0),1);holes=(ff==0)
    a[holes]=1
    hull=cv2.convexHull(cv2.findNonZero(main));hm=np.zeros_like(main);cv2.fillConvexPoly(hm,hull,1)
    hm=cv2.erode(hm,np.ones((9,9),np.uint8));a[hm>0]=1
    x0,y0,w0,h0,_=st[big];dome=np.zeros_like(main);cv2.fillConvexPoly(dome,hull,1);dome=cv2.erode(dome,np.ones((3,3),np.uint8));dome[int(y0+h0*.68):,:]=0
    # drop weak/haze components
    for i in range(1,n):
        if i==big: continue
        r=(lbl==i)
        if st[i,cv2.CC_STAT_AREA]<60 or dist[r].max()<22 or dist[r].mean()<16: a[cv2.dilate(r.astype(np.uint8),np.ones((5,5),np.uint8))>0]=0
    # kill floor shadow band + weak haze outside the scoop
    x,y,ww2,hh2,_=st[big];bot=y+hh2
    band=np.zeros_like(a,bool);band[int(bot-hh2*.12):,:]=True;band[hm>0]=False
    a[band&(dist<34)]=0
    outside=hm==0
    a[outside&(dist<15)]=0
    a=np.maximum(a,cv2.GaussianBlur(dome.astype(np.float32),(0,0),1.2))
    a[hm>0]=1
    out=np.dstack([im,(a*255).astype(np.uint8)])
    cv2.imwrite(f'{D}/{name}_cut.png',out)
    comps=[(i,st[i]) for i in range(1,n) if i!=big and st[i,cv2.CC_STAT_AREA]>=800]
    print(name,'main',st[big],'parts',len(comps))
    return out,lbl,big,st
if __name__=='__main__':
    for n in sys.argv[1:]: cut(n)
