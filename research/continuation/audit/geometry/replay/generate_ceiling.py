from pathlib import Path
import re
src=Path('gate_state.cpp').read_text()
def sub(a,b,n=1):
    global src
    assert src.count(a)==n,(a,src.count(a))
    src=src.replace(a,b)
sub('terminal cut.', 'terminal cut with asymmetric low lifts.')
sub('constexpr i64 rate = 560684','constexpr i64 rate = 560716')
sub('492000+1497*r-800*j','500000+1500*r-1000*j')
sub('if(h<=2400 || h>=240000)return 0;','assert(h>=22000 && h<240000);')
sub('380970000-1097*h-80000*w','391970000-1100*h-100000*w')
sub('784000000-697*h','784000000-700*h')
sub('dv<=S/10','dv<=12*S/100')
sub(r'<<"\nheight_difference_min "<<slack', '')
sub("static void report",r'''// Integrate the negative strip by its trapezoidal sections. With z
// as vertical height and divisor 1.5, the total has an affine density.
// Measure z in 1e-6 and use the two endpoint heights. For a segment
// [l,h] the mean z^2 equals (l^2+l*h+h^2)/3.
static i64 negative(i64 w,i64 raw) {
    if(raw>=0)return 0;
    i64 height=125000-100*(w-1001);
    assert(height>0 && raw%2==0);
    i64 left=std::max<i64>(0,height+raw+raw/2);
    wide b=height,l=left;
    wide span=b-l;
    wide mass=span*(wide(60)*986250*(b+l)+19*(b*b+b*l+l*l));
    return pos(mass,wide(12000)*1500*561*20);
}

// Compare the ideal untrimmed exchange by the exact value of its
// affine integrand at the interval midpoint.
static i64 exchange(i64 j,i64 w,i64 M){
    if(w>1000)return 0;
    i64 h=1500000-1500*w+1000*j;
    if(h>=50000)return 0;
    i64 lo=900000+h,hi=U-std::max<i64>(0,h);
    i64 bound=1256000000-175*(2*U-lo-hi);
    assert(800000<=lo && lo<hi && hi<=U);
    return ceil_ratio((hi-lo)*(M-bound),U);
}

static void report''')
sub('    i64 strip_sum=0,removal=0;','    i64 strip_sum=0,removal=0,sx=0,sz=0;\n    Map zbonus(fee.size());')
sub('i64 gain=strip(w,1508000-1497*w+800*j);','i64 h=1500000-1500*w+1000*j;\n            i64 gain=(102500<h && h<239900?strip(w,h):0);')
sub('''            i64 p=std::max(0,1725-4*(w-1001));
            bonus[k]=104000*p*p/(1497*561);''','''            i64 r=w-2001;
            bonus[k]=negative(w,500000+1500*r-1000*j);
            zbonus[k]=negative(w,564000+1414*r);
            sx+=bonus[k];
            if(!j)sz+=zbonus[k];''')
sub('12324','8640',2)
sub('        Prim p(fee);',r'''        std::cout<<"core_cap_numerator "<<mx<<'\n';
        Prim p(fee);''')
sub('1508000-1497*w+800*j','1500000-1500*w+1000*j')
sub('-2400<=h && h<=244800','97500<=h && h<=244900')
sub('    i64 R=S;', r'''    std::cout<<"negative_x_sum "<<sx<<"\nnegative_z_row "<<sz<<"\nfourth_floor "<<fourth_cost()<<'\n';
    i64 R=S;''')
sub('i64 mx=INT64_MAX,mz=INT64_MAX;', 'i64 mx=INT64_MAX,mz=INT64_MAX,cost=0;')
sub('''            i64 t=X.ordinary(j,w,M,0)+bonus[k];
            i64 u=X.ordinary(j,w,M,1)+(w<=1000?0:bonus[k]);''','''            i64 bill=exchange(j,w,M);
            cost+=bill;
            i64 t=X.ordinary(j,w,M,0)+bonus[k]-bill;
            i64 u=X.ordinary(j,w,M,1)+zbonus[k];''')
sub('>1600','>1800',2)
sub('-1600','-1800',2)
sub('    std::cout<<"extra_cell_count', '    assert(slack>0);\n    std::cout<<"extra_cell_count')
sub('            report(x,M,"X");',r'''            std::cout<<"exchange_sum "<<cost<<'\n';
            report(x,M,"X");''')
sub('return 290000000-700000*j+1560000*w-value;','return 41*(290000000-700000*j+1560000*w)/40-value;')
sub('auto rect=minimum(-3,0,534,569,[](i64,i64,i64 value){return value;});',r'''auto rect=minimum(-10,0,470,600,[](i64,i64 w,i64 value){
                return value-1010000000-950000*(w-500);
            });
            auto tail=minimum(90,100,800,1000,[](i64,i64 w,i64 value){
                return value-1256000000-350000*(w-1000);
            });
            auto low_end=-minimum(90,100,1000,1000,[](i64,i64,i64 a){return -a;});
            auto at_zero=minimum(-100,100,0,0,[](i64,i64,i64 a){return a;});
            assert(low_end<=1270000000 && at_zero>=200000000 && M>=1400000000);
            std::cout<<"maximum_low_end "<<low_end<<"\nminimum_zero "<<at_zero<<"\ntail_gap "<<tail<<'\n';''')
sub('return 278692*U+1404124000*w-75628000*a+396183*w*w-50737*a*w+1743*a*a-1000*value;', 'return 203*(278692*U+1404124000*w-75628000*a+396183*w*w-50737*a*w+1743*a*a)/200-1000*value;')
sub('rect>=1040000000','rect>0 && tail>0')
sub('rectangle_minimum','negative_gap')
fourth=Path('third_cost.h').read_text().split('I fourth_profile')[0]
for a,b in [('I','i64'),('Wide','wide'),('require','assert'),('N','n'),('B','S'),('quotient','pos')]:
    fourth=re.sub(r'\b'+a+r'\b',b,fourth)
fourth=fourth.replace('492000+1497*s-80*t','500000+1500*s-100*t').replace('422928','421072').replace('377420788147453364','372753777786585298').replace('5800','5750')
sub('int main(){',fourth+'\nint main(){')
Path('ceiling_state.cpp').write_text(src)
