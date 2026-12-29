#include <cassert>
#include <cstdio>
#include <initializer_list>
using namespace std;
int main(){
 int tally=0,hits=0;
 for(int x=0;x<(1<<23);x++){
    int m=__builtin_popcount(x),e=0;
    for(int d=1;d<=11;d++)e+=__builtin_popcount(x&(x>>d)&(x>>(d*2)));
    for(int v:{27,28}){
        int z=184+(m-16)*v;
        if(z>0)assert(e*184*184>=23*z*z);
        assert(v*m-4*e<=16*v-4*23);
    }
    if(x==8110335||x==8356335){assert(m==16&&e==23);hits++;}
    tally++;
 }
 assert(hits==2);
 printf("N=23 checked %d subsets, paired prices 27/4 and 7\n",tally);
}
