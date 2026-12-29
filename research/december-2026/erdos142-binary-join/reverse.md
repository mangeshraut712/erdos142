### Recovering mixed progressions from a logarithmic family of contractions

For a positive odd height $h$ consider the clipped rows $2A,2A+h$ with $A\subset[0,n)$ free and target $[0,2n)$. Every mixed $k$-progression has odd physical step $d$. The following family catches **every** such progression with $d>h$ for all fixed $k$. At $h=1$ the only remaining step is one.

Start at $q=h+2$ and while $q<2n$ use
$$
 f_{q,s}(x)=x+s-h\lfloor(x+s)/q\rfloor,\qquad
 s\in\{\lfloor iq/4\rfloor:0\le i<4\}.
$$
Advance $q$ by $2(1+\lfloor q/(32k)\rfloor)$. There are $O_k(1+\log(2n/h))$ maps for $h<2n$. The last $q\le d$ satisfies $0\le d-q\le q/(16k)$ by parity. Write $e_i\in\{0,1\}$ for the alternating row labels, $e=e_0$, and $x_i$ for the sources. Then
$$
 x_i=x_0+\tfrac12(id-h(e_i-e)).
$$
Choose a shift with $r=(x_0+s)\bmod q$ in the half-open interval
$$
 [e(q-h)/2,\ e(q-h)/2+(q+h)/2-(k-1)(d-q)/2).
$$
All endpoints are integers. The interval lies in $[0,q]$ and its length is at least $\lceil q/4\rceil$, the maximum circular gap of the four shifts. Put $b_i=(i-e_i+e)/2$, an integer. Then
$$
 0\le r+x_i-x_0-qb_i
 =r+i(d-q)/2+(q-h)(e_i-e)/2<q.
$$
Thus the floors differ from the initial floor by $b_i$ and the image is a nonconstant progression of step $(d-h)/2$. The sources increase strictly since $d>h$.

**Cover test.** For each map take any source set whose deletion destroys all progressions of source images with steps in $[(q-h)/2,(q-h)/2+q/(32k)]$. Here all preimage choices must be accounted for. The union of the payments hits every mixed progression of step greater than $h$. At height one it suffices to test progressions outside the merged class defined below, since the image step is strictly between zero and $q-1$. To handle step one, pay a cover of adjacent pairs of $A$, since every physical step-one progression of length at least three uses two consecutive sources. For triples the resulting test is exact if one minimizes the **union** cost: each adjacent pair forces a physical triple, and after covering them each nonmerged image triple must have source defect of absolute value one by the second-difference proof below. Either sign lifts into the two rows. For longer words this converse is not claimed.

[Finite check](../erdos142-binary-join/reverse.py) · [Output](../erdos142-binary-join/reverse.log) tests 1,098,516 combinations at height one, including both starting labels, all initial residues, and $3\le k\le9$ for $n=1024$. The two starting labels require differently located phase intervals. The argument gives no small upper bound on the union of payments. Steps at most $h$ for larger heights require separate control.
