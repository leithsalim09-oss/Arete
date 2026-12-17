# Pilot: integration by substitution and by parts (1.8.4), written to the golden guide v2

17 Dec 2026. Seven exam questions, one for each real shape of 1.8.4 in `docs/pure-guide.md` section 4. Each one is a twin of a
named real question: the same parts, marks, givens and kind of answer, but a different function and different numbers. Every
answer was solved blind and checked in SymPy. Each scheme row uses the codes of its source's real Pearson scheme where we
hold it; otherwise the scheme is marked "modelled, no official scheme".

This is for Leith and ChatGPT to review **before** any variants are written. Nothing here is in the app yet.

Calculator banner on all six: *In this question you must show all stages of your working. Solutions relying entirely on
calculator technology are not acceptable.*

---

## Pilot 1 · substitution not given, show a given answer
**Source:** 2018 P1 Q13 (7 marks, one part, A\*) · **Rating:** 1950 (A\*) · scheme codes from the real 2018 P1 scheme

**Question (7 marks).** Show that
$$\int_0^3 4x\sqrt{2x+3}\,dx=\frac{12}{5}\left(18+\sqrt3\right)$$

**Mark scheme**
| Mark | AO | Row |
| --- | --- | --- |
| M1 | 3.1a | Chooses a suitable substitution, $u=\sqrt{2x+3}$ or $u=2x+3$ |
| B1 | 1.1b | $dx=u\,du$ (for $u=\sqrt{2x+3}$) or $dx=\tfrac12du$, with $x=\tfrac{u^2-3}{2}$ |
| M1 | 1.1b | Integrand fully in $u$: $\int 2(u^2-3)u^2\,du$ |
| dM1 | 2.1 | Integrates to $\tfrac25u^5-2u^3$ (dependent on the previous M1) |
| B1 | 1.1b | Limits $\sqrt3$ and $3$ used, or back-substitutes and uses $0$ and $3$ |
| A1 | 1.1b | $\left(\tfrac{486}{5}-54\right)-\left(\tfrac{18\sqrt3}{5}-6\sqrt3\right)$ or equivalent |
| A1\* | 2.1 | $\tfrac{216}{5}+\tfrac{12\sqrt3}{5}=\tfrac{12}{5}(18+\sqrt3)$ cso, no errors |

**Notes:** $dx$ must be replaced; integrating in $u$ with $x$-limits scores no more than M1 B1 M1 dM1. Parts with
$u=4x$ is an acceptable alternative (same marks).
**Checked:** a wrong $dx=du$ gives $\int 4\cdot\tfrac{u^2-3}{2}u\,du$; it loses B1, keeps M1, and A1\* is impossible.
Parts gives the same value.

---

## Pilot 2 · given substitution, dx asked for first, then division
**Source:** Nov 2021 P2 Q12 (3 + 4, A\*) · **Rating:** 1920 (A\*) · codes from the real Nov 2021 P2 scheme

**(a)** Use the substitution $u=3+\sqrt x$ to show that
$$\int_0^4\frac{x}{3+\sqrt x}\,dx=\int_p^q\frac{2(u-3)^3}{u}\,du$$
where $p$ and $q$ are constants to be found. **(3)**

**(b)** Hence, using algebraic integration, find the exact value of $\displaystyle\int_0^4\frac{x}{3+\sqrt x}\,dx$, giving
your answer in the form $a+b\ln\frac53$ where $a$ and $b$ are rational. **(4)**

**Mark scheme**
| Mark | AO | Row |
| --- | --- | --- |
| (a) B1 | 1.1b | $dx=2(u-3)\,du$ or $\frac{du}{dx}=\frac1{2\sqrt x}$ |
| M1 | 2.1 | Substitutes fully, $x=(u-3)^2$: $\int\frac{(u-3)^2}{u}\cdot2(u-3)\,du$ |
| A1\* | 1.1b | Given integrand with $p=3$, $q=5$ |
| (b) M1 | 3.1a | Expands and divides: $2u^2-18u+54-\frac{54}{u}$ |
| A1 | 1.1b | $\tfrac23u^3-9u^2+54u-54\ln u$ |
| dM1 | 2.1 | Applies limits 5 and 3 (dependent on M1) |
| A1 | 1.1b | $\tfrac{88}{3}-54\ln\tfrac53$ |

