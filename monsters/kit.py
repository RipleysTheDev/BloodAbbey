# Shared sculpting tools; every body below is its own.
def M(c,g,*p,k=.8):
    "a limb with torn muscle strands along it"
    o=C(c,0,*p)
    for a,b in zip(p,p[1:]):
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
        for sd,col in ((-.45,c),(.4,g)):
            ra,rb=a[2],b[2]; rm=(ra+rb)/2
            o+=C(col,rm*k,(a[0]+nx*ra*sd,a[1]+ny*ra*sd,max(.3,ra*.16)),((a[0]+b[0])/2+nx*rm*sd,(a[1]+b[1])/2+ny*rm*sd,max(.5,rm*.36)),(b[0]+nx*rb*sd,b[1]+ny*rb*sd,max(.25,rb*.14)))
    return o
def fan(c,root,tips,r0=2,r1=1.4,n=3,up=0):
    "stretched skin between tips"
    o=''
    for a,b in zip(tips,tips[1:]):
        for k in range(n):
            t=k/n; sag=math.sin(math.pi*t)*.12
            x=a[0]+(b[0]-a[0])*t; y=a[1]+(b[1]-a[1])*t
            o+=C(c,up,(root[0],root[1],r0),(x+(root[0]-x)*sag,y+(root[1]-y)*sag,r1))
    return o
def talon(c,x,y,n=3,w=2.4,l=3.5,d=1,cl='INK',r=1.2):
    "short clawed paw: call inside no body"
    o=F
    for k in range(n):
        u=k-(n-1)/2; o+=C(c,.4,(x+u*w*.6,y,r*1.3),(x+u*w*1.15,y+l*.55*d,r))
    o+=E+F
    for k in range(n):
        u=k-(n-1)/2; o+=C(cl,0,(x+u*w*1.15,y+l*.6*d,r*.6),(x+u*w*1.4,y+l*1.1*d,.1))
    return o+E
def glow(*p,c='AMBER',r=.5): return ''.join(C(c,0,(x,y,r),(x,y,r)) for x,y in p)
def hole(x,y,rx,ry,c='INK'): return f'DISC + {c}, {q(x)}, {q(y)}, {q(rx*4)}, {q(ry*4)}\n'
def fangs(x0,x1,y,l,n,r=.5,d=1,bow=0):
    o=F
    for k in range(n):
        t=k/(n-1); x=x0+(x1-x0)*t; e=y-bow*math.sin(math.pi*t); o+=C('BONE',0,(x,e,r),(x+(.3 if k%2 else -.3),e+d*l*(1 if k%2==0 else .62),0))
    return o+E
def skull(c,x,y,r,up=0,jaw=0):
    "small skull; call inside no body"
    o=F+C(c,up,(x,y-r*.2,r),(x,y,r*.95))+C(c,up,(x-r*.35,y+r*.95+jaw,r*.4),(x+r*.35,y+r*.95+jaw,r*.4))+C(c,up+r*.75,(x-r*.8,y-r*.1,r*.22),(x-r*.15,y+r*.12,r*.2))+C(c,up+r*.75,(x+r*.8,y-r*.1,r*.22),(x+r*.15,y+r*.12,r*.2))+E
    o+=C('INK',0,(x-r*.42,y+r*.2,r*.27),(x-r*.38,y+r*.3,r*.25))+C('INK',0,(x+r*.42,y+r*.2,r*.27),(x+r*.38,y+r*.3,r*.25))
    return o+C('INK',0,(x-r*.38,y+r*.9+jaw*.5,r*.12+jaw*.4),(x+r*.38,y+r*.9+jaw*.5,r*.12+jaw*.4))
def heap(c,g,*p,extra=''):
    o=pool()+F+C(c,0,*p)
    for k,(a,b) in enumerate(zip(p,p[1:])): o+=C(g,(a[2]+b[2])*.42,(a[0],a[1]-a[2]*.2,.8),(b[0],b[1]-b[2]*.3,.9))+C(c,(a[2]+b[2])*.42,(a[0]+1,a[1]+a[2]*.3,1),(b[0],b[1]+b[2]*.2,1.2))
    return W('ART_DEAD')+o+E+extra+'OUTLINE\n'
LIVE=W('ART_LIVE'); ATT=W('ART_ATTACK'); CALM=W('ART_CALM')
def both(fn,bits,la,lb,*a): return W(bits,0,la,lb)+fn(*a)+W(bits,0,lb,la,0,1)+fn(*a)
