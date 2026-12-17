# An independent check using integer powers and alternating series.
def entropy_upper(p,hi)
  a,b=p.numerator,p.denominator
  den=a**a*(b-a)**(b-a)
  rhs=(10**14*b)**b
  raise 'entropy' unless hi**b*den>rhs
  Rational(hi,10**14)
end
def negexp(x)
  raise 'range' unless x>=0 && x<=4
  term=Rational(1,1)
  sum=term
  1.upto(32) do |k|
    term=term*(-x)/k
    sum+=term
  end
  [sum-term*x/33,sum]
end
def density(t,a)
  (1-negexp(t)[0])/(t*negexp(t*a)[0])
end
x=Rational('0.228825')
a=Rational('0.3291773')
s=Rational('2.211411')
t=Rational('2.026691')
bound=Rational('0.833845')
e=entropy_upper((1-x)/2,194786391601673)
caps=[entropy_upper(x,171232598825450)*e/4, density(s,a),density(t,1-2*a)*e/2]
raise 'rank' unless caps.max<bound
raise 'lower' unless negexp(Rational('1.205679')**2/8)[0]>bound
raise 'upper' unless negexp(Rational('1.205680')**2/8)[1]<bound
p caps.map{|u|(u*10**10).ceil}
p [1205679,1205680]
