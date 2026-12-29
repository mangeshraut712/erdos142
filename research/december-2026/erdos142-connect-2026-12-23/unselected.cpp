// Check why the selection in X is needed, using all three relevant objectives.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
int main(){
 for(int n:{8,24}){
    unsigned r=0;int peak=0;
    for(unsigned b=0;b<(1u<<n);b++){
        unsigned g=0;
        for(int d=1;2*d<n;d++)g+=__builtin_popcount(b&(b>>d)&(b>>(d+d)));
        unsigned j=__builtin_popcount(b);
        if(g==0)r=std::max(r,j);
        peak=std::max(peak,20*int(j)-3*int(g));
        if(n==24){
           assert(j<=10||9*g>=5*(j-10)*(j-10));
           if(b==16220655)assert(j==16&&g==20);
        }
    }
    assert(n==8?(r==4&&peak==124):(r==10&&peak==260));
    printf("n=%d r=%d 20C=%d\n",n,r,peak);
 }
 assert(6*124*124>260*260);
}
