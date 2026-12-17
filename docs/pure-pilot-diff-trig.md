# Pilot 2: differentiation (1.7) and trigonometry (1.5), written to the golden guide v2

17 Dec 2026. Eleven exam questions, one for each main real shape in `docs/pure-guide.md` section 4. Each is a twin of a
named real question: the same parts, marks, wording, givens and kind of answer, but a different function, numbers or
context. **Diagrams follow the real paper exactly.** The source questions were checked in the original PDFs: only
2025 P1 Q15, 2018 P1 Q9 and 2018 P1 Q3 have a figure, so only their twins (D3, D5, T1) have one. Every answer was
solved blind and checked in SymPy (numerically for the trig equations and solution counts). Each scheme uses the codes
of its source's real Pearson scheme where we hold it; otherwise it is marked "modelled, no official scheme".

For review by Leith and ChatGPT. Nothing is in the app yet.

---

# Differentiation

## D1 · first principles, polynomial
**Source:** 2024 P1 Q4 and 2022 P2 Q4 (3 marks, B) · **Rating:** 1600 (B) · modelled, no official scheme

Given that $y=3x^2$, use differentiation from first principles to show that $\dfrac{dy}{dx}=6x$ **(3)**

| Mark | AO | Row |
| --- | --- | --- |
| B1 | 1.2 | $\dfrac{3(x+h)^2-3x^2}{h}$ or equivalent with $\delta x$ |
| M1 | 2.1 | Expands and simplifies to $\dfrac{6xh+3h^2}{h}=6x+3h$ |
| A1\* | 2.5 | "As $h\to0$, $6x+3h\to6x$, so $\dfrac{dy}{dx}=6x$": limit notation and a conclusion needed |

**Notes:** $h=0$ written instead of $h\to0$ loses the A1\*. The sin and cos proofs (2018 P2 Q9, 2023 P1 Q12) are
bookwork, so their twin is the same proof for the other function; they are rated A (1720), not A\*.
**Checked:** limit is $6x$.

---

## D2 · quotient rule to a given form, then hence
**Source:** 2019 P1 Q3 (4 + 1, B) · **Rating:** 1620 (B) · codes from the real 2019 P1 scheme

$$y=\frac{3x^2+18x+23}{(x+3)^2}\qquad x\ne-3$$

**(a)** Show that $\dfrac{dy}{dx}=\dfrac{A}{(x+3)^n}$ where $A$ and $n$ are constants to be found. **(4)**

**(b)** Hence deduce the range of values for $x$ for which $\dfrac{dy}{dx}<0$ **(1)**

| Mark | AO | Row |
| --- | --- | --- |
| (a) M1 | 3.1a | Quotient rule: $\dfrac{(x+3)^2(6x+18)-(3x^2+18x+23)\cdot2(x+3)}{(x+3)^4}$ |
| A1 | 1.1b | $\dfrac{(6x+18)(x+3)^2-2(x+3)(3x^2+18x+23)}{(x+3)^4}$ or equivalent |
| M1 | 2.1 | Cancels a factor of $(x+3)$ and simplifies the numerator |
| A1 | 1.1b | $\dfrac{8}{(x+3)^3}$, so $A=8$, $n=3$ |
| (b) B1ft | 2.2a | $x<-3$ |

