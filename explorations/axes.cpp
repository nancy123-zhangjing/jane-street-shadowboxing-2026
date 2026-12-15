#define main oldMain
#include "pinsig.cpp"
#undef main
#include <vector>
#include <set>
#include <map>
#include <sstream>
struct Pt{int i,j,x,y;};
vector<Pt> pts;
std::map<string,pair<double,string>> top;
string best;
double eval(string v){
 auto t=mp.find(v);if(t==mp.end())return -100;
 return t->second;
}
vector<string>targets={"goodbye","year","mister","calendar","theyear","thenew","twenty","six","good","bye","jane","street","the","new","old","happy","next","winter","friend","dear","sweet","prince","boxing","shadow","ring","out","with","welco","solve","puzzl","start","past","riddl","hello","world","goodnight","oldyear","puzzle","theold","twenty","happy","till","wait","goodnight","until","last","dear","times","finish","december","month","light","morse","day","dark","end","over","school","work","class","clock","time","cruel","old","era","night","thing","forever","stranger"};
set<string>wants;
void judge(string t,string info){
 if(used.count(t))return;
 used.insert(t);
 if(t.size()<4)return;
 double a=eval(t);
 string str=t;
 for(int j=1;j<int(t.size())-1;j++){
  string u=t.substr(0,j),v=t.substr(j);
  double x=eval(u)+eval(v)-.5;
  if(x>a){a=x;str=u+" "+v;}
 }
 if(a<-30&&!wants.count(t))return;
 double score=a-.05*t.size();
 top[t]={score,info+" "+str};
 if(wants.count(t))cout<<"target "<<t<<" "<<info<<endl;
}
void run2(int mode){
 int V[11],H[11];string a,b;
 for(int w=0;w<(1<<pts.size());w++){
  fill(H,H+11,1);fill(V,V+11,1);
  for(int i=0;i<pts.size();i++){
   auto p=pts[i];
   if(w>>i&1)H[p.i]=2*H[p.i]+(mode&1?p.y:p.x);
   else V[p.j]=2*V[p.j]+(mode&2?p.x:p.y);
  }
  int ok=1;for(int j=0;j<11;j++)if((H[j]!=1&&!morseDecode[H[j]])||(V[j]!=1&&!morseDecode[V[j]])){ok=0;break;}
  if(!ok)continue;
  a.clear();b.clear();
  for(int i=0;i<11;i++){if(H[i]!=1)a+=morseDecode[H[i]];if(V[i]!=1)b+=morseDecode[V[i]];}
  string info=to_string(mode)+" "+to_string(w)+" "+a+"+"+b;
  for(int dr=0;dr<2;dr++){
   if(dr)reverse(a.begin(),a.end());
   for(int dc=0;dc<2;dc++){
    if(dc)reverse(b.begin(),b.end());
    judge(a+b,info);judge(b+a,info);
   }
   reverse(b.begin(),b.end());
  }
 }
}
int main(int argc,char**argv){
 ifstream f("work/words.txt");string w;double sc;
 while(f>>w>>sc)mp[w]=sc;
 for(int i=0;i<26;i++){int v=1;for(char c:mb[i])v=v*2+(c=='-');morseDecode[v]=i+'a';}
 for(auto&t:targets)for(auto&u:targets){wants.insert(t);wants.insert(t+u);}
 int i,j,x,y;while(cin>>i>>j>>x>>y)pts.push_back({i,j,x,y});
 for(int mode=0;mode<4;mode++)run2(mode);
 vector<pair<double,string>>ans;
 for(const auto&k:top)ans.push_back(k.second);
 sort(ans.rbegin(),ans.rend());
 cout<<top.size()<<" candidates / "<<used.size()<<endl;
 for(int k=0;k<min(30,(int)ans.size());k++)cout<<ans[k].first<<" "<<ans[k].second<<endl;
}
