#define main previous_main
#include "joint.cpp"
#undef main
#include <set>
M W[3],Lim[3],mid[3],Y;
map<string,M> mask;
M even;
set<M> seen;
int count0=0,count1=0;
int A[3],B[3];
ofstream out;
inline bool valid(M x,int i){
 M u=(x&(x<<1)&~(x<<2)) & mid[i]; // run start plus one
 M p=(x & ~((x<<1)&Lim[i]))&Lim[i]; // onset
 if(!(p&even) || !(p&~even)){
  M q=(x & ~((x>>1)&Lim[i]))&Lim[i];
  if(!((q&p) | ((p<<2)&q)))return false;
  if((p|(p<<2))&q && (q&~(p|(p<<2)))==0)return true;
 }
 return false;
}
inline bool v2(M x,int i){
 M p=(x & ~((x<<1)&Lim[i]))&Lim[i]; // onset
 if((p&even)&&(p&~even))return false;
 M q=(x & ~((x>>1)&Lim[i]))&Lim[i];
 if((q&~(p|(p<<1)))==0)return true;
 return false;
}
void check(M X,int mode,int pol,int mod, const Layer&a,const Layer&b,const Layer&c,const Layer&e){
 if(!valid(X,0)||!valid(X,1)||!valid(X,2))return;
 int score=n(X&Lim[0]);
 if(score<10||score>35||n(X&Lim[1])<5||n(X&Lim[2])<5)return;
 X&=~Y;
 if(seen.insert(X).second){
  out<<a.t<<b.t<<c.t<<e.t<<" "<<mode<<" "<<pol<<" "<<mod;
  for(int i=0;i<3;++i){
   out<<" ";
   for(int j=A[i];j<=B[i];++j)out<<int(X>>j&1);
  }
  out<<"\n";
 }
}
int main(int argc,char**argv){
 init();
 int order=atoi(argv[1]);out.open("work/pulses"+to_string(order)+".txt");
 vector<int>pos;
 for(int i=0;i<121;i++){
  if(i%2==0)even|=M(1)<<i;
  int r=i/11,c=i%11;
  if(order&2&&r%2)c=10-c;
  if(order&1)swap(r,c);
  pos.push_back(r*11+c);
 }
 auto convert=[&](M z){M w=0;for(int i=0;i<121;i++)w|=(z>>pos[i]&1)<<i;return w;};
 for(auto&L:layer)for(auto&a:L)a.v=convert(a.v);
 for(auto&[k,v]:d)v=convert(v);
 Y=d["punct"];
 int cur=0,prev=0;
 for(int i=0;i<121;i++)if(Y>>i&1){
  A[cur]=prev;B[cur]=i-1;Lim[cur]=(M(1)<<i)-(M(1)<<prev);
  mid[cur]=Lim[cur]&(Lim[cur]<<1);cur++;prev=i+1;
 }
 M m[]={0,d["marked"],d["marks"],d["ink"],d["lines"],d["h"],d["v"],d["ish"],d["isv"],d["numbers"],d["isd"],d["iss"]};
 for(auto&a:layer[0])for(auto&b:layer[1])for(auto&c:layer[2])for(auto&e:layer[3]){
  M A=a.v,B=b.v,C=c.v,D=e.v;
  M high=A&B,low=A|B,high2=C&D,low2=C|D;
  M two=high|high2|(low&low2),three=(high&low2)|(high2&low),both=high&high2,any=low|low2,xor1=A^B^C^D;
  M mask[]={both,any,xor1,any&~two,two&~three,three&~both,two,three,(A^B)&(C^D),low&low2,(A^B)|(C^D),high^high2,(A^C)&(B^D),(A^D)&(B^C),high|high2,low^low2};
  for(int j=0;j<16;++j){
   M x=mask[j];
   for(int q=0;q<(j<8?12:1);q++){
    M z=x^m[q];
    check(z,j,0,q,a,b,c,e);check(~z,j,1,q,a,b,c,e);
   }
  }
 }
 cout<<"tests "<<order<<" valid "<<seen.size()<<endl;
}
