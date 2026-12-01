import sys
# GF(256)
EXP=[0]*512; LOG=[0]*256
x=1
for i in range(255):
    EXP[i]=x; LOG[x]=i; x<<=1
    if x&256: x^=0x11d
for i in range(255,512): EXP[i]=EXP[i-255]
def gmul(a,b): return 0 if a==0 or b==0 else EXP[LOG[a]+LOG[b]]
def rs_gen(n):
    g=[1]
    for i in range(n):
        ng=[0]*(len(g)+1)
        for j,c in enumerate(g):
            ng[j]^=c; ng[j+1]^=gmul(c,EXP[i])
        g=ng
    return g
def rs_ecc(data,n):
    g=rs_gen(n); r=list(data)+[0]*n
    for i in range(len(data)):
        c=r[i]
        if c:
            for j in range(len(g)): r[i+j]^=gmul(g[j],c)
    return r[len(data):]

# self-test (Thonky HELLO WORLD 1-M)
assert rs_ecc([32,91,11,120,209,114,220,77,67,64,236,17,236,17,236,17],10)==[196,35,39,119,235,215,231,226,93,23]

def fmt_bits(ecl,mask):
    d=(ecl<<3)|mask; r=d<<10
    for i in range(14,9,-1):
        if r>>i&1: r^=0b10100110111<<(i-10)
    return ((d<<10)|r)^0b101010000010010
assert format(fmt_bits(0b00,0),'015b')=='101010000010010'  # M, mask0
assert format(fmt_bits(0b01,0),'015b')=='111011111000100'  # L, mask0

def make(text, ver=3, ndata=44, necc=26, align=[6,22], remainder=7):
    n=17+4*ver
    data=text.encode()
    bits='0100'+format(len(data),'08b')+''.join(format(b,'08b') for b in data)
    cap=ndata*8
    bits+='0'*min(4,cap-len(bits))
    bits+='0'*((8-len(bits)%8)%8)
    cw=[int(bits[i:i+8],2) for i in range(0,len(bits),8)]
    pads=[236,17];k=0
    while len(cw)<ndata: cw.append(pads[k%2]);k+=1
    allcw=cw+rs_ecc(cw,necc)
    stream=''.join(format(c,'08b') for c in allcw)+'0'*remainder
    M=[[None]*n for _ in range(n)]; R=[[False]*n for _ in range(n)]
    def setf(r,c,v): M[r][c]=v; R[r][c]=True
    def finder(r0,c0):
        for r in range(-1,8):
            for c in range(-1,8):
                rr,cc=r0+r,c0+c
                if 0<=rr<n and 0<=cc<n:
                    v = 0<=r<=6 and 0<=c<=6 and (r in (0,6) or c in (0,6) or (2<=r<=4 and 2<=c<=4))
                    setf(rr,cc,1 if v else 0)
    finder(0,0); finder(0,n-7); finder(n-7,0)
    for i in range(8,n-8): setf(6,i,1 if i%2==0 else 0); setf(i,6,1 if i%2==0 else 0)
    for ar in align:
        for ac in align:
            if R[ar][ac]: continue
            for r in range(-2,3):
                for c in range(-2,3):
                    setf(ar+r,ac+c,1 if max(abs(r),abs(c))!=1 else 0)
    setf(4*ver+9,8,1)
    # reserve format
    for i in range(9):
        if not R[8][i]: setf(8,i,0)
        if not R[i][8]: setf(i,8,0)
    for i in range(8): setf(8,n-1-i,0); setf(n-1-i,8,0)
    # place data
    path=[]
    col=n-1; up=True
    while col>0:
        if col==6: col-=1
        rows=range(n-1,-1,-1) if up else range(n)
        for r in rows:
            for c in (col,col-1):
                if not R[r][c]: path.append((r,c))
        up=not up; col-=2
    assert len(path)==len(stream),(len(path),len(stream))
    masks=[lambda i,j:(i+j)%2==0,lambda i,j:i%2==0,lambda i,j:j%3==0,lambda i,j:(i+j)%3==0,
           lambda i,j:(i//2+j//3)%2==0,lambda i,j:(i*j)%2+(i*j)%3==0,lambda i,j:((i*j)%2+(i*j)%3)%2==0,
           lambda i,j:((i+j)%2+(i*j)%3)%2==0]
    def build(mk):
        G=[row[:] for row in M]
        for (r,c),b in zip(path,stream):
            v=int(b)
            if masks[mk](r,c): v^=1
            G[r][c]=v
        f=format(fmt_bits(0b00,mk),'015b')
        tl=[(8,0),(8,1),(8,2),(8,3),(8,4),(8,5),(8,7),(8,8),(7,8),(5,8),(4,8),(3,8),(2,8),(1,8),(0,8)]
        for k,(r,c) in enumerate(tl): G[r][c]=int(f[k])
        for k in range(7): G[n-1-k][8]=int(f[k])
        for k in range(7,15): G[8][n-15+k]=int(f[k])
        return G
    def penalty(G):
        p=0
        for lines in (G,[list(x) for x in zip(*G)]):
            for line in lines:
                run=1
                for i in range(1,n):
                    if line[i]==line[i-1]: run+=1
                    else:
                        if run>=5: p+=run-2
                        run=1
                if run>=5: p+=run-2
                s=''.join(map(str,line))
                p+=40*(s.count('10111010000')+s.count('00001011101'))
        for r in range(n-1):
            for c in range(n-1):
                if G[r][c]==G[r+1][c]==G[r][c+1]==G[r+1][c+1]: p+=3
        dark=sum(map(sum,G)); p+=10*(abs(dark*100//(n*n)-50)//5)
        return p
    best=min(range(8),key=lambda m:penalty(build(m)))
    G=build(best)
    # read-back check
    for (r,c),b in zip(path,stream):
        v=G[r][c]^(1 if masks[best](r,c) else 0)
        assert v==int(b)
    return G,best

if __name__=='__main__':
    url,out=sys.argv[1],sys.argv[2]
    G,mk=make(url)
    n=len(G); q=4; S=n+2*q
    rects=''.join(f'<rect x="{c+q}" y="{r+q}" width="1" height="1"/>' for r in range(n) for c in range(n) if G[r][c])
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" shape-rendering="crispEdges"><rect width="{S}" height="{S}" fill="#fff"/><g fill="#1d2128">{rects}</g></svg>'
    open(out,'w').write(svg)
    print('mask',mk,'size',n)
