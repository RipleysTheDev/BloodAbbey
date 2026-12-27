# Thorn Abbess: a flayed saint grown out of a heap of living briar, crowned with it
br='BRIAR'; fl='FLESH'
root=lambda *p:C(br,0,*p)
thick=F+root((32,46,8),(20,54,6),(6,59,3),(0,62,.8))+root((32,46,8),(44,54,6),(58,58,3),(63,62,.8))+root((30,50,7),(24,60,4),(14,63,1))+root((34,50,7),(40,60,4),(50,63,1))+C(br,3,(32,48,6),(32,60,5),(30,63,2))+C('OXBLOOD',7,(24,50,1),(16,57,1.2),(8,60,.4))+C('OXBLOOD',7.4,(38,49,1),(46,57,1.4),(54,60,.4))+C(br,6,(20,48,1.6),(32,54,2),(45,49,1.6))+C(br,7,(18,56,1.5),(33,59,1.8),(48,56,1.5))+''.join(C('BONE',5,(x,y,.9),(x+d,y-5,0)) for x,y,d in [(12,56,-3),(20,52,-2),(26,56,1),(38,55,-1),(45,52,2),(53,56,3)])+E
halo=F+''.join(C(br,0,(32+math.sin(a)*7,14-math.cos(a)*7,2),(32+math.sin(a+.1)*13,14-math.cos(a+.1)*11,1.2),(32+math.sin(a+.25)*19,14-math.cos(a+.25)*(13.6),.1)) for a in (-1.9,-1.4,-.9,-.45,0,.45,.9,1.4,1.9))+E
ts=F+C(fl,0,(25,27,4.4),(39,27,4.4))+C(fl,0,(32,30,6.4),(32,38,4.4),(32,46,5))+''.join(P(fl,6-k*.3,(30.4,33+k*2.1,.5),(26.6+k*.4,34+k*2.2,.8)) for k in range(5))+P('GORE',6.4,(31,26,1),(27,27,1.6),(25,31,.8))+C('OXBLOOD',7,(32,24,1),(32,42,1.4))+C(br,7.6,(24,30,1),(33,35,1.1),(40,31,1))+C(br,6.6,(26,41,1),(33,38,1.2),(39,43,1))+E
arm1=F+M(fl,'GORE',(23,27,3.4),(12,33,2.4),(8,44,1.8))+C(br,2.4,(20,26,.8),(13,36,1),(7,40,.8))+E+talon(fl,8,46,4,1.7,5,r=.7)
arm2=F+M(fl,'GORE',(23,27,3.4),(11,24,2.4),(6,13,1.8))+C(br,2.4,(20,30,.8),(11,20,1),(5,16,.8))+E+talon(fl,6,11,4,1.7,5,-1,r=.7)
def abh(o_):
    s=F+C('SMOKE',0,(25,14,3),(25,24,2.4))+C('SMOKE',0,(39,14,3),(39,24,2.4))+C(fl,3,(32,12,4.8),(32,18,4))+C(fl,8,(27.8,13,.9),(31.4,15.4,.8))+C(fl,8,(36.2,13,.9),(32.6,15.4,.8))+C(br,8,(26.6,9.6,1),(32,10.6,1.2),(37.4,9.6,1))+C('GORE',8.6,(29,11,.5),(28.6,20,.4))+C('GORE',8.6,(35,11,.5),(35.8,21,.4))+E
    s+=C('INK',0,(29.4,15.8,1.2),(30,16.6,.9))+C('INK',0,(34.6,15.8,1.2),(34,16.6,.9))+glow((29.8,16),(34.2,16),c='HOT',r=.6)
    return s+(C('INK',0,(32,18,.9),(32,29,2.4))+C('GORE',0,(32,22,.5),(32,28,1.2))+fangs(30.4,30.4,19,2,2,.5)+F+''.join(C('BONE',0,(32+sd*(1.6+k*.3),19+k*2,.55),(32-sd*.2,20+k*2,0)) for k in range(5) for sd in (-1,1))+E if o_ else C('INK',0,(30,20,.6),(34,20,.6))+F+''.join(C('BRIAR',0,(30+k*1.3,18.6,.35),(30+k*1.3,21.4,.35)) for k in range(4))+E)
