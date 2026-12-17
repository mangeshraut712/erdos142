# Independent check of four_fold.tex by powers and negative exponentials.
require 'json'
def neg_exp(x)
  raise unless (0..3).cover?(x)
  a=1r
  b=1r
  34.times do |i|
    a=-a*x/(i+1)
    b+=a
  end
  m=10**16
  [Rational(((b-a)*m).floor,m), Rational((b*m).ceil,m)]
end
def entropy_power(a,b)
  Rational(b**b,a**a*(b-a)**(b-a))
end
def comparison(v,x)
  (v.numerator*x.numerator**1000) <=> (v.denominator*x.denominator**1000)
end
raise unless entropy_power(491,1000)<2**1000*neg_exp(161r/1000)[0]
raise unless comparison(entropy_power(18,1000),neg_exp(9015r/100000)[1])<0
u=18167r/10000
raise unless 982r/18>1/neg_exp(u)[0]
raise unless 8021347842r/10**10 < (839406r/10**6)*neg_exp(u/40)[0]
p=215r/100
d=16r/100000
N=10**10
g=N*(1-neg_exp(p)[0])/(p*neg_exp((p-d)/3)[0])
raise unless g.ceil < 8413900000
v=entropy_power(18,1000)
a=901400000
b=901500000
while a+1<b
  c=(a+b)/2
  x,y=neg_exp(Rational(c,N))
  if comparison(v,y)<0
    b=c
  elsif comparison(v,x)>0
    a=c
  else
    raise
  end
end
l=N
h=2*N
while l+1<h
  c=(l+h)/2
  x,y=neg_exp(Rational(c**2,8*N*N))
  if x>841390r/10**6
    l=c
  elsif y<841390r/10**6
    h=c
  else
    raise
  end
end
puts JSON.generate([g.ceil,b,l,h])
