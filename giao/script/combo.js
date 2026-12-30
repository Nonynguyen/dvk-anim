// Ban cat 3 don: moi don la danh sach [khung don (30 hinh/giay), khung nguon trong video]. Khung am = ve dang thu the (noi suy).
const CB=[
 {ten:'Đòn 1: quét ngang',key:[[0,22],[23,45]],chem:15,noi:23,thu:12},
 {ten:'Đòn 2: quét chéo xuống',key:[[0,45],[16,61]],chem:11,noi:16,thu:14},
 {ten:'Đòn 3: nhảy quét',key:[[0,61],[3,61.7],[7,66],[12,70.5],[15,75],[16,77],[20,77.12],[23,80],[29,97],[48,122]],chem:16,noi:29,thu:5}];
const TRE=6,NHAY=1,SAN=1000;                                  // cua so bam tre sau moc noi; do cao nhay so voi video (1 = y nhu mau)
const dai=a=>{const c=CB[a];return c.key[c.key.length-1][0]+c.thu};
const lerp=(a,b,u)=>a+(b-a)*u;
function nguon(a,t){const K=CB[a].key;let i=0;while(i+2<K.length&&K[i+1][0]<=t)i++;return lerp(K[i][1],K[i+1][1],Math.max(0,Math.min(1,(t-K[i][0])/(K[i+1][0]-K[i][0]))))}
// giao noi suy theo 3D: huong = (x, y man hinh, chieu sau), nen luc quet qua phia may no ngan lai chu khong quay dung
const LG=915,chuan=v=>{const l=Math.hypot(...v)||1;return v.map(z=>z/l)};
function slerp(A,B,u){let c=Math.max(-1,Math.min(1,A[0]*B[0]+A[1]*B[1]+A[2]*B[2]));const o=Math.acos(c);if(o<1e-4)return B.slice();const s=Math.sin(o);if(s<1e-3)return chuan(A.map((z,i)=>lerp(z,B[i],u)));return A.map((z,i)=>(Math.sin((1-u)*o)*z+Math.sin(u*o)*B[i])/s)}
const chieu=(v,x,y,an)=>[x-v[0]*LG/2,y-v[1]*LG/2,x+v[0]*LG/2,y+v[1]*LG/2,0,an];
let KG=null;function giao3(D,f){if(!KG)KG=D.f.map((q,i)=>D.g[i]&&{f:q,v:chuan([(D.g[i][2]-D.g[i][0])/LG,(D.g[i][3]-D.g[i][1])/LG,D.sau[i]]),x:(D.g[i][0]+D.g[i][2])/2,y:(D.g[i][1]+D.g[i][3])/2,an:D.g[i][5]}).filter(Boolean);let i=0;while(i+2<KG.length&&KG[i+1].f<=f)i++;const A=KG[i],B=KG[i+1],u=Math.max(0,Math.min(1,(f-A.f)/(B.f-A.f)));return{v:slerp(A.v,B.v,u),x:lerp(A.x,B.x,u),y:lerp(A.y,B.y,u),an:(B.f-A.f>2)||(u<.5?A.an:B.an)}}
function dangNguon(D,f){let i=0;while(i+2<D.f.length&&D.f[i+1]<=f)i++;const u=Math.max(0,Math.min(1,(f-D.f[i])/(D.f[i+1]-D.f[i]))),j=i+1,A=D.k[i],B=D.k[j];
 const cao=490,n=lerp(D.nhay[i],D.nhay[j],u),k=A.map((p,q)=>[lerp(p[0],B[q][0],u),lerp(p[1],B[q][1],u)]);
 const g=giao3(D,f);
 const thap=Math.max(k[10][1],k[11][1]),dy=SAN-thap-n*cao*NHAY,dx=-k[14][0];           // 10,11 = co chan; san co dinh, hong o giua
 return{k:k.map(p=>[p[0]+dx,p[1]+dy]),g:chieu(g.v,g.x+dx,g.y+dy,g.an),v:g.v,yaw:lerp(D.yaw[i],D.yaw[j],u),sau:g.v[2],nhay:n*NHAY,s:D.s[i],f}}
function tron(A,B,u){const v=u*u*(3-2*u);const V=slerp(A.v,B.v,v),mx=lerp(A.g[0]+A.g[2],B.g[0]+B.g[2],v)/2,my=lerp(A.g[1]+A.g[3],B.g[1]+B.g[3],v)/2,g0=chieu(V,mx,my,1),lun=Math.max(0,Math.max(g0[1],g0[3])-SAN-45),g=chieu(V,mx,my-lun,1);
 let dy=(B.yaw-A.yaw)%360;if(dy>180)dy-=360;if(dy<-180)dy+=360;return{k:A.k.map((p,i)=>[lerp(p[0],B.k[i][0],v),lerp(p[1],B.k[i][1],v)]),g,v:V,yaw:A.yaw+dy*v,sau:V[2],nhay:lerp(A.nhay,B.nhay,v),s:B.s,f:null}}
function dang(D,a,t){if(a<0)return dangNguon(D,22);const c=CB[a],e=c.key[c.key.length-1][0];return t<=e?dangNguon(D,nguon(a,t)):tron(dangNguon(D,nguon(a,e)),dangNguon(D,22),Math.min(1,(t-e)/c.thu))}
// may trang thai: a=-1 dung cho. Bam giua don chi dat co; toi moc noi moi sang don sau.
class May{constructor(){this.a=-1;this.t=0;this.co=false;this.log=[]}
 vao(a){this.a=a;this.t=0;this.co=false;this.log.push(a+1)}
 bam(){if(this.a<0)this.vao(0);else{const c=CB[this.a];if(this.t<=c.noi+TRE){if(this.t>=c.noi)this.vao((this.a+1)%3);else this.co=true}}}
 buoc(dt){if(this.a<0)return;const c=CB[this.a],cu=this.t;this.t+=dt;if(this.co&&this.t>=c.noi){const du=this.t-c.noi;this.vao((this.a+1)%3);this.t=du;return}if(this.t>=dai(this.a)){this.a=-1;this.t=0;this.co=false}}}
if(typeof module!=='undefined')module.exports={CB,dang,May,dai,TRE,nguon};