live('Thorn Abbess','Organ Colossus',LIVE+halo+W('ART_LIVE',1)+thick+LIVE+ts+both(lambda:arm1,'ART_CALM',0,254)+both(lambda:arm2,'ART_ATTACK',0,0)+CALM+abh(0)+ATT+abh(1)+LIVE+'OUTLINE\n'
 +heap(br,'OXBLOOD',(6,60,3),(20,56,5),(34,54,6),(48,57,5),(60,61,2),extra=F+C(fl,5,(26,50,3.6),(38,49,4))+''.join(C('BONE',9,(27+k*2.6,47,.5),(28.6+k*2.6,53,.6)) for k in range(4))+C(fl,5,(24,50,1.6),(14,46,1.3),(9,51,1))+C(fl,5,(47,51,3.4),(49,53,3))+''.join(C(br,2,(x,54,1.4),(x+d,44,.1)) for x,d in ((18,-3),(33,-4),(43,1),(54,3)))+E+C('INK',0,(47,53,.8),(47,53,.8))+C('INK',0,(50,53,.8),(50,53,.8))))
# Organ Colossus: a headless choir-beast, pipes rammed through its lungs, singing from the chest
oc='OXBLOOD'
pipes=F+''.join(C('STEEL' if k%2 else 'BRONZE',0,(x,26,2.6),(x+(x-32)*.12,t,2.6))+C('BRASS',1.6,(x+(x-32)*.12-1.8,t+2,.9),(x+(x-32)*.12+1.8,t+2,.9)) for k,(x,t) in enumerate([(13,16),(18,9),(24,5),(30,3),(36,6),(42,4),(48,10),(52,17)]))+E+''.join(hole(x+(x-32)*.12,t-1,1.5,1) for x,t in [(13,16),(18,9),(24,5),(30,3),(36,6),(42,4),(48,10),(52,17)])
tr=F+C(oc,0,(18,28,8),(32,25,9),(46,28,8))+C(oc,0,(22,38,8),(42,38,8))+C(oc,0,(28,47,6),(36,47,6))+''.join(P('GORE' if k%2 else oc,9,(31,20+k*1.6,.8),(23-k*.5,20+k*2,1.4),(14,24+k*3,.8)) for k in range(4))+P(oc,7.6,(24,46,1.2),(18,40,1.8),(14,33,1))+E
def chest3(o_):
    s=hole(32,36,11,4.4+o_*3.6)+hole(32,37,8,2.4+o_*3,'OXBLOOD')+(hole(32,37,4.4,2.8,'HOT') if o_ else '')
    return s+fangs(22.4,41.6,33-o_*2.4,4.4,10,.8,1,1.6)+fangs(23.6,40.4,40.6+o_*3,4,9,.8,-1,-1.6)
eyes=C('INK',0,(22,26,1.7),(25,27.4,1.3))+C('INK',0,(42,26,1.7),(39,27.4,1.3))+C('INK',0,(28,23,1),(29,23.6,.8))+C('INK',0,(36,23,1),(35,23.6,.8))+glow((23.4,26.6),(40.6,26.6),r=.8)+glow((28.5,23.3),(35.5,23.3),r=.5)
oarm=F+M(oc,'GORE',(12,28,6.4),(5,40,4.4),(8,50,4.6))+C('BRONZE',5,(3,45,1.2),(12,46,1.2))+E+talon(oc,8,53,3,3.4,6,r=1.5)
oarm2=F+M(oc,'GORE',(12,28,6.4),(5,21,4.4),(6,12,4.4))+C('BRONZE',5,(2,16,1.2),(10,16,1.2))+E+talon(oc,6,9,3,3.2,6,-1,r=1.5)
oleg=F+M(oc,'GORE',(26,48,5),(21,54,4),(23,60,3))+E+talon(oc,22,59,3,3,4,r=1.3)
live('Organ Colossus','Drowned Bishop',LIVE+pipes+both(lambda:oleg,'ART_LIVE',254,0)+LIVE+tr+eyes+CALM+chest3(0)+ATT+chest3(1)+both(lambda:oarm,'ART_CALM',254,0)+both(lambda:oarm2,'ART_ATTACK',0,0)+LIVE+'OUTLINE\n'
 +heap(oc,'GORE',(12,56,5),(26,53,9),(42,54,8),(52,58,4),extra=F+''.join(C(c,3,(x,50,2.2),(x+d,t,2.2)) for x,d,t,c in [(16,-8,42,'STEEL'),(24,-5,35,'BRONZE'),(32,1,32,'STEEL'),(40,6,37,'BRONZE'),(47,9,45,'STEEL')])+E+hole(35,57,9,2.6)+fangs(28,42,55.4,2.6,8,.6)))
