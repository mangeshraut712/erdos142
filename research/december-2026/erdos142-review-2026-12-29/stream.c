#include <stdio.h>
#include <zstd.h>
int main(void){
 static char in[131072],out[131072];
 ZSTD_DCtx *d=ZSTD_createDCtx(); size_t n,r=1;
 while((n=fread(in,1,sizeof(in),stdin))){
 ZSTD_inBuffer i={in,n,0};
 while(i.pos<n){ZSTD_outBuffer o={out,sizeof(out),0};
 r=ZSTD_decompressStream(d,&o,&i); if(ZSTD_isError(r))return 1;
 if(fwrite(out,1,o.pos,stdout)!=o.pos)return 2;}}
 return r!=0||ferror(stdin);
}
