#include <algorithm>
#include <cassert>
#include <cstdio>
#include <iostream>
#include <vector>
using namespace std;
using I=long long;
using W=__int128;
struct Plane{I a,b,c;};
int main(){
  static I X[201][3002];
  auto fp=fopen("tmp/profiles","rb"); assert(fp && fread(X,sizeof(X),1,fp)==1); fclose(fp);
  I y[12],z[12],p[8],n;
  vector<Plane> rows[8];
  for(int i=0;i<12;++i) cin>>y[i]>>z[i];
  for(int i=0;i<8;++i){
    cin>>p[i]>>n;
    assert(n>0 && n<10 && (!i || p[i]>p[i-1]));
    rows[i]={{0,0,0},{-436000,0,1414000}};
    for(int j=0;j<n;++j){Plane l; cin>>l.a>>l.b>>l.c; rows[i].push_back(l);}
  }
  assert(cin && p[0]==0 && p[7]==500000);
  I count[2]={},rects=0,maxTop[2]={},slopeSlack=1000000;
  W credit[2]={};
  for(I a=0;a<5000;++a){
    I pref[5641]={};
    for(int s=0;s<5640;++s){
      I t=2*(a%100)+1,u=2*(s%10)+1;
      auto row=[&](int j){return (20-u)*X[j][s/10]+u*X[j][s/10+1];};
      pref[s+1]=pref[s]+(200-t)*row(100+a/100)+t*row(101+a/100);
    }
    const I v=564000+(1414*(a+1)+9)/10;
    const I start=max(0LL,(v+2-1000000+99)/100);
    for(I r=0;r<5000;++r){
      const I h=1000*a+3240000-1169*(r+1); // 10^7 times min h
      if(h<0) break;
      ++rects;
      I ell[8];
      for(int i=0;i<8;++i){
        I q=0;
        for(auto f:rows[i]) q=max(q,10000*f.a+f.b*(r+(f.b<0))+f.c*(a+(f.c<0)));
        ell[i]=q/10000-1;
        if(i) slopeSlack=min(slopeSlack,ell[i]-ell[i-1]+2*(p[i]-p[i-1]));
      }
      // Test a proposed height directly at each p-knot in range and
      // by linear interpolation at the left end p=(v+2-top)/2.
      auto admissible=[&](I end){
        I top=100*end, left=v+2-top;
        for(int i=7;i>=0;--i){
          if(left<=2*p[i]){ if(ell[i]>=top) return true; }
          else return i<7 && (ell[i]-top)*(2*p[i+1]-left)+(ell[i+1]-top)*(left-2*p[i])>=0;
        }
        return false;
      };
      I finish=start,hi=5640;
      assert(!admissible(hi));
      while(finish+1<hi){
        I mid=(finish+hi)/2;
        if(admissible(mid)) finish=mid;
        else hi=mid;
      }
      if(finish>start) assert(admissible(finish));
      assert(!admissible(finish+1));
      bool ok=false;
      for(int i=0;i<12;++i)
        ok|=h*(10000*y[i]+1000*r)>=10000000LL*(10000*y[i]-1000*r+2*r*z[i]);
      for(int q=0;q<=1;q++){
        I stop=q?(ok?max(start,ell[0]/100):start):finish;
        assert(stop<5640);
        count[q]+=stop-start;
        maxTop[q]=max(maxTop[q],stop);
        credit[q]+=pref[stop]-pref[start];
      }
    }
  }
  assert(slopeSlack>0);
  W total=credit[0]+2*credit[1],den=W(4000)*64*1000000000000LL*562123;
  I value=total*1000000/den;
  assert(total>0 && total<W(1000000000000LL)*100000000000LL);
  for(I rate:{562123000,562123001,562123040}){
    W denominator=W(4000)*64*1000000000000LL*rate;
    I lower=total*1000000000/denominator;
    I micro=total*1000000000000000LL/denominator;
    cout<<"rate "<<rate<<" credit in millionths "<<micro<<'\n';
    assert(lower==663671);
  }
  cout<<"rectangles "<<rects<<" min ell slope numerator slack "<<slopeSlack<<'\n';
  cout<<"cell totals "<<count[0]<<' '<<count[1]<<" max upper edge indices "<<maxTop[0]<<' '<<maxTop[1]<<" combined floor "<<value<<'\n';
  assert(count[0]==39530464547 && count[1]==1746591941 && value==663671);
}