**Notes:** not cancelling $(x+3)$ gives $n=4$ (the report's trap). **Alternative:** writing $y=3-4(x+3)^{-2}$ first: M1 for splitting the fraction as $3+\frac{c}{(x+3)^2}$, A1 for
$c=-4$, M1 for differentiating $(x+3)^{-2}$ by the chain rule, A1 for $8(x+3)^{-3}$.
**Checked:** SymPy gives $\frac{8}{(x+3)^3}$.

---

## D3 · optimisation of a shape, with a figure
**Source:** 2025 P1 Q15 (4 + 3 + 2, A) · **Rating:** 1780 (A) · modelled, no official scheme

![Figure 1](pure-pilot-figures/pilotD3-figure.svg)

*Figure 1*

Figure 1 shows the plan view for the design of a patio.

The shape of this design consists of a sector of a circle $AOB$ joined to a rectangle $OBCD$.

Given that
* the radius of the sector is $r$ metres and angle $AOB$ is $\theta$ radians
* the length and width of the rectangle are $r$ metres and $\frac14r$ metres respectively
* the total area of the patio is $150\text{ m}^2$

**(a)** show that the perimeter of the patio, $P$ metres, is given by
$$P=2r+\frac{300}{r}$$
You must make your method clear. **(4)**

Using algebraic differentiation,

**(b)** find the value of $r$ for which $P$ has a stationary value. **(3)**

**(c)** Prove, by further differentiation, that this value of $r$ gives the minimum perimeter of the patio. **(2)**

| Mark | AO | Row |
| --- | --- | --- |
| (a) M1 | 3.1a | Area equation: $\frac12r^2\theta+\frac14r^2=150$ |
| M1 | 3.1a | Perimeter in $r$ and $\theta$: $P=r\theta+r+\frac14r+r+\frac14r=r\theta+\frac52r$ |
| dM1 | 2.1 | Eliminates $\theta$ using $r\theta=\frac{300}{r}-\frac12r$ |
| A1\* | 2.1 | $P=2r+\frac{300}{r}$ cso |
| (b) M1 | 1.1b | $\frac{dP}{dr}=2-\frac{300}{r^2}$ |
| dM1 | 1.1b | Sets to 0 and solves for $r$ |
| A1 | 1.1b | $r=\sqrt{150}=5\sqrt6$, awrt 12.2 |
| (c) M1 | 1.1b | $\frac{d^2P}{dr^2}=\frac{600}{r^3}$ evaluated or considered at their $r$ |
| A1 | 2.4 | $>0$ so a minimum, with a conclusion |

**Notes:** the most common slip is leaving out a side of the rectangle, or counting $OB$ (which is inside the shape).
**Checked:** $r=5\sqrt6$; then $\theta=1.5$ rad, so the shape exists; $P''=\frac{2\sqrt6}{15}>0$.

---

## D4 · implicit differentiation, then a normal with integer coefficients
**Source:** 2023 P2 Q7 (4 + 3, B then A) · **Rating:** 1720 (A) · codes from the real 2023 P2 scheme

*In this question you must show all stages of your working. Solutions relying on calculator technology are not acceptable.*

A curve has equation
$$x^3+3xy-2y^2=8$$

**(a)** Find $\dfrac{dy}{dx}$ in terms of $x$ and $y$ **(4)**

The point $P(2,3)$ lies on the curve.

**(b)** Find the equation of the normal to the curve at $P$, giving your answer in the form $ax+by+c=0$, where $a$, $b$
and $c$ are integers to be found. **(3)**

| Mark | AO | Row |
| --- | --- | --- |
| (a) M1 | 1.1b | Implicit terms: $3x^2\ldots-4y\frac{dy}{dx}$ |
| B1 | 1.1b | $3y+3x\frac{dy}{dx}$ for the product |
| M1 | 2.1 | Collects $\frac{dy}{dx}$ terms and factorises |
| A1 | 1.1b | $\dfrac{dy}{dx}=\dfrac{3x^2+3y}{4y-3x}$ or equivalent |
| (b) M1 | 1.1b | Substitutes $(2,3)$: gradient $\frac{21}{6}=\frac72$, normal gradient $-\frac27$ |
| dM1 | 1.1b | $y-3=-\frac27(x-2)$ |
| A1 | 2.2a | $2x+7y-25=0$ |

**Checked:** $P$ is on the curve; the gradient is $\frac72$.

---

## D5 · implicit differentiation for the furthest points, with a figure
**Source:** 2018 P1 Q9 (4 + 5 + 1, A then A\*) · **Rating:** 1920 (A\*) · codes from the real 2018 P1 scheme

![Figure 2](pure-pilot-figures/pilotD5-figure.svg)

*Figure 2*

Figure 2 shows a sketch of the curve with equation $x^2+2xy+4y^2=60$

**(a)** Show that $\dfrac{dy}{dx}=-\dfrac{x+y}{x+4y}$ **(4)**

The curve is used to model the shape of a running track, with both $x$ and $y$ measured in hundreds of metres.

The points $P$ and $Q$ represent the points that are furthest west and furthest east of the origin $O$, as shown in Figure 2.

Using part (a),

**(b)** find the exact coordinates of the point $Q$. **(5)**

**(c)** Explain briefly how to find the coordinates of the point that is furthest north of the origin $O$. (You do not
need to carry out this calculation.) **(1)**

| Mark | AO | Row |
| --- | --- | --- |
| (a) M1 | 2.1 | Either $4y^2\to8y\frac{dy}{dx}$ or $2xy\to2y+2x\frac{dy}{dx}$ |
| A1 | 1.1b | $2x+2y+2x\frac{dy}{dx}+8y\frac{dy}{dx}=0$ fully correct |
| M1 | 2.1 | Collects and factorises |
| A1\* | 1.1b | Given answer cso |
| (b) M1 | 2.2a | Furthest east means a vertical tangent: $x+4y=0$ |
| M1 | 3.1a | Substitutes $x=-4y$ into the curve |
| A1 | 1.1b | $12y^2=60$, $y=\pm\sqrt5$ |
| dM1 | 1.1b | Finds $x$ and chooses the east point (positive $x$) |
| A1 | 2.2a | $Q\left(4\sqrt5,-\sqrt5\right)$ |
| (c) B1ft | 2.4 | Set $x+y=0$ (horizontal tangent), solve with the curve, take the point with positive $y$ |

**Notes:** the A\* step is seeing that "furthest east" means $\frac{dx}{dy}=0$ (denominator zero), not $\frac{dy}{dx}=0$.
**Checked:** the vertical tangents are at $\left(\pm4\sqrt5,\mp\sqrt5\right)$; north is $\left(-2\sqrt5,2\sqrt5\right)$.
The figure is drawn from the real equation.

---

## D6 · forming and solving a differential equation in context
**Source:** 2024 P1 Q14 (1 + 5 + 2 + 1, A) · **Rating:** 1780 (A) · modelled, no official scheme

An oil spill on the surface of the sea is spreading.

In a simple model,
* the oil spill is modelled as a circle
* the rate of increase of the radius of the oil spill is inversely proportional to the square of the radius of the oil spill

At time $t$ hours, the radius of the oil spill is $r$ metres.

**(a)** Write down a differential equation to model this situation. **(1)**

At the instant when $t=2$
* the radius is 6 m
* the radius is increasing at a rate of $0.25\text{ m h}^{-1}$

**(b)** Solve the differential equation to show that
$$r^3=27t+162$$ **(5)**

**(c)** Hence find the radius of the oil spill when $t=10$. Give your answer to the nearest centimetre. **(2)**

**(d)** Suggest a limitation of the model. **(1)**

| Mark | AO | Row |
| --- | --- | --- |
| (a) B1 | 3.3 | $\frac{dr}{dt}=\frac k{r^2}$ |
| (b) M1 | 3.1a | $0.25=\frac k{36}\Rightarrow k=9$ |
| M1 | 1.1b | Separates: $\int r^2\,dr=\int k\,dt$ |
| A1 | 1.1b | $\frac13r^3=kt+c$ |
| dM1 | 3.4 | Uses $t=2$, $r=6$ (with their $k$) to find $c$ |
| A1\* | 2.1 | $r^3=27t+162$ cso |
| (c) M1 | 3.4 | $r^3=27(10)+162=432$, $r=\sqrt[3]{432}$ |
| A1 | 1.1b | 7.56 m |
| (d) B1 | 3.5b | For example: the spill will not stay circular (wind and currents), or the radius cannot keep increasing forever |

**Notes:** the source's demand is kept: a power of $r$ to integrate, the constant from one instant, then an inverse
power (here a cube root) to finish. The traps are $k=0.25\times6$ (using proportional, not inversely proportional) and
finding $c$ from $t=0$.
**Checked:** $k=9$; $\frac{216}{3}=18+c$ gives $c=54$, so $r^3=27t+162$; $r(10)=\sqrt[3]{432}=7.5595$, which is
7.56 m to the nearest cm (not close to a rounding boundary).

---

# Trigonometry

## T1 · sector, perimeter as a multiple of the arc, exact radius, with a figure
**Source:** 2018 P1 Q3 (4 marks, B) · **Rating:** 1650 (B) · codes from the real 2018 P1 scheme

![Figure 3](pure-pilot-figures/pilotT1-figure.svg)

*Figure 3*

Figure 3 shows a sector $AOB$ of a circle with centre $O$ and radius $r$ cm.

The angle $AOB$ is $\theta$ radians.

The area of the sector $AOB$ is $20\text{ cm}^2$

Given that the perimeter of the sector is 5 times the length of the arc $AB$, find the exact value of $r$. **(4)**

| Mark | AO | Row |
| --- | --- | --- |
| B1 | 1.1b | $\frac12r^2\theta=20$ |
| B1 | 1.1b | $2r+r\theta=5r\theta$ |
| M1 | 3.1a | Solves to get $\theta=\frac12$ and uses it in the area equation |
| A1 | 1.1b | $r=\sqrt{80}=4\sqrt5$ cao |

**Notes:** the perimeter needs both radii; "exact" means a surd.
**Checked:** $\theta=\frac12$, $r=4\sqrt5$. The figure is drawn at $\theta=0.5$ rad.

---

## T2 · small angle approximations
**Source:** 2024 P2 Q5 (3 marks, B) · **Rating:** 1600 (B) · codes from the real 2024 P2 scheme

Given that $\theta$ is small and in radians, use the small angle approximations to find an approximate numerical value of
$$\frac{2\theta\tan3\theta}{1-\cos4\theta}$$ **(3)**

| Mark | AO | Row |
| --- | --- | --- |
| B1 | 1.1a | $\tan3\theta\approx3\theta$ or $\cos4\theta\approx1-\frac{(4\theta)^2}{2}=1-8\theta^2$ |
| M1 | 2.1 | Substitutes both: $\dfrac{2\theta\cdot3\theta}{8\theta^2}$ |
| A1 | 1.1b | $\frac34$ |

**Notes:** the trap is $\frac{4\theta^2}{2}$ instead of $\frac{(4\theta)^2}{2}$. The codes were re-checked against the
original 2024 P2 scheme PDF: B1 for either approximation, then M1 for using both, then A1.
**Checked:** the limit as $\theta\to0$ is $\frac34$.

---

## T3 · prove an identity, then hence with a doubled variable and a lost root
**Source:** Nov 2021 P1 Q10 (4 + 4, A then A\*) · **Rating:** 1920 (A\*) · codes from the real Nov 2021 P1 scheme

*In this question you should show all stages of your working. Solutions relying entirely on calculator technology are not acceptable.*

**(a)** Given that $1+\cos2\theta+\cos\theta\ne0$, prove that
$$\frac{\sin2\theta+\sin\theta}{1+\cos2\theta+\cos\theta}\equiv\tan\theta$$ **(4)**

**(b)** Hence solve, for $0<x<180^\circ$
$$\frac{\sin4x+\sin2x}{1+\cos4x+\cos2x}=4\sin2x$$
giving your answers to one decimal place where appropriate. **(4)**

| Mark | AO | Row |
| --- | --- | --- |
| (a) M1 | 2.1 | Uses $\sin2\theta=2\sin\theta\cos\theta$ and $\cos2\theta=2\cos^2\theta-1$ |
| A1 | 1.1b | $\dfrac{2\sin\theta\cos\theta+\sin\theta}{2\cos^2\theta+\cos\theta}$ |
| dM1 | 2.1 | Factorises: $\dfrac{\sin\theta(2\cos\theta+1)}{\cos\theta(2\cos\theta+1)}$ |
| A1\* | 2.1 | Cancels to $\tan\theta$ with no errors |
| (b) M1 | 3.1a | Uses part (a) with $\theta=2x$: $\tan2x=4\sin2x$ |
| A1 | 1.1b | $x=90^\circ$ (from $\sin2x=0$) |
| A1 | 1.1b | $\cos2x=\frac14$ gives $x=37.8^\circ$ |
| A1 | 2.1 | $142.2^\circ$, and all three answers with no extras |

**Notes:** cancelling $\sin2x$ loses $x=90^\circ$ (the trap in the source's report). The left side is undefined where its denominator
$1+\cos4x+\cos2x=\cos2x\,(2\cos2x+1)$ is zero: $x=45^\circ,135^\circ$ ($\cos2x=0$) and $x=60^\circ,120^\circ$
($\cos2x=-\frac12$). None of these is an answer, and candidates are not asked to list them for marks.
**Checked:** a numerical root search on $(0^\circ,180^\circ)$ finds exactly $37.76^\circ$, $90^\circ$ and $142.24^\circ$.

---

## T4 · harmonic form in a seasonal model, with a second model feeding the last part
**Source:** 2024 P1 Q12 (3 + 2 + 2 + 4, A, (d) A\*) · **Rating:** 1900 (A\*) · modelled, no official scheme

**(a)** Express $120\cos\theta-50\sin\theta$ in the form $K\cos(\theta+\alpha)$, where $K>0$ and $0<\alpha<90^\circ$.
State the value of $K$ and give the value of $\alpha$, in degrees, to 2 decimal places. **(3)**

An ecologist studies the number of deer and the number of wolves in a forest for one year.

The number of deer, $D$, is modelled by the equation
$$D=A+120\cos(30t)^\circ-50\sin(30t)^\circ$$
where $t$ months is the time after the start of the year and $A$ is a constant.

Given that, during the year, the maximum number of deer in the forest is 900

**(b)** (i) find a complete equation for this model.

(ii) Hence write down the minimum number of deer in the forest during the year according to the model. **(2)**

The actual number of deer in the forest is at its minimum value at the start of June.

**(c)** Use this information to comment on the model for the number of deer. **(2)**

The number of wolves, $W$, in the forest during the same year is modelled by the equation
$$W=60+30\sin(30t+40)^\circ$$
The number of wolves is at its minimum value after $T$ months.

**(d)** Find, according to the models, the number of deer in the forest at time $T$ months. **(4)**

| Mark | AO | Row |
| --- | --- | --- |
| (a) B1 | 1.1b | $K=130$ |
| M1 | 1.1b | $\tan\alpha=\pm\frac{50}{120}$ or equivalent |
| A1 | 1.1b | $\alpha=22.62^\circ$ |
| (b) B1 | 3.3 | $A=770$: accept $D=770+130\cos(30t+22.62)^\circ$ or $D=770+120\cos(30t)^\circ-50\sin(30t)^\circ$ |
| B1ft | 3.4 | Minimum 640 |
| (c) M1 | 3.4 | Minimum when $30t+22.62=180$, so $t=5.25$ |
| A1 | 3.5a | Compares with the start of June ($t=5$): the model's minimum is about a week later, so its timing is close but slightly late. Accept any reasoned comment on the timing |
| (d) M1 | 3.1b | Minimum of $W$ when $30T+40=270$ |
| A1 | 1.1b | $T=\frac{23}{3}$ |
| dM1 | 3.4 | Substitutes $T$ into their deer model |
| A1 | 3.2a | 731 deer |

**Notes:** the traps are reading "start of June" as $t=6$ instead of $t=5$, and using the wolf model's value instead of
its time.
**Checked:** $K=130$, $\alpha=22.6199^\circ$, $t_{\min}=5.246$, $T=7.667$, $D(T)=731.2$.

---

## T5 · counting solutions of a trig equation
**Source:** 2025 P2 Q13 (1 + 2, A) · **Rating:** 1750 (A) · codes from the real 2025 P2 scheme

Given that for all values of $k$, where $0<|k|<1$, the equation
$$\cos(nx)=k\qquad n\in\mathbb{N}$$
has exactly 8 solutions in the interval $0\le x<2\pi$

(i) deduce the value of $n$ **(1)**

(ii) deduce the number of solutions of the equation
$$\cos^2(nx)=k^2$$
in the interval $0\le x<3\pi$, justifying your answer. **(2)**

| Mark | AO | Row |
| --- | --- | --- |
| (i) B1 | 2.2a | $n=4$ |
| (ii) B1 | 2.2a | $\cos4x=k$ or $\cos4x=-k$: 16 solutions in each interval of length $2\pi$ (8 for each) |
| B1 | 2.4 | 24 in $0\le x<3\pi$, with the reason (8 in each interval of length $\pi$, and three such intervals) |

**Checked:** a numerical count with $k=0.3$ gives 8 and 24.

---

## Not in this pilot, and why
- **Parametric tangent** (2023 P2 Q9) and **log differentiation of $x^x$** (2019 P2 Q11): the next shapes after review.
- **R-form plus an arithmetic series** (2023 P2 Q8): an unusual combination, so I'm leaving it for later.
- **Second derivative for concavity** (2023 P2 Q1): a short B part, best as a skill drill.

## Changes after ChatGPT's review (17 Dec 2026)
ChatGPT judged 8 of 11 to be 1:1 as written, and all the final answers correct. Fixed:
- **D6, question rewritten:** "inversely proportional to the radius" made the integration too easy compared with the
  source. It is now inversely proportional to the **square** of the radius, so the candidate integrates a power and
  then inverts it (a cube root), as the source does. New data: $k=9$, $r^3=27t+162$, $r(10)=7.56$ m.
- **D5, scheme:** re-checked against the original 2018 P1 scheme PDF. Part (a) is M1 (either implicit term), A1 (all
  correct), M1, A1\*, not a separate mark for the product.
- **D2, scheme:** the A1 row now shows the actual quotient-rule expression, and the alternative method has its own
  marks.
- **T3, notes:** the denominator is $\cos2x(2\cos2x+1)$, so $60^\circ$ and $120^\circ$ are holes as well as $45^\circ$
  and $135^\circ$.
- **T4, scheme:** both forms of the complete equation are accepted, and the comment mark now rewards any reasoned
  comment on the timing (the model's minimum is about a week late).
- **T2:** ChatGPT queried the codes. The original 2024 P2 scheme PDF confirms B1, M1, A1 as written. The repo
  breakdown had them wrong and is now corrected.
- All six figures were rendered through Areté's own diagram renderer (`A.diagramHtml`) with no errors.

