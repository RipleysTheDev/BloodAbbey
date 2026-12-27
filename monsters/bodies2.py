import math
W=lambda bits,sway=0,la=0,lb=0,drop=0,mir=0,shift=0:f'ART_WHEN, {bits}, {sway}, {la}, {lb}, {drop}, {mir}, {shift}\n'
F='ART_FUSE, 1\n'; E='ART_FUSE, 0\n'
q=lambda v:max(0,min(255,round(v)))
def C(c,up,*p,op='LIMB'):
    return ''.join(f'{op} + {c}, {q(a[0])}, {q(a[1])}, {q(a[2]*4)}, {q(b[0])}, {q(b[1])}, {q(b[2]*4)}, {q(up*4)}\n' for a,b in zip(p,p[1:]))
def P(c,up,*p): return C(c,up,*p,op='PAIR')
def mirror(p): return [(64-a[0],)+tuple(a[1:]) for a in p]
def maw(cx,cy,rx,ry,n,l,r=.5,turn=0):
    o=''
    for k in range(n):
        a=math.tau*(k+turn)/n; u,v=math.cos(a),math.sin(a)
        o+=C('BONE',0,(cx+u*rx,cy+v*ry,r),(cx+u*max(rx-l,0),cy+v*max(ry-l,0),0))
    return F+o+E
def ring(c,up,cx,cy,rx,ry,r,n=10):
    p=[(cx+math.cos(math.tau*k/n)*rx,cy+math.sin(math.tau*k/n)*ry,r) for k in range(n+1)]
    return C(c,up,*p)
def eye(x,y): return f'LIMB + INK, {x}, {y}, 6, {x}, {y}, 6\nLIMB + AMBER, {x}, {y}, 2, {x}, {y}, 2\n'
def live(name,nxt,t):
    global s
    i,j=part(name,nxt); s=s[:i]+'    // '+name+'\n'+rows(t+'\nART_NEXT')+s[j:]
def fist(c,x,y,d=1,up=0):
    o=C(c,up,(x-1.5,y,3.6),(x+1.5,y,3.6))
    for k in range(4): o+=C(c,up+1.5,(x-4+k*2.6,y+1*d,1.5),(x-4+k*2.6,y+4*d,1.2))
    return o
def nails(x,y,d=1): return ''.join(C('INK',0,(x-4+k*2.6,y+5*d,.7),(x-4.6+k*2.6,y+7*d,0)) for k in range(4))
def pool(): return 'DISC + OXBLOOD, 33, 60, 112, 12\nDISC + INK, 35, 61, 70, 6\n'

# --- Thornling: a knuckle-walking brute, all back and forearm, thorns bursting out of the hump
A='ART_SEA'
def b_arm(m,bits,la,lb,pose):
    if pose=='walk':
        p=[(16,20,7.5),(9,32,4.8),(8,39,5.8),(10,49,3.6)]; f=(10,53,1)
        st=C('GORE',6.2,(20,18,1),(14,24,1.5),(10,30,.7))+C(A,6.4,(14,16,1.6),(10,23,2.2),(8,29,1))+C(A,5.6,(18,22,1.2),(13,28,1.7),(11,32,.8))+C('GORE',5,(6.5,34,.7),(6,40,1.2),(8,47,.5))+C(A,5,(9,34,1),(9,40,1.9),(10,48,.7))+C(A,4.4,(12,36,.8),(12,42,1.3),(12,48,.5))
    else:
        p=[(16,20,7.5),(6,19,5),(5,13,5),(9,7,3.4)]; f=(11,6,-1)
        st=C('GORE',6,(19,17,1),(12,16,1.5),(7,17,.7))+C(A,6,(18,21,1.2),(11,21,2),(6,20,.8))+C(A,5,(3,18,1),(3.5,13,1.8),(7,8,.7))+C('GORE',4.6,(7,18,.7),(7,13,1.1),(9,8,.5))
    return W(bits,0,la,lb,0,m)+F+C(A,0,*p)+st+fist(A,*f,1)+E+nails(*f)
