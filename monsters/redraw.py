import re
s=open('art_base.blood',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
def part(name,nxt):
    i=s.index('    // '+name+'\n'); return i,s.index('    // '+nxt+'\n',i)
def rows(t):
    o=''
    for l in t.strip().splitlines():
        l=l.strip()
        if not l: continue
        a=[x.strip() for x in l.split(',')]; a+=['0']*(8-len(a)); assert len(a)==8,l
        o+='    '+', '.join(a)+',\n'
    return o
def within(name,nxt,pairs):
    global s
    i,j=part(name,nxt); p=s[i:j]
    for a,b in pairs:
        a=rows(a); assert p.count(a)==1,(name,a,p.count(a)); p=p.replace(a,rows(b))
    s=s[:i]+p+s[j:]
