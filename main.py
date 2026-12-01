import http.client,json,os,sys
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
h=U.split("://",1)[1].split("/",1)[0]
def post(a,b):
 d=json.dumps(b)
 C=http.client.HTTPConnection(h,timeout=9)
 try:
  C.request("POST","/"+a,d,{"content-type":"application/json"});r=C.getresponse();x=r.read()
 finally:C.close()
 if r.status>=400:raise Exception(x.decode(errors="replace"))
 return json.loads(x)
DR=(1,1,-1,-1);DF=(-1,1,-1,1)
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+DR[d];c=f+DF[d]
  if 0<=a<8 and 0<=c<8:S[q][d]=a*4+(c>>1)
  a+=DR[d];c+=DF[d]
  if 0<=a<8 and 0<=c<8:J[q][d]=a*4+(c>>1)
AV=[0,0,2,4,7,11,16,0];PM=[0]*32;PK=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);v=AV[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 PM[q]=v;PK[q]=3*(min(f,7-f)+min(r,7-r))-6
Z=[[0]*32 for _ in range(5)];s=987654321
for i in range(5):
 for q in range(32):
  s=(s*6364136223846793005+1442695040888963407)&((1<<64)-1);Z[i][q]=s
ZS=Z[4][0]
MATE=100000;BUDGET=20000
B=[0]*32;Q=0;H=0;N=[0];LIM=[0];AB=[0];PLY0=[0];EV=[0];MT=[0];NP=[0]
TT={};KIL=[[None,None] for _ in range(128)];HIS=[0]*2048;ST=[];DEP=[0]
def vv(pc,q):
 return (100+PM[q]) if pc==1 else(130+PK[q]) if pc==2 else(-100-PM[31-q]) if pc==-1 else(-130-PK[31-q])
def ev(sd):
 return (EV[0]+MT[0]*(24-NP[0])//96)*(1 if sd>0 else -1)
def sq(n):return (ord(n[0])-97>>1)+(int(n[1])-1)*4
def parse_pos(t):
 p=t.split();b=[0]*32
 for q,c in enumerate(p[0]):
  b[q]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b,1 if p[1]=="b" else -1,int(p[2])
def jmp(q,pc,sd,pa,ca,out):
 k=abs(pc)==2;ds=range(4) if k else(range(2) if sd>0 else range(2,4));any=0
 for d in ds:
  l=J[q][d]
  if l<0 or B[l]:continue
  m=S[q][d];mc=B[m]
  if mc*sd>=0:continue
  any=1;B[m]=0;pa.append(l);ca.append(m)
  if abs(pc)==1 and(l>=28 if sd>0 else l<4):out.append((tuple(pa),tuple(ca),1))
  else:jmp(l,pc,sd,pa,ca,out)
  pa.pop();ca.pop();B[m]=mc
 if not any and ca:out.append((tuple(pa),tuple(ca),0))
def gen(sd):
 out=[];cp=[]
 for q in range(32):
  pc=B[q]
  if pc*sd<=0:continue
  k=abs(pc)==2;ds=range(4) if k else(range(2) if sd>0 else range(2,4))
  for d in ds:
   l=J[q][d]
   if l>=0 and not B[l] and B[S[q][d]]*sd<0:cp.append(q);break
 for q in cp:
  pc=B[q];B[q]=0;jmp(q,pc,sd,[q],[],out);B[q]=pc
 if out:return out
 for q in range(32):
  pc=B[q]
  if pc*sd<=0:continue
  k=abs(pc)==2;ds=range(4) if k else(range(2) if sd>0 else range(2,4))
  for d in ds:
   t=S[q][d]
   if t>=0 and not B[t]:out.append(((q,t),(),1 if abs(pc)==1 and(t>=28 if sd>0 else t<4) else 0))
 return out
def make(m):
 global Q,H
 pa,ca,cr=m;f=pa[0];t=pa[-1];pc=B[f]
 tk=tuple((c,B[c]) for c in ca)
 ST.append((pc,tk,cr,Q,H,EV[0],MT[0],NP[0]))
 H^=Z[pc+2][f];B[f]=0;EV[0]-=vv(pc,f);MT[0]-=(100 if abs(pc)==1 else 130)*(1 if pc>0 else -1)
 for c,pv in tk:H^=Z[pv+2][c];B[c]=0;EV[0]-=vv(pv,c);MT[0]-=(100 if abs(pv)==1 else 130)*(1 if pv>0 else -1);NP[0]-=1
 np=pc if abs(pc)==2 else(2 if pc>0 else-2) if cr else pc
 B[t]=np;H^=Z[np+2][t];H^=ZS;EV[0]+=vv(np,t);MT[0]+=(100 if abs(np)==1 else 130)*(1 if np>0 else -1)
 Q=0 if ca else Q+1
def unmake(m):
 global Q,H
 pa,ca,cr=m;pc,tk,cr2,Q0,H0,S0,M0,N0=ST.pop();f=pa[0];t=pa[-1]
 B[t]=0;B[f]=pc
 for c,pv in tk:B[c]=pv
 Q=Q0;H=H0;EV[0]=S0;MT[0]=M0;NP[0]=N0
def lk(sd):
 s=0
 for q in range(32):
  pc=B[q]
  if pc*sd<=0:continue
  k=abs(pc)==2;ds=range(4) if k else(range(2) if sd>0 else range(2,4))
  for d in ds:
   t=S[q][d]
   if t<0:continue
   if B[t]:
    if B[t]*sd<0:
     l=J[q][d]
     if l>=0 and not B[l]:return 2
   else:s=1
 return s
def srch(sd,dep,al,be,ply):
 global H
 N[0]+=1
 if N[0]>=LIM[0]:AB[0]=1;return 0
 if Q>=40 or PLY0[0]+ply>=400:return 0
 if ply>100:return ev(sd)
 if dep<=0:
  r=lk(sd)
  if r==1:return ev(sd)
  if r==0:return -MATE+ply
 ms=gen(sd)
 if not ms:return -MATE+ply
 cap=len(ms[0][1])>0
 if dep<0:dep=0
 key=(H,Q);e=TT.get(key)
 if e and e[0]>=dep:
  sc=e[1]
  if sc>MATE-1000:sc-=ply
  elif sc<-MATE+1000:sc+=ply
  if e[2]==3 or(e[2]==2 and sc>=be)or(e[2]==1 and sc<=al):return sc
  ttm=e[3]
 else:ttm=None
 k0,k1=KIL[ply]
 def ok(m):
  if m==ttm:return 1<<30
  pa,ca,cr=m
  if ca:return 1000000+100*len(ca)+10*sum(1 for c in ca if abs(B[c])==2)+(1000 if cr else 0)
  if cr:return 500000
  if m==k0:return 400000
  if m==k1:return 300000
  return HIS[(0 if sd>0 else 1024)+pa[0]+32*pa[-1]]
 ms.sort(key=ok,reverse=True)
 a0=al;best=-MATE-1;bm=ms[0]
 for m in ms:
  make(m);sc=-srch(-sd,dep-1,-be,-al,ply+1);unmake(m)
  if AB[0]:return 0
  if sc>best:best=sc;bm=m
  if sc>al:al=sc
  if al>=be:
   if not m[1] and not m[2]:
    if KIL[ply][0]!=m:KIL[ply][1]=KIL[ply][0];KIL[ply][0]=m
    HIS[(0 if sd>0 else 1024)+m[0][0]+32*m[0][-1]]+=dep*dep+1
   break
 TT[key]=(dep,best+ply if best>MATE-1000 else best-ply if best<-MATE+1000 else best,1 if best<=a0 else 2 if best>=be else 3,bm)
 return best
def parse_move(mv):
 pa=[sq(mv[i:i+2]) for i in range(0,len(mv),2)];ca=[]
 for a,b in zip(pa,pa[1:]):
  if abs((b>>2)-(a>>2))==2:
   r1=a>>2;f1=(a&3)*2+(r1&1);r2=b>>2;f2=(b&3)*2+(r2&1);ca.append(((r1+r2)//2)*4+(((f1+f2)//2)>>1))
 pc=B[pa[0]]
 return (tuple(pa),tuple(ca),1 if abs(pc)==1 and(pa[-1]>=28 if pc>0 else pa[-1]<4) else 0)
def choose(pos,legal,plies):
 global B,Q,H
 B,sd,Q=parse_pos(pos);H=0;PLY0[0]=plies;EV[0]=0;MT[0]=0;NP[0]=0
 for q,pc in enumerate(B):
  if pc:H^=Z[pc+2][q];EV[0]+=vv(pc,q);MT[0]+=(100 if abs(pc)==1 else 130)*(1 if pc>0 else -1);NP[0]+=1
 if sd<0:H^=ZS
 if len(legal)==1:return legal[0]
 if len(TT)>400000:TT.clear()
 N[0]=0;AB[0]=0;LIM[0]=BUDGET
 for i in range(128):KIL[i][0]=None;KIL[i][1]=None
 for i in range(2048):HIS[i]=0
 rms=[(mv,parse_move(mv)) for mv in legal]
 order=rms;best=rms[0][0];bs=-MATE-1
 for d in range(1,33):
  al=-MATE-1;scs=[];ab=0
  for mv,m in order:
   make(m);sc=-srch(-sd,d-1,-MATE-1,-al,1);unmake(m)
   if AB[0]:ab=1;break
   scs.append((sc,mv,m))
   if sc>al:al=sc
  if ab:break
  scs.sort(key=lambda x:-x[0])
  best=scs[0][1];bs=scs[0][0];order=[(mv,m) for sc,mv,m in scs];DEP[0]=d
  if bs>MATE-1000:break
 return best
while True:
 g=post("game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  try:mv=choose(g["position"],g["legal_moves"],g["plies"])
  except Exception as e:print("choose failed:",e,file=sys.stderr);mv=g["legal_moves"][0]
  try:g=post("move",{"game":g["game"],"move":mv})
  except Exception as e:
   print("move refused:",e,file=sys.stderr);g=post("game",{})
   break
 print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