# Drowned Bishop: bloated and split, eels where his bowels were
db='ART_SEA'
fat=F+C(db,0,(22,34,8),(32,30,9),(42,34,8))+C(db,0,(24,46,11),(40,46,11))+C(db,10,(20,38,1),(18,48,1.6),(24,57,.8))+C(db,10,(44,38,1),(46,48,1.6),(41,57,.8))+C('GORE',11,(31,33,.8),(29,42,1.2),(26,48,.6))+''.join(C('ROBE',a,(x,28,3),(x2,46,3.4),(x3,60,1.4)) for x,x2,x3,a in [(20,13,10,3),(44,51,54,3)])+C('BRASS',7,(21,28,.8),(16,46,.9),(14,59,.6))+C('BRASS',7,(43,28,.8),(48,46,.9),(50,59,.6))+E
def belly(o_):
    s=hole(33,47,5+o_*2,8)+hole(33,48,3+o_*2,6,'OXBLOOD')+F
    for k,(x,y) in enumerate([(22,60),(28,63),(35,62),(42,63),(46,58)] if not o_ else [(12,50),(20,62),(33,63),(46,62),(56,48)]): s+=C('VERDIGRIS' if k%2 else 'DUSK',k*.4,(33,46+k*.8,1.8),((33+x)/2+(2 if k%2 else -2),(47+y)/2,1.5),(x,y,.3))
    return s+E+F+''.join(C('BONE',0,(33+sd*(5+o_*2),42+k*3,.6),(33+sd*(2.4+o_),42.8+k*3,0)) for k in range(4) for sd in (-1,1))+E
def bh(o_):
    s=F+C('BONE',0,(27,14,2.6),(26,8,2.6),(30,1,.8))+C('BONE',0,(37,14,2.6),(38,8,2.6),(34,3,.8))+C('BONE',.6,(32,13,4),(32,8,3))+C('OXBLOOD',4.6,(32,13,.8),(32,5,.7))+C('BRASS',4,(26,14,1.2),(38,14,1.2))+E
    s+=F+C(db,3,(32,20,5.4),(32,25,5.6))+C(db,3,(27,27,3),(37,27,3))+C(db,9,(27,18,1.2),(31,20,1))+C(db,9,(37,18,1.2),(33,20,1))+E+hole(32,27+o_,4,1+o_*2.6)
    s+=F+''.join(C('MOSS',5,(28+k*2,25,.7),(27.4+k*2.2,31+(k%2)*3,.7),(28+k*2,35+(k*7)%5,.2)) for k in range(5))+E if not o_ else fangs(29,35,26,2.6,5,.5)+fangs(29.6,34.4,31,2.2,4,.5,-1)
    return s+C('INK',0,(28.8,21.4,1.5),(29.4,22,1.2))+C('INK',0,(35.2,21.4,1.5),(34.6,22,1.2))+glow((29.2,21.6),(34.8,21.6),c='PALE',r=.6)
