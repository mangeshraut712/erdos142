"""Local source generator for candidate numerical witnesses at the new cut."""
from pathlib import Path
def edit(s):
 for old,new in [
    ('240,300,365,435,507,581,655,728,798,868,931','260,322,389,459,532,606,680,751,819,887,948'),
    ('988,1038,1082,1119,1150,1176,1199,1218,1234,1249','1002,1050,1091,1126,1156,1181,1202,1220,1236,1242'),
    ('439000','444000'),('416000','450500'),('912','886'),('3824','3772'),
    ('500000-100*','510000-100*'),('500000+1500*','510000+1500*'),
    ('600000-100*','610000-100*'),('144000-100*','167000-100*'),
    ('600000*len','610000*len'),('144000**2','167000**2'),
    ('963200','961700'),('19*w','18*w'),('19*(b*b','18*(b*b'),('19*144000','18*167000'),
    ('5*n+15*','51*n//10+15*'),('5*K+15*','51*K/10+15*'),
    ('s<300 || 30*s<43*(t+1)-138*K/10','s<320 || 750*s<1075*(t+1)-337*K'),
    ('max(300,(43*(t+1)-138*n//10+29)//30)','max(320,(1075*(t+1)-337*n+749)//750)'),
    ('416*n+1500*t','4505*n+15000*t'), ('15000*t)//1000','15000*t)//10000'),
    ('439*n+1500','444*n+1500'),
    ('12000;j++','12200;j++'),('12001> J','12201> J'),
    ('total<430000000','total<460000000'),
 ]:
  s=s.replace(old,new)
 return s
s=edit(Path('seven_credit.py').read_text())
s=s[:s.index('def fee(')]+s[s.index('def low('):]
s=s[:s.index('if __name__')]
s=s.replace("starts at .15", "starts at .16")
Path('cells_credit.py').write_text(s)
h=edit(Path('seven_integral.hpp').read_text())
h=h[:h.index('// Integrate each positive-part')]+'}\n'
Path('cells_integral.hpp').write_text(h)

s=edit(Path('seven_state.cpp').read_text())
s=s[:s.index('static i64 strip(')]+s[s.index('// Integrate the negative strip'):]
s=s.replace('seven_integral.hpp','cells_integral.hpp').replace('seven_low','low_credit').replace('seven_sum','signed_sum')
s=s.replace('constexpr i64 rate = 561950;', 'static i64 rate;')
s=s.replace('i64 h=1500000-1500*w+1000*j;', 'i64 h=1490000-1500*w+1000*j;')
s=s.replace('88000','114000').replace('824000','772000').replace('1253000000-212','1247000000-220').replace('724000<=lo','662000<=lo')
s=s.replace('w<=400','w<=394')
s=s.replace('int main(){','''#include "cells_loss.hpp"
#include <fstream>
int main(int argc,char** argv){
    assert(argc>=2);
    rate=std::atoi(argv[1]);
    const i64 initial=argc>2?std::atoll(argv[2]):1003000000;
    const bool exploration=argc>3;''')
s=s.replace('1003000000),z','initial),z').replace('R=1003000000;','R=initial;')
s=s.replace('    weights();','    weights();').replace('i64 low,high,hat,boost;','i64 low,high,boost;').replace('>>high>>hat>>boost;','>>high>>boost;').replace('&& hat>0','')
s=s.replace('    Partial::setup();','    Partial::setup();\n    CellCharge loss;')
s=s.replace('    Map zbonus(bonus.size());','    Map zbonus(bonus.size()),base_x(bonus.size()),base_z(bonus.size());')
s=s.replace('i64 a=510000+1500*r-1000*j,b=564000+1414*r;', 'i64 a=510000+1500*r-1000*j,b=564000+1414*r;')
s=s.replace('        i64 c=Partial::charge(w,a),d=Partial::charge(w,b);\n        cx+=c; if(!j)cz+=d;\n        bonus[k]=negative(w,a)+p-c;\n        zbonus[k]=negative(w,b)+q-d;','''        base_x[k]=negative(w,a)+p;
        base_z[k]=negative(w,b)+q;''')
