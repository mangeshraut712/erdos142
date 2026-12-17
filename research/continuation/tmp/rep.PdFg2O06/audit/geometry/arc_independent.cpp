// Second implementation for arc_certificate.py. Use C++17 with UBSan.
// Extends prefixes using all suffix tests. The rational inverse uses a
// weighted circulant rather than cumulative sums. Primitive frequencies
// are tested via Ramanujan sums rather than cyclotomic division.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using I=__int128_t;
using J=long long;
using Word=vector<int>;
using Vec=vector<I>;
using Mask=unsigned long long;
I magnitude(I a){return a<0?-a:a;}
I divisor(I a,I b){while(b){I c=a%b;a=b;b=c;}return a;}
long long small(I a){assert(a>=0 && a<((I)1<<62));return (long long)a;}
struct rule{
    vector<J> c;
    I mass;
};
struct cycle{
    int q;
    Word v;
    I num,den;
    Mask A,B;
};
int binom(int n,int k){
    int c=1; for(int i=1;i<=k;i++)c=c*(n+1-i)/i; return c;
}
int mobius(int n){
    int v=1;
    for(int j=2;j<=n;j++)if(n%j==0){
        n/=j; v=-v; if(n%j==0)return 0;
    }
    return v;
}
int ram(int q,int t){
    int v=0;
    for(int d=1;d<=q;d++)
        if(q%d==0 && t%d==0)v+=d*mobius(q/d);
    return v;
}
Mask frequencies(const Vec &z){
    Mask result=0;
    int n=(int)z.size();
    for(int q=2;q<=n;q++)if(n%q==0){
        for(int i=0;i<q;i++){
            I sum=0;
            for(int j=0;j<n;j++)sum+=z[j]*ram(q,j-i);
            if(sum){result|=1ULL<<q;break;}
        }
    }
    return result;
}
int weight(Mask m){
    int phi=0;
    for(int q=2;q<63;q++)if(m&(1ULL<<q))
        for(int j=1;j<q;j++)if(gcd(j,q)==1)phi++;
    return phi;
}
cycle inspect(const Word &v,int D){
    int q=(int)v.size();
    assert(q>0 && q<63 && accumulate(v.begin(),v.end(),0)==0);
    Vec y(v.begin(),v.end()); I den=1;
    for(int z=0;z<=D;z++){
        Vec w(q,0);
        for(int j=0;j<q;j++)
            for(int a=1;a<q;a++)w[j]+=a*y[(j+a)%q];
        den*=q;
        y=w;
    }
    I num=*max_element(y.begin(),y.end())-*min_element(y.begin(),y.end());
    I g=divisor(num,den);
    Vec y2=y;for(auto &x:y2)x*=x;
    return {q,v,num/g,den/g,frequencies(y),frequencies(y2)};
}
struct ArcSearch{
    int D,n,a,b,limit,cap;
    vector<vector<rule>> checks;
    set<Word> full;
    vector<J> hits;
    void enumerate(Word &v){
        int len=(int)v.size();
        if(len>0){
            for(int k=2;k<=len;k++)
                for(const auto &r:checks[k]){
                    I z=0;
                    for(int j=0;j<k;j++)z+=(I)r.c[j]*v[len-k+j];
                    if(b*magnitude(z)>=a*r.mass)return;
                }
            hits[len]++;
        }
        if(len==limit){full.insert(v);return;}
        for(int w=-cap;w<=cap;w++){
            v.push_back(w); enumerate(v);v.pop_back();
        }
    }
    void run(int index,istream& in,istream& widths){
        int nr;
        in>>D>>n>>a>>b>>nr;
        assert(D>0 && D<16 && n>D+2 && a>0 && a<b && nr>0 && in);
        limit=n-D-1;
        cap=((1<<D)*a-1)/b;
        checks.resize(limit+1);hits.assign(limit+1,0);
        for(int i=0;i<nr;i++){
            int k;in>>k; assert(k>=2 && k<=limit);
            rule r;r.c.resize(k);
            Vec h(k+D+1,0);
            for(int l=0;l<k;l++){
                in>>r.c[l];
                for(int j=0;j<=D+1;j++)h[l+j]+=(I)r.c[l]*binom(D+1,j)*((j&1)?-1:1);
            }
            I sum=0;
            for(I x:h)sum+=magnitude(x);
            assert(sum>0 && sum%2==0 && in);
            r.mass=sum/2;
            checks[k].push_back(r);
        }
        Word v;
        enumerate(v);
        int rounds=0;J total=(J)full.size();
        // Each word represents a directed edge between its end words.
        // Prune in synchronous rounds using the inverse orientation.
        while(true){
            set<Word> remove;
            map<Word,int> into,from;
            for(const auto &u:full){
                into[Word(u.begin(),u.end()-1)]++;
                from[Word(u.begin()+1,u.end())]++;
            }
            for(const auto &u:full)
                if(!from.count(Word(u.begin(),u.end()-1))
                        || !into.count(Word(u.begin()+1,u.end())))remove.insert(u);
            if(remove.empty()){
                assert(into==from && into.size()==full.size());
                break;
            }
            for(const auto &u:remove)full.erase(u);
            rounds++;
        }
        map<Word,Word> pred;
        for(const auto &u:full)
            pred[Word(u.begin()+1,u.end())]=Word(u.begin(),u.end()-1);
        set<Word> types;
        while(!pred.empty()){
            auto start=pred.begin()->first,w=start;
            Word seq;
            do{
                seq.push_back(w.back());
                auto old=w;w=pred.at(old);pred.erase(old);
            }while(w!=start);
            reverse(seq.begin(),seq.end());
            auto least=seq;
            for(size_t i=1;i<seq.size();i++){
                rotate(seq.begin(),seq.begin()+1,seq.end());
                least=min(least,seq);
            }
            assert(types.insert(least).second);
        }
        cout<<"CASE "<<index<<" "<<D<<" "<<n<<" "<<a<<" "<<b<<" "<<nr<<" "
            <<total<<" "<<rounds<<" "<<full.size()<<" "<<types.size()<<"\n";
        cout<<"WORDS";for(int j=1;j<=limit;j++)cout<<" "<<hits[j];cout<<"\n";
        vector<cycle> solutions;
        for(auto &block:types){
            cycle c=inspect(block,D);
            cout<<"CYCLE "<<c.q;
            for(int x:block)cout<<" "<<x;
            cout<<" "<<small(c.num)<<" "<<small(c.den)<<" "<<c.A<<" "<<c.B<<"\n";
            solutions.push_back(c);
        }
        string line;
        assert(getline(widths,line));
        istringstream lit(line);
        J x,y;char slash;
        while(lit>>x>>slash>>y){
            assert(slash=='/' && x>0 && y>0 && x*b<=y*a);
            Mask A=0,B=0;int kill=0;
            for(auto &c:solutions){
                if(c.num*y>=c.den*x)kill=max(kill,c.q);
                else {A|=c.A;B|=c.B;}
            }
            B&=~A;
            int order=2*D+1+(D+1)*weight(A)+weight(B);
            int sites=max(max(n,order),(D+2)/2*kill)+2*rounds;
            cout<<"WIDTH "<<x<<" "<<y<<" "<<A<<" "<<B<<" "<<kill<<" "<<order<<" "<<sites<<"\n";
        }
    }
};
int main(){
    ifstream in("arc_filters.txt"),widths("arc_widths.txt");
    int runs;in>>runs;assert(in && widths && runs==9);
    for(int r=1;r<=runs;r++){ArcSearch S;S.run(r,in,widths);}
    string tail;assert(!(in>>tail) && !(widths>>tail));
}