barm=F+M('ROBE','ROBE',(18,31,4.6),(9,41,4))+C(db,1,(9,42,2.6),(9,48,2.4))+E+talon(db,9,50,4,1.8,3.6,r=.9)
barm2=F+M('ROBE','ROBE',(18,31,4.6),(8,25,4))+C(db,1,(7,23,2.6),(6,16,2.4))+E+talon(db,6,14,4,1.8,3.6,-1,r=.9)
live('Drowned Bishop','Candle Hydra',W('ART_LIVE',1)+fat+CALM+belly(0)+ATT+belly(1)+both(lambda:barm,'ART_CALM',0,254)+both(lambda:barm2,'ART_ATTACK',0,0)+W('ART_CALM',0,1,0)+bh(0)+ATT+bh(1)+LIVE+'OUTLINE\n'
 +heap(db,'GORE',(12,57,4),(26,53,9),(38,54,8),(48,57,4),extra=hole(28,53,6,3)+F+''.join(C('VERDIGRIS' if k%2 else 'DUSK',2,(28,53,1.6),((28+x)/2,50+k,1.4),(x,y,.3)) for k,(x,y) in enumerate([(8,61),(16,62),(26,62),(36,62),(12,46)]))+C(db,6,(48,55,3.6),(50,57,3.2))+C('BONE',2,(54,54,2.6),(60,53,1.6),(62,50,.3))+C('BRASS',6,(53,51,1),(54,58,1))+E+C('INK',0,(48,56,.8),(48,56,.8))))
# Candle Hydra: five throats of tallow and bone rising from one gutted trunk, each still alight
cw='BONE'
def neck(x0,y0,mx,my,x,y,r): return F+C(cw,0,(x0,y0,r+1.4),(mx,my,r),(x,y+3,r*.8))+C('GORE',r*.9,(x0,y0,.8),(mx,my,1),(x,y+4,.5))+''.join(C(cw,r*.7,(mx+(x-mx)*t-r*.8,my+(y-my)*t,.45),(mx+(x-mx)*t+r*.8,my+(y-my)*t+.6,.45)) for t in (.0,.35,.7))+E
def hh(x,y,r,o_): return f'FLAME, {q(x)}, {q(y-r+1)}, {q(min(y-r,r*2.2))}, {q(r*.8)}\n'+skull(cw,x,y,r,2,o_)+glow((x-r*.4,y+r*.25),(x+r*.4,y+r*.25),c='HOT',r=.55)+F+''.join(C(cw,2,(x+k*r*.7,y+r,.6),(x+k*r*.8,y+r+3+(k*3)%4,.4)) for k in (-1,1))+E
trk=F+C(cw,0,(20,52,8),(32,46,10),(44,52,8))+C(cw,0,(14,60,4),(50,60,4))+C('OXBLOOD',6,(22,44,1.4),(16,54,2),(12,61,1))+C('OXBLOOD',6,(42,44,1.4),(48,54,2),(52,61,1))+E+hole(32,53,7,7)+hole(32,54,5,5,'OXBLOOD')+F+''.join(P('BONE',2,(31,47+k*3,.5),(26,46+k*3,.9),(23,49+k*3,.6)) for k in range(4))+C('GORE',0,(31,50,2),(33,55,2.4),(31,60,1.2))+E
cl2=F+C(cw,0,(14,55,3.4),(8,59,2.6))+E+talon(cw,7,59.5,3,2.6,3.4,r=1)
def hy(o_): 
    return neck(22,46,10,38,8,24-o_*2,2.6)+hh(8,22-o_*2,4.2,o_*2)+neck(42,46,54,38,56,24-o_*2,2.6)+hh(56,22-o_*2,4.2,o_*2)+neck(26,42,19,30,19,15+o_,3)+hh(19,13+o_,4.6,o_*2)+neck(38,42,45,30,45,15+o_,3)+hh(45,13+o_,4.6,o_*2)
