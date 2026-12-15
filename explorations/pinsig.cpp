#include <iostream>
#include <fstream>
#include <algorithm>
#include <cstring>
#include <queue>
#include <set>
#include <cmath>
#include <unordered_map>
using namespace std;
string mb[]={".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--..","-----",".----","..---","...--","....-",".....","-....","--...","---..","----."};
char morseDecode[256],buff[128],word[128];
unordered_map<string,double> mp;
const string CODE="_.-|/";
using Hit=pair<double,string>;
priority_queue<Hit,vector<Hit>,greater<Hit>>ans;
set<string>used;
int num[128],key[128],L;
string name,ord,t;
bool strict;
void solve(){
 int j=0,k=0,m=0,z=1,prev=0;
 double sc=0;
 for(int i=0;i<L;i++){
  int x=num[i],v=x>=0?key[x]:5;
  if(!v)continue;
  if(v<3){
   z=z*2+v-1;if(z>=64)return;
   prev=0;continue;
  }
  if(z!=1){
   if(!morseDecode[z])return;
   word[k++]=buff[j++]=morseDecode[z];m++;z=1;
  }else if(v==3 || v==4){
   if(strict)return;
   if(v==3)continue;
  }else if(strict&&prev)return;
  if(v>=4){
   if(!k)return;
   word[k]=0;
   auto it=mp.find(word);
   if(it==mp.end())return;
   sc+=it->second;
   buff[j++]=(v==4?' ':char(-x));k=0;
  }
  prev=v;
 }
 if(m<8||m>38||!j||buff[j-1]!='.')return;
 buff[j]=0;
 if(used.insert(buff).second){
  string kstr;
  for(int i=0;i<11;i++)kstr+=CODE[key[i]];
  ans.push({sc/m,name+" "+ord+" "+kstr+" "+buff});
  if(ans.size()>100)ans.pop();
 }
}
long long tries=0;
void run(int k,int used,int mex){
 if(k==11){if((used&14)==14){solve();tries++;}return;}
 if(k==10){key[10]=0;run(11,used,mex);return;}
 int hi=(k==4||k==9)?min(4,mex):mex;
 for(int i=0;i<hi;i++){key[k]=i;run(k+1,used|(1<<i),mex);}
}
int main(int argc,char**argv){
 ifstream f("work/words.txt"),q("work/reads.txt");string w;double sc;
 while(f>>w>>sc)mp[w]=sc;
 for(int i=0;i<36;i++){int v=1;for(char c:mb[i])v=v*2+(c=='-');morseDecode[v]=i<26?'a'+i:'0'+i-26;}
 strict=atoi(argv[1]);int n=0;
 while(q>>name>>ord>>t){
  if(!name.empty()&&name!="GBPO0000"&&name!="GOPB0000"&&name!="GBPO4000"&&ord!="row")continue;
  L=t.size();for(int i=0;i<L;i++)num[i]=t[i]>='A'?t[i]-'A':-t[i];
  run(0,0,atoi(argv[2]));n++;
 }
 vector<Hit>v;while(!ans.empty()){v.push_back(ans.top());ans.pop();}
 cout<<n<<" "<<tries<<" "<<used.size()<<endl;
 reverse(v.begin(),v.end());for(auto& h:v)cout<<h.first<<" "<<h.second<<endl;return 0;
}
