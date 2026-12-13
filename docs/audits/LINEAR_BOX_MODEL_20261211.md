# A prime cyclic model for a linear box cell

11 December 2026. A linear Bohr cell with arbitrary generator residues has a model in a prime cyclic group. Its order is bounded by a rank-dependent constant times the size of the centered difference box. The construction keeps the individual characters of the model as explicit phases on the original cell. The earlier lattice lift and bounded-rank embedding outline motivate the construction. [Lattice lift](WINDOW_LATTICE_MODEL_20261002.md) · [Earlier bounded-rank model](BOUNDED_RANK_VACUITY_20261002.md)

## Statement

Let `p` be prime, `r≥1`, `ξ₁=1`, and `ξ₂,…,ξᵣ∈F_p`. Choose integer `1≤L<p/12` and starting residues `t_j`, with each represented by a chosen integer lift. Write

    W = {x: ξ_j x ∈ [t_j,t_j+L) mod p for all j},
    B_L = {x: |ξ_j x|_p ≤ L for all j}.

For nonempty `W` write `Z_j(x)` for the unique integer in `[t_j,t_j+L)` congruent to `ξ_j x`. The intervals may wrap and the generators may repeat. There exist a prime `q>3` and an injection `φ:W→F_q` satisfying

    |W| ≤ q ≤ 24 [12·6^r r²+1]^r |B_L|.                     (1)

In particular `|W|≥c_r |B_L|` gives `q≤C(r)|W|` with the additional factor `1/c_r` in the constant. For any finite list `x_i∈W` and integer coefficients with `Σm_i=0` and `Σ|m_i|≤12`,

    Σ_i m_i x_i=0 in F_p    if and only if    Σ_i m_i φ(x_i)=0 in F_q.  (2)

This includes every ordered slot-triple relation from slots `0,1,2,3`. For `i<j<k` it has coefficients `j−k,k−i,i−j` on the three entries, with absolute sum at most six. Since `2` and `3` are invertible in both fields, that equation is equivalent to the three entries being the indicated slots of a single progression, and nonzero differences correspond by injectivity. Four-term progressions themselves correspond by two consecutive second-difference equations.

Every character on `F_q`, restricted via `φ`, takes the form

    e_q(h φ(x)) = e(θ₀ + Σ_j θ_j Z_j(x)),                    (3)

for rational real phases `θ₀,…,θᵣ`, with `e(s)=exp(2πis)` and `e_q(s)=e(s/q)`. Changing the chosen interval lift only changes constants in this expression. The result is local to `W`.

## A basis with controlled coefficients and a counting bound

Use the full-rank integer lattice `Λ={z∈Zʳ: z mod p=(ξ₁x,…,ξᵣx) for some x}`. A basis is the column `(1,ξ₂,…,ξᵣ)` (any integer representatives), followed by the columns `p e₂,…,p eᵣ`. The map `x↦` the centered coordinate lifts bijects `B_L` with `Λ∩[−L,L]ʳ` since `2L<p`. For any anchor `x₀∈W`, all differences `Z(x)−Z(x₀)` belong to this lattice cube.

Here is a basis argument including the case where the short lattice points only span a proper subspace. Among all ordered lattice bases `b₁,…,bᵣ`, minimize the product of the Gram determinants of the first `i` vectors over `1≤i<r`. These determinants are positive integers. For `r=1` the product is one. Let `b_i*` be the orthogonal Gram–Schmidt vectors, `g_i=||b_i*||₂`, and write `b_i=b_i*+Σ_(h<i) u_ih b_h*`. Subtracting integer multiples of earlier vectors preserves each prefix lattice and its Gram determinant. Size-reduce each vector against its predecessors in descending order to arrange `|u_ih|≤1/2`. Swapping `b_i,b_(i+1)` changes only the `i`th prefix determinant. Its ratio to the original value is `(g_(i+1)²+u_(i+1,i)²g_i²)/g_i²`, by projection off the first `i−1` vectors. Minimality forces `g_(i+1)²≥3g_i²/4`. In particular `g_i≤2g_(i+1)` and `||b_i||₂≤2^r g_i`, the latter by summing the squared orthogonal components.

For any lattice vector `y=Σ n_i b_i` in the cube, projection onto `b_i*` gives

    |n_i| ≤ sqrt(r)L/g_i + (1/2)Σ_(j>i)|n_j|.

Thus `Σ_(j≥i)|n_j| ≤ sqrt(r)L Σ_(j≥i)(3/2)^(j−i)/g_j ≤ 3^r r L/g_i` since `1/g_j≤2^(j−i)/g_i`. In the opposite direction put `T_i=floor(L/(r 2^r g_i))`. Every combination with `|n_i|≤T_i` has norm at most `L` by the bound on `||b_i||₂`. These combinations are distinct lattice points in the cube, so

    |B_L| ≥ ∏_i (2T_i+1).                                   (4)

Let `K_i` be the maximum of `|n_i|` over the differences `Z(x)−Z(x₀)` for `x∈W`, and set `R_i=12K_i+1`. With `s_i=L/(r 2^r g_i)`, the coefficient estimate gives `K_i≤6^r r² s_i`. Since `max(1,s_i)≤2 floor(s_i)+1`, (4) yields

    R=∏_i R_i ≤ [12·6^r r²+1]^r |B_L|.                     (5)

In an inactive direction `K_i=0` and the factor is exactly one.

## The encoding and its characters

Put `P_i=∏_(j<i) R_j`. By Bertrand’s postulate choose a prime `12R<q<24R`. Let `B` be the basis matrix with columns `b_i`, `n(x)=B⁻¹[Z(x)−Z(x₀)]∈Zʳ` and `φ(x)=Σ_i P_i n_i(x) mod q`.

For coefficients in (2), put `d_j=Σ_i m_i n_j(x_i)`. They satisfy `|d_j|≤12K_j=R_j−1`, hence `|Σ_j P_j d_j|≤R−1` by telescoping. If the model relation holds modulo `q`, this integer is zero. Reducing successively modulo each active `R_j` yields `d_j=0` because `|d_j|<R_j`; inactive coordinates already vanish. The reverse implication follows by linearity. Therefore the model relation is equivalent to the zero integer vector `Σ_i m_i [Z(x_i)−Z(x₀)]`.

If the original relation holds modulo `p`, every entry of that vector is a multiple of `p` with magnitude at most `12(L−1)<p`, and thus is zero. Conversely, its first coordinate reduces modulo `p` to the original relation because `ξ₁=1` and the coefficients sum to zero. This proves (2), which with coefficients `1,−1` proves injectivity and (1). Finally the row vector `(h/q)(P₁,…,Pᵣ)B⁻¹` gives the rational coefficients in (3), with their evaluation at `−Z(x₀)` giving `θ₀`.

The verifier reduces six lattice bases by integer size reductions and strict prefix-volume-decreasing swaps. It checks models with zero to three active coordinates, including wrapped intervals, repeated generators and a singleton. It compares 263,934 original and encoded relations and 192 rational character values with exact arithmetic. [Finite verifier](../../verification/scripts/verify_linear_box_model_20261211.py)