def hy2(o_): return neck(32,44,32,34,32,24+o_*3,4)+hh(32,20+o_*3,6.4,o_*3)
live('Candle Hydra','Rose Window',W('ART_CALM',1,254,0)+hy(0)+ATT+hy(1)+LIVE+trk+both(lambda:cl2,'ART_LIVE',0,0)+W('ART_CALM',0,0,254)+hy2(0)+ATT+hy2(1)+LIVE+'OUTLINE\n'
 +W('ART_DEAD')+pool()+F+C(cw,0,(20,54,6),(34,53,8),(44,56,5))+C('GORE',6.6,(24,50,1.4),(38,52,1.6))+C(cw,1,(18,54,2.6),(9,50,2),(6,56,1.8))+C(cw,2,(28,50,2.6),(24,42,2),(16,42,1.8))+C(cw,1,(44,54,2.6),(54,50,2),(58,56,1.8))+E+skull(cw,6,57,3.6)+skull(cw,14,43,3.6)+skull(cw,57,57,3.8)+skull(cw,37,56,4.8,8)+'OUTLINE\n')
# Rose Window: one lidless eye the size of a door, nailed in a wheel of iron and arms
iron='SLATE'
def rot(a,r): return (32+math.cos(a)*r,32+math.sin(a)*r)
spokes=F+''.join(C('BONE' if k%2 else iron,0,rot(a,20)+(2,),rot(a+.05,26)+(1.5,),rot(a+(.16 if k%2 else 0),31.5)+(.1,)) for k in range(16) for a in [math.tau*(k+.5)/16])+E
wheel=F+ring(iron,0,32,32,20,20,3.4,16)+''.join(C('BRONZE',3,rot(math.tau*k/8,18)+(1,),rot(math.tau*k/8,22.4)+(1.1,)) for k in range(8))+E
flesh2=F+''.join(C('GORE' if k%2 else 'OXBLOOD',0,rot(math.tau*k/18,17)+(1.9,),rot(math.tau*(k+.5)/18,10)+(1.4,)) for k in range(18))+''.join(C(c,2,rot(math.tau*(k+.3)/8,16.6)+(1.6,),rot(math.tau*(k+.3)/8,12.4)+(.8,)) for k,c in enumerate(('GLASS','AMBER','TEAL','ART_CORAL')*2))+E
def ball(o_):
    s=F+C('PALE' if 0 else 'BONE',0,(32,31,10.6),(32,33,10.6))+E
    s+=''.join(C('GORE',0,rot(a,10)+(.5,),rot(a+.2,7.4)+(.3,),rot(a+.05,5.4)+(.1,)) for a in [math.tau*k/11 for k in range(11)])
    s+=hole(32,32,5.4+o_*1.4,5.4+o_*1.4,'OXBLOOD')+hole(32,32,4.6+o_*1.4,4.6+o_*1.4,'HOT')+hole(32,32,3+o_,3+o_,'AMBER')+hole(32,32,.9 if not o_ else 1.6,3.6+o_*1.6)
    lid=0 if o_ else 3.4
    s+=F+C('OXBLOOD',5,(20,28,1.6),(25,22.6+lid,2.4),(32,21+lid,2.6),(39,22.6+lid,2.4),(44,28,1.6))+C('OXBLOOD',5,(20,36,1.6),(25,41.4-lid*.5,2.2),(32,43-lid*.5,2.4),(39,41.4-lid*.5,2.2),(44,36,1.6))+E
    return s+fangs(24,40,24.4+lid,2.8,8,.55,1,1.4)+fangs(24.6,39.4,40.4-lid*.5,2.4,7,.5,-1,-1.4)
live('Rose Window','Rain Mother',W('ART_LIVE',0,1,255)+spokes+wheel+flesh2+W('ART_CALM',0,1,255)+ball(0)+ATT+ball(1)+LIVE+'OUTLINE\n'
 +W('ART_DEAD')+pool()+F+''.join(C(iron,0,(32+math.cos(a)*24,56+math.sin(a)*6,2.4),(32+math.cos(a+.5)*24,56+math.sin(a+.5)*6,2.4)) for a in [math.tau*k/13 for k in range(12)])+''.join(C('BONE',0,(x,53,1.4),(x+d,43,.1)) for x,d in ((10,-5),(22,-3),(42,3),(54,5)))+E+F+C('BONE',2,(26,54,5.4),(36,54,5.8))+C('OXBLOOD',7,(22,50,1.6),(32,48,2),(41,51,1.6))+C('GORE',7,(24,56,.6),(34,58,.8))+E+hole(37,55,2.6,2.4,'OXBLOOD')+hole(37.4,55,1.1,1.6)+'OUTLINE\n')
