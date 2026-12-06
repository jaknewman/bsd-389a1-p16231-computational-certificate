# Hecke Eisenstein-jet separator — finite verification log

**Date:** 2026-12-06  
**Reproducer:** verification/bsd389_hecke_eisenstein_jet_separator.py

## Exact arithmetic

For
\[
E:y^2+y=x^3+x^2-2x,
\]
the two values \(x=0,1\) each give two affine points over \(\mathbb F_2\), plus the point at infinity. Therefore
\[
\#E(\mathbb F_2)=5,\qquad a_2=2+1-5=-2.
\]

For the weight-two coefficient sequence \(\sigma_1(m)=\sum_{d\mid m}d\), the Hecke formula
\[
(T_2a)_m=a_{2m}+2\mathbf 1_{2\mid m}a_{m/2}
\]
gives \(T_2\sigma_1=3\sigma_1\). This was checked exactly for \(1\le m\le200\); the identity itself follows from the divisor-sum recurrence.

For
\[
A_m(u)=\sum_{d\mid m}d^{1-u}(m/d)^u,
\]
the \(j\)-th jet at zero is
\[
A_m^{(j)}(0)=\sum_{d\mid m}d\bigl(\log(m/d)-\log d\bigr)^j.
\]
Using an equivalent SymPy calculation with independent prime-log symbols, I checked exactly that
\[
(T_2-3)^4A^{(j)}(0)=0
\]
for \(j=0,1,2,3\) and \(1\le m\le50\).

The all-\(m\) identity follows from the formal Hecke eigenfamily relation
\[
T_2A(u)=(2^u+2^{1-u})A(u)
\]
and differentiation: the \(j\)-th derivative is a generalized eigenvector of nilpotence index at most \(j+1\).

## Result

`HECKE_JET_SEPARATOR_FINITE_CHECK_PASS`

The stored script is the reproducible entry point for the same finite checks. This verifies the exact spectral gap (a_2(f)=-2) versus the Eisenstein eigenvalue (3), and the annihilation of the displayed one-parameter Eisenstein jets. It does **not** prove that every higher-order nuisance term in Monroe v15, §16.2, belongs to this jet space. That inclusion and the uniform remainder estimate are precisely hypothesis (H) in the corrected cusp-first note.


## Important limitation: mixed divisor-log obstruction

For
\[
B_{1,0}(m)=\sum_{d\mid m}d\log d,
\]
the same Hecke operator does not annihilate the full mixed divisor-log family. Directly from the coefficient formula,
\[
\bigl((T_2-3)^4B_{1,0}\bigr)(1)=-22\log2\ne0.
\]
The reproducer now checks this exact counterexample as well. Thus the one-parameter Eisenstein-jet separator cannot be promoted to the complete nuisance fit without enlarging and identifying the relevant Hecke-stable module.


The same exact divisor calculation gives, for \(m=2^r u\) with \(u\) odd,
\[
(T_2-3)B_{1,0}(m)=2^{r+1}\log2\,\sigma_1(u).
\]
The reproducer checks this identity for \(1\le m\le100\). This is the explicit local boundary defect that must be incorporated in any larger nuisance module; it is not killed by the simple fourth-power Eisenstein-jet operator.


## Prime-by-prime mixed-log boundary formula

For a prime \(\ell\nmid389\), write \(m=\ell^r u\) with \((u,\ell)=1\). Exact divisor splitting gives
\[
\begin{aligned}
(T_\ell-(1+\ell))B_{1,0}(m)
&=\ell^{r+1}\log\ell\,\sigma_1(u),\\
(T_\ell-(1+\ell))B_{0,1}(m)
&=\log\ell\,\sigma_1(u).
\end{aligned}
\]
The reproducer checks both identities for \(\ell=2,3,5\) and \(1\le m\le100\). This exhibits the local boundary cocycle responsible for the failure of the simple Eisenstein-jet annihilator on mixed divisor-log terms.