def b_leg(m,la,lb): return W('ART_LIVE',0,la,lb,0,m)+F+C(A,0,(26,41,6),(21,49,4.6),(24,57,2.6),(21,61,2.4))+C(A,5,(24,40,1.2),(20,46,1.8),(20,51,.8))+C('GORE',4.8,(28,43,.8),(24,48,1.3),(22,53,.6))+C(A,0,(21,61,2),(16,62,1.5))+E
def thorn(*p): return C('BRIAR',0,*p)
body=F+C(A,0,(21,21,9),(32,17,10.5),(43,21,9))+C(A,0,(32,26,12),(32,34,9),(32,42,7))
for k in range(5): body+=P('GORE' if k%2 else A,10.4,(31,25+k*2,1),(26,24+k*2.6,1.5),(21+k*.9,20+k*3.2,.9))
for k in range(3): body+=P(A,8,(30,36+k*3,1.7),(26,35+k*3,1.2))
body+=E+'DISC + INK, 36, 35, 20, 24\n'+F+''.join(C('BONE',0,(31,30.6+k*2.6,.5),(35,31.5+k*2.6,.8),(40,30+k*2.6,.5)) for k in range(4))+E
def b_head(open_):
    o=F+C(A,4,(32,17,5.4),(32,21,5))+P(A,8,(26.5,17,1.5),(31,19.6,1.3))+P(A,5,(27,22,1.8),(28,27+open_*2,1.8),(32,28.5+open_*3,1.6))+C(A,8.5,(32,19,1),(32,22,1.2))+E
    o+=P('INK',0,(29,20.4,1.4),(29.6,20.8,1.2))
    o+=f'DISC + INK, 32, {25+open_}, {15+open_*3}, {7+open_*8}\n'+(f'DISC + OXBLOOD, 32, {27+open_}, 8, 6\n' if open_ else '')
    o+=F
    for k,l in enumerate((2,1.2,1.6,1.1,2.2)): o+=C('BONE',0,(28.6+k*1.7,23.6,.45),(28.8+k*1.6,24+l+open_,0))
    for k,l in enumerate((2.6,1,1.2,2.4)): o+=C('BONE',0,(29.4+k*1.8,27.2+open_*3,.5),(29.2+k*1.9,27-l+open_*2.4,0))
    return o+E
back=W('ART_LIVE')+F+''.join(thorn(*p) for p in [
 [(20,18,2.2),(12,10,1.5),(9,2,.2)],[(26,12,2.4),(22,5,1.4),(23,0,.2)],[(31,10,2),(32,4,1.1),(30,0,.2)],
 [(38,12,2.6),(43,5,1.6),(42,0,.2)],[(44,17,2),(52,10,1.3),(56,3,.2)],[(17,21,1.6),(7,17,1),(2,11,.2)],[(47,21,1.6),(57,20,1),(62,14,.2)]])+E
live('Thornling','Lamprey Monk',back+b_leg(0,253,0)+b_leg(1,0,253)+W('ART_LIVE')+body
 +b_arm(0,'ART_CALM',0,253,'walk')+b_arm(1,'ART_CALM',253,0,'walk')+b_arm(0,'ART_ATTACK',0,0,'up')+b_arm(1,'ART_ATTACK',0,0,'up')
 +W('ART_CALM',0,1,0)+b_head(0)+W('ART_ATTACK')+b_head(1)
 +W('ART_WALK',0,1,0)+P('AMBER',0,(29.6,20.6,.4),(29.6,20.6,.4))+W('ART_ATTACK')+P('AMBER',0,(29.6,20.6,.6),(29.6,20.6,.6))
 +W('ART_LIVE')+'OUTLINE\n'
 +W('ART_DEAD')+pool()+F+C(A,0,(16,56,6),(28,53,8),(42,55,7))+C('BRIAR',0,(24,48,2),(21,40,1.2),(23,34,.2))+C('BRIAR',0,(33,47,2),(36,39,1.2),(34,34,.2))+C('BRIAR',0,(41,50,1.6),(48,43,1),(49,38,.2))
 +C(A,2,(16,55,4.5),(8,58,3.6),(4,60,2.5))+C('GORE',4,(22,52,1.2),(34,56,1.2))+C('GORE',4,(26,49,1.2),(38,54,1.2))+C(A,3,(47,56,4),(52,57,4))+E+P('INK',0,(50,57,1),(50,57,1))+'LIMB + INK, 49, 60, 2, 54, 60, 2\nOUTLINE\n')

# --- Lamprey Monk: starved tall, ribs like a cage, the whole head one sucking wound
B='FLESH'
def m_arm(m,bits,la,lb,up):
    p=[(22,20,2.8),(15,29,1.7),(13,33,2.1),(18,44,1.3)] if not up else [(22,20,2.8),(12,22,1.8),(9,20,2.1),(7,9,1.3)]
    x,y,d=(18,46,1) if not up else (7,7,-1)
    return W(bits,0,la,lb,0,m)+F+C(B,0,*p)+C(B,1.6,(p[0][0]-1,p[0][1]+1,1),(p[1][0],p[1][1],.7))+C(B,0,(x,y-d,1.7),(x,y+d,1.8))+''.join(C(B,.5,(x-1.6+k*1.6,y+d,.8),(x-2.4+k*2.4,y+4*d,.6),(x-1.6+k*1.6,y+6*d,.3)) for k in range(3))+E
