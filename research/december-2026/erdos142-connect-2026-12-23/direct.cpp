// Check price 1 directly, no free-rank inputs. N <= 37.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <vector>
using W=unsigned long long;
int main(int argc,char**argv){
 assert(argc==2);
 int top=atoi(argv[1]);assert(1<=top&&top<=37);
 int best=1;printf("1 0 1\n");
 for(int n=2;n<=top;n++){
    std::vector<W> masks;
    W last=W(1)<<(n-1);
    for(W x=last+1;x<2*last;x+=2){
       int s=__builtin_popcountll(x);
       for(int j=1;2*j<n&&s>=best;j++)
          s-=__builtin_popcountll(x&(x>>j)&(x>>(2*j)));
       if(s>=best){
          if(s>best){masks.clear();best=s;}
          masks.push_back(x);
       }
    }
    for(W x:masks)printf("%d %d %llu\n",n,__builtin_popcountll(x)-best,x);
    fprintf(stderr,"%d %d %zu\n",n,best,masks.size());
 }
}
