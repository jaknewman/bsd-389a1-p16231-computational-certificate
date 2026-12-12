# BSD 389a1 — 12 December 2026: Mellin–height comparison and the unique remaining rank-two identity

## Scope and status

This note archives the exact analytic representation and the exact modular pullback height identity for
\[
E=389a1,\qquad X=X_0(389),\qquad J=J_0(389).
\]
It isolates the remaining comparison without claiming that it has been proved.

The key distinction is:

- the analytic quantity has an exact convergent Mellin/Abel integral representation;
- the arithmetic regulator has an exact functorial realization in the Jacobian;
- the equality between these two realizations is **not established**. It is precisely the rank-two BSD leading-term identity for \(E/\mathbf Q\).

No new local-prime computation is part of this target.

## 1. Exact analytic realization

Let \(f\) be the normalized weight-two newform attached to \(E\). With the normalization
\[
\varphi^*\omega_E=2\pi i f(z)\,dz
\]
for the modular parametrization \(\varphi:X_0(389)\to E\) (Manin constant \(1\)), define
\[
M(s)=\int_0^\infty f(iy)y^{s-1}\,dy.
\]
The Mellin identity gives
\[
M(s)=\frac{\Gamma(s)}{(2\pi)^s}L(E,s).
\]
Since \(L(E,1)=L'(E,1)=0\),
\[
M(1)=M'(1)=0,\qquad
M''(1)=\frac{L''(E,1)}{2\pi}.
\]
Thus
\[
\frac{L''(E,1)}2
=\pi\int_0^\infty f(iy)(\log y)^2\,dy.
\]

Put
\[
\alpha(y)=\int_0^{iy}\varphi^*\omega_E
=-2\pi\int_0^y f(it)\,dt.
\]
Integration by parts, with the endpoint terms vanishing by cuspidality and the order-two zero, yields
\[
\boxed{\frac{L''(E,1)}2
=\int_0^\infty\alpha(y)\log y\,\frac{dy}{y}.}
\tag{A1}
\]
Equivalently,
\[
\boxed{\frac{L''(E,1)}2
=-\frac12\int_0^{i\infty}
\varphi^*\omega_E\,(\log y)^2.}
\tag{A2}
\]
These are exact identities, not numerical approximations. The vanishing of the first two Mellin moments also makes (A1) invariant under replacing \(y\) by \(cy\), \(c>0\).

**What this closes:** the analytic side is represented by a canonical convergent modular integral.

**What it does not close:** it does not evaluate that integral in terms of the Néron–Tate regulator.

## 2. Exact arithmetic realization in the Jacobian

The modular parametrization has degree
\[
\deg(\varphi)=40.
\]
It induces adjoint homomorphisms
\[
\varphi^*:E\longrightarrow J,\qquad
\varphi_*:J\longrightarrow E,
\]
satisfying
\[
\varphi_*\varphi^*=[40].
\]
Adjointness is with respect to the canonical principal polarizations. For
\[
P_1=(0,0),\qquad P_2=(1,0),\qquad D_i=\varphi^*P_i,
\]
functoriality of the canonical heights gives
\[
\langle D_i,D_j\rangle_J
=\langle P_i,\varphi_*\varphi^*P_j\rangle_E
=40\langle P_i,P_j\rangle_E.
\]
Consequently,
\[
\boxed{
\det\bigl(\langle D_i,D_j\rangle_J\bigr)
=40^2\operatorname{Reg}_{\mathbf Q}(E)
=1600\operatorname{Reg}_{\mathbf Q}(E).
}
\tag{A3}
\]

**What this closes:** the rank-two Néron–Tate regulator is transported exactly to the modular Jacobian, with the degree factor \(1600\).

**What it does not close:** (A3) is functorial transport of the known height pairing. It is not an independent arithmetic theta class, and it does not identify a modular integral with a height.

## 3. The single remaining comparison

With \(\Omega_E^{\mathrm{BSD}}\) denoting the period factor in the fixed BSD normalization, the desired comparison is
\[
\boxed{
-\frac12\int_0^{i\infty}
\varphi^*\omega_E\,(\log y)^2
=
\frac{\Omega_E^{\mathrm{BSD}}}{1600}
\det\bigl(\langle D_i,D_j\rangle_J\bigr).
}
\tag{MP}
\]
By (A2) and (A3), (MP) is exactly
\[
\boxed{
\frac{L''(E,1)}2
=\Omega_E^{\mathrm{BSD}}\operatorname{Reg}_{\mathbf Q}(E).
}
\tag{BSD-rank-2}
\]
Equivalently, for
\[
\Xi_E=
\frac{L''(E,1)/2}
{\Omega_E^{\mathrm{BSD}}\operatorname{Reg}_{\mathbf Q}(E)},
\]
the remaining assertion is \(\Xi_E=1\).

Thus the remaining issue is not a missing normalization calculation: it is the full rank-two BSD leading-term equality for \(E/\mathbf Q\). Calling it a “geometric comparison” describes the intended method, not a reduction in its mathematical strength.

## 4. Numerical enclosure and the tempting integrality shortcut

The existing rigorous enclosure is
\[
0.9999230069151<\Xi_E<1.0000761857286.
\]
It would imply \(\Xi_E=1\) if one independently proved
\[
1600\Xi_E\in\mathbf Z.
\]
That integrality statement is **not** a consequence of \(\deg(\varphi)=40\), the Manin constant, or the lattice projection
\[
(e_f\otimes e_f)(L\otimes L)=\frac1{1600}\mathbf Z(f\otimes f).
\]
Those facts control an algebraic modular lattice index; they do not prove integrality of the archimedean period–regulator ratio. The shortcut therefore remains unavailable unless a separate theorem supplies precisely that integrality.

## 5. Exact research target — and no extra target

The one target is to construct, independently of \(L''(E,1)\), a canonical geometric/arithmetic object on the modular side together with a regulator/period comparison theorem proving (MP).

For such a construction to count as a proof, it must:
1. be defined without inserting the analytic leading coefficient or the Néron–Tate regulator into its definition;
2. carry a canonical integral structure and the archimedean metric with the stated normalizations;
3. identify its arithmetic realization with the determinant of the two Néron–Tate heights in (A3);
4. identify its archimedean realization with the Mellin integral (A2), with no undetermined scalar.

A construction that merely renames either side, or assumes the equality in its normalization, is circular and does not close the problem.

## Final status

- (A1)–(A2): **proved exact analytic representation**.
- (A3): **proved exact functorial height identity**, under the stated modular parametrization and polarization normalization.
- (MP), equivalently (BSD-rank-2): **open in this dossier; not proved here**.

The work from this point is restricted to this one comparison. No further local-prime gates or unrelated obstructions are added.
