# Private working proof for the remaining positive interpolation estimate

The low comparison is formalized in PositiveData, AffineReturn, WindowData, WindowIntegral, Glue, Pieces and LowComplete. This note describes the argument. Lean uses two-sided integral inequalities and supporting quadratics, so it does not require a derivative at the junctions.

Let S = 10⁹, M = 1427683559, C = 1.886. Fix a cell (i,k) with i < 200, k < 1000. Let a = (k+t)/1000 and w = 0.61 + 1.5a − (i+s)/1000 for 0 ≤ s,t ≤ 1. The resulting w is in [0.41,2.11]. The exact mesh in a has step 0.001, inside the coarser 0.01 spacing of the input table.

For 0 ≤ a,x ≤ 1 let Y(a,x) be the ordinary table interpolant in array units. At x = 1 use column 1000, the left limit. At a = 1 use row 200. These choices extend the function on open positive panels continuously. The endpoint grid entries agree on adjoining panels because interpolation has weight 0 or 1 there. Changing the value at x = 0 or 1 has no effect on the integral. Write I(a,b) for the integral from 0 to b of Y(a,x).

For fixed x, Y is affine on the whole a mesh interval. Indeed floor(k/10) = q gives a ∈ [q/100,(q+1)/100] since k+1 ≤ 10(q+1), also at the final column. The row slope bound is 0.13S because adjacent row values differ by at most 1300000. Similarly adjacent x values differ by at most 1700000, giving slope bound 1.7S. Linear interpolation in the other coordinate preserves both bounds by convex combination. The bounds on each interval imply the global bounds by subdivision. The same affine dependence on a passes to I on every fixed integration interval by linearity.

The function in positiveProxy is F(a,w). Away from the endpoints its formulas follow by splitting the positive integral at one.

| Range of w | F(a,w) |
| --- | --- |
| [0.41,1] | I(a,w)/2 |
| [1,C] | (I(a,1) + M(w−1) − I(a,w−1))/2 |
| [C,2] | (I(a,1) + M(w−1) − I(a,w−1))/2 − L(w)/4 |
| [2,2.11] | M/2 − L(w)/4 |

Here X = w−1.772, B = max(0,2−w), and L(w) = (X−B)(M−1249000000) + 215000000(X²−B²). Since X=B at C the formulas match there. They also match at one and two. Thus F is affine in a for fixed w, and continuous in w for fixed a.

Choose D(a,w) to be the right derivative in w, using the left derivative at 2.11. It suffices to verify the following two bounds throughout the rectangle.

1. For fixed w, the Lipschitz constant of D in a is at most 0.065S. In the first interval D = Y(a,w)/2. In the second and third the only parameter dependence is −Y(a,w−1)/2. In the last it is zero. The choice at every division point is independent of a.
2. For fixed a, D(a,w) − 0.85S w is nonincreasing. Inside each interval this follows from the x slope bound on Y and convexity of L on each of its two pieces. On [C,2] the sum X+B is constant, so L is linear there. On [2,2.11] its second derivative is 430000000. At one the jump of D is (M−Y(a,0)−Y(a,1))/2 ≤ 0. At C it is −[2(M−1249000000)+430000000(0.228)]/4 < 0. At two the jump is (2Y(a,1)−M−1249000000)/4 ≤ 0. The two inequalities at one and two hold on every row interval by the two endpoint checks and convex interpolation. At interior Y mesh nodes continuity of Y gives equality of the relevant one-sided derivatives.

Integrating the second bound over the subinterval between w and u yields

    F(a,u) ≤ F(a,w) + D(a,w)(u−w) + 425000000(u−w)².

For u < w the derivative inequality is reversed before integrating from u to w and negating. The chosen right derivative supports the bound on both sides of a downward jump. All integrals can be subdivided at the finite mesh and at the three junctions.

For a chord let a = (1−p)a₀+pa₁ and w = (1−p)w₀+pw₁. Apply the last inequality at (a₀,w) and (a₁,w) to the two endpoints. Using affinity in a, the excess of the chord over F(a,w) is at most

    p(1−p) [425000000(Δw)² + (D(a₁,w)−D(a₀,w)) Δw]
    ≤ [425000000(Δw)² + 65000000 |Δa| |Δw|]/4.

With s fixed and t moving, Δa=0.001 and Δw=0.0015. The bound is 263.4375. With t fixed and s moving, Δa=0 and Δw=−0.001. The bound is 106.25. Interpolate the two row estimates by nonnegative weights of sum one, then add the column estimate. The resulting upper error is 369.6875, smaller than the available 739. The calculation uses only the positive part of the profile. No differentiation through the clipped negative primitive is needed here.

In Lean, globalSupport supplies the piecewise supporting quadratics and nearSupport bounds the difference between the chosen slopes at the two parameter endpoints by 65000. The proof extends the supports by affinity in the parameter. regularEstimate in LowComplete.lean discharges the positive estimate. The separate terminal step remains open.
