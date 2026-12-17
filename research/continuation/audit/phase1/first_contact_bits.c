/* Third independent full-profile enumeration via the intersection of bit shifts. */
#include <stdio.h>
#include <stdint.h>
#include <limits.h>
#include <stdlib.h>
#define N 26
static unsigned best[6][N+1][N+1];
int main(void)
{
    for(int k=3;k<=5;k++)
        for(int n=1;n<=N;n++)
            for(int j=1;j<=n;j++) best[k][n][j]=UINT_MAX;
    unsigned long long masks=0;
    for(uint32_t z=1;z<(1u<<N);z++){
        int n=(int)(sizeof(unsigned)*CHAR_BIT)-__builtin_clz(z);
        int j=__builtin_popcount(z);
        unsigned e3=0,e4=0,e5=0;
        for(int d=1;2*d<n;d++){
            uint32_t pair=z&(z>>d);
            uint32_t triple=pair&(pair>>d);
            e3+=__builtin_popcount(triple);
            e4+=__builtin_popcount(triple&(triple>>d));
            e5+=__builtin_popcount(triple&(triple>>(2*d)));
        }
        if(e3<best[3][n][j]) best[3][n][j]=e3;
        if(e4<best[4][n][j]) best[4][n][j]=e4;
        if(e5<best[5][n][j]) best[5][n][j]=e5;
        masks++;
    }
    if(masks+1!=(1ull<<N)) return EXIT_FAILURE;
    for(int k=3;k<=5;k++) for(int n=1;n<=N;n++){
        printf("%d %d",k,n);
        for(int j=0;j<=n;j++){
            if(j<n && best[k][n-1][j]<best[k][n][j])
                best[k][n][j]=best[k][n-1][j];
            printf(" %u",best[k][n][j]);
        }
        putchar('\n');
    }
    return 0;
}