robe=F+''.join(C('ROBE',a,(32+(x-32)*.45,39,2.6),(32+(x-32)*.8,49,2.8),(x,e,.6)) for x,e,a in [(18,58,0),(22,63,1),(26,60,2),(30,63,1.4),(34,57,2.4),(38,63,1),(42,61,2),(46,59,0)])+C('LEATHER',4,(25,38,1),(32,40,1.2),(39,38,1))+E
cowl=F+C('ROBE',0,(21,19,4),(24,10,4),(32,5,4),(40,10,4),(43,19,4))+C('ROBE',0,(20,21,4),(17,31,2),(19,40,.6))+C('ROBE',0,(44,21,4),(47,33,2),(45,43,.6))+E
chest=F+C(B,0,(32,20,6),(32,27,6.6),(32,33,4),(32,39,4))+C(B,0,(22,20,2.6),(32,19,3),(42,20,2.6))+P(B,3.4,(31,21,.9),(23,19,1))
for k in range(5): chest+=P(B,4.6-k*.4,(31,23+k*2.4,.6),(26.5+k*.4,23.6+k*2.6,.8),(25.5+k*.8,26+k*2.4,.6))
chest+=C('GORE',5.2,(32,21,.8),(32,34,.5))+E
def m_head(rx,ry,cy,hot):
    o=F+C(B,1,(32,21,3),(32,cy+2,3.6))+ring(B,3,32,cy,rx,ry,2.1)+ring('GORE',4.6,32,cy,rx-1.4,ry-1.6,.8)+E
    o+=f'DISC + INK, 32, {q(cy)}, {q((rx-1)*4)}, {q((ry-1)*4)}\n'
    if hot: o+=f'DISC + OXBLOOD, 32, {q(cy)}, {q((rx-3)*4)}, {q((ry-4)*4)}\nDISC + HOT, 32, {q(cy)}, 6, 10\n'
    return o+maw(32,cy,rx-.8,ry-.8,14,2.6)+maw(32,cy,rx-2.6,ry-3,9,1.6,.4,.5)
drool=C('GORE',0,(30,20,.6),(30,27,.2))+C('GORE',0,(34,20,.7),(35,31,.2))
live('Lamprey Monk','Bell Golem',W('ART_LIVE')+cowl+W('ART_LIVE',0,254,1)+robe+W('ART_LIVE')+chest
 +m_arm(0,'ART_CALM',0,254,0)+m_arm(1,'ART_CALM',254,0,0)+m_arm(0,'ART_ATTACK',0,0,1)+m_arm(1,'ART_ATTACK',0,0,1)
 +W('ART_CALM',0,1,0)+m_head(5,6.5,12,0)+drool+W('ART_ATTACK')+m_head(8,10,13,1)+W('ART_LIVE')+'OUTLINE\n'
 +W('ART_DEAD')+pool()+F+C('ROBE',0,(12,57,3),(24,54,5.5),(38,56,5))+C('ROBE',1,(18,56,3),(6,61,1))+C('ROBE',2,(26,56,3),(14,62,1))+C(B,2,(36,52,3),(30,44,1.6),(24,47,1.3),(20,45,1))+''.join(C('BONE',3,(33+k*2.6,50,.6),(35+k*2.6,57,.6)) for k in range(4))+ring(B,2,51,56,5,4.4,1.8)+E+'DISC + INK, 51, 56, 17, 14\n'+maw(51,56,4.4,3.8,11,2)+'OUTLINE\n')

