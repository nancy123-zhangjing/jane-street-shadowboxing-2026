#define main previous_main
#include "joint.cpp"
#undef main
#include <set>
#include <cstdint>
#include <functional>
M zmark;
int main(){
 init();
 auto number=d["numbers"],punct=d["punct"],glyph=d["marks"];
 auto h=d["ish"],v=d["isv"],s=d["iss"],dots=d["isd"];
 using U=unsigned long long;
 for(int polarity=0;polarity<2;polarity++){
  vector<Layer> t[4];
  for(int i=0;i<4;i++)for(auto &l:layer[i]){
   auto v=l.v^(polarity?F:0);
   if((v&punct)==punct)t[i].push_back({v,l.t});
  }
  cout<<"all "<<polarity<<" layers";
  for(auto& q:t)cout<<" "<<q.size();
  int best=0;
  for(auto&a:t[0])for(auto&b:t[1])for(auto&c:t[2])for(auto&e:t[3]){
   M w=a.v&b.v&c.v&e.v;
   if(w&number)continue;
   int score=n(w&glyph);
   if(score>best){best=score;}
  }
  cout<<" best "<<best<<endl;
 }
 const string algorithm[]={"ALL","ANY","XOR","ONE","TWO","THREE","HALF","MAJORITY","PAIRS","BOTH","CHANGE","ABvsCD","OPPOSE","XAND","PARITYPAIRS","LONEPAIR"};
 // for 11x11 all conditions, find canonical masks that could leave Morse.
 const M p=d["punct"];
 set<U>seen; ofstream out("work/filtered.txt");
 auto dump=[&](M q,int mode,const Layer&a,const Layer&b,const Layer&c,const Layer&e,int invert){
  q&=F;
  if((q&number)||(q&p)!=p)return;
  q&=glyph;
  if(n(q)<14 || n(q&dots)<3 || n(q&h)<3)return;
  if((q&s) && (q&v) && (q&dots) && (q&h))return;
  U packed=0;
  int k=0;for(int i=0;i<121;i++)if(glyph>>i&1)packed|=U(q>>i&1)<<k++;
  if(seen.insert(packed).second)out<<packed<<" "<<algorithm[mode]<<invert<<" "<<a.t+b.t+c.t+e.t<<"\n";
 };
 for(auto&a:layer[0])for(auto&b:layer[1])for(auto&c:layer[2])for(auto&e:layer[3]){
  M A=a.v,B=b.v,C=c.v,D=e.v;
  M high=A&B,low=A|B,high2=C&D,low2=C|D;
  M two=high|high2|(low&low2),three=(high&low2)|(high2&low);
  M both=high&high2,any=low|low2,xor1=A^B^C^D;
  M mask[]={both,any,xor1,any&~two,two&~three,three&~both,two,three,(A^B)&(C^D),low&low2,(A^B)|(C^D),high^high2,(A^C)&(B^D),(A^D)&(B^C),high|high2,low^low2};
  for(int m=0;m<16;++m){
   if((mask[m]&p)==p)dump(mask[m],m,a,b,c,e,0);
   else if(!(mask[m]&p))dump(~mask[m],m,a,b,c,e,1);
  }
 }
 cout<<"total "<<seen.size()<<endl;
}