**Notes:** a candidate who expands $(u-3)^3$ wrongly can still earn M1 dM1. $\ln u$, not $\ln|u|$, is fine since $u>0$.
**Checked:** $\int_0^4$ numerically 1.749, and $\tfrac{88}{3}-54\ln\tfrac53=1.749$.

---

## Pilot 3 · substitution with a root, then partial fractions to ln a
**Source:** Nov 2020 P1 Q10 (4 + 6, A\*) · **Rating:** 1960 (A\*) · **modelled, no official scheme** (Nov 2020 P1 scheme not held)

**(a)** Use the substitution $x=u^2+2$ to show that
$$\int_3^6\frac{4}{(x-2)\left(2+\sqrt{x-2}\right)}\,dx=\int_p^q\frac{8}{u(2+u)}\,du$$
where $p$ and $q$ are positive constants to be found. **(4)**

**(b)** Hence, using algebraic integration, show that
$$\int_3^6\frac{4}{(x-2)\left(2+\sqrt{x-2}\right)}\,dx=\ln a$$
where $a$ is a rational constant to be found. **(6)**

**Mark scheme**
| Mark | AO | Row |
| --- | --- | --- |
| (a) B1 | 1.1b | $dx=2u\,du$ |
| M1 | 1.1b | Substitutes: $\frac{4\cdot2u}{u^2(2+u)}$ |
| A1 | 1.1b | Simplifies to $\frac{8}{u(2+u)}$ |
| B1 | 2.1 | Limits $p=1$, $q=2$ |
| (b) M1 | 3.1a | Partial fractions $\frac Au+\frac B{2+u}$ |
| A1 | 1.1b | $\frac4u-\frac4{2+u}$ |
| M1 | 1.1b | Integrates to $\alpha\ln u+\beta\ln(2+u)$ |
| A1 | 1.1b | $4\ln u-4\ln(2+u)$ |
| dM1 | 2.1 | Limits and log laws to one log |
| A1 | 2.2a | $\ln\frac{81}{16}$, so $a=\frac{81}{16}$ |

**Notes:** answers like $4\ln\frac32$ score up to the last A1, which needs the form $\ln a$.
**Checked:** both sides equal 1.622.

---

## Pilot 4 · a trig substitution with a letter constant, area in terms of π
**Source:** 2024 P1 Q13 (4 + 4, A\*) · **Rating:** 2000 (A\*) · **modelled, no official scheme** (2024 P1 scheme not held)

**(a)** Given that $a$ is a positive constant, use the substitution $x=a\sin^2\theta$ to show that
$$\int_0^{a/2}x^{1/2}(a-x)^{1/2}\,dx=\frac{a^2}{2}\int_0^{\pi/4}\sin^2 2\theta\,d\theta$$ **(4)**

**(b)** Hence use algebraic integration to show that
$$\int_0^{a/2}x^{1/2}(a-x)^{1/2}\,dx=k\pi a^2$$
where $k$ is a constant to be found. **(4)**

**Mark scheme**
| Mark | AO | Row |
| --- | --- | --- |
| (a) B1 | 1.1b | $dx=2a\sin\theta\cos\theta\,d\theta$ |
| M1 | 2.1 | Substitutes: $\sqrt{a\sin^2\theta}\sqrt{a\cos^2\theta}\cdot2a\sin\theta\cos\theta$, using $1-\sin^2\theta=\cos^2\theta$ |
| dM1 | 2.1 | Uses $\sin2\theta=2\sin\theta\cos\theta$ to reach $\frac{a^2}{2}\sin^22\theta$ |
| A1\* | 2.1 | Limits: $x=\frac a2\Rightarrow\sin^2\theta=\frac12\Rightarrow\theta=\frac\pi4$; fully correct cso |
| (b) M1 | 3.1a | $\sin^22\theta=\frac{1-\cos4\theta}{2}$ |
| A1 | 1.1b | $\frac{a^2}{4}\left[\theta-\frac{\sin4\theta}{4}\right]$ |
| dM1 | 2.1 | Limits $0$ and $\frac\pi4$ |
| A1 | 1.1b | $\frac{\pi a^2}{16}$, $k=\frac1{16}$ |

