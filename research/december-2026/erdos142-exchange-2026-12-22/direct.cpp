// Independent enumeration of all ties at the minimum positive count
// at each size. Run with a single maximum length, group by exact span.
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <cstdint>
#include <ctime>
using U=uint64_t;
int goal[55][55];bool win[55][55];
int main(int argc,char**argv){
 int stop=atoi(argv[1]);assert(stop<=54);
 int k,n,m,e;unsigned long long B;
 while(scanf("%d%d%d%d%llu",&k,&n,&m,&e,&B)==5)goal[n][m]=e;
 for(n=3;n<=stop;n++){
    time_t t=time(nullptr);
    for(m=1;m<n;m++){
       int g=goal[n][m];if(!g)continue;
       win[n][m]=true;
       for(int i=0;i<m;i++)
        for(int j=m+1;j<=n;j++)
          if((g-goal[n][i])*(j-m)>=(goal[n][j]-g)*(m-i))win[n][m]=false;
    }
    U end=U(1)<<n;long long hits=0;
    for(U f=(end>>1)|1;f<end;f+=2){
        int s=__builtin_popcountll(f);if(!win[n][s])continue;
        int limit=goal[n][s],count=0;
        for(int d=1;2*d<n && count<=limit;d++)count+=__builtin_popcountll(f&(f>>d)&(f>>(2*d)));
        assert(count>=limit);
        if(count==limit){hits++;printf("%d %d %d %llu\n",n,s,limit,(unsigned long long)f);}
    }
    fflush(stdout);
    fprintf(stderr,"%d %lld %ld\n",n,hits,long(time(nullptr)-t));
 }
}