# --- Leech Hound: skinless, low and heavy, its face split four ways
H='OXBLOOD'
def h_leg(m,la,lb): return W('ART_CALM',0,la,lb,0,m)+F+C(H,0,(20,31,7.5),(13,41,4.4),(16,52,2.8),(14,59,3.2))+C('GORE',6.2,(20,26,.9),(15,33,1.6),(12,40,.7))+C(H,6.4,(16,28,1),(12,34,1.8),(11,40,.8))+C('GORE',5.8,(23,31,.9),(18,37,1.4),(14,42,.6))+C('GORE',3.4,(12,42,.6),(13,47,1),(15,53,.5))+C(H,3.4,(15,42,.6),(16,47,1),(17,52,.5))+''.join(C(H,1,(11+k*3,59,1.6),(9.5+k*3.4,61.4,1.3)) for k in range(3))+E+''.join(C('INK',0,(9+k*3.4,61.6,.7),(7.6+k*3.5,63,.2)) for k in range(3))
def h_reach(m): return W('ART_ATTACK',0,0,0,0,m)+F+C(H,0,(20,30,7.5),(9,34,4.6),(6,25,3),(7,20,3.2))+C('GORE',6.2,(20,25,.9),(14,29,1.6),(9,31,.7))+C(H,6.2,(21,31,1),(15,34,1.7),(9,35,.7))+C('GORE',3.6,(6,32,.6),(5,27,1.1),(6,21,.5))+''.join(C(H,1,(4.5+k*2.8,19,1.5),(3.5+k*3.2,15.6,1.1)) for k in range(3))+E+''.join(C('INK',0,(3.5+k*3.2,15.4,.7),(2.6+k*3.4,12.4,.1)) for k in range(3))
def h_hind(m,la,lb): return W('ART_LIVE',0,la,lb,0,m)+F+C(H,0,(25,38,5),(22,48,3.2),(26,56,2),(24,60,2.2))+C('GORE',2,(23,40,1),(22,48,.7))+E
trunk=F+C(H,0,(22,28,9),(32,22,11),(42,28,9))+C(H,0,(32,32,12),(32,42,8))
for k in range(5): trunk+=P('GORE' if k%2 else H,9.5,(31,13+k*3.2,.9),(24-k*.6,16+k*3.6,1.4),(18-k*.2,21+k*3.6,.9))
for k in range(3): trunk+=P('BONE',2.5,(27,41+k*2.6,.5),(23.5+k,38+k*2.6,.7))
trunk+=E
spine=F+''.join(C('BONE',0,(x,y,1.8),(x+dx*.5,y-h*.6,1.1),(x+dx,y-h,.1)) for x,y,dx,h in [(21,19,-5,11),(26,14,-4,11),(32,12,1,12),(38,14,4,10),(44,19,6,12)])+E
def h_calm():
    o=F+C(H,5,(32,26,6.4),(32,34,5.6),(32,42,4.2))+P('GORE',9.6,(28,24,1.2),(28.5,34,1),(31,43,.8))+P(H,10,(26.5,27,1.3),(31,30.4,1.2))+P(H,6,(27,36,2),(29,45,1.7))+E
    o+='LIMB + INK, 32, 34, 5, 32, 47, 6\nPAIR + INK, 32, 40, 4, 26, 43, 2\n'+F
    for k in range(6): o+=P('BONE',0,(29.8,35+k*2,.45),(32.2,35.8+k*2.1,0))
    return o+P('BONE',0,(28,41,.5),(27.6,46,0))+P('BONE',0,(26,42,.4),(25.6,45,0))+E+P('INK',0,(28.6,30.6,1.3),(29.4,31,1.1))+P('INK',0,(26.6,33.6,.9),(26.6,33.6,.9))
def h_bite():
    pet=[(20,24),(44,24),(18,46),(46,46)]
    o=F+C(H,2,(32,28,7),(32,38,7))+''.join(C(H,5,(32,35,4.6),((32+x)/2,(35+y)/2,4),(x,y,1.4))+C('GORE',9,(32,35,1.6),((32+x)/2,(35+y)/2,1.4),(x,y,.4)) for x,y in pet)+E+'DISC + INK, 32, 35, 22, 24\nDISC + OXBLOOD, 32, 36, 12, 14\nDISC + INK, 32, 36, 6, 9\n'
    o+=F
    for x,y in pet:
        dx,dy=(x-32),(y-35); L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
        for k in range(4):
            t=5+k*2.6; w=3-k*.5
            for sg in (-1,1): o+=C('BONE',0,(32+ux*t-uy*w*sg,35+uy*t+ux*w*sg,.55),(32+ux*(t-1),35+uy*(t-1),0))
    return o+E+maw(32,35,5,5.4,10,1.8)
live('Leech Hound','Cage Walker',W('ART_LIVE')+spine+h_hind(0,0,254)+h_hind(1,254,0)+W('ART_LIVE')+trunk+h_leg(0,253,0)+h_leg(1,0,253)+h_reach(0)+h_reach(1)
 +W('ART_CALM',0,1,0)+h_calm()+W('ART_WALK',0,1,0)+P('AMBER',0,(29,31,.5),(29,31,.5))+W('ART_ATTACK')+h_bite()+W('ART_LIVE')+'OUTLINE\n'
 +W('ART_DEAD')+pool()+F+C(H,0,(16,55,6),(30,51,8.5),(42,55,6))+''.join(C('GORE',4,(18+k*4,47+k*.5,.9),(20+k*4,56,.9)) for k in range(6))+''.join(C('BONE',5.5,(27+k*3,46+k*.4,.6),(29+k*3,54,.7)) for k in range(4))+C(H,0,(15,53,4),(8,46,2),(4,49,1.8))+C(H,3,(44,56,4.5),(53,58,3))+C(H,3,(46,54,3),(54,51,2))+E+'LIMB + INK, 47, 57, 4, 56, 55, 1\n'+C('BONE',0,(49,54,.6),(49,56,0))+C('BONE',0,(52,53,.6),(52,56,0))+C('BONE',0,(50,59,.6),(50,57,0))+'OUTLINE\n')