# Rain Mother: the last thing in the abbey. A drowned queen of six arms, weeping blood through her hair
rm='BONE'
hair=F+''.join(C('OXBLOOD' if k%3 else 'DEEP',(k*5%4)*.6,(32+(k-8)*1.0,7+abs(k-8)*.5,2),(32+(k-8)*2.6,24,2.2),(32+(k-8)*3.3,46,1.9),(32+(k-8)*3.5,62-(k*7)%6,.5)) for k in range(17))+E
gown=F+''.join(C('DEEP' if k%2 else 'OXBLOOD',(k*3)%4*.5,(32+(k-4)*1.4,40,3),(32+(k-4)*3.4,52,3.2),(32+(k-4)*4.4,62,2)) for k in range(9))+E
rt=F+C(rm,0,(24,26,3.4),(40,26,3.4))+C(rm,0,(32,28,5.6),(32,36,4),(32,43,3.4))+E+hole(32,34,3.4,6)+hole(32,35,2,4,'GORE')+F+''.join(P(rm,2,(30.8,28.6+k*2.6,.5),(27,28.6+k*2.6,.9),(26,31+k*2.6,.6)) for k in range(5))+C('GORE',1,(32,31,1.6),(31.4,36,1.9),(32.4,40,.6))+E
rma=lambda ex,ey,hx,hy_,d:F+M(rm,'GORE',(24,28,2.7),(ex,ey,1.9),(hx,hy_,1.4))+E+talon(rm,hx,hy_+d,4,1.6,5.4,d,r=.65)
def rh(o_):
    s=F+C(rm,3,(32,12,4.8),(32,18,3.8))+C(rm,3,(30,22+o_*3,1.8),(34,22+o_*3,1.8))+C(rm,8,(27.6,13,.9),(31,14.6,.8))+C(rm,8,(36.4,13,.9),(33,14.6,.8))+''.join(C(rm,1,(32+k*2.4,8,1.3),(32+k*4.4,3,.9),(32+k*5,0 if abs(k)<2 else 1,.1)) for k in (-2,-1,0,1,2))+E
    s+=C('INK',0,(29.2,15.4,1.6),(29.8,16.6,1.2))+C('INK',0,(34.8,15.4,1.6),(34.2,16.6,1.2))+glow((29.6,16),(34.4,16),c='WHITE',r=.45)+hole(32,20.6+o_*1.6,2.2+o_*.8,1+o_*3)
    s+=fangs(30.2,33.8,19.4,1.6+o_,5,.35)+F+C('GORE',0,(29.4,17.6,.7),(28.8,24,.8),(29,31,.2))+C('GORE',0,(34.6,17.6,.7),(35.2,25,.8),(35,34,.2))+E
    return s
live('Rain Mother','Ember pot',W('ART_LIVE',1)+hair+gown+both(lambda:rma(12,22,6,12,-1),'ART_CALM',0,1)+both(lambda:rma(12,36,10,48,1),'ART_CALM',1,0)+both(lambda:rma(8,24,2.6,8,-1),'ART_ATTACK',0,0)+both(lambda:rma(8,34,1.6,26,-1),'ART_ATTACK',0,0)+LIVE+rt+both(lambda:rma(17,38,25,47,1),'ART_CALM',0,255)+both(lambda:rma(14,38,8,46,1),'ART_ATTACK',0,0)+CALM+rh(0)+ATT+rh(1)+LIVE+'OUTLINE\n'
 +W('ART_DEAD')+pool()+F+''.join(C('OXBLOOD' if k%3 else 'DEEP',(k*5%4)*.6,(46,54,2.4),(34-k,46+k*1.4,2.4),(6+k*2,50+k*1.2,.8)) for k in range(9))+E+F+C(rm,2,(28,54,3.6),(38,53,4))+''.join(C(rm,6,(27+k*2.8,50.6,.5),(28.4+k*2.8,56.6,.6)) for k in range(4))+C(rm,2,(26,54,1.8),(17,44,1.5),(10,46,1.2))+C(rm,2,(36,51,1.8),(39,41,1.5),(46,39,1.2))+C(rm,3,(20,57,1.6),(12,60,1.2))+E+talon(rm,9,46,3,1.6,3,r=.5)+talon(rm,47,39,3,1.6,3,r=.5)+skull(rm,50,55,4.6,4,1.6)+'OUTLINE\n')
