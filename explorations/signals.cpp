#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <array>
#include <string>
#include <queue>
#include <map>
#include <cstdint>
#include <ctime>
using namespace std;
using Mask=uint64_t;
struct Layer{Mask mask;string name;};
vector<Layer> data0[4];
int code[32], symbol[42], length1[42], div1,div2;
string name0;
int16_t first1[26],two[676],tri[17576],quad1[456976];
int cost[5][26][26][26]; // best next letter ignoring the final bit
using Output=pair<int,string>;
priority_queue<Output,vector<Output>,greater<Output>> top;
long long total=0,pruned=0;
const int N=42;
template<typename T>void re(ifstream& file,T& a){file.read((char*)&a,sizeof(a));}
void init(string fn){
 ifstream f("work/model.bin",ios::binary);re(f,first1);re(f,two);re(f,tri);re(f,quad1);
 string alphabet[26]={".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."};
 fill(code,code+32,31);
 for(int i=0;i<26;i++){int v=1;for(char q:alphabet[i])v=v*2+(q=='-');code[v]=i;}
 ifstream fs("work/"+fn+".txt");string sy;int end;fs>>sy>>div1>>div2>>end;
 if(div1>div2)swap(div1,div2);
 if(sy.size()!=42 || end!=42){cerr<<"bad file"<<endl;exit(3);}
 for(int i=0;i<42;++i)symbol[i]=sy[i]-'0';
 for(int k=0;k<4;k++){
  int n;fs>>n;
  for(int j=0;j<n;j++){Layer x;fs>>x.mask>>x.name;data0[k].push_back(x);}
 }
}
inline int load1(int n,int x){return n==0?first1[x]:(n==1?two[x]:(n==2?tri[x]:quad1[x]));}
void search(string perm,string len,int pol,bool backwards){
 vector<Layer> v[4];Mask use[4]={};
 for(int i=0;i<N;++i){
  length1[i]=len[symbol[i]]-'0';
  for(int j=0;j<length1[i];++j)use[j]|=Mask(1)<<i;
 }
 for(int k=0;k<4;++k){
  map<Mask,string> l;
  for(auto& x:data0[perm[k]-'0']){
   Mask y=((pol>>k)&1?~x.mask:x.mask)&use[k];if(!l.count(y))l[y]=x.name;
  }
  for(auto q:l)v[k].push_back({q.first,q.second});
 }
 int early=-64*165;
 int n0=0;int lim[42];
 for(int i=0;i<N;++i){
  if(i==div1||i==div2)n0=0;
  lim[i]=min(3,n0++);
 }
 int cutoff=(top.size()<150)?early:top.top().first;
 int X[42],Y[42],Z[42];
 int rev[5][16];
 for(int n=1;n<5;++n)for(int i=0;i<1<<n;i++){
  int x=0;for(int k=0;k<n;++k)x=2*x+((i>>k)&1);
  rev[n][i]=code[(1<<n)+(backwards?i:x)];
 }
 for(auto&a:v[0])for(auto&b:v[1]){
  for(int i=0;i<42;++i) X[i]=((a.mask>>i)&1)+2*((b.mask>>i)&1);
  for(auto&c:v[2]){
   Mask allow0=0,allow1=0;
   for(int i=0;i<42;++i){
    const int n=length1[i];
    int g=X[i]+4*((c.mask>>i)&1);
    Y[i]=rev[n][g]; Z[i]=n<4?Y[i]:rev[n][g+8];
    if(Y[i]==31)allow1|=Mask(1)<<i;
    if(Z[i]==31)allow0|=Mask(1)<<i;
   }
   total+=v[3].size();
   if(allow0&allow1)continue;
   for(auto&d:v[3]){
    Mask bits=d.mask;
    if((bits&allow0)||(~bits&allow1))continue;
    ++pruned;
    int sum=0,ctx=0;
    for(int i=0;i<N;++i){
     const int t=(bits>>i&1)?Z[i]:Y[i];
     if(!lim[i])ctx=0;
     ctx=26*(ctx%17576)+t;
     sum+=load1(lim[i],ctx);
     if((i==21||i==32) && sum<cutoff+78*(N-1-i)){sum=early-1;break;}
    }
    if(sum>cutoff){
     string word;
     for(int i=0;i<N;++i){
      if(!lim[i]&&i>0)word+='/';
      word+=char('A'+((bits>>i&1)?Z[i]:Y[i]));
     }
     top.push({sum,word+" "+len+" "+a.name+" "+b.name+" "+c.name+" "+d.name+" "+to_string(pol)+" "+to_string(backwards)});
     if(top.size()>150)top.pop();
     if(top.size()==150)cutoff=top.top().first;
    }
   }
  }
 }
}
int main(int argc,char**argv){
 init(argv[1]);string perm=argv[2];
 for(int k=0;k<(argc>3?atoi(argv[3]):1);k++){
  for(int i=0;i<2;i++)for(int pol:{0,15}){
   string p="1234";do{search(perm,p,pol,i!=0);}while(next_permutation(p.begin(),p.end()));
  }
  next_permutation(perm.begin(),perm.end());
  cerr<<k<<" total "<<total<<" valid "<<pruned<<" elapsed "<<clock()*1./CLOCKS_PER_SEC<<" s"<<endl;
 }
 vector<Output> r;while(!top.empty()){r.push_back(top.top());top.pop();}
 reverse(r.begin(),r.end());
 for(auto&x:r)cout<<-x.first/64.<<" "<<x.second<<endl;
}