**Notes:** the limit $\frac\pi4$ is the new step compared with the source (which runs to $\frac\pi2$); $\sin\pi=0$ makes
the answer a pure multiple of $\pi a^2$.
**Checked:** with $a=1$ both sides are 0.19635.

---

## Pilot 5 · area by parts twice, exact
**Source:** 2024 P2 Q11 (5 marks, A) · **Rating:** 1800 (A) · codes from the real 2024 P2 scheme

![Figure 1](pure-pilot-figures/pilot5-figure.svg)

*Figure 1*

Figure 1 shows a sketch of part of the curve $C$ with equation $y=6x^2e^{-2x}$, $x\ge0$. The region $R$, shown shaded, is bounded by
* the curve $C$
* the line with equation $x=1$
* the $x$-axis

Find the exact area of $R$, giving your answer in the form $A+Be^{-2}$ where $A$ and $B$ are rational numbers to be
found. **(5)**

**Mark scheme**
| Mark | AO | Row |
| --- | --- | --- |
| M1 | 1.1b | Parts once: $\pm\alpha x^2e^{-2x}\pm\beta\int xe^{-2x}dx$ |
| M1 | 1.1b | Parts again on $\int xe^{-2x}dx$ |
| A1 | 1.1b | $-3x^2e^{-2x}-3xe^{-2x}-\tfrac32e^{-2x}$ |
| dM1 | 2.1 | Limits 1 and 0 applied, $e^0=1$ used (dependent on both M) |
| A1 | 1.1b | $\tfrac32-\tfrac{15}{2}e^{-2}$ |

**Notes:** the lower limit does not vanish here (it gives $+\tfrac32$), the commonest slip.
**Checked:** area 0.4850 both ways.

---

## Pilot 6 · trapezium estimate then exact by parts with (ln x)²
**Source:** Nov 2021 P1 Q11 (3 + 5, B then A\*) · **Rating:** 1950 (A\*, from part b) · codes from the real Nov 2021 P1 scheme.
Filed under 1.8.4; part (a) is also recorded as 1.9.3.

![Figure 2](pure-pilot-figures/pilot6-figure.svg)

*Figure 2*

Figure 2 shows a sketch of part of the curve $C$ with equation $y=(\ln x)^2$, $x>0$. The region $R$, shown shaded in Figure 2, is bounded by $C$, the $x$-axis and the lines $x=3$ and $x=9$.
The table shows corresponding values of $x$ and $y$, with $y$ to 4 decimal places.

| $x$ | 3 | 4.5 | 6 | 7.5 | 9 |
| --- | --- | --- | --- | --- | --- |
| $y$ | 1.2069 | 2.2622 | 3.2104 | 4.0598 | 4.8278 |

**(a)** Use the trapezium rule, with all the $y$ values in the table, to find an estimate for the area of $R$, giving your
answer to 3 significant figures. **(3)**

**(b)** Use algebraic integration to find the exact area of $R$, giving your answer in the form
$a(\ln3)^2+b\ln3+c$, where $a$, $b$ and $c$ are integers to be found. **(5)**