s=s.replace('sx+=bonus[k]; tx+=p;','sx+=base_x[k]; tx+=p;').replace('sz+=zbonus[k];tz+=q;','sz+=base_z[k];tz+=q;')
s=s[:s.index('    {\n        auto strip1=')]+s[s.index('    i64 total=0,corners=0,zsum=0;'):]
s=s.replace('1500*w-500000-1000*j','1500*w-490000-1000*j').replace('bonus[k]-=340000','bonus[k]-=400000')
s=s.replace('assert(single>=66650)','assert(single>=65500)').replace('66650','65000')
s=s.replace('    std::cout<<"cost_x_sum "<<cx<<"\\ncost_z_row "<<cz<<\'\\n\';','')
s=s.replace('negative_x_sum','gross_x_sum').replace('negative_z_row','gross_z_row')
s=s.replace('Prim X(x),Z(z);','''Prim X(x),Z(z);
        cx=0;cz=0;
        loss.assign(z);
        for(int j=-100;j<=100;j++)for(int w=1001;w<width;w++){
            int k=index(j,w);
            i64 r=w-2001;
            i64 c=loss.charge(r,510000+1500*r-1000*j);
            i64 d=loss.charge(r,564000+1414*r);
            cx+=c; if(!j)cz+=d;
            bonus[k]=base_x[k]-c;
            zbonus[k]=base_z[k]-d;
        }''')
s=s.replace('+hat+boost','+boost').replace('boost+hat+','boost+')
s=s.replace('        } else {\n            assert(0<R','''        } else {
            std::cout<<"cost_x_sum "<<cx<<"\\ncost_z_row "<<cz<<'\\n';
            loss.report();
            assert(0<R''')
s=s.replace('            assert(qcap<=8600000 && qmax<=1300000000 && *std::max_element(z.begin(),z.end())<=1429000000);','')
s=s.replace('57*(290000000-700000*j+1560000*w)/50','123*(290000000-700000*j+1560000*w)/100')
s=s.replace('109*(278692','115*(278692')
s=s.replace('minimum(-10,0,456,600','minimum(-12,0,443,610').replace('1005000000-950000','1013000000-900000')
s=s.replace('minimum(87,100,720,1000','minimum(85,100,660,1000').replace('1253000000-424000','1247000000-440000')
s=s.replace('minimum(87,100,1000,1000','minimum(85,100,1000,1000')
s=s.replace('minimum(-40,-26','minimum(-41,-26')
s=s[:s.index('            auto cut0=')]+s[s.index('            std::cout<<"gate_gap '):]
s=s.replace('<<"\\ncut0_gap "<<cut0','')
s=s.replace('            assert(nested_gap>0 && R*S>=1000*Partial::free_floor*(1000*rate+1));','''            if(exploration){
                std::ofstream stream("replay/cells.bin",std::ios::binary);
                stream.write(reinterpret_cast<char*>(x.data()),x.size()*8);
                stream.write(reinterpret_cast<char*>(z.data()),z.size()*8);
            } else {
                assert(nested_gap>0 && R*S>=1000*Partial::free_floor*(1000*rate+1));
                assert(gap>0 && rect>0 && tail>0 && poly>U);
            }''')
Path('cells_state.cpp').write_text(s)
s=s.replace('    weights();','')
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
Path('cells_expl.cpp').write_text(s)
for file,old,new in [('cells_integral.hpp','for(int sigma=0;sigma<K','for(int sigma=320;sigma<K'),('cells_credit.py','for i in range(n):\n        W','for i in range(320,n):\n        W')]:
    f=Path(file);f.write_text(f.read_text().replace(old,new))
for name in ['cells_state.cpp','cells_expl.cpp']:
    f=Path(name);f.write_text(f.read_text().replace('>=65500','>=75600').replace('65000','75600').replace('<=1020000','<=1120000'))
for file in ['cells_integral.hpp','cells_credit.py','cells_expl.cpp','cells_state.cpp']:
 f=Path(file)
 s=f.read_text()
 for old,new in [
    ('260,322,389,459,532,606,680,751,819,887,948','262,324,390,461,534,608,682,753,822,890,951'),
    ('1002,1050,1091,1126,1156,1181,1202,1220,1236,1242','1005,1053,1094,1129,1159,1184,1205,1223,1239,1243'),
    ('70000LL*(K','80000LL*(K'),('700LL*(100','800LL*(100'),
    ('+700*np.arange','+800*np.arange'),('row=y+35*','row=y+40*'),
    ('961700','965700'),('1013000000-900000','1017000000-900000'),
    ('1247000000-220','1249000000-215'),('1247000000-440000','1249000000-430000')]:
    s=s.replace(old,new)
 f.write_text(s)
for file in ['cells_expl.cpp','cells_state.cpp']:
 f=Path(file);f.write_text(f.read_text().replace('75600','75750'))
