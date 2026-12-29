### Exact maximizers cannot concentrate on the repeated boxes

Use natural logarithms. In the three-box construction below take $Q=FB^d$ and
$$
 S=\left\{u+F\sum_{i=0}^{d-1}x_iB^i\pmod Q:
   -F/4<u<F/4,\quad 0\le x_i<M\right\}
$$
with integral parameters. This allows arbitrary low digits in the indicated interval, independently in every copy. Let $A$ be any maximum triple-free set in $[0,N)$ or any maximizer of $|A|-e_k(A)/v$ for fixed $k\ge3$ and any $v>0$. The same conclusion holds for maximum $k$-progression-free sets. Uniformly for integers $a,b$,
$$
 \frac{|\{x\in A:x\bmod Q\in aS+b\}|}{|A|}
 \le \exp(- (\gamma-o(1))l),\qquad
 \gamma=4\log 4-4\sqrt{2\log 2}>0.83 .
$$
Indeed the tag term is a multiple of $Q$, as is the copy spacing $2W$. Thus the entire construction, including any integer affine image fitting in the interval, covers only a vanishing proportion of a winner. Even a union of $\exp(0.8l)$ such residue sets has vanishing proportion. This bounds intersections and does not forbid containment of a small example in a larger winner.

**Residue estimate.** Write $V(n)$ for the optimum at the same fixed price, or for the rank in the free case. Set $m=\lfloor N/Q\rfloor\ge1$. Every residue class contributes at most $3V(m)$ sites. Indeed in a score winner deletion bounds each internal degree by $v$, so on a restricted row the score is at least $(1-1/k)$ times its size. The row has length at most $m+1$ after rescaling, and subdivision gives $V(m+1)\le2V(m)$. The free case follows directly. On the other hand
$$
 V(N)\ge r_3(\lfloor Q/2\rfloor)V(m).
$$
Place copies of a length-$m$ winner at $Qx+y$, with $y$ ranging over a triple-free subset of the first $\lfloor Q/2\rfloor$ low digits starting at zero. Every progression has constant low digit by considering consecutive triples modulo $Q$. Thus scores add. Since $|A|\ge V(N)$, any $s$ residues carry at most a fraction $3s/r_3(\lfloor Q/2\rfloor)$.

**Constants matter here.** For $T\to\infty$ take $p$ nearest to $\sqrt{2\log T/\log 2}$ and $u=\lfloor T^{1/p}/2\rfloor$. Among vectors in $[0,u)^p$ at least $u^p/(1+pu^2)$ have the same squared norm. Encoding in base $2u$ gives a triple-free set in $[0,T)$ by digit separation and strict convexity. Since $p/T^{1/p}=o(1)$ this gives
$$
 \log(T/r_3(T))\le p\log 2+2\log T/p+O(\log p)
 =(2\sqrt{2\log 2}+o(1))\sqrt{\log T}.
$$
Here $\log Q=4l^2+O(l\log l)$ and $|aS+b|\le FM^d=Q4^{-d}$. Substituting proves the bound.

**Consequence for the joint stripping argument.** For triples one can delete the union of the above $\exp(0.8l)$ residue sets before stripping, retaining its stated conclusions. In that application take $N=n$ and fixed $P>0$. The extra loss is $o(C)$ since $|A|\le3C/2$, so deleting all corresponding physical copies costs $o(DC)$ in the expectation bound. This works for a prescribed union even if chosen after seeing the winner. It gives no classification of arbitrary high-degree defect families by such boxes. That classification or another structural restriction would be needed to obtain a contradiction by this argument.
