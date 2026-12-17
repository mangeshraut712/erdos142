// Included in the generated C++17 replay after the Region structure.
// Moments of each tetrahedron are accumulated independently from the
// Python computation with face vertices and the tetrahedron centroid.
struct Position {
    I t, s;
};
struct Segment {
    Position lo, hi;
};
using OGrid = std::array<Segment,57>;
constexpr I scale9=1000000000;
Wide integrated(const std::array<Position,4>& v) {
    Wide st=0,ss=0,tt=0,ts=0,uu=0;
    for (auto [t,s] : v) {
        require(400000000<=t && t<=600000000);
        require(120000000<=s && s<=450000000);
        st+=t;ss+=s;tt+=Wide(t)*t;ts+=Wide(t)*s;uu+=Wide(s)*s;
    }
    const Wide total=Wide(20)*278692*scale9*scale9
        +5*(1404124*ss-75628*st)*scale9
        +396183*(ss*ss+uu)-50737*(ss*st+ts)+1743*(st*st+tt);
    require(total>0);
    return total;
}
Wide prism(const std::array<Segment,3>& v) {
    Wide total=0;
    for (int i=0;i<3;++i) {
        const I height=v[i].hi.s-v[i].lo.s;
        require(height>=0);
        if (!height) continue;
        std::array<Position,4> tet{};
        for (int j=0;j<=i;++j) tet[j]=v[j].lo;
        for (int j=i;j<3;++j) tet[j+1]=v[j].hi;
        total+=height*integrated(tet);
    }
    return total;
}
I loss(const Region& region) {
    Wide total=0;
    I first=0,last=0,triangles=0;
    OGrid old{};
    auto row=[&](I w,I z) {
        OGrid now{};
        const I start=1169*w-324000+1000*z;
        for(I i=0;i<=56;++i) {
            const I t=start+i*2000;
            const I bottom=1414*t-436000000;
            I high=bottom;
            for(const auto& panel:region.data) for(auto [a,b,c]:panel.forms) {
                const I num=a*1000000+b*1000*w+c*t;
                const I top=num/1000+(num%1000>0);
                high=std::max(top,high);
            }
            if (i==56||w>=757) require(high==bottom);
            now[i]={{1000*t,bottom},{1000*t,high}};
        }
        if(last>0) {
            require(w>last);
            for(int i=1;i<=56;++i) {
                const Wide a=prism({old[i-1],old[i],now[i-1]});
                const Wide b=prism({old[i],now[i-1],now[i]});
                triangles+=2;
                // Round once per rectangular patch, strictly upwards.
                total+=(w-last)*2000*((a+b+scale9-1)/scale9);
            }
        } else first=w;
        old=now;
        last=w;
    };
    for(auto [y,z]:profile) row(y,z);
    for(I y=649;y<=757;y+=4) row(y,0);
    require(first==500 && last==757 && triangles==4368);
    const Wide den=Wide(scale9)*scale9*1920*rate;
    return quotient(total+den-1,den);
}