# Ink Scribe: skin over sticks, eyes sewn shut, quills hammered down its bent back
ik='SMOKE'
quills=F+''.join(C('BONE',0,(x,y,1.1),((x+tx)/2+1,(y+ty)/2,1.7),(tx,ty,.1)) for x,y,tx,ty in [(27,20,10,4),(30,17,19,1),(34,15,30,0),(39,16,42,0),(43,19,53,4),(45,23,60,12),(25,25,5,14)])+E
sb=F+C(ik,0,(28,24,4.6),(40,22,5))+C(ik,0,(34,28,5),(33,36,3),(32,42,3))+''.join(P(ik,5-k*.4,(31,28+k*2.3,.45),(27.4+k*.5,29+k*2.3,.75)) for k in range(5))+C('INK',5.4,(33,25,.8),(34,34,1.2),(32,42,.7))+C('CLOTH',2,(27,42,2.2),(37,42,2.2))+C('CLOTH',2,(30,44,2.4),(29,53,1.4),(30,58,.3))+C('CLOTH',2.4,(35,44,2.2),(36,51,1.4),(35,55,.3))+E
sleg=F+M(ik,'GORE',(28,43,2.7),(21,50,1.9),(25,58,1.2))+E+talon(ik,24.5,59,3,1.8,3.2,r=.7)
sarm=F+M(ik,'GORE',(24,25,2.5),(12,31,1.7),(14,42,1.5))+C(ik,1,(13,43,1.8),(15,45,1.7))+E+F+C('STEEL',0,(12,42,1),(9,50,1.7),(5,62,.05))+E+C('INK',0,(7.6,55,.7),(5,62,.1))
sarm2=F+M(ik,'GORE',(24,25,2.5),(12,24,1.7),(11,15,1.5))+C(ik,1,(10,14,1.8),(12,13,1.7))+E+F+C('STEEL',0,(12,14,1),(16,7,1.7),(24,0,.05))+E+C('INK',0,(19,4,.7),(24,0,.1))
def shd(o_):
    s=F+C(ik,1,(34,24,2.6),(29,20,2.2),(28,15,2.4))+E+skull('BONE',27,14,5,3,o_*3)
    s+=F+C('LEATHER',9,(22.4,14.6,.9),(31.6,14.6,.9))+C('BONE',10,(24,13,.3),(24,16.4,.3))+C('BONE',10,(26,13,.3),(26,16.4,.3))+C('BONE',10,(29,13,.3),(29,16.4,.3))+C('GORE',10,(25,16,.4),(24.6,20,.3))+E
    return s+(hole(27,20.5,2.6,2.8)+C('INK',0,(27,22,1.3),(28,33,1.5),(26,43,.3)) if o_ else fangs(24.8,29.2,18.6,1.6,5,.35))
live('Ink Scribe','Leech Hound',LIVE+quills+both(lambda:sleg,'ART_LIVE',253,0)+LIVE+sb+both(lambda:sarm,'ART_CALM',0,254)+both(lambda:sarm2,'ART_ATTACK',0,0)+W('ART_CALM',1,1,0)+shd(0)+ATT+shd(1)+LIVE+'OUTLINE\n'
 +heap(ik,'GORE',(12,58,2.6),(24,56,4),(38,55,4.4),extra='DISC + INK, 46, 61, 60, 7\n'+F+''.join(C('BONE',2,(x,53,1),(x+d*.5,45,1.5),(x+d,36,.1)) for x,d in ((22,-9),(28,-4),(34,1),(40,7)))+C(ik,2,(14,57,1.4),(8,50,1.2),(4,57,.9))+C(ik,3,(46,57,3.6),(50,58,3.2))+E+C('INK',0,(47,57,.7),(52,57,.7))))