**Mark scheme**
| Mark | AO | Row |
| --- | --- | --- |
| (a) B1 | 1.1b | $h=1.5$ |
| M1 | 1.1b | $\frac{1.5}{2}\left[1.2069+4.8278+2(2.2622+3.2104+4.0598)\right]$ |
| A1 | 1.1b | 18.8 |
| (b) M1 | 3.1a | Parts with $u=(\ln x)^2$: $x(\ln x)^2-\int2\ln x\,dx$ |
| A1 | 1.1b | Correct first stage |
| dM1 | 2.1 | Parts again: $\int\ln x\,dx=x\ln x-x$ |
| A1 | 1.1b | $x(\ln x)^2-2x\ln x+2x$ |
| A1 | 1.1b | Limits with $\ln9=2\ln3$: $33(\ln3)^2-30\ln3+12$ |

**Notes:** $\ln9$ must become $2\ln3$; $(\ln x)^2\ne2\ln x$; $\int(\ln x)^2dx\ne\frac{(\ln x)^3}{3}$ (both from the examiner report).
**Checked:** exact 18.871, estimate 18.82 (an underestimate, since $C$ is concave on $[3,9]$: $y''=\frac{2(1-\ln x)}{x^2}<0$ for $x>e$).

---

## Pilot 7 · area from a figure, with a given trig substitution
**Source:** 2025 P1 Q16 (4 + 3, A\*) · **Rating:** 1950 (A\*) · **modelled, no official scheme** (2025 P1 scheme not held)

![Figure 3](pure-pilot-figures/pilot7-figure.svg)

*Figure 3*

Figure 3 shows a sketch of part of the curve $C$ with equation
$$y=\frac{1}{(4-x^2)^{3/2}}\qquad -2<x<2$$
The region $R$, shown shaded in Figure 3, is bounded by $C$, the $y$-axis, the $x$-axis and the line with equation
$x=\sqrt3$.

**(a)** Use the substitution $x=2\sin u$ to show that the area of $R$ is given by
$$\int_a^b k\sec^2u\,du$$
where $a$, $b$ and $k$ are constants to be found. **(4)**

**(b)** Hence, using algebraic integration, find the exact area of $R$. Give your answer in simplest form. **(3)**

**Mark scheme**
| Mark | AO | Row |
| --- | --- | --- |
| (a) B1 | 1.1b | $dx=2\cos u\,du$ |
| M1 | 1.1b | Substitutes fully: $\frac{2\cos u}{(4-4\sin^2u)^{3/2}}$ |
| dM1 | 2.1 | Uses $1-\sin^2u=\cos^2u$ and simplifies to $\frac{2\cos u}{8\cos^3u}=\frac14\sec^2u$ |
| A1 | 1.1b | $k=\frac14$, $a=0$, $b=\frac\pi3$ |
| (b) M1 | 1.1b | $\int\sec^2u\,du=\tan u$ |
| dM1 | 2.1 | Limits $0$ and $\frac\pi3$ |
| A1 | 1.1b | $\frac{\sqrt3}{4}$ cao |

**Notes:** the limit $x=\sqrt3$ gives $\sin u=\frac{\sqrt3}{2}$, so $u=\frac\pi3$; $(4\cos^2u)^{3/2}=8\cos^3u$ is the
step that is most often slipped. The source's figure gives the region with two vertical lines; here the $y$-axis is one
boundary, so $a=0$.
**Checked:** area 0.4330 numerically and $\frac{\sqrt3}{4}=0.4330$.

---

## Not in the pilot, and why
- **Cyclic parts** ($e^x\sin x$): no real 9MA0 question in the 15 papers uses it, so it stays a **skill** drill (rated
  below B), not an exam twin.
- **Normal then area by parts** (2018 P2 Q13, 10 marks, with a figure): the next shape to write after this review.

## Diagrams in real 1.8.4 questions
Of the 13 real substitution and parts questions, **5 have a figure**: 2018 P2 Q13, Nov 2021 P1 Q11, 2024 P2 Q11,
2025 P1 Q16 and 2025 P2 Q15 (Nov 2021 P2 Q12 is unknown, as its paper isn't held). **All five are area questions**: a
sketch of part of the curve with the region $R$ shaded. The "show that this integral equals…" questions never have
one. So pilots 5, 6 and 7 have figures, and pilots 1 to 4 don't.
