// Independent integer widths for each possible clipping t bin.
// Use an affine recurrence for the primitive on the intervals in t.
struct CellCharge {
    static constexpr int steps=443, cols=3000;
    static constexpr i64 dt=2000, C=1886000;
    std::vector<std::int32_t> lengths;
    std::array<i64,steps+1> density{}, slope{}, value{};
    i64 max_total=0;
    static i64 trim(int j){return std::max<i64>(0,270000-3*(C-U-(j+1)*dt)/2);}
    static i64 up(i64 a,i64 b){return a/b+int(a%b>0);}
    static i64 down(i64 a,i64 b){return a/b-int(a%b<0);}
    CellCharge():lengths(steps*cols) {
        for(int j=0;j<steps;j++){
            i64 top=U+(j+1)*dt;
            i64 A=215*top/100-2918500;
            assert(A==4300*(j+1)-768500);
            i64 total=0;
            for(int k=0;k<cols;k++){
                i64 y=1000*k;
                i64 lower=down(2*(y-A),3);
                i64 h_limit=std::min(U,up(1000*(y+1000-676000),1169));
                i64 high=std::max<i64>(0,h_limit-std::max(-U,std::min(lower,U-trim(j))));
                i64 q_limit=std::min({U/2,up(1000*(y+1000+324000),1169),up(1000*(676000-y),513)});
                i64 q=std::max<i64>(0,q_limit-std::max<i64>(0,lower));
                lengths[j*cols+k]=high+q;
                total+=high+q;
            }
            max_total=std::max(max_total,total);
        }
        assert(max_total<=1500000000);
    }
    void assign(const Map& z) {
        std::array<i64,cols> upper;
        for(int k=0;k<cols;k++){
            int h=index(0,k+(k>=1000));
            upper[k]=std::max(z[h],z[h+1]);
            assert(0<upper[k] && upper[k]<=4*S);
        }
        for(int j=0;j<steps;j++){
            i64 mass=0;
            for(int k=0;k<cols;k++)mass+=upper[k]*lengths[j*cols+k];
            density[j]=up(mass+16000*S*1200+trim(j)*2880*S,11360*S);
            assert(density[j]>0 && density[j]<300000);
            value[j+1]=value[j]+dt*slope[j]+dt*dt*density[j];
            slope[j+1]=slope[j]+2*dt*density[j];
        }
    }
    i64 integral(i64 q) const{
        if(q<=U)return 0;
        i64 i=std::min<i64>((q-U)/dt,steps);
        i64 u=q-U-dt*i;
        return value[i]+u*(slope[i]+u*density[i]);
    }
    i64 charge(i64 r,i64 raw) const{
        if(raw>=U)return 0;
        i64 top=2010000-100*r,bottom=510000-100*r+3*std::max<i64>(0,raw)/2;
        return up(integral(top)-integral(bottom),3000000000LL);
    }
    void report() const{
        std::cout<<"width_total "<<max_total<<"\ndensity";
        for(int j=0;j<steps;j++)std::cout<<' '<<density[j];
        std::cout<<"\nprimitive_end "<<value[steps]<<"\nmax_density "<<*std::max_element(density.begin(),density.end())<<'\n';
    }
};
