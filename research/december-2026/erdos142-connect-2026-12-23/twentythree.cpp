// A full small interval verification without rank or frontier inputs.
#include <array>
#include <algorithm>
#include <cassert>
#include <cstdio>
int main(){
 std::array<unsigned,24> lo{};lo.fill(200);
 for(unsigned a=0;a<(1u<<23);a++){
   unsigned g=0;
   for(int d=1;2*d<23;d++)g+=__builtin_popcount(a&(a>>d)&(a>>(d+d)));
   unsigned j=__builtin_popcount(a);
   if(8*j==84+3*g)printf("mask %u\n",a);
   lo[j]=std::min(lo[j],g);
   assert(j<=9||9*g>=4*(j-9)*(j-9));
   assert(8*j<=84+3*g);
 }
 assert(lo[9]==0&&lo[10]==1&&lo[12]==4);
 for(unsigned j=0;j<=23;j++)printf("%d%c",lo[j],j<23?' ':'\n');
}
