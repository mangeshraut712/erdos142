#include<vector>
#include<algorithm>
#include<iostream>
#include<numeric>
using namespace std;
bool ok(vector<int>const&x, vector<int>const&y,int q){
 vector<int>R(q);
 for(int i:x)for(int j:y)R[(2*j+q-i)%q]++;
 if(*min_element(R.begin(),R.end())<2)return false;for(int s=0;s<q;s++){int sum=0;for(int j:x)sum+=R[(j+q-s)%q]-1;if(sum<8*x.size())return false;}
 vector<int>I(q,-1);
 for(int i=0;i<(int)x.size();i++)I[x[i]]=i;
 for(int s=0;s<q;s++){
 vector<int> L={x[0]},seen(q);seen[x[0]]=1;
 for(int i=0;i<(int)L.size();i++)
 for(int j:y){
 int a=(2*j+s+q-L[i])%q;
 if(I[a]>=0&&!seen[a]){seen[a]=1;L.push_back(a);}
 }
 if(L.size()!=x.size())return false;
 }
 return true;
}
int main(){
 int Q=1;vector<int>X={0};
 for(int i=1;i<=10;i++){
 int k=X.size();for(int l=0;l<k;l++)X.push_back(X[l]+Q);Q*=3;
 if(i<7) continue;
 for(int q=Q+2;q<Q+200;q+=2){
 for(int a=2;a<q/2;a++){
 if(gcd(a,q)>1)continue;
 vector<int>Y;for(int v:X)Y.push_back(v*a%q);
 if(ok(X,Y,q)&&ok(Y,X,q)){cout<<i<<" "<<q<<" "<<a<<endl;return 0;}
 }}
 cerr<<i<<endl;
 }}
