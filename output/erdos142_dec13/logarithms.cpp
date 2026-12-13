// Search for bijective logarithms by assigning one prime at a time.
// Unobserved entries are reported as unknown, never as nonexistence.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using L=long long;
int m,v[601],used[601],largest[601];
L nodes,limit;
vector<int> P;
vector<vector<int>> T;
bool search(int i) {
    if(i==int(P.size())) return true;
    if(++nodes>limit && 3*P[i]<=m) return false;
    int p=P[i];
    if(2*p>m){
        int x=1;
        for(int j=i;j<int(P.size());j++){
            while(x<m&&used[x])++x;
            v[P[j]]=x++;
        }
        return true;
    }
    // From here only doubletons followed by singletons remain. The allowed
    // doubletons are edges of the cycles of translation by v[2]. Break
    // each cycle at an occupied vertex (or anywhere if the cycle is free).
    if(3*p>m && p>2){
        const int d=v[2],g=gcd(m,d);
        vector<int> possible;
        for(int a=0;a<g;a++) {
            int t=a;
            for(int j=0;j<m/g && !used[t];j++)t=(t+d)%m;
            int acc=-1;
            for(int j=0;j<m/g;j++,t=(t+d)%m){
                if(used[t])acc=-1;
                else if(acc<0)acc=t;
                else {possible.push_back(acc);acc=-1;}
            }
        }
        int j=i;
        while(j<int(P.size())&&2*P[j]<=m) j++;
        if(int(possible.size())<j-i)return false;
        for(int a=i;a<j;a++){
            int x=possible[a-i];
            v[P[a]]=x;used[x]=P[a];v[2*P[a]]=(x+d)%m;used[v[2*P[a]]]=2*P[a];
        }
        return search(j);
    }
    // Equal patterns can be ordered without loss.
    int lo=i && P[i-1]*P[i-1]>m && m/P[i-1]==m/p?v[P[i-1]]+1:1;
    for(int x=lo;x<m;x++){
        if(used[x] || (p==2 && m%x)) continue;
        int n=0;
        for(int a:T[i]) {
            int b=v[a/p]+x;
            if(b>=m)b-=m;
            if(used[b])break;
            used[b]=a; v[a]=b; ++n;
        }
        if(n==int(T[i].size())&&search(i+1))return true;
        for(int j=0;j<n;j++)used[v[T[i][j]]]=0;
        if(nodes>=limit) return false;
    }
    return false;
}
int main(int argc,char**argv){
    if(argc!=4)return 2;
    int hi=stoi(argv[2]); if(hi>600||stoi(argv[1])<2||stoi(argv[1])>hi)return 2;
    limit=stoll(argv[3]);
    for(int p=2;p<=hi;p++)if(!largest[p])for(int n=p;n<=hi;n+=p)largest[n]=p;
    for(m=stoi(argv[1]);m<=hi;m++){
        fill(used,used+m,0); used[0]=1; v[1]=0; nodes=0;
        T.clear(); P.clear();
        for(int p=2;p<=m;p++)if(p==largest[p]){
            P.push_back(p); T.emplace_back();
            for(int a=p;a<=m;a+=p)if(largest[a]==p)T.back().push_back(a);
        }
        if(search(0)){
            cout<<m;
            for(int p:P)cout<<' '<<v[p];
            cout<<endl;
        }
        else cerr<<"Unknown "<<m<<" "<<nodes<<endl;
    }
}