# Cage Walker: a gibbet that learned to walk with the dead man still inside
cs='STEEL'; dm='FLESH'
prisoner=F+C(dm,0,(27,26,2.4),(37,26,2.4))+C(dm,0,(32,27,4),(32,33,2.6),(32,38,2.8))+''.join(P(dm,3.4,(31,28+k*2,.4),(28.4,28.6+k*2,.7)) for k in range(4))+C(dm,1,(27,26,1.6),(24,32,1.2),(27,37,1))+C(dm,1,(37,26,1.6),(40,32,1.2),(37,37,1))+E
cagef=F+''.join(C(cs,0,(32+k*2.4,10,.8),(32+k*4.4,20,.9),(32+k*4.4,34,.9),(32+k*3.2,43,.8)) for k in (-2.4,-1.25,1.25,2.4))+C(cs,.6,(26,10,1.4),(38,10,1.4))+C(cs,.8,(21.4,21,1.2),(42.6,21,1.2))+C(cs,.8,(21.4,33,1.2),(42.6,33,1.2))+C(cs,1,(24,43,2),(40,43,2))+E
topk=F+C(cs,0,(32,9,2.6),(32,4,1.4),(32,1,1))+''.join(C(cs,0,(32+k*5,10,1.2),(32+k*8,3,.1)) for k in (-1,1))+''.join(C(cs,0,(32+k*10.6,(21 if k*k==1 else 27),1),(32+k*15,17,.1)) for k in (-1,1))+E
stil=F+C(cs,0,(26,43,2.2),(16,36,1.8))+E+F+C(cs,1,(16,36,2.2),(19,50,1.5))+C(cs,1,(19,50,1.8),(13,60,1.2))+C('GORE',2.6,(17,38,.6),(19,48,.7))+E+F+''.join(C(cs,0,(13,59.6,1.2),(13+k*4,62.6,.2)) for k in (-1.6,0,1.3))+E
hookarm=F+C(cs,0,(22,22,1.8),(10,26,1.4))+C(cs,.6,(10,26,1.6),(6,38,1.1))+E+F+C(cs,0,(6,38,1.2),(5,46,1.2),(9,51,1),(13,48,.7),(13,45,.1))+E
hookarm2=F+C(cs,0,(22,22,1.8),(10,18,1.4))+C(cs,.6,(10,18,1.6),(9,8,1.1))+E+F+C(cs,0,(9,8,1.2),(5,3,1.2),(1.6,6,1),(1,11,.1))+E
live('Cage Walker','Moth Vicar',both(lambda:stil,'ART_LIVE',252,0)+LIVE+topk+hole(32,27,10,16)+W('ART_CALM',1)+prisoner+ATT+prisoner+LIVE+cagef+W('ART_CALM',1)+skull(dm,32,19,4.6,6)+glow((30,20),(34,20),r=.6)+ATT+skull(dm,32,19,5,6,2.6)+glow((29.9,20),(34.1,20),c='HOT',r=.8)+LIVE+both(lambda:hookarm,'ART_CALM',0,254)+both(lambda:hookarm2,'ART_ATTACK',0,0)+LIVE+'OUTLINE\n'
 +W('ART_DEAD')+pool()+F+C(dm,0,(24,57,3),(38,57,3.4))+E+skull(dm,45,57,3.6)+F+''.join(C(cs,0,(14,56+k*2.4,.8),(28,54+k*3.4,.9),(44,54+k*3.4,.9),(54,56+k*2.4,.8)) for k in (-2,-1,0,1,1.8))+C(cs,1,(14,51,1.3),(14,61,1.3))+C(cs,1,(30,46,1.2),(30,61,1.2))+C(cs,1,(54,51,1.6),(54,61,1.6))+C(cs,0,(16,52,1.6),(8,42,1.4),(3,50,.9))+C(cs,0,(24,49,1.6),(28,38,1.4),(20,34,.6))+E+'OUTLINE\n')
