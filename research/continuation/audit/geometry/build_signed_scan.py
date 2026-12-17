from pathlib import Path
s=Path('plane_integral.hpp').read_text().replace('1124*K','1126*K').replace('562*1000000','563*1000000')
s=s[:s.index('    207,')]+"""    240,300,365,435,507,581,655,728,798,868,931,
    988,1038,1082,1119,1150,1176,1199,1218,1234,1249
""" + s[s.index('};'):]
s=s.replace('quad*3,10000000','quad*4,10000000')
s=s.replace('total<430000000','total<450000000')
s=s.replace("    std::cout<<\"nested\";\n    for(i64 v:G)std::cout<<' '<<v;\n    std::cout<<'\\n';","")
Path('signed_integral_expl.hpp').write_text(s)
s=Path('plane_state.cpp').read_text()
s=s.replace('constexpr i64 rate = 561390;','static i64 rate;').replace('int main(){','''#include <fstream>
int main(int argc,char** argv){
    assert(argc>=2);
    rate=std::atoi(argv[1]);
    i64 init=argc>2?std::atoll(argv[2]):1003000000;
    i64 tail=argc>3?std::atoll(argv[3]):1252000000;''')
s=s.replace('plane_integral.hpp','signed_integral_expl.hpp').replace('1500*562*20','1500*563*20').replace('963200','961200')
s=s.replace('static i64 exchange(i64 j,i64 w,i64 M)','static i64 exchange(i64 j,i64 w,i64 M, i64 base)').replace('i64 bound=1256000000','i64 bound=base').replace('exchange(j,w,M);','exchange(j,w,M,tail);')
s=s.replace('    weights();','''    low=112670;
    high=15448;
    hat=176500;
    deep=0;
    weights();''').replace('1003000000)','init)').replace('R=1003000000;','R=init;')
s=s.replace('>=hat);','>=2500);')
s=s.replace('    i64 R=init;', '''    i64 bonusLow=0;
    for(int j=-100;j<=100;j++)for(int w=0;w<=1000;w++){
        i64 raw=1500*w-500000-1000*j;
        i64 b=raw<0?(negative(w+2001,raw)+Partial::addition(w+2001,raw))*2:0;
        if(std::abs(raw)<=2500)b-=340000;
        bonus[index(j,w)]=b;
        bonusLow+=b;
    }
    std::cout<<"signed "<<bonusLow<<'\\n';
    i64 R=init;''')
s=s.replace('t-1800','t-2400').replace('u-1800','u-2400').replace('out-320','out-400')
s=s[:s.index('            assert(qcap')] + '''            std::cout<<"qcap "<<qcap<<" qmax "<<qmax<<'\\n';
            report(x,M,"X"); report(z,M,"Z");
            auto minimum=[&](int l,int h,int p,int q,auto f){
                i64 ret=INT64_MAX;
                for(i64 j=l;j<=h;j++)for(i64 w=p;w<=q;w++)ret=std::min(ret,f(j,w,x[index(j,w)]));
                return ret;
            };
            i64 gap=minimum(9,37,0,85,[](i64 j,i64 w,i64 value){
                return (5*(290000000-700000*j+1560000*w))/4-value;
            });
            auto rect=minimum(-10,0,456,600,[](i64,i64 w,i64 value){
                return value-1000000000-950000*(w-500);
            });
            auto tgap=minimum(87,100,720,1000,[&](i64,i64 w,i64 value){
                return value-tail-424000*(w-1000);
            });
            auto poly=minimum(40,60,120,450,[](i64 j,i64 w,i64 value){
                i64 a=10*j;
                return 115*(278692*U+1404124000*w-75628000*a+396183*w*w-50737*a*w+1743*a*a)/100-1000*value;
            });
            auto cut0=minimum(-27,0,0,330,[](i64 j,i64 w,i64 value){
                return value-284000000+700000*j-1320000*w-550*w*w;
            });
            std::cout<<"high "<<gap<<" neg "<<rect<<" tail "<<tgap<<" right "<<poly<<" strip "<<cut0
                     <<" nested "<<minimum(0,100,0,1000,Partial::gap)<<'\\n';
            std::ofstream stream("replay/signed-expl.bin",std::ios::binary);
            stream.write(reinterpret_cast<char*>(x.data()),x.size()*8);
            stream.write(reinterpret_cast<char*>(z.data()),z.size()*8);
        }
    }
}
'''
s=s.replace('    weights();','    ;')
s=s[:s.index('static i64 credit')]+"""#include <fstream>
static i64 credit(const Map& x){
    static i64 t[51][1001]{};
    static bool ready=false;
    if(!ready){
        std::ifstream f("replay/clip_weights.bin",std::ios::binary);
        f.read(reinterpret_cast<char*>(t),sizeof(t));
        assert(f);
        ready=true;
    }
    wide mass=0;
    for(int j=0;j<=50;j++)for(int i=0;i<=1000;i++)mass+=wide(t[j][i])*x[index(j,i)];
    return pos(mass*U,wide(4000)*64*m*m*m*rate);
}

""" +s[s.index('static void weights('):]
Path('signed_expl.cpp').write_text(s.replace('dv<=12*S/100 && dw<=17*S/10','dv<=22*S/100 && dw<=23*S/10'))
