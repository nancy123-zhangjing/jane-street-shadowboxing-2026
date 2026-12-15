#define main unused
#include "pinsig.cpp"
#undef main
#include <map>
#include <array>
#include <sstream>
using U=unsigned long long;
struct Trie {int next[26];double val;};
vector<Trie> lex(1);
vector<string> theme={"shadow","time","old","year","new","happier","start","begin","the","years","last","this","next","twenty","six","dear","see","you","father","dearest","night","dear","dearly","friend","good","bye","another","and","in","with","out","day","calendar","times","morse","janestreet","street","jane","past","until","next","solvers","puzzles","puzzle","hello","welcome","dear","goodbye","season","december","winter","world","ring","bells","boxing","usher","bring","wishes","end","see","part","greet","greetings","light","days","change","coming","comes","here","prepare","hope","wish","greeting","happiest","oldest","once","again","joy","roll","happy","ahead","look","future","for","night","over","santa","cheers","starts","starts","ends","tomorrow","till","then","lucky","meet","luck","oldie","ending","ringing","sun","welcome","friend","friends","farewell","merry","dear","puzzlers","happier","thank","thanks","auld","more","take","care","daily","goes","goodnight","lights","dawn","tonight","everyone","silver","enter","clocks","hour","hours","bells","my","beloved","make","resolution","resolutions","bring","all","kind","rest","let","lets","hope","bright","celebrate","celebration","week","weeks","on","now","work","world","old","school","age","era","lunar","dog","horse","rat","goat","star","ages","sing","lang","syne","be","as","hidden","box","lights","say","hand","off","every","newest","nice","to","our","on","it","its","of","but","by","in","so","a","we","hello","coming","an","as","next","coming","yearly"};
void learn(string s,double z){
 if(s.size()>11||s.size()==1&&s!="i"&&s!="a"||s.find_first_not_of("abcdefghijklmnopqrstuvwxyz")!=string::npos)return;
 int k=0;
 for(char q:s){
  int c=q-'a';
  if(!lex[k].next[c]){lex[k].next[c]=lex.size();lex.emplace_back();}
  k=lex[k].next[c];
 }
 if(!lex[k].val||lex[k].val<z)lex[k].val=z;
 mp[s]=lex[k].val;
}
struct Bit{int x,y,b;};
vector<Bit>A;
struct Ch{char t;U mask;};
vector<Ch> sets[11];vector<int> orders[11];
double loss[11];
int seq[11],side,syms;char tmp[14];
long long leaves,steps;
map<string,pair<double,U>> best;
void finish(U bits,int k,double sc){
 leaves++;
 char other[12];int m=0;
 for(int i=0;i<11;i++){
  int t=1;
  for(int g:orders[i])if((bits>>g&1)==0)t=2*t+A[g].b;
  if(t>1){
   if(t>31||!morseDecode[t])return;
   other[m++]=morseDecode[t];
  }
 }
 if(m<3)return;
 double s=-1e6;int b=-1;
 string a(other,m);
 auto it=mp.find(a);
 if(it!=mp.end())s=it->second;
 for(int i=1;i<m;i++){
  auto j=mp.find(a.substr(0,i));if(j==mp.end())continue;
  auto l=mp.find(a.substr(i));if(l==mp.end())continue;
  if(j->second+l->second>s){s=j->second+l->second;b=i;}
 }
 if(s<=-1e5)return;
 if(b>0)a.insert(b," ");
 string line=string(tmp,k)+" / "+a;double z=sc+s;
 if(!best.count(line)||best[line].first<z)best[line]={z,bits};
}
void attempt(int row,int k,int node,U x,bool joined,double val,bool gap){
 steps++;
 if(row==11){
  if(k>=3&&node&&lex[node].val)finish(x,k,val+lex[node].val);
  return;
 }
 if(node&&!joined&&lex[node].val){
  tmp[k]=' ';attempt(row,k+1,0,x,true,val+lex[node].val,false);
 }
 for(auto a:sets[row]){
  if(!a.t){attempt(row+1,k,node,x,joined,val,node!=0);continue;}
  if(gap)continue;
  int p=lex[node].next[a.t-'a'];
  if(p){tmp[k]=a.t;attempt(row+1,k+1,p,x|a.mask,joined,val,false);}
 }
}
void solve2(int flips){
 for(int i=0;i<11;i++){
  auto& opt=sets[i];opt.clear();
  vector<int> l;auto &v=orders[i];v.clear();
  for(int j=0;j<A.size();j++){
   if(A[j].x==((flips&1)?10-i:i))l.push_back(j);
   if(A[j].y==((flips&4)?10-i:i))v.push_back(j);
  }
  if(flips&2)reverse(l.begin(),l.end());
  if(flips&8)reverse(v.begin(),v.end());
  for(int t=0;t<(1<<l.size());t++){
   int ch=1;U m=0;
   for(int j=0;j<l.size();j++)if(t>>j&1){ch=2*ch+A[l[j]].b;m|=U(1)<<l[j];}
   if(ch==1||ch<=31&&morseDecode[ch])opt.push_back({morseDecode[ch],m});
  }
 }
 attempt(0,0,0,0,false,0,false);
}
int main(int argc,char** argv){
 for(int i=0;i<26;i++){int n=1;for(char c:mb[i])n=2*n+(c=='-');morseDecode[n]=i+'a';}
 ifstream f("work/words.txt");string w;double s;int cnt=0;
 while(f>>w>>s&&cnt++<atoi(argv[1]))learn(w,s-.8);
 for(auto t:theme)learn(t,-1.9-.2*max(0,5-(int)t.size()));
 string name;int n;
 while(cin>>name>>n){
  A.resize(n);best.clear();steps=leaves=0;
  for(auto &p:A)cin>>p.x>>p.y>>p.b;
  for(int i=0;i<16;i++)solve2(i);
  cout<<name<<" "<<best.size()<<" matches "<<steps<<" steps "<<leaves<<" leaves\n";
  vector<tuple<double,string,U>> z;
  for(auto &p:best)z.emplace_back(p.second.first,p.first,p.second.second);
  sort(z.rbegin(),z.rend());
  for(int i=0;i<min(20,int(z.size()));i++)cout<<get<0>(z[i])<<" "<<get<1>(z[i])<<" "<<get<2>(z[i])<<"\n";
  cout.flush();
 }
}
