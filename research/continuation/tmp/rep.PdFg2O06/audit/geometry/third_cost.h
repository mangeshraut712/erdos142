// Independent lower integral for the fourth-coordinate supplement.
// For each plane take a minimum over eight corners, then bisect.
I fourth_cost() {
    constexpr I m=200, q=1000/m;
    constexpr std::array<std::array<I,5>,2> planes = {{
        {-19340,573763,647914,-2182716,467300},
        {334950,566590,-564680,-7687500,460000}
    }};
    Wide sum=0;
    I count=0, top=0;
    for(I i=0;i<500;i+=q) for(I j=0;j<500;j+=q) {
        if(1000*j<1169*(i+q)-324000)continue;
        for(I k=0;k<250;k+=q) {
            if(1000*k<1414*(j+q)-436000)continue;
            I z=0;
            for(auto [a,b,c,d,g]:planes) {
                I lo=2*B, ve=0;
                for(I r:{i,i+q})for(I t:{j,j+q})for(I s:{k,k+q}) {
                    lo=std::min(lo,1000*a+b*r+c*t+d*s);
                    ve=std::max(ve,492000+1497*s-80*t);
                }
                require(ve+4<2*g);
                if(lo<=0) continue;
                I p=lo/N;
                require(p<2*g);
                I L=0,R=U;
                while(L+1<R) {
                    I c=(L+R)/2;
                    if (p*(2*g-ve+c-4)>=2*g*(c+2)) L=c;
                    else R=c;
                }
                z=std::max(z,L);
            }
            require(z<=500000);
            if(z==0)continue;
            top=std::max(z,top);
            ++count;
            // Trapezoid, affine at each upper s corner.
            const I base=27600000-8100*(k+q);
            sum+=Wide(z)*(base+base+146*z)/2;
        }
    }
    require(count==131215 && top==422928 && sum==Wide(377420788147453364LL));
    const I mu=1000*rate+1;
    const I floor=quotient(sum*10000000000000LL,Wide(256)*m*m*m*mu*mu);
    require(floor>=5800);
    return floor;
}
I fourth_profile(const Grid& X) {
    I gap=2*B;
    for(I i=0;i<=25;++i)for(I j=0;j<=500;++j)
        gap=std::min(gap,X[(J+i)*cols+j]-(276000000-810000*i+1460000*j));
    require(gap>0);
    return gap;
}
