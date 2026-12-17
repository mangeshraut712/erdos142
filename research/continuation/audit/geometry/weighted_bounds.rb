# Exact algebra independent of check_weighted.py. Alternating exponentials,
# then the direct comparison exp(-coefficient^2/8) with the volume bound.
require 'json'
def bounds(t)
  raise unless 0<t && t<2
  u=1r
  s=u
  32.times do |k|
    u=u*(-t)/(k+1)
    s+=u
  end
  [s-u,s]
end
t=18167r/10000
m=10**10
x,y=bounds(t/2)
lo,hi=bounds(t)
a=((1+1/y)*(1-hi)*m/(2*t)).floor
b=((1+1/x)*(1-lo)*m/(2*t)).ceil
raise unless a+1==b
u=10**10
v=2*u
while u+1<v
  j=(u+v)/2
  l,h=bounds(Rational(j**2,8*m*m))
  if m*l>b
    u=j
  elsif m*h<b
    v=j
  else
    raise
  end
end
puts JSON.generate([a,b,u,v])
