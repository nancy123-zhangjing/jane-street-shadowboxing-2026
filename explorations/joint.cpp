#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <array>
#include <algorithm>
#include <fstream>
using namespace std;
using M=__uint128_t;
struct Layer{M v;string t;};
map<string,M>d;
vector<Layer> layer[4];
const M F=(M(1)<<121)-1;
int n(M t){return __builtin_popcountll(t)+__builtin_popcountll(t>>64);}
M get(istream& f,string& key){uint64_t a,b;f>>a>>b>>key;return (M(a)<<64)+b;}
void init(){
 ifstream f("work/views.txt");
 int z;f>>z;string key;
 while(z--){auto x=get(f,key);d[key]=x;}
 for(int j=0;j<4;j++){f>>z;while(z--){auto v=get(f,key);layer[j].push_back({v,key});}}
}
struct Score{
 int best=130,hits=0;string combo;
 void update(int k,const Layer&a,const Layer&b,const Layer&c,const Layer&e){
  if(k<best){best=k;hits=0;combo=a.t+b.t+c.t+e.t;}
  hits+=(k==best);
 }
};
int binary(M q[16],M s,M f,int limit){
 int u=0;
 for(int i=0;i<16;++i){
  u+=min(n(q[i]&s),n(q[i]&f));
  if(u>limit)return u;
 }
 return u;
}
int main(){
 init();string names[]={"marked","marks","ink","lines","h","v","numbers","punct","isd","ish","isv","iss"};
 vector<M> targets;
 for(auto t:names)targets.push_back(d[t]);
 vector<Score>s(30);
 M T=d["marks"];
 for(auto&a:layer[0])for(auto&b:layer[1])for(auto&c:layer[2]){
  M p[8];
  for(int i=0;i<8;i++)p[i]=F&(i&4?a.v:~a.v)&(i&2?b.v:~b.v)&(i&1?c.v:~c.v);
  for(auto&e:layer[3]){
   M q[16];for(int i=0;i<8;i++){q[2*i]=p[i]&~e.v;q[2*i+1]=p[i]&e.v;}
   for(int j=0;j<6;++j)s[j].update(binary(q,targets[j],~targets[j],s[j].best),a,b,c,e);
   for(int j=3;j<6;++j)s[6+j].update(binary(q,targets[j],T&~targets[j],s[6+j].best),a,b,c,e);
   int cost=0,cost2=0;
   for(M m:q){
    int u[4];for(int k=0;k<4;k++)u[k]=n(m&targets[8+k]);
    int sum=u[0]+u[1]+u[2]+u[3];
    int mx=max(max(u[0],u[1]),max(u[2],u[3]));
    int m2=min(min(u[0],u[1]),min(u[2],u[3]));
    cost+=sum-mx;
    cost2+=m2+min(max(min(u[0],u[1]),min(u[2],u[3])),min(max(u[0],u[1]),max(u[2],u[3])));
   }
   s[12].update(cost,a,b,c,e);s[13].update(cost2,a,b,c,e);
  }
 }
 for(int j=0;j<14;j++)if(s[j].hits)cout<<j<<" "<<(j<12?names[j%6]:"glyphs")<<" "<<s[j].best<<" "<<s[j].hits<<" "<<s[j].combo<<endl;return 0;
}
