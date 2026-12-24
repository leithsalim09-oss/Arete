/* Maths stretch set: harder than A*. Made by tools/stretch/build.py, do not edit by hand. Read only by stretch.html.
   Never load this in index.html or add it to A.SEEDS: these questions must not reach ratings or papers (docs/maths-stretch.md). */
window.ARETE_STRETCH = {
 "topics": [
  {
   "key": "integration",
   "name": "Integration",
   "onMock": true,
   "questions": [
    {
     "id": "st-7edb3a0d2d",
     "topics": [
      "1.8.4",
      "1.8.2",
      "1.2.7"
     ],
     "title": "An area from the inverse function",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = sqrt(x/(1 - x)), 0 <= x < 1",
     "parts": [
      {
       "label": "a",
       "q": "Use the substitution x = sin^2 theta to show that int_(1/4)^(3/4) f(x) dx = pi/6",
       "scheme": [
        [
         "B1",
         "dx/dtheta = 2 sin theta cos theta"
        ],
        [
         "M1",
         "sqrt(sin^2 theta/cos^2 theta) x 2 sin theta cos theta = 2 sin^2 theta"
        ],
        [
         "B1",
         "x = 1/4 gives theta = pi/6 and x = 3/4 gives theta = pi/3"
        ],
        [
         "dM1",
         "∫ 2 sin^2 theta dtheta = ∫ (1 - cos 2theta) dtheta = theta - (1/2) sin 2theta (needs the M1 for the substitution)"
        ],
        [
         "A1*",
         "(pi/3 - (1/2) sin(2pi/3)) - (pi/6 - (1/2) sin(pi/3)) = pi/6, since the two sine terms are both sqrt(3)/4, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find f^-1(x), stating its domain.",
       "scheme": [
        [
         "M1",
         "y^2 (1 - x) = x, so x(1 + y^2) = y^2"
        ],
        [
         "A1",
         "f^-1(x) = x^2/(1 + x^2)"
        ],
        [
         "B1",
         "domain x >= 0"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence, without any further integration, find the exact value of int_(1/sqrt(3))^(sqrt(3)) x^2/(1 + x^2) dx",
       "scheme": [
        [
         "M1",
         "f(1/4) = 1/sqrt(3) and f(3/4) = sqrt(3), so the integral is the area between y = f(x) and the y-axis from y = 1/sqrt(3) to y = sqrt(3)"
        ],
        [
         "M1",
         "(3/4) x sqrt(3) - (1/4) x (1/sqrt(3)) - pi/6, the large rectangle less the small rectangle less the area in (a)"
        ],
        [
         "A1",
         "(2 sqrt(3))/3 - pi/6 oe"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Deduce the exact value of int_(1/sqrt(3))^(sqrt(3)) 1/(1 + x^2) dx",
       "scheme": [
        [
         "M1",
         "1/(1 + x^2) = 1 - x^2/(1 + x^2), so the integral is (sqrt(3) - 1/sqrt(3)) - ((2 sqrt(3))/3 - pi/6)"
        ],
        [
         "A1",
         "pi/6 cao"
        ]
       ]
      }
     ],
     "source": "2024 P1 Q13",
     "why": "The inverse function has to be read as an area against the y-axis, with no hint that this is the way in.",
     "trap": "Change the limits as well as dx. The inverse function needs its domain for the last mark."
    },
    {
     "id": "st-80ce9e1984",
     "topics": [
      "1.8.7",
      "1.4.4",
      "1.6.4"
     ],
     "title": "Infinitely many regions",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has equation\ny = e^(-x) sin 2x, x >= 0\nC meets the x-axis at the origin and at x = pi/2, pi, 3pi/2, ...\nThe finite regions between C and the x-axis, taken in order from the origin, have areas A_1, A_2, A_3, ...",
     "parts": [
      {
       "label": "a",
       "q": "Show that ∫ e^(-x) sin 2x dx = -(1/5) e^(-x) (sin 2x + 2 cos 2x) + c",
       "scheme": [
        [
         "M1",
         "by parts: I = -e^(-x) sin 2x + ∫ 2e^(-x) cos 2x dx"
        ],
        [
         "dM1",
         "by parts again: ∫ 2e^(-x) cos 2x dx = -2e^(-x) cos 2x - ∫ 4e^(-x) sin 2x dx (needs the first M1)"
        ],
        [
         "A1",
         "I = -e^(-x) sin 2x - 2e^(-x) cos 2x - 4I"
        ],
        [
         "A1*",
         "5I = -e^(-x) (sin 2x + 2 cos 2x), so I = -(1/5) e^(-x) (sin 2x + 2 cos 2x) + c, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that A_1, A_2, A_3, ... is a geometric sequence and state its common ratio.",
       "scheme": [
        [
         "M1",
         "limits (n - 1)pi/2 and n pi/2, where sin 2x = 0 and cos 2x = (-1)^(n-1) and (-1)^n"
        ],
        [
         "M1",
         "A_n = (2/5)(e^{-(n-1)pi/2} + e^{-n pi/2}), taking the size of the integral since the regions alternate above and below the axis"
        ],
        [
         "A1",
         "A_n = (2/5)(1 + e^(-pi/2)) e^{-(n-1)pi/2}"
        ],
        [
         "A1",
         "A_(n+1)/A_n = e^(-pi/2), which does not depend on n, so geometric with common ratio e^(-pi/2)"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find, in its simplest form, the exact total area of all the regions.",
       "scheme": [
        [
         "M1",
         "S_inf = (2/5)(1 + e^(-pi/2))/(1 - e^(-pi/2))"
        ],
        [
         "A1",
         "2(e^(pi/2) + 1)/(5(e^(pi/2) - 1)) oe"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the smallest number of regions, starting from the first, whose total area is more than 99.9% of the total area.",
       "scheme": [
        [
         "M1",
         "1 - e^(-N pi/2) > 0.999, so e^(-N pi/2) < 0.001"
        ],
        [
         "A1",
         "N > 2 ln(1000)/pi = 4.397..., so 5 regions"
        ]
       ]
      }
     ],
     "source": "2024 P2 Q11",
     "why": "Parts twice that comes back to itself, areas that change sign, then a geometric series built from the integral.",
     "trap": "Regions below the axis give negative integrals, so the size has to be taken before the areas are added."
    },
    {
     "id": "st-fe6500e7e9",
     "topics": [
      "1.8.2",
      "1.7.4",
      "1.3.2"
     ],
     "title": "A loop cut by a line",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has parametric equations\nx = 3 - t^2, y = 3t - t^3, t ∈ ℝ\nC crosses itself once, at the origin, and so encloses a finite region R.",
     "parts": [
      {
       "label": "a",
       "q": "Find the two values of t at the origin, and show that the tangents to C at the origin cross at an angle of pi/3",
       "scheme": [
        [
         "B1",
         "3 - t^2 = 0 and t(3 - t^2) = 0 together give t = sqrt(3) and t = -sqrt(3)"
        ],
        [
         "M1",
         "dy/dx = (3 - 3t^2)/(-2t)"
        ],
        [
         "A1",
         "gradients sqrt(3) and -sqrt(3)"
        ],
        [
         "A1*",
         "the tangents make angles pi/3 and 2pi/3 with the positive x-axis, so they cross at pi/3, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that a Cartesian equation of C is y^2 = x^2 (3 - x)",
       "scheme": [
        [
         "M1",
         "y = t(3 - t^2) = tx, so y^2 = t^2 x^2"
        ],
        [
         "A1*",
         "t^2 = 3 - x, so y^2 = x^2 (3 - x), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the exact area of R.",
       "scheme": [
        [
         "M1",
         "area = 2 ∫ y (dx/dt) dt over the upper half, with dx/dt = -2t"
        ],
        [
         "A1",
         "2 int_0^(sqrt(3)) (6t^2 - 2t^4) dt"
        ],
        [
         "dM1",
         "2 [2t^3 - 2t^5/5] from 0 to sqrt(3) = 2(6 sqrt(3) - (18 sqrt(3))/5) (needs the M1 for the area)"
        ],
        [
         "A1",
         "(24 sqrt(3))/5 cao"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The line y = x cuts R into two pieces. Find the exact area of the smaller piece.",
       "scheme": [
        [
         "M1",
         "y = tx, so the line meets C again where t = 1, at (2, 2)"
        ],
        [
         "M1",
         "area under C from x = 0 to x = 2 is int_1^(sqrt(3)) (6t^2 - 2t^4) dt, less the triangle of area (1/2) x 2 x 2"
        ],
        [
         "A1",
         "((12 sqrt(3))/5 - 8/5) - 2"
        ],
        [
         "A1",
         "(6/5)(2 sqrt(3) - 3) oe, which is less than half of (24 sqrt(3))/5 so it is the smaller piece"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q16",
     "why": "A self-crossing curve, the shortcut y = tx, and limits in t that run backwards.",
     "trap": "The limits are values of t, not of x, and dx/dt must be in the integral."
    },
    {
     "id": "st-0d31fead01",
     "topics": [
      "1.8.3",
      "1.8.7",
      "1.4.2",
      "1.6.3"
     ],
     "title": "Rectangles, ln 2 and a product",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe area under the curve y = 1/x between x = 1 and x = 2 is split into n strips, each of width 1/n, where n is a positive integer.",
     "parts": [
      {
       "label": "a",
       "q": "By considering rectangles that lie below the curve and rectangles that lie above it, show that\nsum_(r=1)^n 1/(n + r) < ln 2 < sum_(r=0)^(n-1) 1/(n + r)",
       "scheme": [
        [
         "M1",
         "the edges of the strips are x = 1 + r/n, where y = 1/(1 + r/n) = n/(n + r)"
        ],
        [
         "A1",
         "a rectangle on the strip has area (1/n) x n/(n + r) = 1/(n + r)"
        ],
        [
         "M1",
         "y = 1/x is decreasing, so the right-hand edge gives a rectangle below the curve (r = 1 to n) and the left-hand edge gives one above it (r = 0 to n - 1)"
        ],
        [
         "A1*",
         "the area under the curve is [ln x] from 1 to 2 = ln 2, which lies between the two sums, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the smallest value of n for which these two sums differ by less than 0.001",
       "scheme": [
        [
         "M1",
         "all the terms cancel except the first and the last: 1/n - 1/(2n)"
        ],
        [
         "A1",
         "1/(2n) < 0.001, so n > 500 and the smallest value is n = 501"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Show that the limit, as n -> ∞, of sum_(r=1)^n (1/n) ln(1 + r/n) is ln 4 - 1",
       "scheme": [
        [
         "M1",
         "with x = 1 + r/n and strips of width 1/n, the limit is int_1^2 ln x dx"
        ],
        [
         "dM1",
         "by parts: [x ln x - x] from 1 to 2 (needs the M1 for the integral)"
        ],
        [
         "A1*",
         "(2 ln 2 - 2) - (0 - 1) = 2 ln 2 - 1 = ln 4 - 1, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "P_n = (1 + 1/n)(1 + 2/n)(1 + 3/n)...(1 + n/n)\nDeduce the exact limit of (P_n)^(1/n) as n -> ∞.",
       "scheme": [
        [
         "M1",
         "ln((P_n)^(1/n)) = (1/n)(ln(1 + 1/n) + ln(1 + 2/n) + ... + ln(1 + n/n)), which is the sum in part (c)"
        ],
        [
         "A1",
         "the limit is e^(ln 4 - 1) = 4/e cao"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q12",
     "why": "The limit of a sum has to be built rather than recognised, and the last part hides the same sum inside a product.",
     "trap": "Say why the rectangles lie above or below: the curve is decreasing."
    },
    {
     "id": "st-7aae85fc43",
     "topics": [
      "1.8.5",
      "1.8.4",
      "1.2.9",
      "1.6.3"
     ],
     "title": "Partial fractions with an unknown power",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nI_n(a) = int_1^a 1/(x(x^n + 1)) dx, where n is a positive integer and a > 1",
     "parts": [
      {
       "label": "a",
       "q": "Use the substitution u = x^n to show that\nI_n(a) = (1/n) ln(2a^n/(a^n + 1))",
       "scheme": [
        [
         "M1",
         "du/dx = nx^(n-1), so dx/x = du/(nu)"
        ],
        [
         "A1",
         "(1/n) int_1^(a^n) 1/(u(u + 1)) du"
        ],
        [
         "M1",
         "1/(u(u + 1)) = 1/u - 1/(u + 1)"
        ],
        [
         "dM1",
         "(1/n) [ln u - ln(u + 1)] from u = 1 to u = a^n (needs the M1 for partial fractions)"
        ],
        [
         "A1*",
         "(1/n)(ln(a^n/(a^n + 1)) - ln(1/2)) = (1/n) ln(2a^n/(a^n + 1)), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Given that I_n(2) = (1/n) ln(32/17), find the value of n.",
       "scheme": [
        [
         "M1",
         "2 x 2^n/(2^n + 1) = 32/17, so 34 x 2^n = 32 x 2^n + 32"
        ],
        [
         "A1",
         "2^n = 16, so n = 4"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Show that, however large a is, I_3(a) < (1/3) ln 2",
       "scheme": [
        [
         "M1",
         "2a^3/(a^3 + 1) = 2 - 2/(a^3 + 1)"
        ],
        [
         "A1*",
         "this is less than 2 for every a > 1 and ln is an increasing function, so I_3(a) < (1/3) ln 2, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Hence find the exact value of int_2^3 1/(x^4 + x) dx, writing your answer as a single logarithm.",
       "scheme": [
        [
         "M1",
         "x^4 + x = x(x^3 + 1), so the integral is I_3(3) - I_3(2)"
        ],
        [
         "M1",
         "(1/3)(ln(54/28) - ln(16/9))"
        ],
        [
         "A1",
         "(1/3) ln(243/224) oe"
        ]
       ]
      }
     ],
     "source": "2020 Nov P1 Q10",
     "why": "The power is a letter throughout, so the substitution, the partial fractions and the logs all have to be done in general.",
     "trap": "dx has to be replaced in full, and the limits become 1 and a^n."
    },
    {
     "id": "st-70b608d106",
     "topics": [
      "1.8.2",
      "1.8.1",
      "1.5.6",
      "1.5.5"
     ],
     "title": "Two regions with a moving boundary",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curves with equations\ny = sin 2x and y = k cos x, 0 <= x <= pi/2\nwhere k is a constant and 0 < k < 2, meet at the point where x = alpha and at the point where x = pi/2\nThe region R_1 is bounded by the two curves and the y-axis.\nThe region R_2 is the finite region enclosed by the two curves between x = alpha and x = pi/2",
     "parts": [
      {
       "label": "a",
       "q": "Show that sin alpha = k/2",
       "scheme": [
        [
         "M1",
         "2 sin x cos x = k cos x, so cos x (2 sin x - k) = 0"
        ],
        [
         "A1*",
         "cos x = 0 gives x = pi/2, so at the other point sin alpha = k/2, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that the area of R_1 is k^2/4",
       "scheme": [
        [
         "M1",
         "int_0^alpha (k cos x - sin 2x) dx = [k sin x + (1/2) cos 2x] from 0 to alpha"
        ],
        [
         "M1",
         "k sin alpha + (1/2) cos 2alpha - 1/2 = k sin alpha - sin^2 alpha"
        ],
        [
         "A1*",
         "k(k/2) - k^2/4 = k^2/4, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given that the area of R_2 is 4 times the area of R_1, find the exact value of k.",
       "scheme": [
        [
         "M1",
         "int_alpha^(pi/2) (sin 2x - k cos x) dx = [-(1/2) cos 2x - k sin x] from alpha to pi/2"
        ],
        [
         "A1",
         "(1/2 - k) - (-(1/2)(1 - k^2/2) - k^2/2) = 1 - k + k^2/4"
        ],
        [
         "M1",
         "1 - k + k^2/4 = k^2, so 3k^2 + 4k - 4 = 0"
        ],
        [
         "dM1",
         "(3k - 2)(k + 2) = 0 (needs the M1 for the equation in k)"
        ],
        [
         "A1",
         "k = 2/3 only, since 0 < k < 2"
        ]
       ]
      },
      {
       "label": "d",
       "q": "As k varies, the total area of R_1 and R_2 changes. Find the least possible value of this total area.\nShow also that, for the value of k that gives this least total, the region that lies above the x-axis and below both curves has area 3/4",
       "scheme": [
        [
         "M1",
         "k^2/4 + 1 - k + k^2/4 = (1/2)(k - 1)^2 + 1/2"
        ],
        [
         "A1",
         "least total area 1/2, when k = 1"
        ],
        [
         "M1",
         "the area under y = sin 2x is int_0^(pi/2) sin 2x dx = 1, and the region below both curves is what is left when R_2 is removed"
        ],
        [
         "A1*",
         "1 - (1 - 1/2)^2 = 3/4, cso"
        ]
       ]
      }
     ],
     "source": "2019 P1 Q8",
     "why": "The limit alpha is never found as an angle: everything has to be carried through sin alpha = k/2. The last region is never integrated directly.",
     "trap": "Give the reason for rejecting k = -2: the question says 0 < k < 2."
    },
    {
     "id": "st-9210e4270a",
     "topics": [
      "1.8.7",
      "1.8.4",
      "1.7.3"
     ],
     "title": "A sine of a logarithm",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has equation\ny = sin(ln x), 1 <= x <= e^pi",
     "parts": [
      {
       "label": "a",
       "q": "Find the exact coordinates of the maximum point of C.",
       "scheme": [
        [
         "M1",
         "dy/dx = (1/x) cos(ln x) = 0, so ln x = pi/2"
        ],
        [
         "A1",
         "(e^(pi/2), 1)"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Use the substitution x = e^u, followed by integration by parts, to show that\nint_1^(e^pi) sin(ln x) dx = (e^pi + 1)/2",
       "scheme": [
        [
         "M1",
         "dx = e^u du, giving int_0^pi e^u sin u du"
        ],
        [
         "M1",
         "by parts: [e^u sin u] - ∫ e^u cos u du"
        ],
        [
         "dM1",
         "by parts again: I = [e^u sin u - e^u cos u] from 0 to pi - I (needs the M1 for parts)"
        ],
        [
         "A1",
         "2I = [e^u (sin u - cos u)] from 0 to pi"
        ],
        [
         "A1*",
         "2I = e^pi - (-1), so I = (e^pi + 1)/2, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "By differentiating x sin(ln x), find the exact value of int_1^(e^pi) cos(ln x) dx",
       "scheme": [
        [
         "M1",
         "d/dx (x sin(ln x)) = sin(ln x) + cos(ln x)"
        ],
        [
         "M1",
         "∫ (sin(ln x) + cos(ln x)) dx = [x sin(ln x)] from 1 to e^pi = 0"
        ],
        [
         "A1",
         "-(e^pi + 1)/2"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The curve with equation y = cos(ln x) meets C once, at the point where x = q. Find the exact area of the region bounded by the two curves and the line x = 1",
       "scheme": [
        [
         "B1",
         "tan(ln x) = 1, so q = e^(pi/4)"
        ],
        [
         "M1",
         "∫ (cos(ln x) - sin(ln x)) dx = x cos(ln x), since d/dx (x cos(ln x)) = cos(ln x) - sin(ln x)"
        ],
        [
         "dM1",
         "[x cos(ln x)] from 1 to e^(pi/4) (needs the M1 for the integral)"
        ],
        [
         "A1",
         "(1/sqrt(2)) e^(pi/4) - 1 oe"
        ]
       ]
      }
     ],
     "source": "2021 Nov P1 Q11",
     "why": "Part (d) only opens up if you spot the partner of the derivative used in (c).",
     "trap": "Keep a bracket round the second integral, or the signs go wrong when parts is used twice."
    },
    {
     "id": "st-b0b5a58f83",
     "topics": [
      "1.8.4",
      "1.5.4",
      "1.5.7"
     ],
     "title": "A pair of integrals",
     "rank": "S",
     "marks": 10,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nI = int_0^(pi/4) cos x/(cos x + sin x) dx and J = int_0^(pi/4) sin x/(cos x + sin x) dx",
     "parts": [
      {
       "label": "a",
       "q": "By finding the values of I + J and I - J, show that I = pi/8 + (1/4) ln 2",
       "scheme": [
        [
         "B1",
         "I + J = int_0^(pi/4) 1 dx = pi/4"
        ],
        [
         "M1",
         "I - J = ∫ (cos x - sin x)/(cos x + sin x) dx, where the top is the derivative of the bottom"
        ],
        [
         "A1",
         "[ln(cos x + sin x)] from 0 to pi/4 = ln(sqrt(2)) = (1/2) ln 2"
        ],
        [
         "A1*",
         "2I = pi/4 + (1/2) ln 2, so I = pi/8 + (1/4) ln 2, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence find the exact value of int_0^(pi/4) (7 cos x + sin x)/(cos x + sin x) dx",
       "scheme": [
        [
         "M1",
         "7I + J, with J = pi/8 - (1/4) ln 2"
        ],
        [
         "A1",
         "pi + (3/2) ln 2"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Use the substitution u = tan x to find the exact value of int_0^1 1/((1 + u)(1 + u^2)) du",
       "scheme": [
        [
         "B1",
         "du/dx = sec^2 x and 1 + u^2 = sec^2 x, so du/(1 + u^2) = dx"
        ],
        [
         "M1",
         "limits 0 and pi/4: int_0^(pi/4) 1/(1 + tan x) dx"
        ],
        [
         "dM1",
         "multiplies top and bottom by cos x: int_0^(pi/4) cos x/(cos x + sin x) dx = I (needs the M1 for changing the variable)"
        ],
        [
         "A1",
         "pi/8 + (1/4) ln 2"
        ]
       ]
      }
     ],
     "source": "2025 P2 Q15",
     "why": "Neither integral can be done alone. The last part looks like partial fractions but that route is not on the specification.",
     "trap": "Do not split a fraction over a sum in the denominator. Look for the derivative of the bottom on the top."
    },
    {
     "id": "st-9bc952d7bb",
     "topics": [
      "1.8.2",
      "1.7.2",
      "1.2.5",
      "1.4.4"
     ],
     "title": "Tangent after tangent",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has equation y = x^3 - 5x + 2\nThe tangent to C at the point P_1, where x = p and p > 0, meets C again at the point P_2",
     "parts": [
      {
       "label": "a",
       "q": "Show that the x-coordinate of P_2 is -2p",
       "scheme": [
        [
         "M1",
         "dy/dx = 3p^2 - 5, so the tangent is y = (3p^2 - 5)(x - p) + p^3 - 5p + 2 = (3p^2 - 5)x - 2p^3 + 2"
        ],
        [
         "A1",
         "meets C where x^3 - 3p^2 x + 2p^3 = 0"
        ],
        [
         "dM1",
         "(x - p) is a repeated factor: (x - p)^2 (x + 2p) = 0 (needs the M1 for the tangent)"
        ],
        [
         "A1*",
         "x = p is P_1, so P_2 has x = -2p, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that the area of the finite region bounded by C and the tangent at P_1 is (27/4)p^4",
       "scheme": [
        [
         "M1",
         "int_(-2p)^p (x^3 - 3p^2 x + 2p^3) dx, C being above the tangent as (x - p)^2 (x + 2p) >= 0 here"
        ],
        [
         "A1",
         "[x^4/4 - 3p^2 x^2/2 + 2p^3 x] from -2p to p"
        ],
        [
         "dM1",
         "(p^4/4 - 3p^4/2 + 2p^4) - (4p^4 - 6p^4 - 4p^4) = 3p^4/4 + 6p^4 (needs the M1 for the integral)"
        ],
        [
         "A1*",
         "(27/4)p^4, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The tangent to C at P_2 meets C again at P_3, the tangent at P_3 meets C again at P_4, and so on. The region bounded by C and the tangent at P_n has area A_n\nGiven that p = 1, find the smallest value of N for which A_1 + A_2 + ... + A_N > 10^9",
       "scheme": [
        [
         "M1",
         "P_n has x = (-2)^(n-1) p, so p is replaced by -2p each time and each area is (-2)^4 = 16 times the one before"
        ],
        [
         "A1",
         "A_1 + ... + A_N = (27/4)(16^N - 1)/15"
        ],
        [
         "M1",
         "16^N > 1 + 10^9 x 60/27, so N > ln(2.22 x 10^9)/ln 16 = 7.76..."
        ],
        [
         "A1",
         "N = 8"
        ]
       ]
      }
     ],
     "source": "2018 P2 Q13",
     "why": "All in terms of p, a repeated factor to spot, and a geometric series that comes from the geometry.",
     "trap": "Show the repeated factor from the tangent. Reading the root from a calculator scores nothing here."
    },
    {
     "id": "st-4d954a5a27",
     "topics": [
      "1.8.4",
      "1.8.2",
      "1.3.1",
      "1.2.2"
     ],
     "title": "Between a circle and a reciprocal curve",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe circle C_1 has equation x^2 + y^2 = 4\nThe curve C_2 has equation y = sqrt(3)/x, x > 0\nThe finite region R is enclosed by C_1 and C_2",
     "parts": [
      {
       "label": "a",
       "q": "Find the exact coordinates of the two points where C_1 and C_2 meet.",
       "scheme": [
        [
         "M1",
         "x^2 + 3/x^2 = 4, so x^4 - 4x^2 + 3 = 0"
        ],
        [
         "A1",
         "x^2 = 1 or x^2 = 3"
        ],
        [
         "A1",
         "(1, sqrt(3)) and (sqrt(3), 1)"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Using a suitable trigonometric substitution, find the exact area of R.",
       "scheme": [
        [
         "M1",
         "area = int_1^(sqrt(3)) (sqrt(4 - x^2) - sqrt(3)/x) dx, with x = 2 sin theta and dx = 2 cos theta dtheta"
        ],
        [
         "A1",
         "∫ 4 cos^2 theta dtheta with limits pi/6 and pi/3"
        ],
        [
         "dM1",
         "∫ (2 + 2 cos 2theta) dtheta = 2theta + sin 2theta (needs the M1 for the substitution)"
        ],
        [
         "A1",
         "(2pi/3 + sqrt(3)/2) - (pi/3 + sqrt(3)/2) = pi/3"
        ],
        [
         "B1",
         "int_1^(sqrt(3)) sqrt(3)/x dx = sqrt(3) ln(sqrt(3)) = (sqrt(3)/2) ln 3"
        ],
        [
         "A1",
         "pi/3 - (sqrt(3)/2) ln 3 cao"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The line with equation x + y = k, where k is a constant, passes through the inside of R. Find the exact range of possible values of k.",
       "scheme": [
        [
         "M1",
         "the line touches C_2 when x^2 - kx + sqrt(3) = 0 has equal roots: k^2 = 4 sqrt(3)"
        ],
        [
         "A1",
         "k = 2 x 3^(1/4), touching where x = 3^(1/4) = 1.316..., which is between 1 and sqrt(3), so on the edge of R"
        ],
        [
         "M1",
         "the line touches C_1 when its distance from O is 2: k/sqrt(2) = 2, at (sqrt(2), sqrt(2)), which is also on the edge of R"
        ],
        [
         "A1",
         "2 x 3^(1/4) < k < 2 sqrt(2)"
        ]
       ]
      }
     ],
     "source": "2025 P1 Q16",
     "why": "No substitution is given and nothing says the two curves meet twice. The last part needs the picture: a different curve sets each end of the range.",
     "trap": "dx becomes 2 cos theta dtheta, and the limits must be in radians."
    },
    {
     "id": "st-f9751d0782",
     "topics": [
      "1.8.4",
      "1.5.5",
      "1.8.1",
      "1.8.0"
     ],
     "title": "Even powers and odd powers",
     "rank": "S",
     "marks": 15,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.",
     "parts": [
      {
       "label": "a",
       "q": "Show that sin^2 2x cos^2 2x = (1/8)(1 - cos 8x)",
       "scheme": [
        [
         "M1",
         "sin 2x cos 2x = (1/2) sin 4x, so the left-hand side is (1/4) sin^2 4x"
        ],
        [
         "M1",
         "sin^2 4x = (1/2)(1 - cos 8x)"
        ],
        [
         "A1*",
         "(1/8)(1 - cos 8x), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "The curve y = f(x) passes through the point (pi/8, pi/4 + 1), and f'(x) = 16 sin^2 2x cos^2 2x\nFind f(x).",
       "scheme": [
        [
         "M1",
         "f'(x) = 2 - 2 cos 8x"
        ],
        [
         "A1",
         "f(x) = 2x - (1/4) sin 8x + c"
        ],
        [
         "A1",
         "pi/4 + 1 = pi/4 - 0 + c, so f(x) = 2x - (1/4) sin 8x + 1"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Using a suitable substitution, find the exact value of int_0^(pi/4) sin^2 2x cos^3 2x dx",
       "scheme": [
        [
         "M1",
         "u = sin 2x, du/dx = 2 cos 2x, so cos 2x dx = (1/2) du"
        ],
        [
         "M1",
         "cos^2 2x = 1 - u^2, giving (1/2) ∫ u^2 (1 - u^2) du"
        ],
        [
         "A1",
         "limits u = 0 and u = 1: (1/2) [u^3/3 - u^5/5] from 0 to 1"
        ],
        [
         "A1",
         "1/15"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Hence find the exact value of int_0^(pi/4) sin^2 2x cos^2 2x (1 + cos 2x)^2 dx",
       "scheme": [
        [
         "M1",
         "expands (1 + cos 2x)^2 to give sin^2 2x cos^2 2x + 2 sin^2 2x cos^3 2x + sin^2 2x cos^4 2x"
        ],
        [
         "A1",
         "the first two integrals are (1/8)(pi/4) = pi/32 and 2 x 1/15 = 2/15"
        ],
        [
         "M1",
         "for the third, cos^2 2x = (1/2)(1 + cos 4x), giving half of the first integral plus (1/8) ∫ sin^2 4x cos 4x dx"
        ],
        [
         "A1",
         "[(1/96) sin^3 4x] from 0 to pi/4 = 0, so the third integral is pi/64"
        ],
        [
         "A1",
         "(3pi)/64 + 2/15"
        ]
       ]
      }
     ],
     "source": "2024 P1 Q13",
     "why": "Even powers need a double angle and odd powers need a substitution, and the last part mixes both without saying which is which.",
     "trap": "The angle doubles each time: sin^2 4x uses cos 8x, and integrating cos 8x divides by 8."
    },
    {
     "id": "st-275493913c",
     "topics": [
      "1.8.4",
      "1.8.7",
      "1.5.4",
      "1.8.2"
     ],
     "title": "A substitution you have to choose",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has equation y = (sqrt(4 - x^2))/x^2, 0 < x <= 2",
     "parts": [
      {
       "label": "a",
       "q": "Using a suitable trigonometric substitution, show that int_1^(sqrt(3)) (sqrt(4 - x^2))/x^2 dx = (2 sqrt(3))/3 - pi/6",
       "scheme": [
        [
         "M1",
         "x = 2 sin theta, dx = 2 cos theta dtheta and sqrt(4 - x^2) = 2 cos theta"
        ],
        [
         "A1",
         "∫ cot^2 theta dtheta"
        ],
        [
         "B1",
         "x = 1 gives theta = pi/6 and x = sqrt(3) gives theta = pi/3"
        ],
        [
         "dM1",
         "∫ (cosec^2 theta - 1) dtheta = -cot theta - theta (needs the M1 for the substitution)"
        ],
        [
         "A1*",
         "(-1/sqrt(3) - pi/3) - (-sqrt(3) - pi/6) = (2 sqrt(3))/3 - pi/6, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "By applying integration by parts to the integral in part (a), find the exact value of int_1^(sqrt(3)) 1/(sqrt(4 - x^2)) dx",
       "scheme": [
        [
         "M1",
         "u = sqrt(4 - x^2) and dv/dx = x^(-2), so du/dx = -x/sqrt(4 - x^2) and v = -1/x"
        ],
        [
         "A1",
         "[-(sqrt(4 - x^2))/x] - ∫ 1/(sqrt(4 - x^2)) dx"
        ],
        [
         "M1",
         "the bracket is -1/sqrt(3) + sqrt(3) = (2 sqrt(3))/3, so (2 sqrt(3))/3 - pi/6 = (2 sqrt(3))/3 - ∫ 1/(sqrt(4 - x^2)) dx"
        ],
        [
         "A1",
         "pi/6 cao"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The constant a is positive. Show that the value of\nint_(a/2)^(a sqrt(3)/2) (sqrt(a^2 - x^2))/x^2 dx\ndoes not depend on a.",
       "scheme": [
        [
         "M1",
         "x = a sin theta, dx = a cos theta dtheta and sqrt(a^2 - x^2) = a cos theta"
        ],
        [
         "M1",
         "the integrand becomes (a cos theta x a cos theta)/(a^2 sin^2 theta) = cot^2 theta"
        ],
        [
         "A1*",
         "the limits are pi/6 and pi/3 for every a, so a has disappeared and the value is always (2 sqrt(3))/3 - pi/6, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The finite region R is bounded by C, the x-axis and the line x = 1. Find the exact area of R.",
       "scheme": [
        [
         "M1",
         "C meets the x-axis at x = 2, where theta = pi/2, so the limits are pi/6 and pi/2"
        ],
        [
         "A1",
         "(0 - pi/2) - (-sqrt(3) - pi/6) = sqrt(3) - pi/3"
        ]
       ]
      }
     ],
     "source": "2025 P1 Q16",
     "why": "The substitution is not given, and the same integral is then used by parts to find a different one.",
     "trap": "cot^2 theta has to become cosec^2 theta - 1 before it can be integrated."
    }
   ]
  },
  {
   "key": "differentiation",
   "name": "Differentiation",
   "onMock": true,
   "questions": [
    {
     "id": "st-4056b40a82",
     "topics": [
      "1.7.0",
      "1.5.5",
      "1.7.3",
      "1.8.2",
      "1.8.1"
     ],
     "title": "First principles for tan x",
     "rank": "S",
     "marks": 15,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nIn this question x is measured in radians and -pi/2 < x < pi/2",
     "parts": [
      {
       "label": "a",
       "q": "Given that (tan h)/h -> 1 as h -> 0, use differentiation from first principles to show that the derivative of tan x is sec^2 x",
       "scheme": [
        [
         "M1",
         "(tan(x + h) - tan x)/h"
        ],
        [
         "M1",
         "tan(x + h) = (tan x + tan h)/(1 - tan x tan h)"
        ],
        [
         "A1",
         "the top becomes tan h + tan^2 x tan h, so the gradient of the chord is ((tan h)/h) x (1 + tan^2 x)/(1 - tan x tan h)"
        ],
        [
         "M1",
         "as h -> 0, (tan h)/h -> 1 and tan h -> 0, so 1 - tan x tan h -> 1"
        ],
        [
         "A1*",
         "dy/dx = 1 + tan^2 x = sec^2 x, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "The curve C has equation y = tan^2 x - 4 tan x\nShow that d^2y/dx^2 = 2(3 tan x - 1)(tan x - 1) sec^2 x",
       "scheme": [
        [
         "M1",
         "dy/dx = 2 tan x sec^2 x - 4 sec^2 x"
        ],
        [
         "A1",
         "= 2(tan x - 2)(1 + tan^2 x) = 2 tan^3 x - 4 tan^2 x + 2 tan x - 4"
        ],
        [
         "M1",
         "d^2y/dx^2 = (6 tan^2 x - 8 tan x + 2) sec^2 x"
        ],
        [
         "A1*",
         "= 2(3 tan x - 1)(tan x - 1) sec^2 x, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the exact range of values of x for which C is concave.",
       "scheme": [
        [
         "M1",
         "sec^2 x > 0, so d^2y/dx^2 < 0 when 1/3 < tan x < 1"
        ],
        [
         "A1",
         "arctan(1/3) < x < pi/4"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The finite region R is bounded by C and the x-axis. Find the exact area of R.",
       "scheme": [
        [
         "B1",
         "C meets the x-axis where tan x = 0 and tan x = 4, so at x = 0 and x = arctan 4"
        ],
        [
         "M1",
         "tan^2 x = sec^2 x - 1, so ∫ (tan^2 x - 4 tan x) dx = tan x - x - 4 ln(sec x)"
        ],
        [
         "M1",
         "with tan x = 4, sec^2 x = 17, so ln(sec x) = (1/2) ln 17"
        ],
        [
         "A1",
         "the integral is 4 - arctan 4 - 2 ln 17, which is negative as C is below the axis, so the area is 2 ln 17 + arctan 4 - 4"
        ]
       ]
      }
     ],
     "source": "2018 P2 Q9",
     "why": "First principles is asked for a function whose limit is not a standard one, and everything after it stays in terms of tan x.",
     "trap": "Write dy/dx = and say what happens as h -> 0. Leaving the limit unfinished loses the last mark."
    },
    {
     "id": "st-5536486c89",
     "topics": [
      "1.7.4",
      "1.3.0",
      "1.3.1"
     ],
     "title": "A tilted oval between two circles",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has equation x^2 + xy + y^2 = 12",
     "parts": [
      {
       "label": "a",
       "q": "Show that dy/dx = -(2x + y)/(x + 2y)",
       "scheme": [
        [
         "M1",
         "2x + (y + x dy/dx) + 2y dy/dx = 0"
        ],
        [
         "A1*",
         "(x + 2y) dy/dx = -(2x + y), so dy/dx = -(2x + y)/(x + 2y), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the greatest value of y on C.",
       "scheme": [
        [
         "M1",
         "dy/dx = 0 gives y = -2x"
        ],
        [
         "dM1",
         "x^2 - 2x^2 + 4x^2 = 12, so x^2 = 4 (needs the M1 for y = -2x)"
        ],
        [
         "A1",
         "y = 4, at (-2, 4)"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The normal to C at the point P passes through the origin O. Find the coordinates of all the possible positions of P.",
       "scheme": [
        [
         "M1",
         "the normal at (x, y) has gradient y/x, so dy/dx = -x/y"
        ],
        [
         "A1",
         "y(2x + y) = x(x + 2y), so y^2 = x^2"
        ],
        [
         "M1",
         "y = x gives 3x^2 = 12, and y = -x gives x^2 = 12"
        ],
        [
         "A1",
         "(2, 2) and (-2, -2)"
        ],
        [
         "A1",
         "(2 sqrt(3), -2 sqrt(3)) and (-2 sqrt(3), 2 sqrt(3))"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The tangents to C at these points form a rectangle. Find its exact area.",
       "scheme": [
        [
         "M1",
         "OP is perpendicular to each tangent, so the sides are twice the distances OP: 2 x 2 sqrt(2) and 2 x 2 sqrt(6)"
        ],
        [
         "A1",
         "4 sqrt(2) x 4 sqrt(6) = 32 sqrt(3)"
        ]
       ]
      },
      {
       "label": "e",
       "q": "Deduce the greatest possible value and the least possible value of x^2 + y^2 for points on C.",
       "scheme": [
        [
         "M1",
         "where OP is greatest or least, a circle with centre O touches C, so the normal to C passes through O"
        ],
        [
         "A1",
         "greatest 24, least 8"
        ]
       ]
      }
     ],
     "source": "2018 P1 Q9",
     "why": "The condition \"normal passes through O\" has to be turned into algebra, then used again to bound a second expression.",
     "trap": "xy needs the product rule, and the 12 differentiates to 0."
    },
    {
     "id": "st-8024db560b",
     "topics": [
      "1.7.4",
      "1.5.5",
      "1.4.4",
      "1.3.2"
     ],
     "title": "A spiral with a constant angle",
     "rank": "S",
     "marks": 10,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has parametric equations\nx = e^t cos t, y = e^t sin t, t ∈ ℝ\nThe point P on C has parameter t, and O is the origin.",
     "parts": [
      {
       "label": "a",
       "q": "Show that dy/dx = tan(t + pi/4)",
       "scheme": [
        [
         "M1",
         "dx/dt = e^t cos t - e^t sin t and dy/dt = e^t sin t + e^t cos t"
        ],
        [
         "A1",
         "dy/dx = (sin t + cos t)/(cos t - sin t)"
        ],
        [
         "M1",
         "divides top and bottom by cos t: (tan t + 1)/(1 - tan t)"
        ],
        [
         "A1*",
         "= (tan t + tan(pi/4))/(1 - tan t tan(pi/4)) = tan(t + pi/4), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence show that the acute angle between OP and the tangent to C at P is the same for every point P on C, and state this angle.",
       "scheme": [
        [
         "M1",
         "the gradient of OP is e^t sin t/(e^t cos t) = tan t, so OP is at angle t to the x-axis"
        ],
        [
         "A1",
         "the tangent is at angle t + pi/4 to the x-axis, so the angle between them is always pi/4"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The points on C with t < 0 at which the tangent is parallel to the x-axis are, in order of decreasing t, P_1, P_2, P_3, ...\nFind the exact value of OP_1 + OP_2 + OP_3 + ...",
       "scheme": [
        [
         "M1",
         "tan(t + pi/4) = 0 with t < 0 gives t = -pi/4, -5pi/4, -9pi/4, ..."
        ],
        [
         "B1",
         "OP = sqrt(e^(2t) cos^2 t + e^(2t) sin^2 t) = e^t"
        ],
        [
         "A1",
         "the distances are e^(-pi/4), e^(-5pi/4), ..., a geometric series with first term e^(-pi/4) and common ratio e^(-pi)"
        ],
        [
         "A1",
         "sum to infinity = e^(-pi/4)/(1 - e^(-pi)) oe"
        ]
       ]
      }
     ],
     "source": "2022 P2 Q16",
     "why": "An angle property proved from a derivative, then a geometric series made of distances along the spiral.",
     "trap": "The conclusion has to say that the angle is the same for every point, not only find it."
    },
    {
     "id": "st-00f2aa3ed6",
     "topics": [
      "1.7.3",
      "1.7.2",
      "1.5.0",
      "1.5.4"
     ],
     "title": "The fastest moment of an opening angle",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nIn triangle ABC, AB = 5 cm and AC = 8 cm.\nAngle BAC is theta radians, 0 < theta < pi, and theta increases at a constant rate of 0.1 radians per second.\nThe length of BC is x cm.",
     "parts": [
      {
       "label": "a",
       "q": "Find the exact rate at which x is increasing at the instant when theta = pi/3",
       "scheme": [
        [
         "M1",
         "x^2 = 89 - 80 cos theta, so 2x dx/dtheta = 80 sin theta"
        ],
        [
         "A1",
         "x = 7 when theta = pi/3"
        ],
        [
         "M1",
         "dx/dt = (40 sin theta/x) x 0.1"
        ],
        [
         "A1",
         "(2 sqrt(3))/7 cm per second oe"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that dx/dtheta is greatest when 40 cos^2 theta - 89 cos theta + 40 = 0",
       "scheme": [
        [
         "M1",
         "(dx/dtheta)^2 = 1600 sin^2 theta/(89 - 80 cos theta), which is greatest when dx/dtheta is greatest since dx/dtheta > 0"
        ],
        [
         "M1",
         "quotient rule, top equal to zero: 2 sin theta cos theta (89 - 80 cos theta) - 80 sin^3 theta = 0"
        ],
        [
         "A1",
         "sin theta is not 0, so 178 cos theta - 160 cos^2 theta = 80(1 - cos^2 theta)"
        ],
        [
         "A1*",
         "80 cos^2 theta - 178 cos theta + 80 = 0, so 40 cos^2 theta - 89 cos theta + 40 = 0, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence find the greatest rate at which x increases, and show that triangle ABC is right-angled at that instant.",
       "scheme": [
        [
         "M1",
         "(8 cos theta - 5)(5 cos theta - 8) = 0"
        ],
        [
         "A1",
         "cos theta = 5/8, rejecting 8/5 as it is more than 1"
        ],
        [
         "M1",
         "x^2 = 89 - 50 = 39 and sin theta = sqrt(39)/8, so dx/dt = 0.1 x 40 x (sqrt(39)/8)/sqrt(39)"
        ],
        [
         "A1",
         "0.5 cm per second"
        ],
        [
         "A1",
         "AB^2 + BC^2 = 25 + 39 = 64 = AC^2, so angle ABC is a right angle"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q15",
     "why": "The rate itself has to be maximised, so a connected-rates answer becomes the thing you differentiate.",
     "trap": "Do not divide by sin theta without saying why it is not zero, and finish with the units."
    },
    {
     "id": "st-6719f9667e",
     "topics": [
      "1.7.2",
      "1.7.3",
      "1.5.3",
      "1.2.10"
     ],
     "title": "Round the corner",
     "rank": "S",
     "marks": 13,
     "q": "Two corridors meet at a right angle. One corridor is 8 m wide and the other is 1 m wide.\nA thin straight pole is held horizontally. It touches the inside corner, and its ends touch the outer walls of the two corridors.\nThe pole makes an angle theta with the walls of the 1 m corridor, 0 < theta < pi/2",
     "parts": [
      {
       "label": "a",
       "q": "Given that the length of the pole in this position is L m, show that L = 1/sin theta + 8/cos theta",
       "scheme": [
        [
         "M1",
         "the part of the pole in the 1 m corridor spans its full width, so its length is 1/sin theta"
        ],
        [
         "A1*",
         "the part in the 8 m corridor spans its full width, so its length is 8/cos theta, and L = 1/sin theta + 8/cos theta, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find, in the form a sqrt(b), the least value of L as theta varies. Justify that it is a minimum.",
       "scheme": [
        [
         "M1",
         "dL/dtheta = -cosec theta cot theta + 8 sec theta tan theta"
        ],
        [
         "A1",
         "= -cos theta/sin^2 theta + 8 sin theta/cos^2 theta"
        ],
        [
         "M1",
         "8 sin^3 theta = cos^3 theta, so tan theta = 1/2"
        ],
        [
         "M1",
         "sin theta = 1/sqrt(5) and cos theta = 2/sqrt(5), so L = sqrt(5) + 4 sqrt(5)"
        ],
        [
         "A1",
         "5 sqrt(5)"
        ],
        [
         "B1",
         "dL/dtheta < 0 when tan theta < 1/2 and dL/dtheta > 0 when tan theta > 1/2, so it is a minimum"
        ]
       ]
      },
      {
       "label": "c",
       "q": "A pole of length 11 m is carried horizontally along one corridor. Determine whether it can be taken round the corner into the other corridor.",
       "scheme": [
        [
         "M1",
         "to get round, there must be room for the pole at every angle theta, so its length must be no more than the least value of L"
        ],
        [
         "A1",
         "5 sqrt(5) = 11.18... > 11, so it can"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Suppose instead that the corridors are a^3 metres wide and b^3 metres wide, where a and b are positive constants. Show that the longest pole that can be carried round the corner has length (a^2 + b^2)^(3/2) metres.",
       "scheme": [
        [
         "M1",
         "L = a^3/sin theta + b^3/cos theta has its minimum where b^3 sin^3 theta = a^3 cos^3 theta, so tan theta = a/b"
        ],
        [
         "A1",
         "sin theta = a/sqrt(a^2 + b^2) and cos theta = b/sqrt(a^2 + b^2)"
        ],
        [
         "A1*",
         "L = (a^2 + b^2) sqrt(a^2 + b^2) = (a^2 + b^2)^(3/2), cso"
        ]
       ]
      }
     ],
     "source": "2025 P1 Q15",
     "why": "A minimum answers a question about a maximum, and then the whole thing is repeated with letters.",
     "trap": "Justify the minimum, and answer the question in words: the pole can be taken round."
    },
    {
     "id": "st-9a935101c4",
     "topics": [
      "1.7.2",
      "1.2.5",
      "1.2.6",
      "1.2.4"
     ],
     "title": "How many normals?",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has equation y = x^2\nThe normal to C at the point (t, t^2) passes through the point A(a, b).",
     "parts": [
      {
       "label": "a",
       "q": "Show that 2t^3 + (1 - 2b)t - a = 0",
       "scheme": [
        [
         "M1",
         "the gradient of the normal is -1/(2t), so b - t^2 = -(a - t)/(2t)"
        ],
        [
         "A1*",
         "2bt - 2t^3 = -a + t, so 2t^3 + (1 - 2b)t - a = 0, which also holds for the normal x = 0 at t = 0, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Given that A is the point (4, 7/2), find the coordinates of every point on C whose normal passes through A.",
       "scheme": [
        [
         "M1",
         "2t^3 - 6t - 4 = 0, so t^3 - 3t - 2 = 0"
        ],
        [
         "M1",
         "t = 2 is a root: (t - 2)(t^2 + 2t + 1) = 0"
        ],
        [
         "A1",
         "(2, 4) and (-1, 1) only, since t = -1 is a repeated root"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Prove that exactly three normals to C pass through A(a, b) if and only if b > 1/2 and 27a^2 < 2(2b - 1)^3",
       "scheme": [
        [
         "M1",
         "let g(t) = 2t^3 + (1 - 2b)t - a, so g'(t) = 6t^2 - (2b - 1)"
        ],
        [
         "A1",
         "if b <= 1/2 then g'(t) >= 0, so g is increasing and has only one root"
        ],
        [
         "A1",
         "if b > 1/2, g has turning points at t = s and t = -s, where s^2 = (2b - 1)/6"
        ],
        [
         "M1",
         "g(s) = 2s^3 - 6s^3 - a = -4s^3 - a, and g(-s) = 4s^3 - a"
        ],
        [
         "M1",
         "there are three distinct roots exactly when the turning points are on opposite sides of the t-axis: -4s^3 < a < 4s^3, so a^2 < 16s^6"
        ],
        [
         "A1*",
         "16s^6 = 16(2b - 1)^3/216 = 2(2b - 1)^3/27, so 27a^2 < 2(2b - 1)^3, cso"
        ]
       ]
      }
     ],
     "source": "2024 P2 Q15",
     "why": "Counting normals becomes counting the roots of a cubic with two letters in it.",
     "trap": "An if and only if proof needs both directions, including b <= 1/2."
    },
    {
     "id": "st-e11f555841",
     "topics": [
      "1.7.3",
      "1.7.2",
      "1.7.0",
      "1.6.3",
      "1.8.2"
     ],
     "title": "A logarithm over x",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has equation y = (ln x)/x, x > 0",
     "parts": [
      {
       "label": "a",
       "q": "Find dy/dx, and hence show that (ln x)/x <= 1/e for all x > 0",
       "scheme": [
        [
         "M1",
         "dy/dx = (x(1/x) - ln x)/x^2"
        ],
        [
         "A1",
         "dy/dx = (1 - ln x)/x^2"
        ],
        [
         "A1*",
         "dy/dx > 0 for 0 < x < e and dy/dx < 0 for x > e, so the greatest value of y is (ln e)/e = 1/e, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the exact coordinates of the point of inflection of C, justifying that it is a point of inflection.",
       "scheme": [
        [
         "M1",
         "d^2y/dx^2 = (x^2 (-1/x) - 2x(1 - ln x))/x^4"
        ],
        [
         "A1",
         "d^2y/dx^2 = (2 ln x - 3)/x^3"
        ],
        [
         "A1",
         "(e^(3/2), (3/2)e^(-3/2))"
        ],
        [
         "B1",
         "2 ln x - 3 is negative just before x = e^(3/2) and positive just after, so d^2y/dx^2 changes sign"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The equation x = e^(kx), where k is a constant, is to be solved for real values of x.\nFind the set of values of k for which the equation has exactly two real roots, and the set of values of k for which it has no real roots.",
       "scheme": [
        [
         "M1",
         "e^(kx) > 0, so x > 0 and taking logs gives ln x = kx, that is (ln x)/x = k"
        ],
        [
         "M1",
         "compares the line y = k with C: y -> 0 from above as x -> ∞, and y decreases without limit as x -> 0"
        ],
        [
         "A1",
         "exactly two real roots when 0 < k < 1/e"
        ],
        [
         "A1",
         "no real roots when k > 1/e"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The region bounded by C, the x-axis and the line x = a, where a > e, is divided into two parts by the vertical line through the maximum point of C. The area of the right-hand part is 8 times the area of the left-hand part. Find the exact value of a.",
       "scheme": [
        [
         "M1",
         "∫ (ln x)/x dx = (1/2)(ln x)^2, by reversing the chain rule or with u = ln x"
        ],
        [
         "M1",
         "the two areas are 1/2 and (1/2)(ln a)^2 - 1/2, so (ln a)^2 - 1 = 8"
        ],
        [
         "A1",
         "ln a = 3 as a > e, so a = e^3"
        ]
       ]
      }
     ],
     "source": "2023 P1 Q15",
     "why": "The equation in part (c) does not look like the curve until logs are taken, and it is then solved without finding a single root.",
     "trap": "A point of inflection needs a change of sign of d^2y/dx^2, not only a zero."
    },
    {
     "id": "st-7fbb2ebf37",
     "topics": [
      "1.7.3",
      "1.5.3",
      "1.7.2",
      "1.2.6"
     ],
     "title": "A maximum with no zero gradient",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe function f is defined by\nf(x) = arcsin(2x sqrt(1 - x^2)), 0 < x < 1",
     "parts": [
      {
       "label": "a",
       "q": "Given that y = arcsin u, show that dy/du = 1/sqrt(1 - u^2) for -1 < u < 1",
       "scheme": [
        [
         "M1",
         "u = sin y, so du/dy = cos y"
        ],
        [
         "A1*",
         "cos y = sqrt(1 - sin^2 y), positive since -pi/2 < y < pi/2, so dy/du = 1/sqrt(1 - u^2), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that, when x is not 1/sqrt(2), f'(x) is either 2/sqrt(1 - x^2) or -2/sqrt(1 - x^2), stating the values of x for which each is true.",
       "scheme": [
        [
         "M1",
         "with u = 2x sqrt(1 - x^2), du/dx = 2 sqrt(1 - x^2) - 2x^2/sqrt(1 - x^2)"
        ],
        [
         "A1",
         "du/dx = 2(1 - 2x^2)/sqrt(1 - x^2)"
        ],
        [
         "M1",
         "1 - u^2 = 1 - 4x^2 + 4x^4 = (1 - 2x^2)^2"
        ],
        [
         "A1",
         "sqrt(1 - u^2) = |1 - 2x^2|, not simply 1 - 2x^2"
        ],
        [
         "A1*",
         "f'(x) = 2/sqrt(1 - x^2) for 0 < x < 1/sqrt(2), and f'(x) = -2/sqrt(1 - x^2) for 1/sqrt(2) < x < 1, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence find the exact coordinates of the maximum point on the curve y = f(x), and explain why this point cannot be found by solving f'(x) = 0",
       "scheme": [
        [
         "M1",
         "f'(x) > 0 for x < 1/sqrt(2) and f'(x) < 0 for x > 1/sqrt(2), so f changes from increasing to decreasing at x = 1/sqrt(2)"
        ],
        [
         "A1",
         "(1/sqrt(2), pi/2)"
        ],
        [
         "B1",
         "neither 2/sqrt(1 - x^2) nor -2/sqrt(1 - x^2) is ever zero: the gradient jumps from positive to negative at a corner, where f'(x) is not defined"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The tangent to the curve y = f(x) at the point where x = 1/2 crosses the x-axis at the point A. Find the exact x-coordinate of A.",
       "scheme": [
        [
         "B1",
         "f(1/2) = arcsin(sqrt(3)/2) = pi/3"
        ],
        [
         "M1",
         "1/2 < 1/sqrt(2), so the gradient is 2/sqrt(3/4) = 4/sqrt(3), and 0 - pi/3 = (4/sqrt(3))(x - 1/2)"
        ],
        [
         "A1",
         "x = 1/2 - (sqrt(3) pi)/12 oe"
        ]
       ]
      }
     ],
     "source": "2019 P1 Q14",
     "why": "A square root of a square has to be written as a modulus, which leaves a curve with a corner at its highest point.",
     "trap": "sqrt((1 - 2x^2)^2) is |1 - 2x^2|. Dropping the modulus gives only half of the answer."
    },
    {
     "id": "st-fd2fe0fc3f",
     "topics": [
      "1.7.0",
      "1.7.1",
      "1.7.2",
      "1.7.3",
      "1.2.2"
     ],
     "title": "Every curve in the family",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nFor each positive constant k, the curve C_k has equation\ny = x^2 e^(-kx), x > 0",
     "parts": [
      {
       "label": "a",
       "q": "Show that, as k varies, the maximum points of the curves C_k all lie on the curve with equation y = x^2/e^2",
       "scheme": [
        [
         "M1",
         "dy/dx = 2x e^(-kx) - kx^2 e^(-kx) = x e^(-kx) (2 - kx)"
        ],
        [
         "A1",
         "dy/dx changes from positive to negative at x = 2/k, so the maximum point has kx = 2"
        ],
        [
         "A1*",
         "there y = x^2 e^(-2) = x^2/e^2, whatever the value of k, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that each curve C_k has exactly two points of inflection, and find, in terms of k, their x-coordinates.",
       "scheme": [
        [
         "M1",
         "d^2y/dx^2 = e^(-kx) (2 - 2kx) - k e^(-kx) (2x - kx^2)"
        ],
        [
         "A1",
         "= e^(-kx) (k^2 x^2 - 4kx + 2)"
        ],
        [
         "M1",
         "kx = (4 +/- sqrt(8))/2"
        ],
        [
         "A1",
         "x = (2 + sqrt(2))/k and x = (2 - sqrt(2))/k"
        ],
        [
         "A1",
         "the quadratic has two distinct positive roots, so d^2y/dx^2 changes sign at each and both are points of inflection"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the equations of the two curves on which the points of inflection lie as k varies.",
       "scheme": [
        [
         "M1",
         "replaces kx in e^(-kx) by 2 + sqrt(2) or 2 - sqrt(2)"
        ],
        [
         "A1",
         "y = e^{-2-sqrt(2)} x^2 and y = e^{-2+sqrt(2)} x^2"
        ]
       ]
      },
      {
       "label": "d",
       "q": "For one value of k, the curve C_k is concave on an interval of length 1 and nowhere else. Find the exact area of the triangle whose vertices are the origin and the feet of the perpendiculars from the maximum point to the axes.",
       "scheme": [
        [
         "M1",
         "concave between the points of inflection: (2 sqrt(2))/k = 1, so k = 2 sqrt(2)"
        ],
        [
         "A1",
         "the maximum point is (1/sqrt(2), 1/(2e^2))"
        ],
        [
         "A1",
         "area = (1/2) x (1/sqrt(2)) x 1/(2e^2) = sqrt(2)/(8e^2) oe"
        ]
       ]
      }
     ],
     "source": "2020 Nov P1 Q15",
     "why": "The constant is never given. The trick is to eliminate k by treating kx as one number.",
     "trap": "Say that d^2y/dx^2 changes sign at both points. Solving it equal to zero is not enough."
    }
   ]
  },
  {
   "key": "algebra",
   "name": "Algebra and functions",
   "onMock": true,
   "questions": [
    {
     "id": "st-73b8139cdb",
     "topics": [
      "1.2.6",
      "1.2.4",
      "1.2.3"
     ],
     "title": "Two moduli and a turning line",
     "rank": "S",
     "marks": 12,
     "q": "f(x) = |x - 1| + |x - 4|, x ∈ ℝ",
     "parts": [
      {
       "label": "a",
       "q": "Sketch the graph of y = f(x), showing the coordinates of the points where the gradient changes.",
       "scheme": [
        [
         "M1",
         "f(x) = 5 - 2x for x < 1, 3 for 1 <= x <= 4, and 2x - 5 for x > 4"
        ],
        [
         "A1",
         "a flat-bottomed V shape through (0, 5), with a horizontal section"
        ],
        [
         "A1",
         "corners at (1, 3) and (4, 3)"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Solve the inequality f(x) < x + 1",
       "scheme": [
        [
         "M1",
         "3 = x + 1 gives x = 2 on the flat section, and 2x - 5 = x + 1 gives x = 6 on the right-hand branch"
        ],
        [
         "A1",
         "5 - 2x = x + 1 gives x = 4/3, which is not less than 1, so there is no solution on the left-hand branch"
        ],
        [
         "A1",
         "2 < x < 6"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The line with equation y = kx, where k is a constant, meets the graph of y = f(x) at exactly one point. Find all the possible values of k.",
       "scheme": [
        [
         "M1",
         "the line passes through O, and passes through the corner (4, 3) when k = 3/4"
        ],
        [
         "A1",
         "k = 3/4 is a value: the line meets the graph only at that corner"
        ],
        [
         "M1",
         "compares k with the branch gradients 2 and -2: when 3/4 < k < 2 the line also meets the right-hand branch, giving two points"
        ],
        [
         "A1",
         "when k >= 2 it no longer meets the right-hand branch, leaving one point"
        ],
        [
         "A1",
         "when k < -2 it meets only the left-hand branch, at x = 5/(k + 2)"
        ],
        [
         "A1",
         "k = 3/4, k >= 2 or k < -2"
        ]
       ]
      }
     ],
     "source": "2026 P1 Q12",
     "why": "Three separate reasons give the answer, and the parallel cases k = 2 and k = -2 behave differently.",
     "trap": "Each solution must be checked against the branch it came from: x = 4/3 is not less than 1."
    },
    {
     "id": "st-4815e76ffd",
     "topics": [
      "1.2.2",
      "1.2.7",
      "1.2.4",
      "1.6.0"
     ],
     "title": "The gap in a range",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = (x^2 + 3)/(x - 1), x ∈ ℝ, x != 1",
     "parts": [
      {
       "label": "a",
       "q": "By treating f(x) = k as a quadratic equation in x, find the range of f.",
       "scheme": [
        [
         "M1",
         "x^2 - kx + (k + 3) = 0"
        ],
        [
         "M1",
         "real roots need k^2 - 4(k + 3) >= 0"
        ],
        [
         "A1",
         "(k - 6)(k + 2) >= 0"
        ],
        [
         "A1",
         "f(x) <= -2 or f(x) >= 6"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the range of the function g(theta) = (sin^2 theta + 3)/(sin theta - 1), where sin theta != 1",
       "scheme": [
        [
         "M1",
         "g(theta) = f(s) with s = sin theta and -1 <= s < 1, so s - 1 < 0 and g(theta) < 0"
        ],
        [
         "A1",
         "from (a), g(theta) <= -2, with equality when s = -1, which sin theta can be"
        ],
        [
         "A1",
         "g(theta) <= -2, as g(theta) takes every value below -2 when s -> 1"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the set of values of k for which the equation e^(2t) + 3 = k(e^t - 1) has exactly one real root t.",
       "scheme": [
        [
         "M1",
         "x = e^t > 0, so exactly one positive root of x^2 - kx + (k + 3) = 0 is needed (x = 1 is never a root, as 1 + 3 != 0)"
        ],
        [
         "M1",
         "the graph of y = x^2 - kx + (k + 3) crosses the positive x-axis exactly once if it is below the axis at x = 0: k + 3 < 0"
        ],
        [
         "A1",
         "k < -3"
        ],
        [
         "M1",
         "equal positive roots need k = 6 or k = -2 from (a): k = 6 gives x = 3, but k = -2 gives x = -1"
        ],
        [
         "A1",
         "at k = -3 the roots are 0 and -3, neither positive, so k = -3 is not included"
        ],
        [
         "A1",
         "k < -3 or k = 6"
        ]
       ]
      }
     ],
     "source": "2018 P1 Q14",
     "why": "The same quadratic is read three ways. Swapping x for sin theta or e^t changes which roots are allowed.",
     "trap": "A root for e^t has to be positive, so the discriminant alone is not enough."
    },
    {
     "id": "st-ddf8659dc6",
     "topics": [
      "1.2.5",
      "1.2.2",
      "1.2.4",
      "1.6.4"
     ],
     "title": "A factor for every k",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = x^3 + (k - 2)x^2 + (9 - 2k)x - 18, where k is a constant",
     "parts": [
      {
       "label": "a",
       "q": "Show that (x - 2) is a factor of f(x) for every value of k.",
       "scheme": [
        [
         "M1",
         "f(2) = 8 + 4(k - 2) + 2(9 - 2k) - 18"
        ],
        [
         "A1*",
         "= 8 + 4k - 8 + 18 - 4k - 18 = 0 for every value of k, so (x - 2) is a factor, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the set of values of k for which the equation f(x) = 0 has three distinct real roots.",
       "scheme": [
        [
         "M1",
         "f(x) = (x - 2)(x^2 + kx + 9)"
        ],
        [
         "M1",
         "k^2 - 36 > 0"
        ],
        [
         "A1",
         "k < -6 or k > 6"
        ],
        [
         "M1",
         "x = 2 must not be a root of the quadratic: 4 + 2k + 9 = 0 gives k = -13/2"
        ],
        [
         "A1",
         "k < -6 with k != -13/2, or k > 6"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence find the set of values of k for which the equation f(x^2) = 0 has exactly 6 distinct real roots.",
       "scheme": [
        [
         "M1",
         "every root of f(x) = 0 must be positive, as each positive root gives two values of x and a negative root gives none"
        ],
        [
         "M1",
         "the graph of y = x^2 + kx + 9 crosses the y-axis at 9 and has its line of symmetry at x = -k/2, so both of its roots are positive when k < 0 and both are negative when k > 0"
        ],
        [
         "A1",
         "k < -6 with k != -13/2"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the set of values of k for which the equation f(3^t) = 0 has three distinct real roots, all of which are greater than -1",
       "scheme": [
        [
         "M1",
         "t > -1 means 3^t > 1/3, so f(x) = 0 needs three distinct roots that are all greater than 1/3. The root x = 2 is one of them"
        ],
        [
         "M1",
         "x^2 + kx + 9 must have two roots greater than 1/3, so it is positive when x = 1/3: 1/9 + k/3 + 9 > 0"
        ],
        [
         "A1",
         "k > -82/3 (the line of symmetry x = -k/2 is to the right of x = 3 when k < -6, so this is enough)"
        ],
        [
         "A1",
         "-82/3 < k < -6 with k != -13/2"
        ]
       ]
      }
     ],
     "source": "2018 P2 Q6",
     "why": "The discriminant is not enough: one value of k has to be removed because two of the roots become the same, and the last two parts depend on where the roots are.",
     "trap": "Use f(2) = 0, not division, and check whether the known root is repeated."
    },
    {
     "id": "st-0506b9b2c2",
     "topics": [
      "1.2.7",
      "1.4.1",
      "1.2.5"
     ],
     "title": "A function with period three",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = (x - 3)/(x + 1), x ∈ ℝ, x != 1, x != -1",
     "parts": [
      {
       "label": "a",
       "q": "Show that ff(x) = (x + 3)/(1 - x)",
       "scheme": [
        [
         "M1",
         "ff(x) = ((x - 3)/(x + 1) - 3)/((x - 3)/(x + 1) + 1) = (x - 3 - 3(x + 1))/(x - 3 + (x + 1))"
        ],
        [
         "A1*",
         "(-2x - 6)/(2x - 2) = (x + 3)/(1 - x), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that fff(x) = x, and hence write down f^-1(x).",
       "scheme": [
        [
         "M1",
         "fff(x) = f((x + 3)/(1 - x)) = (x + 3 - 3(1 - x))/(x + 3 + (1 - x))"
        ],
        [
         "A1",
         "= 4x/4 = x"
        ],
        [
         "B1",
         "f^-1(x) = ff(x) = (x + 3)/(1 - x)"
        ]
       ]
      },
      {
       "label": "c",
       "q": "A sequence is defined by u_1 = 5 and u_(n+1) = f(u_n). Find the value of u_2028",
       "scheme": [
        [
         "M1",
         "the sequence has order 3 and 2028 = 3 x 676, so u_2028 = u_3 = ff(5)"
        ],
        [
         "A1",
         "8/(-4) = -2"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Solve the equation x + f(x) + ff(x) = 0, and show that f maps the set of solutions onto itself.",
       "scheme": [
        [
         "M1",
         "x(x + 1)(x - 1) + (x - 3)(x - 1) - (x + 3)(x + 1) = 0"
        ],
        [
         "A1",
         "x^3 - 9x = 0"
        ],
        [
         "A1",
         "x = 0, x = 3 or x = -3"
        ],
        [
         "A1",
         "f(0) = -3, f(-3) = 3 and f(3) = 0, so f maps {−3, 0, 3} onto itself"
        ]
       ]
      },
      {
       "label": "e",
       "q": "Prove that the graph of y = f(x) does not meet the line y = x",
       "scheme": [
        [
         "M1",
         "(x - 3)/(x + 1) = x gives x^2 + 3 = 0"
        ],
        [
         "A1",
         "x^2 + 3 >= 3 > 0 for all real x, so there are no real roots and the graph never meets the line"
        ]
       ]
      }
     ],
     "source": "2020 Nov P1 Q13",
     "why": "The inverse comes free from the cycle, and the cycle has to be used on a term number in the thousands.",
     "trap": "Finish the proof with a sentence: no real roots, so the graph never meets the line."
    },
    {
     "id": "st-76e804ad0d",
     "topics": [
      "1.2.3",
      "1.2.2",
      "1.6.4",
      "1.2.0"
     ],
     "title": "Sum and product",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe real numbers x and y satisfy the simultaneous equations\nx + y + xy = 11\nx^2 y + xy^2 = 30",
     "parts": [
      {
       "label": "a",
       "q": "By writing s = x + y and p = xy, find all the pairs (x, y).",
       "scheme": [
        [
         "M1",
         "s + p = 11 and sp = 30"
        ],
        [
         "A1",
         "s = 5, p = 6 or s = 6, p = 5"
        ],
        [
         "M1",
         "y = 5 - x gives x(5 - x) = 6, so x^2 - 5x + 6 = 0, and y = 6 - x gives x^2 - 6x + 5 = 0"
        ],
        [
         "A1",
         "(2, 3), (3, 2), (1, 5) and (5, 1)"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence solve the simultaneous equations\n2^a + 3^b + 2^a 3^b = 11\n4^a 3^b + 2^a 9^b = 30\ngiving any answers that are not integers as exact logarithms.",
       "scheme": [
        [
         "M1",
         "with x = 2^a and y = 3^b these are the equations in (a)"
        ],
        [
         "A1",
         "(x, y) = (2, 3) gives a = 1, b = 1"
        ],
        [
         "A1",
         "(3, 2) gives a = log_2 3, b = log_3 2"
        ],
        [
         "A1",
         "(1, 5) gives a = 0, b = log_3 5, and (5, 1) gives a = log_2 5, b = 0"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Suppose instead only that x and y are positive real numbers with x + y + xy = 11. Find the exact least possible value of x + y and the exact greatest possible value of xy.",
       "scheme": [
        [
         "M1",
         "y = s - x and xy = 11 - s give x^2 - sx + (11 - s) = 0, which has a real root x, so s^2 - 4(11 - s) >= 0"
        ],
        [
         "A1",
         "s^2 + 4s - 44 >= 0"
        ],
        [
         "dM1",
         "(s + 2)^2 >= 48 and s > 0, so s >= 4 sqrt(3) - 2 (needs the M1 for the discriminant)"
        ],
        [
         "A1",
         "least value of x + y is 4 sqrt(3) - 2, when x = y"
        ],
        [
         "A1",
         "xy = 11 - s, so its greatest value is 13 - 4 sqrt(3)"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q11",
     "why": "A quadratic is built whose roots are the unknowns, then its discriminant gives an exact bound.",
     "trap": "Give every pair, in both orders, and leave logs exact."
    },
    {
     "id": "st-c9451124a1",
     "topics": [
      "1.2.8",
      "1.2.6",
      "1.5.5",
      "1.5.6"
     ],
     "title": "Every cubic is a moved cubic",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = x^3 - 3x, x ∈ ℝ",
     "parts": [
      {
       "label": "a",
       "q": "Show that 2x^3 - 12x^2 + 18x + 1 can be written as a f(x + b) + c, where a, b and c are integers to be found.",
       "scheme": [
        [
         "B1",
         "a = 2, from the x^3 terms"
        ],
        [
         "M1",
         "x^2 terms: 6b = -12, so b = -2"
        ],
        [
         "A1",
         "2f(x - 2) = 2(x^3 - 6x^2 + 12x - 8) - 6(x - 2) = 2x^3 - 12x^2 + 18x - 4"
        ],
        [
         "A1",
         "c = 5, so it is 2f(x - 2) + 5"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence describe a sequence of transformations that maps the graph of y = f(x) onto the graph of y = 2x^3 - 12x^2 + 18x + 1, and find the set of values of k for which 2x^3 - 12x^2 + 18x + 1 = k has three distinct real roots.",
       "scheme": [
        [
         "B1",
         "translation by 2 units in the positive x direction"
        ],
        [
         "B1",
         "stretch parallel to the y-axis, scale factor 2, then translation by 5 units in the positive y direction, in that order"
        ],
        [
         "M1",
         "f has turning points at (-1, 2) and (1, -2), which move to y = 2(2) + 5 and y = 2(-2) + 5"
        ],
        [
         "A1",
         "1 < k < 9"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Show that f(2 cos theta) = 2 cos 3theta",
       "scheme": [
        [
         "M1",
         "8 cos^3 theta - 6 cos theta = 2(4 cos^3 theta - 3 cos theta)"
        ],
        [
         "A1*",
         "cos 3theta = cos 2theta cos theta - sin 2theta sin theta = 4 cos^3 theta - 3 cos theta, so f(2 cos theta) = 2 cos 3theta, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Hence find, in exact form, the three real roots of x^3 + 6x^2 + 9x + 1 = 0",
       "scheme": [
        [
         "M1",
         "x^3 + 6x^2 + 9x + 1 = f(x + 2) - 1, so f(x + 2) = 1"
        ],
        [
         "M1",
         "x + 2 = 2 cos theta gives cos 3theta = 1/2"
        ],
        [
         "A1",
         "3theta = pi/3, 5pi/3, 7pi/3 for 0 <= theta <= pi"
        ],
        [
         "A1",
         "x = 2 cos(pi/9) - 2, x = 2 cos(5pi/9) - 2 and x = 2 cos(7pi/9) - 2"
        ]
       ]
      }
     ],
     "source": "2019 P1 Q5",
     "why": "A cubic with no rational roots is solved exactly by moving it onto a triple-angle formula.",
     "trap": "The order of the stretch and the translation matters. Say translation, not move."
    },
    {
     "id": "st-604d6f0f18",
     "topics": [
      "1.2.9",
      "1.4.2",
      "1.2.4",
      "1.8.5"
     ],
     "title": "Terms that cancel in threes",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = (3x + 2)/(x(x + 1)(x + 2)), x > 0",
     "parts": [
      {
       "label": "a",
       "q": "Express f(x) in partial fractions.",
       "scheme": [
        [
         "M1",
         "3x + 2 = A(x + 1)(x + 2) + Bx(x + 2) + Cx(x + 1)"
        ],
        [
         "A1",
         "two of A = 1, B = 1, C = -2"
        ],
        [
         "A1",
         "f(x) = 1/x + 1/(x + 1) - 2/(x + 2)"
        ]
       ]
      },
      {
       "label": "b",
       "q": "By writing out the first few terms and the last few terms, show that\nsum_(r=1)^n f(r) = 2 - 1/(n + 1) - 2/(n + 2)",
       "scheme": [
        [
         "M1",
         "r = 1: 1 + 1/2 - 2/3; r = 2: 1/2 + 1/3 - 2/4; r = 3: 1/3 + 1/4 - 2/5; and so on to r = n: 1/n + 1/(n + 1) - 2/(n + 2)"
        ],
        [
         "A1",
         "each of 1/3, 1/4, ..., 1/n appears with total coefficient 1 + 1 - 2 = 0"
        ],
        [
         "A1",
         "what is left is 1 + 1/2 + 1/2 from the start and 1/(n + 1) - 2/(n + 1) - 2/(n + 2) from the end"
        ],
        [
         "A1*",
         "2 - 1/(n + 1) - 2/(n + 2), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the least value of n for which this sum is greater than 1.99",
       "scheme": [
        [
         "M1",
         "1/(n + 1) + 2/(n + 2) < 0.01, so 100(3n + 4) < (n + 1)(n + 2)"
        ],
        [
         "A1",
         "n^2 - 297n - 398 > 0"
        ],
        [
         "A1",
         "n > 298.3..., so n = 299"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the exact value of int_1^2 f(x) dx, giving your answer as a single logarithm.",
       "scheme": [
        [
         "M1",
         "[ln x + ln(x + 1) - 2 ln(x + 2)] from 1 to 2 = (ln 2 + ln 3 - 2 ln 4) - (ln 2 - 2 ln 3)"
        ],
        [
         "A1",
         "ln(27/16)"
        ]
       ]
      }
     ],
     "source": "2019 P1 Q13",
     "why": "Three fractions overlap at once, so the leftovers at each end have to be tracked carefully.",
     "trap": "Write the partial fractions out in full before using them, and give one logarithm at the end."
    },
    {
     "id": "st-70c8c1be0e",
     "topics": [
      "1.2.1",
      "1.2.2",
      "1.6.4",
      "1.8.2"
     ],
     "title": "A quadratic with a surd in it",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.",
     "parts": [
      {
       "label": "a",
       "q": "Find the two pairs of integers p and q such that (p + q sqrt(2))^2 = 17 - 12 sqrt(2)",
       "scheme": [
        [
         "M1",
         "p^2 + 2q^2 = 17 and 2pq = -12"
        ],
        [
         "A1",
         "p = 3, q = -2"
        ],
        [
         "A1",
         "p = -3, q = 2"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence find the exact roots of the equation x^2 - 3x + 3 sqrt(2) - 2 = 0, giving each in its simplest form.",
       "scheme": [
        [
         "M1",
         "the discriminant is 9 - 4(3 sqrt(2) - 2) = 17 - 12 sqrt(2)"
        ],
        [
         "M1",
         "x = (3 +/- (3 - 2 sqrt(2)))/2, using part (a)"
        ],
        [
         "A1",
         "x = 3 - sqrt(2) and x = sqrt(2)"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Solve the equation 4^t + 3 sqrt(2) = 3(2^t) + 2, giving your answers in exact form.",
       "scheme": [
        [
         "M1",
         "(2^t)^2 - 3(2^t) + 3 sqrt(2) - 2 = 0, so 2^t = sqrt(2) or 2^t = 3 - sqrt(2)"
        ],
        [
         "A1",
         "t = 1/2 and t = log_2 (3 - sqrt(2)) oe, both possible as 3 - sqrt(2) > 0"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Show that the area of the finite region bounded by the curve with equation y = 3x - x^2 and the line with equation y = 3 sqrt(2) - 2 is (99 - 70 sqrt(2))/6",
       "scheme": [
        [
         "M1",
         "∫ (3x - x^2 - 3 sqrt(2) + 2) dx with limits sqrt(2) and 3 - sqrt(2), from part (b)"
        ],
        [
         "A1",
         "(3/2)x^2 - (1/3)x^3 - (3 sqrt(2) - 2)x"
        ],
        [
         "dM1",
         "uses both limits, with (3 - sqrt(2))^2 = 11 - 6 sqrt(2) and (3 - sqrt(2))^3 = 45 - 29 sqrt(2) (needs the M1 for the integral)"
        ],
        [
         "A1",
         "27/2 - (31/3) sqrt(2) at the upper limit and -3 + (4/3) sqrt(2) at the lower limit"
        ],
        [
         "A1*",
         "33/2 - (35/3) sqrt(2) = (99 - 70 sqrt(2))/6, cso"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q11",
     "why": "The square root of a surd is needed inside the quadratic formula, and the exact roots then have to be carried through an integral.",
     "trap": "An exact answer needs the surds shown at every step. A decimal scores nothing."
    },
    {
     "id": "st-354fd7aacf",
     "topics": [
      "1.2.10",
      "1.7.2",
      "1.7.3"
     ],
     "title": "Against the current",
     "rank": "S",
     "marks": 14,
     "q": "A boat travels a fixed distance D km up a river, directly against a current of constant speed c km per hour.\nThe boat has speed v km per hour relative to the water, where v > c.\nA model assumes that the boat uses fuel at a rate of kv^3 litres per hour, where k is a positive constant.",
     "parts": [
      {
       "label": "a",
       "q": "Show that, according to the model, the fuel used on the journey is F = (kDv^3)/(v - c) litres.",
       "scheme": [
        [
         "M1",
         "speed over the ground is v - c, so the time taken is D/(v - c) hours"
        ],
        [
         "A1*",
         "F = kv^3 x D/(v - c) = (kDv^3)/(v - c)"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that F is least when v is 50% greater than the speed of the current, and find the least value of F in terms of k, D and c.",
       "scheme": [
        [
         "M1",
         "dF/dv = (kD(3v^2 (v - c) - v^3))/((v - c)^2)"
        ],
        [
         "A1",
         "= kDv^2 (2v - 3c)/(v - c)^2"
        ],
        [
         "A1",
         "dF/dv = 0 when v = 3c/2, with dF/dv < 0 for c < v < 3c/2 and dF/dv > 0 for v > 3c/2, so F is least there"
        ],
        [
         "M1",
         "((27/8)kDc^3)/(c/2)"
        ],
        [
         "A1",
         "(27/4)kDc^2"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The boat returns the same distance with the current behind it. For safety it must have v >= 3c/2 on this journey as well. Show that the least fuel it can use on the return journey is exactly one fifth of the least fuel for the outward journey.",
       "scheme": [
        [
         "M1",
         "here F = (kDv^3)/(v + c), with dF/dv = kDv^2 (2v + 3c)/(v + c)^2"
        ],
        [
         "A1",
         "this is positive for all v > 0, so F is least at the smallest allowed speed, v = 3c/2"
        ],
        [
         "A1*",
         "((27/8)kDc^3)/(5c/2) = (27/20)kDc^2, which is one fifth of (27/4)kDc^2"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Give one reason why the model may not be suitable when v is only slightly greater than c.",
       "scheme": [
        [
         "B1",
         "it predicts fuel use growing without limit as v -> c, because the journey time becomes infinite. A real boat could not run for that long, and the current is not exactly constant"
        ]
       ]
      },
      {
       "label": "e",
       "q": "In a refined model the boat uses fuel at a rate of kv^n litres per hour, where n is a constant and n > 1\nFind, in terms of n and c, the value of v for which the fuel used against the current is least. Given that this speed is only 25% greater than the speed of the current, find the value of n.",
       "scheme": [
        [
         "M1",
         "dF/dv = (kD(nv^(n-1) (v - c) - v^n))/((v - c)^2) = 0, so n(v - c) = v"
        ],
        [
         "A1",
         "v = nc/(n - 1), and dF/dv changes from negative to positive there"
        ],
        [
         "A1",
         "n/(n - 1) = 5/4, so n = 5"
        ]
       ]
      }
     ],
     "source": "2019 P2 Q13",
     "why": "There are almost no numbers, the return journey has no turning point, and at the end even the power is a letter.",
     "trap": "A limitation has to be about the model near v = c, not only that real life is different."
    },
    {
     "id": "st-35423e1511",
     "topics": [
      "1.2.6",
      "1.7.2",
      "1.2.4",
      "1.2.5"
     ],
     "title": "A line and an inverse square",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has equation y = k/x^2, x != 0, where k is a positive constant.\nThe line l has equation y = c - x, where c is a positive constant.",
     "parts": [
      {
       "label": "a",
       "q": "Show that l meets C at exactly one point with x < 0",
       "scheme": [
        [
         "M1",
         "the x-coordinates satisfy x^2 (c - x) = k. Let h(x) = cx^2 - x^3"
        ],
        [
         "A1",
         "for x < 0, h'(x) = 2cx - 3x^2 < 0, so h is decreasing, falling from very large values to 0 at x = 0"
        ],
        [
         "A1",
         "so h(x) takes the positive value k exactly once for x < 0"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find, in terms of k, the set of values of c for which l meets C at three distinct points.",
       "scheme": [
        [
         "M1",
         "for x > 0, h'(x) = x(2c - 3x) = 0 at x = 2c/3"
        ],
        [
         "A1",
         "the greatest value of h for x > 0 is 4c^3/27"
        ],
        [
         "M1",
         "two more points are needed, so 4c^3/27 > k"
        ],
        [
         "A1",
         "c > (27k/4)^(1/3) oe"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given that l is a tangent to C, find, in terms of c only, the coordinates of the point where l touches C and of the point where l meets C again.",
       "scheme": [
        [
         "B1",
         "it touches at (2c/3, c/3)"
        ],
        [
         "M1",
         "x^3 - cx^2 + k = (x - 2c/3)^2 (x - r), and comparing the x^2 terms gives -c = -4c/3 - r, so r = -c/3"
        ],
        [
         "A1",
         "(-c/3, 4c/3)"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The tangent to C at the point P, where x = p and p > 0, meets the x-axis at A and the y-axis at B. Show that P divides AB in the same ratio for every value of p, and state the ratio AP : PB.",
       "scheme": [
        [
         "M1",
         "y - k/p^2 = -(2k/p^3)(x - p)"
        ],
        [
         "A1",
         "A is (3p/2, 0) and B is (0, 3k/p^2)"
        ],
        [
         "A1",
         "the x-coordinates 3p/2, p, 0 are in steps of p/2 and p, so AP : PB = 1 : 2 whatever the value of p"
        ]
       ]
      }
     ],
     "source": "2026 P1 Q12",
     "why": "Two letters throughout, and the number of intersections has to be argued from a graph you invent yourself.",
     "trap": "Exactly one point needs an argument that there is one and that there is no second."
    }
   ]
  },
  {
   "key": "trigonometry",
   "name": "Trigonometry",
   "onMock": true,
   "questions": [
    {
     "id": "st-2e8891caa0",
     "topics": [
      "1.5.0",
      "1.2.5",
      "1.2.1"
     ],
     "title": "Three touching circles",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThree circles with centres A, B and C have radii a, b and c. Each circle touches the other two externally, so that AB = a + b, BC = b + c and CA = c + a.",
     "parts": [
      {
       "label": "a",
       "q": "Show that cos A = 1 - (2bc)/((a + b)(a + c))",
       "scheme": [
        [
         "M1",
         "cos A = ((a + b)^2 + (a + c)^2 - (b + c)^2)/(2(a + b)(a + c))"
        ],
        [
         "A1",
         "the top is 2a^2 + 2ab + 2ac - 2bc = 2(a + b)(a + c) - 4bc"
        ],
        [
         "A1*",
         "cos A = 1 - (2bc)/((a + b)(a + c)), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence show that angle A is a right angle if and only if a(a + b + c) = bc",
       "scheme": [
        [
         "M1",
         "cos A = 0 exactly when (a + b)(a + c) = 2bc"
        ],
        [
         "A1*",
         "a^2 + ab + ac + bc = 2bc, so a(a + b + c) = bc, and each step can be reversed, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given that a = 1, b = 2 and c = 3, find the exact area of the region enclosed between the three circles. Give your answer in the form p + q pi + r arctan(4/3), where p, q and r are rational.",
       "scheme": [
        [
         "B1",
         "1 x 6 = 2 x 3, so angle A = pi/2 and the triangle has sides 3, 4, 5 and area 6"
        ],
        [
         "B1",
         "angle B = arctan(4/3) and angle C = pi/2 - arctan(4/3)"
        ],
        [
         "M1",
         "area = 6 - (1/2)(1^2)(pi/2) - (1/2)(2^2) arctan(4/3) - (1/2)(3^2)(pi/2 - arctan(4/3))"
        ],
        [
         "A1",
         "6 - (5/2) pi + (5/2) arctan(4/3)"
        ]
       ]
      },
      {
       "label": "d",
       "q": "In a different arrangement, b = c = 1 and angle A = 2pi/3\nFind the exact value of a.",
       "scheme": [
        [
         "M1",
         "-1/2 = 1 - 2/(a + 1)^2"
        ],
        [
         "A1",
         "(a + 1)^2 = 4/3, so a = 2/sqrt(3) - 1 oe"
        ]
       ]
      }
     ],
     "source": "2020 Nov P1 Q11",
     "why": "The cosine rule is done entirely in letters, and the region is a triangle with three different sectors removed.",
     "trap": "The three sectors have different radii and different angles, all in radians."
    },
    {
     "id": "st-66ffd3c89b",
     "topics": [
      "1.5.1",
      "1.4.6",
      "1.2.2"
     ],
     "title": "Two constants from two approximations",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\na and b are positive constants.\nWhen theta is small and measured in radians, and theta != 0,\n(1 + a theta sin 2theta - cos b theta)/(theta tan theta) is approximately 12\n(sin a theta)/(tan b theta) is approximately 1/2",
     "parts": [
      {
       "label": "a",
       "q": "Find the value of a and the value of b.",
       "scheme": [
        [
         "M1",
         "sin 2theta is about 2theta, tan theta is about theta and cos b theta is about 1 - (1/2)b^2 theta^2"
        ],
        [
         "A1",
         "2a + (1/2)b^2 = 12"
        ],
        [
         "B1",
         "a/b = 1/2, so b = 2a"
        ],
        [
         "M1",
         "2a + 2a^2 = 12, so (a + 3)(a - 2) = 0"
        ],
        [
         "A1",
         "a = 2 and b = 4, rejecting a = -3"
        ]
       ]
      },
      {
       "label": "b",
       "q": "f(theta) = sqrt(1 + 2theta sin 2theta - cos 4theta), theta > 0\nShow that f(theta) is approximately 2 sqrt(3) theta when theta is small, and find, to 2 significant figures, the percentage error in using this approximation when theta = 0.1",
       "scheme": [
        [
         "M1",
         "1 + 4theta^2 - (1 - 8theta^2) = 12theta^2"
        ],
        [
         "A1",
         "f(theta) is about sqrt(12theta^2) = 2 sqrt(3) theta, since theta > 0"
        ],
        [
         "M1",
         "(0.34641 - 0.34449)/0.34449 x 100, with the calculator in radians"
        ],
        [
         "A1",
         "0.56%"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the limit, as theta -> 0, of (sqrt(4 + (f(theta))^2) - 2)/theta^2",
       "scheme": [
        [
         "M1",
         "sqrt(4 + 12theta^2) = 2(1 + 3theta^2)^(1/2), which is 2(1 + (3/2)theta^2 + ...)"
        ],
        [
         "A1",
         "(2 + 3theta^2 - 2)/theta^2 -> 3"
        ]
       ]
      }
     ],
     "source": "2025 P2 Q6",
     "why": "The small-angle results give simultaneous equations, and the last part needs a binomial expansion on top.",
     "trap": "cos b theta is about 1 - (b theta)^2/2: square the b as well."
    },
    {
     "id": "st-fc290821f1",
     "topics": [
      "1.5.6",
      "1.5.5",
      "1.4.3"
     ],
     "title": "Add up every solution",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = sin x + sin 2x + sin 3x",
     "parts": [
      {
       "label": "a",
       "q": "By writing sin x as sin(2x - x) and sin 3x as sin(2x + x), show that f(x) = sin 2x (1 + 2 cos x)",
       "scheme": [
        [
         "M1",
         "sin(2x - x) + sin(2x + x) = 2 sin 2x cos x"
        ],
        [
         "A1*",
         "f(x) = 2 sin 2x cos x + sin 2x = sin 2x (1 + 2 cos x), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the sum of all the solutions of f(x) = 0 in the interval 0 <= x < 40pi",
       "scheme": [
        [
         "M1",
         "sin 2x = 0 or cos x = -1/2"
        ],
        [
         "A1",
         "for 0 <= x < 2pi: x = 0, pi/2, pi, 3pi/2 and x = 2pi/3, 4pi/3"
        ],
        [
         "M1",
         "these solutions have sum 5pi. In each later interval of length 2pi every solution is 2pi larger, so the sum is 12pi larger"
        ],
        [
         "M1",
         "there are 20 such intervals: an arithmetic series with first term 5pi and common difference 12pi, (20/2)(10pi + 19 x 12pi)"
        ],
        [
         "A1",
         "2380pi"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Solve, for 0 <= x < 2pi, the equation sin x + sin 2x + sin 3x = 1 + cos x + cos 2x",
       "scheme": [
        [
         "M1",
         "1 + cos 2x + cos x = 2 cos^2 x + cos x = cos x (1 + 2 cos x)"
        ],
        [
         "A1",
         "(1 + 2 cos x)(2 sin x cos x - cos x) = 0"
        ],
        [
         "M1",
         "cos x (1 + 2 cos x)(2 sin x - 1) = 0"
        ],
        [
         "A1",
         "two of the three pairs: x = pi/2, 3pi/2; x = 2pi/3, 4pi/3; x = pi/6, 5pi/6"
        ],
        [
         "A1",
         "all of these solutions and no others"
        ]
       ]
      }
     ],
     "source": "2021 Nov P1 Q10",
     "why": "The factor 1 + 2 cos x has to be found on both sides, and must not be divided out.",
     "trap": "Factorise, never cancel: dividing by 1 + 2 cos x or by cos x loses solutions."
    },
    {
     "id": "st-eeb024633d",
     "topics": [
      "1.5.5",
      "1.3.1",
      "1.2.4",
      "1.2.2"
     ],
     "title": "The range of a quotient",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = (sin x + 2)/(cos x + 3), x ∈ ℝ",
     "parts": [
      {
       "label": "a",
       "q": "Given that f(x) = k, show that sin x - k cos x = 3k - 2",
       "scheme": [
        [
         "B1",
         "sin x + 2 = k cos x + 3k, so sin x - k cos x = 3k - 2"
        ]
       ]
      },
      {
       "label": "b",
       "q": "By writing sin x - k cos x in the form R sin(x - alpha), find the exact range of f.",
       "scheme": [
        [
         "M1",
         "R = sqrt(1 + k^2)"
        ],
        [
         "M1",
         "a value of x exists exactly when -R <= 3k - 2 <= R, so (3k - 2)^2 <= 1 + k^2"
        ],
        [
         "A1",
         "8k^2 - 12k + 3 <= 0"
        ],
        [
         "A1",
         "(3 - sqrt(3))/4 <= f(x) <= (3 + sqrt(3))/4"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The point P(cos x, sin x) moves round the circle with equation X^2 + Y^2 = 1, and A is the point (-3, -2). Explain what f(x) represents, and hence find the exact acute angle between the two tangents from A to the circle, in the form 2 arcsin(p).",
       "scheme": [
        [
         "B1",
         "f(x) is the gradient of the line AP"
        ],
        [
         "M1",
         "the distance from A to the centre is sqrt(13), and the radius to a point of contact is perpendicular to the tangent"
        ],
        [
         "A1",
         "half the angle has sine 1/sqrt(13), so the angle is 2 arcsin(1/sqrt(13))"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Use your answers to deduce the exact value of tan(2 arcsin(1/sqrt(13))) in two different ways.",
       "scheme": [
        [
         "M1",
         "the greatest and least gradients g_1 and g_2 are those of the tangents, so tan of the angle between them is (g_1 - g_2)/(1 + g_1 g_2)"
        ],
        [
         "A1",
         "(sqrt(3)/2)/(1 + 6/16) = (4 sqrt(3))/11"
        ],
        [
         "M1",
         "if sin beta = 1/sqrt(13) then tan beta = 1/sqrt(12), and tan 2beta = (2/sqrt(12))/(1 - 1/12)"
        ],
        [
         "A1",
         "(12/11)(1/sqrt(3)) = (4 sqrt(3))/11, the same value"
        ]
       ]
      }
     ],
     "source": "2023 P2 Q8",
     "why": "A range is found from the condition for a trig equation to have a solution, then read as a tangent problem.",
     "trap": "A range needs both ends, with <= and not <."
    },
    {
     "id": "st-e3b8e60cd1",
     "topics": [
      "1.5.3",
      "1.5.7",
      "1.5.6",
      "1.5.5",
      "1.4.2"
     ],
     "title": "A chain of cosecants",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.",
     "parts": [
      {
       "label": "a",
       "q": "Prove that cosec 2x + cot 2x = cot x, where x is not a multiple of pi/2",
       "scheme": [
        [
         "M1",
         "cosec 2x + cot 2x = (1 + cos 2x)/sin 2x"
        ],
        [
         "M1",
         "= (2 cos^2 x)/(2 sin x cos x)"
        ],
        [
         "A1*",
         "= cos x/sin x = cot x, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence solve, for 0 < x < pi, the equation cosec 4x + cot 4x = tan x",
       "scheme": [
        [
         "M1",
         "part (a) with 2x in place of x gives cot 2x = tan x"
        ],
        [
         "M1",
         "(1 - tan^2 x)/(2 tan x) = tan x"
        ],
        [
         "A1",
         "tan^2 x = 1/3"
        ],
        [
         "A1",
         "x = pi/6 and x = 5pi/6"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Show that sum_(r=1)^n cosec(2^r x) = cot x - cot(2^n x), where x is such that every term is defined.",
       "scheme": [
        [
         "M1",
         "part (a) gives cosec 2x = cot x - cot 2x, and in the same way cosec(2^r x) = cot(2^(r-1) x) - cot(2^r x)"
        ],
        [
         "M1",
         "writes out the sum: (cot x - cot 2x) + (cot 2x - cot 4x) + ... + (cot(2^(n-1) x) - cot(2^n x))"
        ],
        [
         "A1*",
         "every term cancels except the first and the last, leaving cot x - cot(2^n x), cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Hence show that cosec(2pi/15) + cosec(4pi/15) + cosec(8pi/15) + cosec(16pi/15) = 0",
       "scheme": [
        [
         "M1",
         "x = pi/15 and n = 4 give cot(pi/15) - cot(16pi/15)"
        ],
        [
         "A1*",
         "cot has period pi, so cot(16pi/15) = cot(pi/15) and the sum is 0, cso"
        ]
       ]
      }
     ],
     "source": "2024 P2 Q8",
     "why": "The identity is used three times with a different angle each time, the last time as a difference that makes a series collapse.",
     "trap": "cot 2x = tan x needs the angle 2x kept. Writing tan x for tan 2x is the usual slip."
    },
    {
     "id": "st-6b1efe8963",
     "topics": [
      "1.5.0",
      "1.5.5",
      "1.5.7",
      "1.2.4"
     ],
     "title": "One angle twice another",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nIn triangle ABC, BC = a, CA = b and AB = c. Angle B is twice the size of angle A.",
     "parts": [
      {
       "label": "a",
       "q": "Show that b = 2a cos A",
       "scheme": [
        [
         "M1",
         "sine rule: b/sin 2A = a/sin A"
        ],
        [
         "A1*",
         "b = (a x 2 sin A cos A)/sin A = 2a cos A, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence show that b^2 = a(a + c)",
       "scheme": [
        [
         "M1",
         "cosine rule: a^2 = b^2 + c^2 - 2bc cos A, with cos A = b/(2a)"
        ],
        [
         "A1",
         "a^3 = ab^2 + ac^2 - b^2 c, so b^2 (a - c) = a(a^2 - c^2)"
        ],
        [
         "M1",
         "b^2 (a - c) = a(a - c)(a + c), so when a != c, dividing by a - c gives b^2 = a(a + c)"
        ],
        [
         "B1",
         "when a = c, angle C = angle A, so the angles are pi/4, pi/2 and pi/4"
        ],
        [
         "A1*",
         "then b^2 = a^2 + c^2 = a^2 + ac by Pythagoras, so b^2 = a(a + c) in every case, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given that a = 4 and c = 5, find the exact area of the triangle and the exact value of sin 3A",
       "scheme": [
        [
         "B1",
         "b^2 = 4 x 9, so b = 6"
        ],
        [
         "M1",
         "cos A = b/(2a) = 3/4, so sin A = sqrt(7)/4"
        ],
        [
         "A1",
         "area = (1/2) x 6 x 5 x sqrt(7)/4 = (15 sqrt(7))/4"
        ],
        [
         "M1",
         "angle C = pi - 3A, so sin 3A = sin C = (c sin A)/a"
        ],
        [
         "A1",
         "(5 sqrt(7))/16"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the set of possible values of b/a",
       "scheme": [
        [
         "M1",
         "A + 2A < pi, so 0 < A < pi/3 and b/a = 2 cos A"
        ],
        [
         "A1",
         "1 < b/a < 2"
        ]
       ]
      }
     ],
     "source": "2021 Nov P1 Q10",
     "why": "Dividing by a - c loses a case that has to be proved separately, and 3A has to be seen as part of the angle sum.",
     "trap": "Dividing by a - c is only allowed when a != c. The other case needs its own line."
    },
    {
     "id": "st-b455d94b5a",
     "topics": [
      "1.5.8",
      "1.5.5",
      "1.5.6",
      "1.2.10"
     ],
     "title": "A rope between two floats",
     "rank": "S",
     "marks": 12,
     "q": "Two floats A and B move only vertically, on lines that are 12 m apart. A straight elastic rope joins them.\nAt time t seconds the heights of A and B above the mean water level, in metres, are modelled by\nh_A = 3 sin((pi t)/6) and h_B = 4 cos((pi t)/6), t >= 0",
     "parts": [
      {
       "label": "a",
       "q": "Show that the length of the rope, L metres, is given by L^2 = 144 + 25 sin^2 ((pi t)/6 - alpha), where alpha is an acute angle to be found in radians to 3 decimal places.",
       "scheme": [
        [
         "M1",
         "L^2 = 12^2 + (h_A - h_B)^2"
        ],
        [
         "M1",
         "3 sin((pi t)/6) - 4 cos((pi t)/6) = R sin((pi t)/6 - alpha) with R = 5 and tan alpha = 4/3"
        ],
        [
         "A1",
         "alpha = 0.927"
        ],
        [
         "A1",
         "L^2 = 144 + 25 sin^2 ((pi t)/6 - 0.927)"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the greatest length of the rope and the first time at which it occurs.",
       "scheme": [
        [
         "B1",
         "L = sqrt(144 + 25) = 13"
        ],
        [
         "M1",
         "sin((pi t)/6 - alpha) = 1 or -1, so (pi t)/6 = alpha - pi/2 + n pi, and the first positive value has n = 1"
        ],
        [
         "A1",
         "(pi t)/6 = 0.927 + pi/2 gives t = 4.77 seconds"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The rope makes a creaking sound whenever it is longer than 12.5 m. Find the percentage of the time for which it creaks.",
       "scheme": [
        [
         "M1",
         "25 sin^2 ((pi t)/6 - alpha) > 12.5^2 - 144 = 12.25, so |sin((pi t)/6 - alpha)| > 0.7"
        ],
        [
         "A1",
         "arcsin 0.7 = 0.7754"
        ],
        [
         "M1",
         "in each half turn, pi, the sine is too small for an angle of 2 x 0.7754: the fraction is 1 - 2(0.7754)/pi"
        ],
        [
         "A1",
         "awrt 50.6%"
        ]
       ]
      },
      {
       "label": "d",
       "q": "State one assumption that has been made about the floats in this model.",
       "scheme": [
        [
         "B1",
         "a valid assumption, for example the floats are treated as particles so the rope joins two points, or the floats never drift sideways"
        ]
       ]
      }
     ],
     "source": "2024 P1 Q12",
     "why": "The harmonic form sits inside a square inside a square root, so both signs of the sine matter.",
     "trap": "Greatest length needs the sine to be 1 or -1, so check which comes first."
    },
    {
     "id": "st-5daba24e20",
     "topics": [
      "1.5.6",
      "1.5.4",
      "1.2.2",
      "1.2.4"
     ],
     "title": "When does it have a solution?",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe equation cos 2x + a sin x = 3a - 17, where a is a constant, is to be solved for 0 <= x < 2pi",
     "parts": [
      {
       "label": "a",
       "q": "Show that the equation can be written as (sin x - 3)(2 sin x + 6 - a) = 0",
       "scheme": [
        [
         "M1",
         "1 - 2 sin^2 x + a sin x = 3a - 17"
        ],
        [
         "A1",
         "2 sin^2 x - a sin x + 3a - 18 = 0"
        ],
        [
         "A1*",
         "(sin x - 3)(2 sin x + 6 - a) = 2 sin^2 x - a sin x + 3a - 18, so the equation takes this form, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the set of values of a for which the equation has at least one solution, and state the values of a for which it has exactly one.",
       "scheme": [
        [
         "M1",
         "sin x = 3 is impossible, so sin x = (a - 6)/2 is needed with -1 <= (a - 6)/2 <= 1"
        ],
        [
         "A1",
         "4 <= a <= 8"
        ],
        [
         "A1",
         "exactly one solution when sin x = 1 or sin x = -1: a = 8 or a = 4"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given that the equation has exactly two solutions and that their sum is 3pi, find the set of possible values of a.",
       "scheme": [
        [
         "M1",
         "two solutions x_1 and x_2 with sin x > 0 have sum pi, and with sin x < 0 they are pi + beta and 2pi - beta, with sum 3pi"
        ],
        [
         "M1",
         "-1 < (a - 6)/2 < 0"
        ],
        [
         "A1",
         "4 < a < 6, where a = 6 is left out because its solutions 0 and pi have sum pi"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Given instead that the equation has exactly two solutions and that one of them is 7/5 of the other, find the exact values of a.",
       "scheme": [
        [
         "M1",
         "the solutions are in the ratio 5 : 7 and have sum pi or 3pi"
        ],
        [
         "A1",
         "5pi/12 and 7pi/12, or 5pi/4 and 7pi/4 (both pairs are possible, as the second pair lies between pi and 2pi)"
        ],
        [
         "A1",
         "sin(5pi/4) = -sqrt(2)/2 gives a = 6 - sqrt(2)"
        ],
        [
         "M1",
         "sin(5pi/12) = sin(pi/4 + pi/6) = (sqrt(6) + sqrt(2))/4"
        ],
        [
         "A1",
         "a = 6 + (sqrt(6) + sqrt(2))/2"
        ]
       ]
      }
     ],
     "source": "2022 P2 Q15",
     "why": "The factorisation has a letter in it, and the last two parts work backwards from the solutions to the constant.",
     "trap": "Reject sin x = 3 with a reason, and check the end values a = 4 and a = 8."
    },
    {
     "id": "st-bee9ca2eef",
     "topics": [
      "1.5.4",
      "1.5.3",
      "1.5.7",
      "1.5.6"
     ],
     "title": "Sec plus tan",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nIn this question -pi/2 < x < pi/2 and sec x + tan x = k",
     "parts": [
      {
       "label": "a",
       "q": "Find sec x - tan x in terms of k, and hence show that sin x = (k^2 - 1)/(k^2 + 1)",
       "scheme": [
        [
         "M1",
         "(sec x + tan x)(sec x - tan x) = sec^2 x - tan^2 x = 1"
        ],
        [
         "A1",
         "sec x - tan x = 1/k"
        ],
        [
         "M1",
         "2 sec x = k + 1/k and 2 tan x = k - 1/k"
        ],
        [
         "A1*",
         "sin x = tan x/sec x = (k - 1/k)/(k + 1/k) = (k^2 - 1)/(k^2 + 1), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence solve sec x + tan x = 3, giving your answer in radians to 3 significant figures.",
       "scheme": [
        [
         "M1",
         "sin x = 8/10"
        ],
        [
         "A1",
         "x = 0.927 only, as x lies between -pi/2 and pi/2"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Prove that sec x + tan x = tan(x/2 + pi/4)",
       "scheme": [
        [
         "M1",
         "the right-hand side is (tan(x/2) + 1)/(1 - tan(x/2)) = (cos(x/2) + sin(x/2))/(cos(x/2) - sin(x/2))"
        ],
        [
         "M1",
         "multiplies top and bottom by cos(x/2) + sin(x/2)"
        ],
        [
         "A1",
         "the top is 1 + 2 sin(x/2) cos(x/2) = 1 + sin x and the bottom is cos^2 (x/2) - sin^2 (x/2) = cos x"
        ],
        [
         "A1*",
         "(1 + sin x)/cos x = sec x + tan x, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The angle y also lies between -pi/2 and pi/2, and sec y + tan y = k^2\nShow that sin y = (2 sin x)/(1 + sin^2 x)",
       "scheme": [
        [
         "M1",
         "sin y = (k^4 - 1)/(k^4 + 1), and from part (a) k^2 = (1 + sin x)/(1 - sin x)"
        ],
        [
         "A1",
         "sin y = ((1 + sin x)^2 - (1 - sin x)^2)/((1 + sin x)^2 + (1 - sin x)^2)"
        ],
        [
         "A1*",
         "= (4 sin x)/(2 + 2 sin^2 x) = (2 sin x)/(1 + sin^2 x), cso"
        ]
       ]
      }
     ],
     "source": "2018 P2 Q12",
     "why": "The result of part (a) has to be reused with k replaced by k^2 and then turned back into x.",
     "trap": "In a proof work from one side only, and keep every line of a printed answer."
    }
   ]
  },
  {
   "key": "sequences",
   "name": "Sequences and series",
   "onMock": true,
   "questions": [
    {
     "id": "st-072179698a",
     "topics": [
      "1.4.1",
      "1.4.4",
      "1.6.4",
      "1.2.5"
     ],
     "title": "A hidden geometric sequence",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nA sequence is defined by\nu_1 = 1 and u_(n+1) = (3u_n + 4)/(u_n + 3)",
     "parts": [
      {
       "label": "a",
       "q": "Find the two values of the constant L for which u_n = L would give a constant sequence.",
       "scheme": [
        [
         "M1",
         "L(L + 3) = 3L + 4, so L^2 = 4"
        ],
        [
         "A1",
         "L = 2 and L = -2"
        ]
       ]
      },
      {
       "label": "b",
       "q": "v_n = (u_n - 2)/(u_n + 2)\nShow that v_1, v_2, v_3, ... is a geometric sequence, stating its first term and common ratio.",
       "scheme": [
        [
         "M1",
         "u_(n+1) - 2 = (3u_n + 4 - 2u_n - 6)/(u_n + 3) = (u_n - 2)/(u_n + 3)"
        ],
        [
         "A1",
         "u_(n+1) + 2 = (5u_n + 10)/(u_n + 3)"
        ],
        [
         "A1",
         "v_(n+1) = (u_n - 2)/(5(u_n + 2)) = (1/5)v_n"
        ],
        [
         "B1",
         "first term (1 - 2)/(1 + 2) = -1/3 and common ratio 1/5"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence show that u_n = 2(3 x 5^(n-1) - 1)/(3 x 5^(n-1) + 1)",
       "scheme": [
        [
         "M1",
         "u_n - 2 = v_n (u_n + 2), so u_n = 2(1 + v_n)/(1 - v_n)"
        ],
        [
         "A1*",
         "v_n = -1/(3 x 5^(n-1)), and multiplying top and bottom by 3 x 5^(n-1) gives the result, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the least value of n for which u_n differs from 2 by less than 10^(-6)",
       "scheme": [
        [
         "M1",
         "2 - u_n = 4/(3 x 5^(n-1) + 1) < 10^(-6)"
        ],
        [
         "M1",
         "5^(n-1) > (4 x 10^6 - 1)/3, so n - 1 > ln(1333333)/ln 5 = 8.76..."
        ],
        [
         "A1",
         "n = 10"
        ]
       ]
      }
     ],
     "source": "2018 P2 Q14",
     "why": "The recurrence is neither arithmetic nor geometric until it is rewritten around its two fixed values.",
     "trap": "n - 1 goes in the power, not n, and the final n is a whole number."
    },
    {
     "id": "st-75d6ffbc5f",
     "topics": [
      "1.4.4",
      "1.4.2",
      "1.4.6",
      "1.4.3"
     ],
     "title": "Arithmetic times geometric",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nS_n = 1 + 2x + 3x^2 + ... + n x^(n-1), where 0 < x < 1",
     "parts": [
      {
       "label": "a",
       "q": "By considering S_n - x S_n, show that S_n = (1 - x^n)/((1 - x)^2) - (n x^n)/(1 - x)",
       "scheme": [
        [
         "M1",
         "x S_n = x + 2x^2 + ... + (n - 1)x^(n-1) + n x^n"
        ],
        [
         "A1",
         "S_n - x S_n = 1 + x + x^2 + ... + x^(n-1) - n x^n"
        ],
        [
         "M1",
         "(1 - x)S_n = (1 - x^n)/(1 - x) - n x^n"
        ],
        [
         "A1*",
         "dividing by 1 - x gives the result, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Given that n x^n -> 0 as n -> ∞, find the sum to infinity of the series 1 + 2x + 3x^2 + ..., and explain how the binomial expansion confirms your answer.",
       "scheme": [
        [
         "B1",
         "1/((1 - x)^2)"
        ],
        [
         "B1",
         "(1 - x)^(-2) = 1 + (-2)(-x) + ((-2)(-3)/(2!))(-x)^2 + ... = 1 + 2x + 3x^2 + ..., valid for |x| < 1"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence find the exact value of the sum to infinity 1/3 + 3/9 + 5/27 + 7/81 + ...",
       "scheme": [
        [
         "M1",
         "the terms are (2r - 1)/3^r, so the sum is twice the sum of r/3^r, less the sum of 1/3^r"
        ],
        [
         "M1",
         "the sum of r/3^r is (1/3) x 1/((1 - 1/3)^2) = 3/4"
        ],
        [
         "A1",
         "2 x 3/4 - 1/2 = 1"
        ]
       ]
      },
      {
       "label": "d",
       "q": "An arithmetic sequence has first term a and common difference d. Each term is multiplied by the corresponding term of the geometric sequence 1, x, x^2, x^3, ... with 0 < x < 1\nShow that the sum to infinity of the products is a/(1 - x) + (dx)/((1 - x)^2)",
       "scheme": [
        [
         "M1",
         "the products are (a + (r - 1)d)x^(r-1), giving a(1 + x + x^2 + ...) + d(x + 2x^2 + 3x^3 + ...)"
        ],
        [
         "M1",
         "the second bracket is x(1 + 2x + 3x^2 + ...)"
        ],
        [
         "A1*",
         "a/(1 - x) + (dx)/((1 - x)^2), cso"
        ]
       ]
      }
     ],
     "source": "2022 P2 Q15",
     "why": "The proof of the geometric sum has to be adapted to a series that is not geometric.",
     "trap": "State |x| < 1 when using a sum to infinity or a binomial expansion."
    },
    {
     "id": "st-a73d95f21e",
     "topics": [
      "1.4.3",
      "1.4.2",
      "1.2.4",
      "1.2.5"
     ],
     "title": "Two sums that are equal",
     "rank": "S",
     "marks": 15,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nAn arithmetic sequence has first term a and common difference d, where a > 0 and d < 0\nThe sum of the first n terms is S_n\nFor two different positive integers p and q, S_p = S_q",
     "parts": [
      {
       "label": "a",
       "q": "Show that 2a + (p + q - 1)d = 0",
       "scheme": [
        [
         "M1",
         "(p/2)(2a + (p - 1)d) = (q/2)(2a + (q - 1)d)"
        ],
        [
         "M1",
         "2a(p - q) + d(p^2 - q^2 - (p - q)) = 0, so (p - q)(2a + (p + q - 1)d) = 0"
        ],
        [
         "A1*",
         "p != q, so dividing by p - q gives 2a + (p + q - 1)d = 0, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Deduce the value of the sum of the first p + q terms.",
       "scheme": [
        [
         "M1",
         "S_(p+q) = ((p + q)/2)(2a + (p + q - 1)d)"
        ],
        [
         "A1",
         "the bracket is 0 by part (a), so the sum is 0"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Prove that if p + q is odd then exactly one term of the sequence is zero, and that if p + q is even then no term is zero.",
       "scheme": [
        [
         "M1",
         "part (a) gives a = -(1/2)(p + q - 1)d, so the nth term is (n - 1)d - (1/2)(p + q - 1)d"
        ],
        [
         "A1",
         "= (d/2)(2n - p - q - 1), and d is not zero, so a term is zero only when 2n = p + q + 1"
        ],
        [
         "A1",
         "if p + q is odd this gives one positive integer n, and if p + q is even then p + q + 1 is odd so there is no such n"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Given that S_9 = S_16 and that the first term is 72, find the common difference, and the greatest possible value of S_n",
       "scheme": [
        [
         "M1",
         "144 + 24d = 0"
        ],
        [
         "A1",
         "d = -6"
        ],
        [
         "M1",
         "the sum grows while the terms are positive: 72 - 6(n - 1) >= 0, so n <= 13"
        ],
        [
         "A1",
         "S_13 = (13/2)(144 - 72) = 468 (the 13th term is 0, so S_12 = 468 as well)"
        ]
       ]
      },
      {
       "label": "e",
       "q": "The rth term of this sequence is u_r. Find sum_(r=1)^40 |u_r|",
       "scheme": [
        [
         "M1",
         "S_40 = 20(144 - 39 x 6) = -1800"
        ],
        [
         "M1",
         "the terms after the 13th are negative with total -1800 - 468 = -2268, so their sizes total 2268"
        ],
        [
         "A1",
         "468 + 2268 = 2736"
        ]
       ]
      }
     ],
     "source": "2026 P2 Q3",
     "why": "No term is given at first, only that two sums are equal, and odd or even decides whether a term can be zero. The modulus at the end splits the series at the greatest sum.",
     "trap": "d is negative. Check the sign of the terms on each side of the greatest sum."
    },
    {
     "id": "st-64838a9666",
     "topics": [
      "1.4.4",
      "1.4.3",
      "1.6.4",
      "1.1.0"
     ],
     "title": "A geometric sequence inside an arithmetic one",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nAn arithmetic sequence has first term a and common difference d, where a > 0 and d != 0\nIts 2nd, 5th and 14th terms, in that order, are the first three terms of a geometric sequence.",
     "parts": [
      {
       "label": "a",
       "q": "Show that d = 2a, and find the common ratio of the geometric sequence.",
       "scheme": [
        [
         "M1",
         "(a + 4d)^2 = (a + d)(a + 13d)"
        ],
        [
         "A1",
         "8ad + 16d^2 = 14ad + 13d^2, so 3d^2 = 6ad"
        ],
        [
         "A1*",
         "d != 0, so d = 2a, cso"
        ],
        [
         "B1",
         "common ratio 9a/(3a) = 3"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Prove that every term of the geometric sequence is a term of the arithmetic sequence.",
       "scheme": [
        [
         "M1",
         "the nth term of the arithmetic sequence is a + 2a(n - 1) = (2n - 1)a, which gives every positive odd multiple of a"
        ],
        [
         "A1",
         "the kth term of the geometric sequence is 3a x 3^(k-1) = 3^k a"
        ],
        [
         "A1",
         "3^k is a product of odd numbers, so it is odd, and 3^k = 2n - 1 with n = (3^k + 1)/2, a positive integer"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The kth term of the geometric sequence is the term in position N of the arithmetic sequence.\nShow that the sum of the first N terms of the arithmetic sequence is (a/4)(3^k + 1)^2",
       "scheme": [
        [
         "M1",
         "S_N = (N/2)(2a + (N - 1)2a) = aN^2"
        ],
        [
         "A1*",
         "N = (3^k + 1)/2 gives (a/4)(3^k + 1)^2, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Given that a = 1, find the smallest value of k for which this sum is greater than one million.",
       "scheme": [
        [
         "M1",
         "(3^k + 1)^2 > 4 x 10^6, so 3^k > 1999"
        ],
        [
         "A1",
         "k > ln 1999/ln 3 = 6.92, so k = 7"
        ]
       ]
      }
     ],
     "source": "2023 P1 Q9",
     "why": "The link between the two sequences has to be proved for every term, not just the three that are given.",
     "trap": "Every term means a proof for a general k. Checking a few terms scores nothing."
    },
    {
     "id": "st-ece1bf1961",
     "topics": [
      "1.4.6",
      "1.4.4",
      "1.4.0",
      "1.1.0"
     ],
     "title": "How good is the approximation?",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = (1 - 4x)^(-1/2), |x| < 1/4",
     "parts": [
      {
       "label": "a",
       "q": "Find the first four terms, in ascending powers of x, of the binomial expansion of f(x).",
       "scheme": [
        [
         "M1",
         "1 + (-1/2)(-4x) + ((-1/2)(-3/2)/(2!))(-4x)^2 + ((-1/2)(-3/2)(-5/2)/(3!))(-4x)^3"
        ],
        [
         "A1",
         "1 + 2x + 6x^2"
        ],
        [
         "A1",
         "+ 20x^3"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that the coefficient of x^r in the expansion is ((2r)!)/((r!)^2)",
       "scheme": [
        [
         "M1",
         "the coefficient is (-1/2)(-3/2)(-5/2)...(-(2r - 1)/2) x ((-4)^r)/(r!)"
        ],
        [
         "A1",
         "the r minus signs cancel and 4^r/2^r = 2^r, leaving 2^r (1 × 3 × 5 × ... × (2r - 1))/(r!)"
        ],
        [
         "M1",
         "multiplies top and bottom by r!, and uses 2^r x r! = 2 × 4 × 6 × ... × 2r"
        ],
        [
         "A1*",
         "(1 × 2 × 3 × ... × 2r)/((r!)^2) = ((2r)!)/((r!)^2), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Use your expansion in part (a) with x = 1/50 to show that sqrt(23) is approximately 4.795776",
       "scheme": [
        [
         "M1",
         "f(1/50) = (23/25)^(-1/2) = 5/sqrt(23), and the expansion gives 1 + 0.04 + 0.0024 + 0.00016 = 1.04256"
        ],
        [
         "A1*",
         "sqrt(23) = 23/sqrt(23) = (23/5) x 1.04256 = 4.795776, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "You may assume that ((2r)!)/((r!)^2) < 4^r for r >= 1\nBy comparing the terms that were left out with a geometric series, prove that sqrt(23) = 4.796 correct to 3 decimal places.",
       "scheme": [
        [
         "M1",
         "the terms left out are positive, and the term in x^r is less than (4x)^r = 0.08^r"
        ],
        [
         "M1",
         "their total is less than 0.08^4 + 0.08^5 + ... = 0.08^4/(1 - 0.08) = 0.0000445..."
        ],
        [
         "A1",
         "so 4.795776 < sqrt(23) < 4.795776 + (23/5) x 0.0000446 < 4.79599"
        ],
        [
         "A1",
         "both ends round to 4.796, so sqrt(23) = 4.796 to 3 decimal places"
        ]
       ]
      }
     ],
     "source": "2023 P2 Q13",
     "why": "It asks for a general term and then a proof of accuracy, where a normal question stops at the estimate.",
     "trap": "Put brackets round -4x before squaring and cubing it."
    },
    {
     "id": "st-93d0d6475c",
     "topics": [
      "1.4.0",
      "1.2.4",
      "1.1.0"
     ],
     "title": "The largest coefficient",
     "rank": "S",
     "marks": 12,
     "q": "The binomial expansion of (3 + 2x)^n, where n is a positive integer, is\na_0 + a_1 x + a_2 x^2 + ... + a_n x^n",
     "parts": [
      {
       "label": "a",
       "q": "Show that (a_(r+1))/(a_r) = 2(n - r)/(3(r + 1)) for r = 0, 1, 2, ..., n - 1",
       "scheme": [
        [
         "M1",
         "a_r = ((n!)/(r!(n - r)!)) 3^(n-r) 2^r"
        ],
        [
         "M1",
         "(a_(r+1))/(a_r) = (r!(n - r)!)/((r + 1)!(n - r - 1)!) x (2/3)"
        ],
        [
         "A1*",
         "= (n - r)/(r + 1) x (2/3) = 2(n - r)/(3(r + 1)), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Given that n = 15, find the value of r for which a_r is greatest.",
       "scheme": [
        [
         "M1",
         "a_(r+1) > a_r when 2(15 - r) > 3(r + 1)"
        ],
        [
         "A1",
         "5r < 27, so the coefficients increase up to a_6, from r = 5, and decrease after that"
        ],
        [
         "A1",
         "r = 6"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the condition on n for the two greatest coefficients in the expansion of (3 + 2x)^n to be equal.",
       "scheme": [
        [
         "M1",
         "a_(r+1) = a_r when 2(n - r) = 3(r + 1), so 2n = 5r + 3"
        ],
        [
         "A1",
         "5r + 3 must be even, so r is odd: r = 2s + 1 gives n = 5s + 4"
        ],
        [
         "A1",
         "n is 4 more than a multiple of 5, that is n = 4, 9, 14, ... (s = 0, 1, 2, ...)"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Given that n = 15, use two suitable values of x to find the exact value of a_1 + a_3 + a_5 + ... + a_15, giving your answer in the form (p^q - 1)/2",
       "scheme": [
        [
         "M1",
         "x = 1 gives a_0 + a_1 + a_2 + ... = 5^15, and x = -1 gives a_0 - a_1 + a_2 - ... = 1^15 = 1"
        ],
        [
         "M1",
         "subtracts, so the even terms cancel: 2(a_1 + a_3 + ... + a_15) = 5^15 - 1"
        ],
        [
         "A1",
         "(5^15 - 1)/2"
        ]
       ]
      }
     ],
     "source": "2018 P1 Q11",
     "why": "No coefficient is ever calculated. The ratio of neighbours does all the work.",
     "trap": "Turn the inequality into a whole number r with a reason, and check the neighbours."
    },
    {
     "id": "st-0928d616c8",
     "topics": [
      "1.4.5",
      "1.4.4",
      "1.6.4",
      "1.2.10"
     ],
     "title": "A loan with growing repayments",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nA loan of £200 000 is repaid monthly. At the end of each month 0.5% interest is added to the amount owed, and then a repayment is made.\nThe first repayment is £P, and each repayment after that is 0.2% more than the one before.\nThe amount owed immediately after the nth repayment is £B_n",
     "parts": [
      {
       "label": "a",
       "q": "Show that B_3 = 200000(1.005)^3 - P(1.005^2 + 1.005 x 1.002 + 1.002^2)",
       "scheme": [
        [
         "M1",
         "B_1 = 200000(1.005) - P and B_2 = 1.005B_1 - 1.002P"
        ],
        [
         "A1*",
         "B_3 = 1.005B_2 - 1.002^2 P, which gives the result"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that B_n = 200000(1.005)^n - (1000P/3)(1.005^n - 1.002^n)",
       "scheme": [
        [
         "M1",
         "the bracket for n repayments is 1.005^(n-1) + 1.005^(n-2) x 1.002 + ... + 1.002^(n-1)"
        ],
        [
         "A1",
         "a geometric series of n terms with first term 1.005^(n-1) and common ratio 1.002/1.005"
        ],
        [
         "M1",
         "the sum is (1.005^(n-1) (1 - (1.002/1.005)^n))/(1 - 1.002/1.005) = (1.005^n - 1.002^n)/(1.005 - 1.002)"
        ],
        [
         "A1*",
         "1/0.003 = 1000/3, giving the result, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given that P = 1000, find the number of repayments needed to clear the loan.",
       "scheme": [
        [
         "M1",
         "B_n <= 0: 200000(1.005)^n <= (1000000/3)(1.005^n - 1.002^n)"
        ],
        [
         "M1",
         "collects terms: (1.005/1.002)^n >= 2.5"
        ],
        [
         "A1",
         "n >= (ln 2.5)/(ln(1.005/1.002)) = 306.5..., so 307 repayments"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the set of values of P for which, according to the model, the loan is never paid off.",
       "scheme": [
        [
         "M1",
         "B_n = 1.005^n (200000 - 1000P/3) + (1000P/3)(1.002)^n, which stays positive for every n if the first bracket is not negative"
        ],
        [
         "A1",
         "1000P/3 <= 200000, so 0 < P <= 600 (if P > 600 the first term is negative and grows faster in size, so the loan is paid off)"
        ]
       ]
      }
     ],
     "source": "2019 P1 Q11",
     "why": "The repayments change every month, so the usual geometric series has a ratio made of two growth rates.",
     "trap": "Round up to a whole number of repayments, and say what the condition on P means."
    },
    {
     "id": "st-eb806b40b7",
     "topics": [
      "1.4.2",
      "1.4.1",
      "1.4.3",
      "1.4.4",
      "1.5.2"
     ],
     "title": "A sum with a rhythm",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nu_r = r^2 cos((r pi)/2), where r is a positive integer.",
     "parts": [
      {
       "label": "a",
       "q": "Write down the values of u_1, u_2, u_3 and u_4, and explain why cos((r pi)/2) is a periodic sequence of order 4",
       "scheme": [
        [
         "B1",
         "0, -4, 0, 16"
        ],
        [
         "B1",
         "cos(((r + 4)pi)/2) = cos((r pi)/2 + 2pi) = cos((r pi)/2), and the values 0, -1, 0, 1 do not repeat sooner"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that sum_(r=1)^(4n) u_r = 4n(2n + 1)",
       "scheme": [
        [
         "M1",
         "groups the terms in fours: the kth group has sum (4k)^2 - (4k - 2)^2"
        ],
        [
         "A1",
         "= 2(8k - 2) = 16k - 4"
        ],
        [
         "M1",
         "the sum from k = 1 to n is an arithmetic series: (n/2)(12 + 16n - 4)"
        ],
        [
         "A1*",
         "= n(8n + 4) = 4n(2n + 1), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the exact value of sum_(r=1)^102 u_r",
       "scheme": [
        [
         "M1",
         "102 = 4 x 25 + 2: the first 100 terms have sum 100 x 51 = 5100"
        ],
        [
         "A1",
         "u_101 = 0 and u_102 = -102^2 = -10404, so the sum is -5304"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find, in terms of n, the sum sum_(r=1)^(4n) 2^r cos((r pi)/2)",
       "scheme": [
        [
         "M1",
         "only even values of r count: -2^2 + 2^4 - 2^6 + ... + 2^(4n)"
        ],
        [
         "A1",
         "a geometric series with first term -4, common ratio -4 and 2n terms"
        ],
        [
         "M1",
         "-4(1 - (-4)^(2n))/(1 + 4)"
        ],
        [
         "A1",
         "(4/5)(16^n - 1)"
        ]
       ]
      }
     ],
     "source": "2021 Nov P2 Q9",
     "why": "Neither sum is a standard series until the terms are grouped by the period.",
     "trap": "Only even terms count, so the common ratio is -4 and there are 2n terms, not 4n."
    }
   ]
  },
  {
   "key": "coordinate",
   "name": "Coordinate geometry",
   "onMock": true,
   "questions": [
    {
     "id": "st-063712f3a4",
     "topics": [
      "1.3.1",
      "1.3.0",
      "1.5.0"
     ],
     "title": "A belt round two wheels",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe circle C_1 has centre O and radius 3\nThe circle C_2 has centre (13, 0) and radius 8\nThe line l has positive gradient, touches both circles, and has both circles on the same side of it.",
     "parts": [
      {
       "label": "a",
       "q": "Show that the distance between the two points at which l touches the circles is 12",
       "scheme": [
        [
         "M1",
         "the radii to the points of contact are both perpendicular to l, so they are parallel. Drawing a line through O parallel to l makes a right-angled triangle with hypotenuse 13 and one side 8 - 3 = 5"
        ],
        [
         "A1*",
         "sqrt(13^2 - 5^2) = 12"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find an equation for l, giving your answer in the form ay = bx + c, where a, b and c are integers.",
       "scheme": [
        [
         "M1",
         "the angle between l and the x-axis has tangent 5/12, so y = (5/12)x + k"
        ],
        [
         "M1",
         "the distance from O to l is 3: the perpendicular from O has equation y = -(12/5)x and meets l where x = -(60/169)k, y = (144/169)k"
        ],
        [
         "A1",
         "this distance is (12/13)k = 3, so k = 13/4"
        ],
        [
         "A1",
         "12y = 5x + 39"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the coordinates of the point where l meets the other line that touches both circles in the same way.",
       "scheme": [
        [
         "M1",
         "by symmetry in the x-axis the two lines meet on the x-axis, so y = 0"
        ],
        [
         "A1",
         "(-39/5, 0)"
        ]
       ]
      },
      {
       "label": "d",
       "q": "A belt passes tightly round the outside of both circles. Show that its length is 24 + 11pi + 10 arcsin(5/13)",
       "scheme": [
        [
         "B1",
         "the two straight pieces have total length 24"
        ],
        [
         "M1",
         "the belt touches C_2 over an angle pi + 2phi and C_1 over an angle pi - 2phi, where sin phi = 5/13"
        ],
        [
         "M1",
         "arcs 8(pi + 2phi) + 3(pi - 2phi)"
        ],
        [
         "A1*",
         "= 11pi + 10phi, so the length is 24 + 11pi + 10 arcsin(5/13), cso"
        ]
       ]
      }
     ],
     "source": "2024 P2 Q14",
     "why": "No points of contact are given, and the two arcs are different fractions of a circle.",
     "trap": "Draw it. The radii to the points of contact are perpendicular to the line."
    },
    {
     "id": "st-c50fcf91dc",
     "topics": [
      "1.3.1",
      "1.2.2",
      "1.1.0"
     ],
     "title": "A constant ratio of distances",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nA is the point (-3, 0) and B is the point (3, 0).\nThe point P(x, y) moves so that PA = k PB, where k is a constant and k > 1",
     "parts": [
      {
       "label": "a",
       "q": "Given that k = 2, show that P moves on a circle, and find its centre and radius.",
       "scheme": [
        [
         "M1",
         "(x + 3)^2 + y^2 = 4((x - 3)^2 + y^2)"
        ],
        [
         "A1",
         "3x^2 - 30x + 3y^2 + 27 = 0, so x^2 - 10x + y^2 + 9 = 0"
        ],
        [
         "A1",
         "(x - 5)^2 + y^2 = 16: centre (5, 0), radius 4"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that, for any k > 1, P moves on a circle with centre (3(k^2 + 1)/(k^2 - 1), 0) and radius 6k/(k^2 - 1)",
       "scheme": [
        [
         "M1",
         "(k^2 - 1)x^2 - 6(k^2 + 1)x + (k^2 - 1)y^2 + 9(k^2 - 1) = 0"
        ],
        [
         "A1",
         "x^2 - 6((k^2 + 1)/(k^2 - 1))x + y^2 + 9 = 0"
        ],
        [
         "M1",
         "completes the square: radius^2 = 9(k^2 + 1)^2/((k^2 - 1)^2) - 9"
        ],
        [
         "A1*",
         "9((k^2 + 1)^2 - (k^2 - 1)^2)/((k^2 - 1)^2) = 36k^2/((k^2 - 1)^2), so the radius is 6k/(k^2 - 1), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "D is the circle with diameter AB. The circle in part (b) meets D at the point Q.\nProve that, for every value of k, the tangents to the two circles at Q are perpendicular.",
       "scheme": [
        [
         "M1",
         "D has centre O and radius 3. If the other circle has centre M and radius r, then OM^2 = 9(k^2 + 1)^2/((k^2 - 1)^2)"
        ],
        [
         "A1",
         "from part (b), OM^2 = r^2 + 9 = MQ^2 + OQ^2"
        ],
        [
         "M1",
         "by the converse of Pythagoras, angle OQM is a right angle"
        ],
        [
         "A1",
         "each tangent at Q is perpendicular to the radius there, and the radii OQ and MQ are perpendicular, so the tangents are perpendicular"
        ]
       ]
      }
     ],
     "source": "2023 P1 Q10",
     "why": "A locus done with a letter, then a proof that never needs the coordinates of Q.",
     "trap": "The radius is a square root, and the general centre has to stay in terms of k."
    },
    {
     "id": "st-104187ad5f",
     "topics": [
      "1.3.0",
      "1.7.2",
      "1.3.1",
      "1.2.2"
     ],
     "title": "A line through a fixed point",
     "rank": "S",
     "marks": 15,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe straight line l passes through the point P(4, 3) and has gradient -m, where m > 0\nl meets the positive x-axis at A and the positive y-axis at B, and O is the origin.",
     "parts": [
      {
       "label": "a",
       "q": "Show that the area of triangle OAB is ((4m + 3)^2)/(2m)",
       "scheme": [
        [
         "M1",
         "y - 3 = -m(x - 4), with y = 0 and with x = 0"
        ],
        [
         "A1",
         "OA = (4m + 3)/m and OB = 4m + 3"
        ],
        [
         "A1*",
         "area = (1/2) x ((4m + 3)/m) x (4m + 3) = ((4m + 3)^2)/(2m), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Use calculus to find the least possible area of triangle OAB, justifying that it is a minimum.",
       "scheme": [
        [
         "M1",
         "area = 8m + 12 + (9/2)m^(-1), so the derivative is 8 - (9/2)m^(-2)"
        ],
        [
         "A1",
         "m^2 = 9/16, so m = 3/4 as m > 0"
        ],
        [
         "A1",
         "least area 6 + 12 + 6 = 24"
        ],
        [
         "B1",
         "the second derivative 9m^(-3) is positive when m = 3/4, so it is a minimum"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given instead that the area of triangle OAB is 27, find the two possible equations of l, giving each with integer coefficients.",
       "scheme": [
        [
         "M1",
         "(4m + 3)^2 = 54m, so 16m^2 - 30m + 9 = 0"
        ],
        [
         "A1",
         "(8m - 3)(2m - 3) = 0, so m = 3/8 or m = 3/2"
        ],
        [
         "A1",
         "3x + 8y = 36 and 3x + 2y = 18"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Suppose instead that P is the point (p, q), where p and q are positive constants.\nProve that, when the area of triangle OAB is least, the circle that passes through O, A and B has its centre at P.",
       "scheme": [
        [
         "M1",
         "y - q = -m(x - p) gives OA = p + q/m and OB = q + p m, so the area is (m x p^2)/2 + pq + (q^2)/(2m)"
        ],
        [
         "M1",
         "the derivative (p^2)/2 - (q^2)/(2m^2) is zero when m^2 = q^2/p^2"
        ],
        [
         "A1",
         "m = q/p as m > 0, and the second derivative (q^2)/(m^3) is positive, so the area is least here"
        ],
        [
         "M1",
         "then OA = 2p and OB = 2q, so the midpoint of AB is (p, q), which is P"
        ],
        [
         "A1*",
         "angle AOB is a right angle, so AB is a diameter of the circle through O, A and B and its midpoint P is the centre, cso"
        ]
       ]
      }
     ],
     "source": "2021 Nov P1 Q7",
     "why": "The gradient is the variable, and the last part repeats the whole argument with letters before a circle theorem finishes it.",
     "trap": "Keep both roots for m, and in the proof keep p and q as letters. Trying one point P proves nothing."
    },
    {
     "id": "st-0f2af2fbcf",
     "topics": [
      "1.3.2",
      "1.7.4",
      "1.8.2",
      "1.5.5"
     ],
     "title": "The path of a point on a wheel",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has parametric equations\nx = theta - sin theta, y = 1 - cos theta, 0 <= theta <= 2pi\nC is the path of a point P on the edge of a wheel of radius 1 that rolls along the x-axis. When P has parameter theta, the centre of the wheel is at (theta, 1).",
     "parts": [
      {
       "label": "a",
       "q": "Show that dy/dx = cot(theta/2)",
       "scheme": [
        [
         "M1",
         "dy/dx = sin theta/(1 - cos theta)"
        ],
        [
         "M1",
         "= (2 sin(theta/2) cos(theta/2))/(2 sin^2 (theta/2))"
        ],
        [
         "A1*",
         "= cot(theta/2), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Prove that the tangent to C at P always passes through the highest point of the wheel.",
       "scheme": [
        [
         "B1",
         "the highest point is H(theta, 2)"
        ],
        [
         "M1",
         "the gradient of PH is (2 - (1 - cos theta))/(theta - (theta - sin theta)) = (1 + cos theta)/sin theta"
        ],
        [
         "A1",
         "= (2 cos^2 (theta/2))/(2 sin(theta/2) cos(theta/2)) = cot(theta/2), the gradient of the tangent at P, so the tangent passes through H"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Show that the area between C and the x-axis is exactly three times the area of the wheel.",
       "scheme": [
        [
         "M1",
         "∫ y (dx/dtheta) dtheta = int_0^(2pi) (1 - cos theta)^2 dtheta"
        ],
        [
         "M1",
         "= int_0^(2pi) (3/2 - 2 cos theta + (1/2) cos 2theta) dtheta"
        ],
        [
         "A1*",
         "[3theta/2 - 2 sin theta + (1/4) sin 2theta] from 0 to 2pi = 3pi, which is 3 x pi(1^2), so the area is three times the area of the wheel, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the exact area of the finite region enclosed by C and the line y = 3/2",
       "scheme": [
        [
         "M1",
         "1 - cos theta = 3/2 gives theta = 2pi/3 and theta = 4pi/3"
        ],
        [
         "M1",
         "∫ (y - 3/2)(dx/dtheta) dtheta = ∫ (-1/2 - cos theta)(1 - cos theta) dtheta"
        ],
        [
         "A1",
         "= ∫ (cos^2 theta - (1/2) cos theta - 1/2) dtheta = (1/4) sin 2theta - (1/2) sin theta"
        ],
        [
         "A1",
         "from 2pi/3 to 4pi/3: (3 sqrt(3))/8 - (-(3 sqrt(3))/8) = (3 sqrt(3))/4"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q16",
     "why": "A geometric fact about the wheel is proved from the gradient, then an area is cut off by a line that is not an axis.",
     "trap": "dx/dtheta must be in the integral, with limits that are values of theta."
    },
    {
     "id": "st-426a0c2d0f",
     "topics": [
      "1.3.2",
      "1.3.1",
      "1.5.5",
      "1.5.6",
      "1.1.0"
     ],
     "title": "A circle with one point missing",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has parametric equations\nx = (1 - t^2)/(1 + t^2), y = 2t/(1 + t^2), t ∈ ℝ",
     "parts": [
      {
       "label": "a",
       "q": "Show that every point of C lies on the circle x^2 + y^2 = 1, and find the coordinates of the one point of the circle that is not on C.",
       "scheme": [
        [
         "M1",
         "((1 - t^2)^2 + 4t^2)/((1 + t^2)^2) = ((1 + t^2)^2)/((1 + t^2)^2) = 1"
        ],
        [
         "M1",
         "x = -1 would need 1 - t^2 = -1 - t^2, which is impossible"
        ],
        [
         "A1",
         "(-1, 0)"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the coordinates of the points where C meets the line x + y = 7/5",
       "scheme": [
        [
         "M1",
         "5(1 - t^2 + 2t) = 7(1 + t^2), so 6t^2 - 5t + 1 = 0"
        ],
        [
         "A1",
         "t = 1/2 or t = 1/3"
        ],
        [
         "A1",
         "(3/5, 4/5) and (4/5, 3/5)"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Deduce that there are infinitely many points on the circle x^2 + y^2 = 1 for which both coordinates are rational.",
       "scheme": [
        [
         "M1",
         "if t is rational then 1 - t^2, 2t and 1 + t^2 are rational and 1 + t^2 != 0, so x and y are rational"
        ],
        [
         "A1",
         "different values of t give different points, as t = y/(1 + x), and there are infinitely many rational values of t"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The substitution t = tan(theta/2) gives cos theta = (1 - t^2)/(1 + t^2) and sin theta = 2t/(1 + t^2)\nA student uses it to solve 2 sin theta - cos theta = 1 for 0 <= theta < 2pi, and finds only one solution.\nFind the student's solution to 3 significant figures, and explain why there is another, stating its value.",
       "scheme": [
        [
         "M1",
         "4t - (1 - t^2) = 1 + t^2, so t = 1/2"
        ],
        [
         "A1",
         "theta = 2 arctan(1/2) = 0.927"
        ],
        [
         "B1",
         "the substitution never gives the point (-1, 0), as tan(theta/2) is not defined at theta = pi"
        ],
        [
         "B1",
         "theta = pi does satisfy the equation, 2(0) - (-1) = 1, so it is the other solution"
        ]
       ]
      }
     ],
     "source": "2021 Nov P1 Q13",
     "why": "The missing point in part (a) is exactly the solution that goes missing in part (d).",
     "trap": "Squaring and adding is only half of the proof. The missing point needs a reason."
    },
    {
     "id": "st-010bea33d3",
     "topics": [
      "1.3.3",
      "1.3.2",
      "1.2.3",
      "1.2.4"
     ],
     "title": "Paths that cross and ships that do not",
     "rank": "S",
     "marks": 14,
     "q": "The positions of two ships are modelled by parametric equations, where the units are km and t hours is the time after noon.\nShip A: x = 1 + 6t, y = 2 + 8t\nShip B: x = 31 - 4t, y = 13t - 3",
     "parts": [
      {
       "label": "a",
       "q": "Show that the paths of the ships cross, but that the ships do not collide.",
       "scheme": [
        [
         "M1",
         "different times are needed for the paths: 1 + 6t = 31 - 4s and 2 + 8t = 13s - 3"
        ],
        [
         "M1",
         "solves 6t + 4s = 30 and 8t - 13s = -5"
        ],
        [
         "A1",
         "t = 37/11 and s = 27/11, both positive, so the paths cross"
        ],
        [
         "A1",
         "ship A is there 10/11 hours after ship B, so they do not collide"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the exact least distance between the ships, and the time at which it occurs.",
       "scheme": [
        [
         "M1",
         "D^2 = (30 - 10t)^2 + (5t - 5)^2 = 125t^2 - 650t + 925"
        ],
        [
         "M1",
         "= 125(t - 2.6)^2 + 80"
        ],
        [
         "A1",
         "least distance sqrt(80) = 4 sqrt(5) km"
        ],
        [
         "A1",
         "at 2.36 pm"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Ship B sets off T hours late instead, where 0 <= T <= 2, but then follows the same path at the same speed. Ship A is not delayed.\nShow that the least distance between the ships after ship B sets off is 4 sqrt(5) |1 - (11/10)T| km, and hence find the set of values of T for which the ships come within 2 sqrt(5) km of each other.",
       "scheme": [
        [
         "M1",
         "replaces t by t - T for ship B: D^2 = (30 + 4T - 10t)^2 + (5t - 5 - 13T)^2"
        ],
        [
         "A1",
         "= 125t^2 - (650 + 210T)t + 185T^2 + 370T + 925"
        ],
        [
         "M1",
         "completes the square: 125(t - (65 + 21T)/25)^2 + 185T^2 + 370T + 925 - (1/5)(65 + 21T)^2"
        ],
        [
         "A1*",
         "what is left is (484/5)T^2 - 176T + 80 = 80(1 - (11/10)T)^2. It is reached at t = (65 + 21T)/25, which is after ship B sets off as t > T for 0 <= T <= 2, cso"
        ],
        [
         "M1",
         "|1 - (11/10)T| < 1/2"
        ],
        [
         "A1",
         "5/11 < T < 15/11"
        ]
       ]
      }
     ],
     "source": "2022 P2 Q16",
     "why": "Two parameters are needed where only one letter is given, then the square is completed with a second letter in it and a modulus comes out.",
     "trap": "Use a different letter for the second time, and end with the conclusion about a collision."
    },
    {
     "id": "st-13272ead5d",
     "topics": [
      "1.3.1",
      "1.2.2",
      "1.2.3",
      "1.8.2"
     ],
     "title": "Tangent to a circle and a parabola",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe circle C has equation x^2 + y^2 = 8\nThe curve P has equation y^2 = 16x\nThe line l with equation y = mx + c, where m > 0, is a tangent to both C and P.",
     "parts": [
      {
       "label": "a",
       "q": "Show that c = 4/m",
       "scheme": [
        [
         "M1",
         "(mx + c)^2 = 16x, so m^2 x^2 + (2mc - 16)x + c^2 = 0"
        ],
        [
         "M1",
         "equal roots: (2mc - 16)^2 = 4m^2 c^2"
        ],
        [
         "A1*",
         "-64mc + 256 = 0, so mc = 4 and c = 4/m, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that c^2 = 8(1 + m^2), and hence find an equation for l.",
       "scheme": [
        [
         "M1",
         "x^2 + (mx + c)^2 = 8 has equal roots: 4m^2 c^2 = 4(1 + m^2)(c^2 - 8)"
        ],
        [
         "A1*",
         "m^2 c^2 = c^2 - 8 + m^2 c^2 - 8m^2, so c^2 = 8(1 + m^2), cso"
        ],
        [
         "M1",
         "16/m^2 = 8(1 + m^2), so m^4 + m^2 - 2 = 0"
        ],
        [
         "A1",
         "(m^2 + 2)(m^2 - 1) = 0, so m = 1 as m > 0"
        ],
        [
         "A1",
         "y = x + 4"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The other common tangent to C and P is the reflection of l in the x-axis. The four points at which the two lines touch C and P are the vertices of a quadrilateral. Find its area.",
       "scheme": [
        [
         "M1",
         "l touches C where 2x^2 + 8x + 8 = 0 and touches P where x^2 - 8x + 16 = 0"
        ],
        [
         "A1",
         "(-2, 2) and (4, 8), with reflections (-2, -2) and (4, -8)"
        ],
        [
         "A1",
         "a trapezium of area (1/2)(4 + 16) x 6 = 60"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the exact area of the finite region enclosed by P and the two common tangents.",
       "scheme": [
        [
         "M1",
         "above the x-axis this is the triangle under l from (-4, 0) to (4, 8), less the area under P from x = 0 to x = 4"
        ],
        [
         "M1",
         "int_0^4 4x^(1/2) dx = [(8/3)x^(3/2)] from 0 to 4 = 64/3"
        ],
        [
         "A1",
         "2(32 - 64/3) = 64/3"
        ]
       ]
      }
     ],
     "source": "2023 P1 Q10",
     "why": "One line has to satisfy two tangency conditions at once, each of which is a discriminant with two unknowns.",
     "trap": "Each tangency is a discriminant equal to 0. Keep the = 0 on every line."
    }
   ]
  },
  {
   "key": "exponentials",
   "name": "Exponentials and logarithms",
   "onMock": true,
   "questions": [
    {
     "id": "st-d99b05478b",
     "topics": [
      "1.6.3",
      "1.6.4",
      "1.6.2",
      "1.1.0"
     ],
     "title": "Logs with every base",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.",
     "parts": [
      {
       "label": "a",
       "q": "Solve the simultaneous equations\nlog_x y + log_y x = 10/3\nxy = 256\nwhere x > 0, y > 0, x != 1 and y != 1",
       "scheme": [
        [
         "M1",
         "with u = log_x y, log_y x = 1/u, so u + 1/u = 10/3"
        ],
        [
         "A1",
         "3u^2 - 10u + 3 = 0, so u = 3 or u = 1/3"
        ],
        [
         "M1",
         "y = x^3 gives x^4 = 256"
        ],
        [
         "A1",
         "x = 4, y = 64"
        ],
        [
         "A1",
         "or, from u = 1/3, x = 64, y = 4"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Prove that, for positive numbers a, b and c with b != 1, a^(log_b c) = c^(log_b a)",
       "scheme": [
        [
         "M1",
         "takes logs to base b of each side: (log_b c)(log_b a) and (log_b a)(log_b c)"
        ],
        [
         "A1",
         "these are equal, and equal logs mean equal numbers, so the result is true"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence solve the equation 3^(log_2 x) + x^(log_2 3) = 54",
       "scheme": [
        [
         "M1",
         "x^(log_2 3) = 3^(log_2 x), so 2 x 3^(log_2 x) = 54"
        ],
        [
         "A1",
         "log_2 x = 3, so x = 8"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Without using a calculator, determine which of log_2 3 and log_3 5 is greater.",
       "scheme": [
        [
         "M1",
         "compares each with 3/2: 3^2 = 9 > 8 = 2^3, so log_2 3 > 3/2"
        ],
        [
         "A1",
         "5^2 = 25 < 27 = 3^3, so log_3 5 < 3/2"
        ],
        [
         "A1",
         "log_2 3 is greater"
        ]
       ]
      }
     ],
     "source": "2023 P1 Q6",
     "why": "The unknown is the base as well as the number, and the comparison needs a value to compare both logs with.",
     "trap": "Give both pairs of solutions, and do not round a log before comparing."
    },
    {
     "id": "st-6bc136cbb6",
     "topics": [
      "1.6.0",
      "1.6.1",
      "1.6.4",
      "1.8.2",
      "1.2.2"
     ],
     "title": "A curve with a hidden line of symmetry",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C has equation y = e^x + k e^(-x), where k is a positive constant.\nThe line with equation y = c, where c > 2 sqrt(k), meets C at the points A and B.",
     "parts": [
      {
       "label": "a",
       "q": "Show that the least value of y on C is 2 sqrt(k)",
       "scheme": [
        [
         "M1",
         "dy/dx = e^x - k e^(-x) = 0, so e^(2x) = k"
        ],
        [
         "A1",
         "e^x = sqrt(k), and d^2y/dx^2 = e^x + k e^(-x) > 0, so this is a minimum"
        ],
        [
         "A1*",
         "y = sqrt(k) + k/sqrt(k) = 2 sqrt(k), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that the x-coordinate of the midpoint of AB does not depend on c.",
       "scheme": [
        [
         "M1",
         "with u = e^x, u^2 - cu + k = (u - u_1)(u - u_2), so u_1 u_2 = k"
        ],
        [
         "A1",
         "x_1 + x_2 = ln u_1 + ln u_2 = ln k, so the midpoint has x-coordinate (1/2) ln k, whatever the value of c"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given that k = 4 and that AB has length ln 9, find the value of c.",
       "scheme": [
        [
         "M1",
         "ln u_1 - ln u_2 = ln 9, so u_1 = 9u_2"
        ],
        [
         "M1",
         "9(u_2)^2 = 4, so u_2 = 2/3 and u_1 = 6"
        ],
        [
         "A1",
         "c = u_1 + u_2 = 20/3"
        ]
       ]
      },
      {
       "label": "d",
       "q": "For these values of k and c, find the exact area of the finite region enclosed by C and the line, giving your answer in the form p ln 3 + q.",
       "scheme": [
        [
         "M1",
         "∫ (20/3 - e^x - 4e^(-x)) dx = 20x/3 - e^x + 4e^(-x), with limits ln(2/3) and ln 6"
        ],
        [
         "M1",
         "(20/3) ln 9 - (6 - 2/3) + (4/6 - 6)"
        ],
        [
         "A1",
         "(40/3) ln 3 - 32/3"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q10",
     "why": "The roots are never found from the quadratic formula. Their sum and product are read through logs instead.",
     "trap": "It is a quadratic in e^x. Taking logs of each term separately is the common error."
    },
    {
     "id": "st-a8d3f0507d",
     "topics": [
      "1.6.6",
      "1.6.4",
      "1.4.4",
      "1.7.2"
     ],
     "title": "Dose after dose",
     "rank": "S",
     "marks": 12,
     "q": "A patient swallows a tablet. The concentration of the drug in the blood, C milligrams per litre, t hours later is modelled by\nC = 80(e^(-0.2t) - e^(-0.4t)), t >= 0",
     "parts": [
      {
       "label": "a",
       "q": "Find the exact time at which the concentration is greatest, and the greatest concentration.",
       "scheme": [
        [
         "M1",
         "dC/dt = 80(-0.2e^(-0.2t) + 0.4e^(-0.4t)) = 0"
        ],
        [
         "A1",
         "e^(-0.2t) = 1/2, so t = 5 ln 2"
        ],
        [
         "A1",
         "C = 80(1/2 - 1/4) = 20"
        ]
       ]
      },
      {
       "label": "b",
       "q": "The drug works while the concentration is at least 15 milligrams per litre. Find the exact length of time for which one tablet works, in the form a ln b.",
       "scheme": [
        [
         "M1",
         "with u = e^(-0.2t), 80(u - u^2) = 15, so 16u^2 - 16u + 3 = 0"
        ],
        [
         "A1",
         "u = 3/4 or u = 1/4"
        ],
        [
         "A1",
         "t = 5 ln(4/3) and t = 5 ln 4, a time of 5 ln 3 hours"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The patient then takes one tablet every 10 ln 2 hours for a long time. The concentrations from all the tablets are added together.\nShow that, t hours after the most recent tablet, the total concentration is approximately\n80((4/3)e^(-0.2t) - (16/15)e^(-0.4t)), 0 <= t < 10 ln 2",
       "scheme": [
        [
         "M1",
         "the earlier tablets were taken t + 10 ln 2, t + 20 ln 2, ... hours ago, and e^(-0.2 x 10 ln 2) = 1/4"
        ],
        [
         "M1",
         "80(e^(-0.2t) (1 + 1/4 + 1/16 + ...) - e^(-0.4t) (1 + 1/16 + 1/256 + ...))"
        ],
        [
         "A1*",
         "sums to infinity 1/(1 - 1/4) = 4/3 and 1/(1 - 1/16) = 16/15, giving the result, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Hence show that, after a long time, the drug is always working.",
       "scheme": [
        [
         "M1",
         "with u = e^(-0.2t), 1/4 < u <= 1 and the total is 80((4/3)u - (16/15)u^2)"
        ],
        [
         "A1",
         "this is a quadratic with a maximum, so on the interval it is least at an end"
        ],
        [
         "A1*",
         "u = 1 and u = 1/4 both give 64/3 = 21.3..., which is more than 15, so the drug is always working, cso"
        ]
       ]
      }
     ],
     "source": "2018 P2 Q14",
     "why": "A geometric series of whole functions, then a least value that is at the ends and not at a turning point.",
     "trap": "A least value on an interval can be at an end, so both ends must be tested."
    },
    {
     "id": "st-f8f068b639",
     "topics": [
      "1.6.5",
      "1.6.3",
      "1.7.2",
      "1.2.10"
     ],
     "title": "Two models through the same points",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nA scientist measures a quantity y for two values of x and finds that y = 8 when x = 2 and y = 32 when x = 4\nShe considers two models:\nModel P: y = ax^n\nModel Q: y = kb^x",
     "parts": [
      {
       "label": "a",
       "q": "For each model, state what should be plotted to give a straight line, and find the values of the constants.",
       "scheme": [
        [
         "B1",
         "Model P: log y against log x. Model Q: log y against x"
        ],
        [
         "M1",
         "divides the two values: 4 = 2^n for Model P, or 4 = b^2 with b > 0 for Model Q"
        ],
        [
         "A1",
         "n = 2 and a = 2"
        ],
        [
         "A1",
         "b = 2 and k = 2"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that, for x > 0, the two models give the same value of y only when x = 2 and x = 4",
       "scheme": [
        [
         "M1",
         "2x^2 = 2 x 2^x gives 2 ln x - x ln 2 = 0. Let g(x) = 2 ln x - x ln 2"
        ],
        [
         "A1",
         "g'(x) = 2/x - ln 2, which is positive for x < 2/(ln 2) and negative for x > 2/(ln 2)"
        ],
        [
         "A1*",
         "so g increases and then decreases and has at most two roots. x = 2 and x = 4 are both roots, so the models agree only there, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the value of x, between 2 and 4, at which the ratio of the value of y given by Model P to the value given by Model Q is greatest, and show that this greatest ratio is 4/((e ln 2)^2)",
       "scheme": [
        [
         "M1",
         "the ratio is x^2/2^x, whose log is g(x), so it is greatest at x = 2/(ln 2) (= 2.885...)"
        ],
        [
         "M1",
         "2^x = e^(x ln 2), which is e^2 when x = 2/(ln 2)"
        ],
        [
         "A1*",
         "(4/((ln 2)^2))/e^2 = 4/((e ln 2)^2), cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "In general, suppose that the curves y = ax^n and y = kb^x, where a, n and k are positive and b > 1, meet at the points where x = p and x = q, with 0 < p < q\nShow that the ratio of ax^n to kb^x is greatest when x = (q - p)/(ln q - ln p)",
       "scheme": [
        [
         "M1",
         "the log of the ratio is ln a + n ln x - ln k - x ln b, with derivative n/x - ln b"
        ],
        [
         "A1",
         "this is positive and then negative, so the ratio is greatest at x = n/(ln b)"
        ],
        [
         "M1",
         "the ratio is 1 at p and at q, so n ln p - p ln b = n ln q - q ln b"
        ],
        [
         "A1*",
         "n(ln q - ln p) = (q - p) ln b, so n/(ln b) = (q - p)/(ln q - ln p), cso"
        ]
       ]
      }
     ],
     "source": "2019 P2 Q11",
     "why": "Fitting the constants is routine. Proving that there is no third crossing point, and then finding the greatest ratio for any two curves of these kinds, is not.",
     "trap": "Two roots found is not a proof that there are only two. That needs the gradient."
    },
    {
     "id": "st-5450b2741c",
     "topics": [
      "1.6.4",
      "1.6.0",
      "1.2.2",
      "1.2.4",
      "1.6.3"
     ],
     "title": "Real roots of an exponential equation",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe equation 9^x - 2k(3^x) + k + 6 = 0, where k is a constant, is to be solved for real values of x.",
     "parts": [
      {
       "label": "a",
       "q": "Find the set of values of k for which the equation has two distinct real roots.",
       "scheme": [
        [
         "M1",
         "with u = 3^x, u^2 - 2ku + k + 6 = 0 must have two distinct positive roots"
        ],
        [
         "M1",
         "4k^2 - 4(k + 6) > 0, so (k - 3)(k + 2) > 0"
        ],
        [
         "M1",
         "both positive: the smaller root k - sqrt(k^2 - k - 6) must be more than 0, so k > 0 and k + 6 > 0"
        ],
        [
         "A1",
         "k > 3"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the set of values of k for which the equation has exactly one real root.",
       "scheme": [
        [
         "M1",
         "exactly one positive root u: u^2 - 2ku + k + 6 is negative at u = 0, so k + 6 < 0"
        ],
        [
         "A1",
         "k < -6, or equal positive roots: k = 3 (k = -2 gives u = -2, which is rejected)"
        ],
        [
         "A1",
         "k = -6 gives u = 0 or u = -12, so no real root x: the answer is k < -6 or k = 3"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given that the two real roots differ by 1, find the exact value of k.",
       "scheme": [
        [
         "M1",
         "one value of u is 3 times the other: comparing (u - r)(u - 3r) with the quadratic gives 4r = 2k and 3r^2 = k + 6"
        ],
        [
         "A1",
         "3k^2 - 4k - 24 = 0"
        ],
        [
         "A1",
         "k = (2 + 2 sqrt(19))/3, rejecting the negative value as k > 3"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Prove that when there are two distinct real roots, their sum is greater than 2",
       "scheme": [
        [
         "M1",
         "(u - u_1)(u - u_2) = u^2 - 2ku + k + 6 gives 3^(x_1) x 3^(x_2) = k + 6, so x_1 + x_2 = log_3 (k + 6)"
        ],
        [
         "A1",
         "k > 3, so x_1 + x_2 > log_3 9 = 2"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q10",
     "why": "Roots in u and roots in x behave differently, and a boundary value has to be thrown out in each of the first two parts.",
     "trap": "3^x is always positive, so roots in u that are zero or negative are rejected with that reason."
    },
    {
     "id": "st-b55fa4b487",
     "topics": [
      "1.6.2",
      "1.6.0",
      "1.2.7",
      "1.8.7",
      "1.3.0"
     ],
     "title": "Between a curve and its inverse",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.",
     "parts": [
      {
       "label": "a",
       "q": "By considering the minimum value of e^x - x - 1, prove that e^x >= x + 1 for all real x.",
       "scheme": [
        [
         "M1",
         "the derivative e^x - 1 is negative for x < 0 and positive for x > 0"
        ],
        [
         "A1",
         "so the least value is e^0 - 0 - 1 = 0, and e^x - x - 1 >= 0 for all x"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Deduce that ln x <= x - 1 for all x > 0",
       "scheme": [
        [
         "M1",
         "replaces x by ln x: e^(ln x) >= ln x + 1"
        ],
        [
         "A1",
         "x >= ln x + 1, so ln x <= x - 1"
        ]
       ]
      },
      {
       "label": "c",
       "q": "P is a point on the curve y = e^x and Q is a point on the curve y = ln x. Find the least possible distance PQ, justifying your answer.",
       "scheme": [
        [
         "M1",
         "P is on or above the line y = x + 1 and Q is on or below the line y = x - 1"
        ],
        [
         "A1",
         "these parallel lines are sqrt(2) apart, so PQ >= sqrt(2)"
        ],
        [
         "A1",
         "P(0, 1) and Q(1, 0) give PQ = sqrt(2), so the least distance is sqrt(2)"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The finite region R is bounded by the curves y = e^x and y = ln x and the lines x + y = 1 and x + y = e + 1. Find the exact area of R.",
       "scheme": [
        [
         "M1",
         "the corners are (0, 1), (1, e), (e, 1) and (1, 0), and R is symmetrical about y = x"
        ],
        [
         "M1",
         "splits R at x = 1: int_0^1 (e^x - (1 - x)) dx + int_1^e (e + 1 - x - ln x) dx"
        ],
        [
         "A1",
         "the first integral is e - 1 - 1/2 = e - 3/2"
        ],
        [
         "M1",
         "the second is (e + 1)(e - 1) - (e^2 - 1)/2 - [x ln x - x] from 1 to e = (e^2 - 1)/2 - 1"
        ],
        [
         "A1",
         "(1/2)e^2 + e - 3"
        ]
       ]
      }
     ],
     "source": "2018 P2 Q13",
     "why": "The shortest distance is found with two inequalities and no calculus on the distance at all.",
     "trap": "Least distance needs an inequality and a pair of points where it is reached."
    }
   ]
  },
  {
   "key": "vectors",
   "name": "Vectors",
   "onMock": true,
   "questions": [
    {
     "id": "st-905cccdd7b",
     "topics": [
      "1.10.4",
      "1.10.2",
      "1.2.3"
     ],
     "title": "One seventh of a triangle",
     "rank": "S",
     "marks": 13,
     "q": "In triangle OAB, the position vectors of A and B relative to O are a and b.\nP lies on OA with OP : PA = 1 : 2\nQ lies on AB with AQ : QB = 1 : 2\nR lies on BO with BR : RO = 1 : 2\nThe line OQ meets BP at X and meets AR at Y. The lines AR and BP meet at Z.",
     "parts": [
      {
       "label": "a",
       "q": "Find, in terms of a and b, vec(OQ), vec(BP) and vec(AR).",
       "scheme": [
        [
         "B1",
         "vec(OQ) = a + (1/3)(b - a) = (2/3)a + (1/3)b"
        ],
        [
         "B1",
         "vec(BP) = (1/3)a - b"
        ],
        [
         "B1",
         "vec(AR) = (2/3)b - a"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that OX : XY : YQ = 3 : 3 : 1",
       "scheme": [
        [
         "M1",
         "vec(OX) = p((2/3)a + (1/3)b) = b + q((1/3)a - b)"
        ],
        [
         "M1",
         "a and b are not parallel, so (2/3)p = (1/3)q and (1/3)p = 1 - q"
        ],
        [
         "A1",
         "q = 2p, so p = 3/7"
        ],
        [
         "M1",
         "vec(OY) = s((2/3)a + (1/3)b) = a + r((2/3)b - a), so (2/3)s = 1 - r and (1/3)s = (2/3)r"
        ],
        [
         "A1",
         "s = 2r, so s = 6/7"
        ],
        [
         "A1*",
         "vec(OX) = (3/7)vec(OQ) and vec(OY) = (6/7)vec(OQ), so OX : XY : YQ = 3 : 3 : 1, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence prove that the area of triangle XYZ is exactly one seventh of the area of triangle OAB.",
       "scheme": [
        [
         "M1",
         "area OAQ = (1/3) area OAB, as AQ = (1/3)AB, and area OAY = (6/7) area OAQ"
        ],
        [
         "A1",
         "area OAY = (2/7) area OAB"
        ],
        [
         "M1",
         "the same argument from the other two corners gives area ABZ = area BOX = (2/7) area OAB"
        ],
        [
         "A1",
         "these three triangles and XYZ fill OAB without overlapping, so area XYZ = 1 - 3(2/7) = 1/7 of area OAB"
        ]
       ]
      }
     ],
     "source": "2025 P2 Q14",
     "why": "Two separate comparisons of coefficients, then an area argument that uses the symmetry of the construction.",
     "trap": "State that a and b are not parallel before comparing coefficients.",
     "bold": "ab"
    },
    {
     "id": "st-4e65df35bc",
     "topics": [
      "1.10.3",
      "1.10.1",
      "1.10.4",
      "1.2.2"
     ],
     "title": "The nearest point on a line in three dimensions",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nRelative to a fixed origin O, the point A has position vector -3i + 5j + k and the point B has position vector 3i + 2j + 7k\nThe point P lies on the straight line through A and B, with vec(AP) = t(2i - j + 2k), where t is a real number.",
     "parts": [
      {
       "label": "a",
       "q": "Show that every such point P is on the line AB, and state the value of t when P is at B.",
       "scheme": [
        [
         "M1",
         "vec(AB) = 6i - 3j + 6k = 3(2i - j + 2k), so AP is parallel to AB and shares the point A"
        ],
        [
         "A1",
         "t = 3"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that OP^2 = 9(t - 1)^2 + 26, and hence find the position vector of the point F on the line that is closest to O.",
       "scheme": [
        [
         "M1",
         "vec(OP) = (2t - 3)i + (5 - t)j + (1 + 2t)k"
        ],
        [
         "A1",
         "OP^2 = 9t^2 - 18t + 35"
        ],
        [
         "A1*",
         "= 9(t - 1)^2 + 26, cso"
        ],
        [
         "A1",
         "least when t = 1: vec(OF) = -i + 4j + 3k"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the exact area of triangle OAB.",
       "scheme": [
        [
         "M1",
         "OF is the shortest distance from O to the line, so OF is perpendicular to AB"
        ],
        [
         "M1",
         "(1/2) x 9 x sqrt(26)"
        ],
        [
         "A1",
         "(9/2) sqrt(26)"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The point O is reflected in the line AB to give the point E. Find the position vector of E.",
       "scheme": [
        [
         "M1",
         "F is the midpoint of OE, so vec(OE) = 2vec(OF)"
        ],
        [
         "A1",
         "-2i + 8j + 6k"
        ]
       ]
      },
      {
       "label": "e",
       "q": "D is the point on the line AB for which angle AOD is a right angle. Find the position vector of D.",
       "scheme": [
        [
         "M1",
         "Pythagoras in triangle AOD, with AD = 3t: OA^2 + OD^2 = AD^2, so 35 + 9t^2 - 18t + 35 = 9t^2"
        ],
        [
         "A1",
         "t = 35/9"
        ],
        [
         "A1",
         "(1/9)(43i + 10j + 79k)"
        ]
       ]
      }
     ],
     "source": "2024 P2 Q7",
     "why": "The shortest distance in 3D is done by completing the square, and the right angle by Pythagoras, since the scalar product is not on the specification.",
     "trap": "Give a position vector as the answer, not only the value of t."
    },
    {
     "id": "st-f7544bbb3b",
     "topics": [
      "1.10.4",
      "1.10.2",
      "1.10.1",
      "1.5.0"
     ],
     "title": "Seven lines through one point",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nOABC is a tetrahedron. The position vectors of A, B and C relative to O are a, b and c.\nThe point D has position vector (1/3)(a + b + c) and the point G has position vector (1/4)(a + b + c).",
     "parts": [
      {
       "label": "a",
       "q": "Show that G lies on the line OD and on the line that joins the midpoint of OA to the midpoint of BC.",
       "scheme": [
        [
         "B1",
         "vec(OG) = (3/4)vec(OD), so G is on OD"
        ],
        [
         "M1",
         "the midpoints are M = (1/2)a and N = (1/2)(b + c), and vec(MN) = (1/2)(b + c - a)"
        ],
        [
         "A1",
         "vec(MG) = (1/4)(b + c - a) = (1/2)vec(MN), so G is the midpoint of MN"
        ]
       ]
      },
      {
       "label": "b",
       "q": "E is the point with position vector (1/3)(b + c). Show that G lies on AE, and find the ratio AG : GE.",
       "scheme": [
        [
         "M1",
         "vec(AE) = (1/3)(b + c) - a and vec(AG) = (1/4)(b + c) - (3/4)a"
        ],
        [
         "A1",
         "vec(AG) = (3/4)vec(AE), so G is on AE and AG : GE = 3 : 1"
        ]
       ]
      },
      {
       "label": "c",
       "q": "In a particular tetrahedron\na = 3 sqrt(2)(i + j), b = 3 sqrt(2)(i + k), c = 3 sqrt(2)(j + k)\nShow that every edge has length 6, and that G is the same distance from O and from A.",
       "scheme": [
        [
         "M1",
         "OA = 3 sqrt(2) x sqrt(2) = 6, and the same for OB and OC"
        ],
        [
         "A1",
         "vec(AB) = 3 sqrt(2)(-j + k) has length 6, and the same for BC and CA"
        ],
        [
         "M1",
         "vec(OG) = (1/4)(6 sqrt(2))(i + j + k) = ((3 sqrt(2))/2)(i + j + k), with length ((3 sqrt(2))/2) x sqrt(3)"
        ],
        [
         "A1",
         "vec(AG) = ((3 sqrt(2))/2)(-i - j + k), which has the same length, (3 sqrt(6))/2"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Hence find the exact value of cos(OGA), and the size of angle OGA to the nearest 0.1 degrees.",
       "scheme": [
        [
         "M1",
         "cosine rule in triangle OGA: (27/2 + 27/2 - 36)/(2 x 27/2)"
        ],
        [
         "A1",
         "-1/3"
        ],
        [
         "A1",
         "109.5 degrees"
        ]
       ]
      }
     ],
     "source": "2022 P2 Q13",
     "why": "A general proof in three vectors, then an angle in 3D that has to come from the cosine rule.",
     "trap": "For a point to be on a line, show a multiple and a shared point, then say so.",
     "bold": "abc"
    },
    {
     "id": "st-d2b026ff98",
     "topics": [
      "1.10.4",
      "1.10.1",
      "1.2.2",
      "1.3.0"
     ],
     "title": "A force you can adjust",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nTwo forces act on a particle:\nP = c(3i + 4j) newtons and Q = (10i - 5j) newtons\nwhere c is a real constant that can be positive or negative. The resultant of P and Q is R newtons.",
     "parts": [
      {
       "label": "a",
       "q": "Show that the square of the magnitude of R is 25c^2 + 20c + 125",
       "scheme": [
        [
         "M1",
         "R = (3c + 10)i + (4c - 5)j"
        ],
        [
         "A1*",
         "(3c + 10)^2 + (4c - 5)^2 = 25c^2 + 20c + 125, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Find the value of c for which the magnitude of R is least, and show that R is then perpendicular to P.",
       "scheme": [
        [
         "M1",
         "25(c + 2/5)^2 + 121"
        ],
        [
         "A1",
         "c = -2/5, with least magnitude 11"
        ],
        [
         "M1",
         "R = (44/5)i - (33/5)j, which has gradient -3/4, and P has gradient 4/3"
        ],
        [
         "A1",
         "(-3/4) x (4/3) = -1, so R is perpendicular to P"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the values of c for which the magnitude of R is sqrt(265)",
       "scheme": [
        [
         "M1",
         "25c^2 + 20c - 140 = 0, so 5c^2 + 4c - 28 = 0"
        ],
        [
         "A1",
         "c = 2 or c = -14/5"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the exact positive value of c for which R bisects the angle between P and Q, explaining your reasoning.",
       "scheme": [
        [
         "M1",
         "P, Q and R are two sides and a diagonal of a parallelogram. The diagonal bisects the angle exactly when the parallelogram is a rhombus, so P and Q must have equal magnitudes"
        ],
        [
         "M1",
         "5c = sqrt(10^2 + 5^2)"
        ],
        [
         "A1",
         "c = sqrt(5)"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q9",
     "why": "The last part is one line of working once a rhombus is spotted, and very long if it is not.",
     "trap": "Equal sides make the rhombus, and the reasoning has to be written down.",
     "bold": "PQR"
    },
    {
     "id": "st-60446bd2ad",
     "topics": [
      "1.10.4",
      "1.10.0",
      "1.10.3",
      "1.1.0"
     ],
     "title": "Joining the midpoints",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nABCD is a quadrilateral. The position vectors of A, B, C and D are a, b, c and d.\nK, L, M and N are the midpoints of AB, BC, CD and DA.",
     "parts": [
      {
       "label": "a",
       "q": "Prove that KLMN is always a parallelogram.",
       "scheme": [
        [
         "M1",
         "vec(KL) = (1/2)(b + c) - (1/2)(a + b) = (1/2)(c - a)"
        ],
        [
         "A1",
         "vec(NM) = (1/2)(c + d) - (1/2)(d + a) = (1/2)(c - a)"
        ],
        [
         "A1",
         "vec(KL) = vec(NM), so one pair of opposite sides is equal and parallel, and KLMN is a parallelogram"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Prove that KLMN is a rhombus if and only if the diagonals of ABCD have equal length.",
       "scheme": [
        [
         "M1",
         "KL has length (1/2)AC, and in the same way vec(LM) = (1/2)(d - b) has length (1/2)BD"
        ],
        [
         "A1",
         "a parallelogram is a rhombus exactly when two adjacent sides are equal: KL = LM if and only if AC = BD"
        ]
       ]
      },
      {
       "label": "c",
       "q": "In one case A is the origin, B has position vector 6i + 2j and C has position vector 8i + 6j\nGiven that KLMN is a square and that ABCD is convex, find the position vector of D.",
       "scheme": [
        [
         "M1",
         "BD must have the same length as AC, which is 10, and be perpendicular to AC"
        ],
        [
         "A1",
         "vec(BD) = -6i + 8j or vec(BD) = 6i - 8j"
        ],
        [
         "M1",
         "D is 10j or 12i - 6j. In a convex quadrilateral B and D are on opposite sides of AC, whose equation is y = (3/4)x"
        ],
        [
         "A1",
         "B is below this line, so D must be above it: D has position vector 0i + 10j"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the area of ABCD.",
       "scheme": [
        [
         "M1",
         "the diagonals are perpendicular, so the area is (1/2) × AC × BD"
        ],
        [
         "A1",
         "50"
        ]
       ]
      }
     ],
     "source": "2022 P1 Q9",
     "why": "Two general proofs, then a square that has to be translated into a condition on the diagonals.",
     "trap": "Finish with the sentence: one pair of sides is equal and parallel, so it is a parallelogram.",
     "bold": "abcd"
    }
   ]
  },
  {
   "key": "numerical",
   "name": "Numerical methods",
   "onMock": true,
   "questions": [
    {
     "id": "st-527a5e7d31",
     "topics": [
      "1.9.1",
      "1.4.1",
      "1.6.4",
      "1.2.1"
     ],
     "title": "How fast does it converge?",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nA sequence is defined by x_(n+1) = sqrt(6 + x_n), x_1 = 1",
     "parts": [
      {
       "label": "a",
       "q": "Find the exact limit of the sequence, given that it converges.",
       "scheme": [
        [
         "M1",
         "L = sqrt(6 + L), so L^2 - L - 6 = 0"
        ],
        [
         "A1",
         "L = 3, rejecting -2 as every term is positive"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Show that 3 - x_(n+1) = (3 - x_n)/(3 + sqrt(6 + x_n))",
       "scheme": [
        [
         "M1",
         "multiplies top and bottom of 3 - sqrt(6 + x_n) by 3 + sqrt(6 + x_n)"
        ],
        [
         "A1*",
         "(9 - (6 + x_n))/(3 + sqrt(6 + x_n)) = (3 - x_n)/(3 + sqrt(6 + x_n)), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence prove that every term of the sequence is less than 3, and that each term is less than one fifth as far from 3 as the term before it.",
       "scheme": [
        [
         "M1",
         "if x_n < 3 then the right-hand side in part (b) is positive, so x_(n+1) < 3"
        ],
        [
         "A1",
         "x_1 = 1 < 3, so x_2 < 3, so x_3 < 3, and so on for every term"
        ],
        [
         "A1",
         "every term is at least 1, so 3 + sqrt(6 + x_n) >= 3 + sqrt(7) > 5, and 3 - x_(n+1) < (1/5)(3 - x_n)"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find a value of n for which you can be certain that x_n is within 10^(-8) of 3",
       "scheme": [
        [
         "M1",
         "3 - x_n <= 2 x (1/5)^(n-1)"
        ],
        [
         "A1",
         "5^(n-1) > 2 x 10^8, so n - 1 > 11.87..."
        ],
        [
         "A1",
         "n = 13 (or any larger value)"
        ]
       ]
      },
      {
       "label": "e",
       "q": "A student uses the iteration x_(n+1) = (x_n)^2 - 6 instead, starting with a value close to 3 but not equal to 3. Show algebraically why this will not settle down to 3",
       "scheme": [
        [
         "M1",
         "x_(n+1) - 3 = (x_n)^2 - 9 = (x_n - 3)(x_n + 3)"
        ],
        [
         "A1",
         "when x_n is close to 3, x_n + 3 is close to 6, so the distance from 3 becomes about 6 times larger at each step"
        ]
       ]
      }
     ],
     "source": "2023 P1 Q15",
     "why": "The usual question asks for a few terms. This one proves how quickly they close in.",
     "trap": "Working out terms is not a proof. Use the result in part (b) for every n."
    },
    {
     "id": "st-d3fe7d7595",
     "topics": [
      "1.9.2",
      "1.4.1",
      "1.2.1",
      "1.6.4"
     ],
     "title": "Newton-Raphson and square roots",
     "rank": "S",
     "marks": 13,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe Newton-Raphson method is applied to f(x) = x^2 - 3 with first approximation x_1 = 2",
     "parts": [
      {
       "label": "a",
       "q": "Show that x_(n+1) = (1/2)(x_n + 3/(x_n)), and find x_3 as an exact fraction.",
       "scheme": [
        [
         "M1",
         "x_(n+1) = x_n - ((x_n)^2 - 3)/(2x_n)"
        ],
        [
         "A1*",
         "= (1/2)(x_n + 3/(x_n)), cso"
        ],
        [
         "B1",
         "x_2 = 7/4 and x_3 = 97/56"
        ]
       ]
      },
      {
       "label": "b",
       "q": "v_n = (x_n - sqrt(3))/(x_n + sqrt(3))\nShow that v_(n+1) = (v_n)^2",
       "scheme": [
        [
         "M1",
         "x_(n+1) - sqrt(3) = ((x_n)^2 - 2 sqrt(3) x_n + 3)/(2x_n) = ((x_n - sqrt(3))^2)/(2x_n)"
        ],
        [
         "A1",
         "x_(n+1) + sqrt(3) = ((x_n + sqrt(3))^2)/(2x_n)"
        ],
        [
         "A1*",
         "dividing, v_(n+1) = (v_n)^2, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Show that v_1 = (2 - sqrt(3))^2, and hence write down an expression for v_n.",
       "scheme": [
        [
         "M1",
         "multiplies top and bottom of (2 - sqrt(3))/(2 + sqrt(3)) by 2 - sqrt(3)"
        ],
        [
         "A1",
         "the bottom is 4 - 3 = 1, so v_1 = (2 - sqrt(3))^2"
        ],
        [
         "A1",
         "v_n = (2 - sqrt(3))^(2^n)"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Given that x_n - sqrt(3) = (2 sqrt(3) v_n)/(1 - v_n), find the least value of n for which x_n is within 10^(-20) of sqrt(3)",
       "scheme": [
        [
         "M1",
         "v_n is very small, so 2 sqrt(3) v_n < 10^(-20) is needed (dividing by 1 - v_n makes no difference to the result)"
        ],
        [
         "M1",
         "2^n > ln(2 sqrt(3) x 10^20)/(-ln(2 - sqrt(3))) = 35.9..."
        ],
        [
         "A1",
         "2^5 = 32 is too small and 2^6 = 64 is large enough, so n = 6"
        ]
       ]
      },
      {
       "label": "e",
       "q": "State, with a reason, what would happen if the first approximation were x_1 = 0",
       "scheme": [
        [
         "B1",
         "f'(0) = 0, so the tangent is parallel to the x-axis and never meets it (the formula divides by zero), so the method fails"
        ]
       ]
      }
     ],
     "source": "2022 P2 Q6",
     "why": "It proves why Newton-Raphson roughly doubles the number of correct figures at each step.",
     "trap": "Show the substitution into the formula, and keep fractions exact."
    },
    {
     "id": "st-53cbb856cb",
     "topics": [
      "1.9.3",
      "1.8.2",
      "1.4.2",
      "1.2.4"
     ],
     "title": "The exact error in the trapezium rule",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nT_n is the estimate of int_a^b x^2 dx given by the trapezium rule with n strips of equal width h.",
     "parts": [
      {
       "label": "a",
       "q": "Show that the trapezium on the strip from x = p to x = p + h overestimates the area under y = x^2 by exactly h^3/6, whatever the value of p.",
       "scheme": [
        [
         "M1",
         "trapezium: (h/2)(p^2 + (p + h)^2) = hp^2 + h^2 p + h^3/2"
        ],
        [
         "M1",
         "int_p^(p+h) x^2 dx = (1/3)((p + h)^3 - p^3) = hp^2 + h^2 p + h^3/3"
        ],
        [
         "A1*",
         "the difference is h^3/2 - h^3/3 = h^3/6, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence show that the total error in T_n is (b - a)^3/(6n^2)",
       "scheme": [
        [
         "M1",
         "n strips, each with error h^3/6, where h = (b - a)/n"
        ],
        [
         "A1*",
         "n x (b - a)^3/(6n^3) = (b - a)^3/(6n^2), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the least number of strips for which the trapezium rule gives int_0^3 x^2 dx with an error of less than 0.0001",
       "scheme": [
        [
         "M1",
         "27/(6n^2) < 0.0001, so n^2 > 45000"
        ],
        [
         "A1",
         "n = 213"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Show that (4T_(2n) - T_n)/3 is exactly equal to int_a^b x^2 dx",
       "scheme": [
        [
         "M1",
         "T_(2n) = I + E/4, where I is the exact value and E = (b - a)^3/(6n^2) is the error in T_n"
        ],
        [
         "A1*",
         "(4I + E - (I + E))/3 = I, so the combination is exact, cso"
        ]
       ]
      },
      {
       "label": "e",
       "q": "The same combination is used with one strip and two strips to estimate int_1^2 1/x dx. Find the estimate as an exact fraction and its percentage error to 2 significant figures.",
       "scheme": [
        [
         "M1",
         "T_1 = (1/2)(1 + 1/2) = 3/4 and T_2 = (1/4)(1 + 2(2/3) + 1/2) = 17/24"
        ],
        [
         "A1",
         "(4(17/24) - 3/4)/3 = 25/36"
        ],
        [
         "A1",
         "the exact value is ln 2, so the error is 0.19%"
        ]
       ]
      }
     ],
     "source": "2023 P1 Q5",
     "why": "The error is found exactly, not just called an overestimate, and is then used to cancel itself out.",
     "trap": "There are n strips but n + 1 ordinates, so h is (b - a)/n."
    },
    {
     "id": "st-688004a767",
     "topics": [
      "1.9.0",
      "1.5.1",
      "1.5.6",
      "1.2.2"
     ],
     "title": "A sign change that lies",
     "rank": "S",
     "marks": 11,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = tan x - 1/x, x > 0",
     "parts": [
      {
       "label": "a",
       "q": "Show that f(1.5) > 0 and f(1.6) < 0. A student says that this proves that f(x) = 0 has a root between 1.5 and 1.6. Explain why the student is wrong.",
       "scheme": [
        [
         "B1",
         "f(1.5) = 13.4... and f(1.6) = -34.8..., in radians"
        ],
        [
         "M1",
         "f is not continuous on the interval: tan x has an asymptote at x = pi/2 = 1.57..."
        ],
        [
         "A1",
         "so the sign change is caused by the asymptote. In fact f(x) > 0 from 1.5 up to pi/2 and f(x) < 0 from pi/2 to 1.6, so there is no root"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Prove that, for each positive integer n, the equation f(x) = 0 has exactly one root in the interval n pi < x < n pi + pi/2",
       "scheme": [
        [
         "M1",
         "on this interval f is continuous and f'(x) = sec^2 x + 1/x^2 > 0, so f is increasing and has at most one root"
        ],
        [
         "A1",
         "as x -> n pi from above, f(x) -> -1/(n pi) < 0"
        ],
        [
         "A1",
         "as x -> n pi + pi/2 from below, f(x) -> ∞, so f changes sign and there is exactly one root"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The root in part (b) is written as n pi + p, where 0 < p < pi/2\nShow that tan p = 1/(n pi + p), and explain why p is small when n is large.",
       "scheme": [
        [
         "M1",
         "tan(n pi + p) = tan p"
        ],
        [
         "A1",
         "tan p = 1/(n pi + p) < 1/(n pi), which tends to 0 as n increases, so p is small"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Use a small angle approximation to find an estimate, to 4 decimal places, for the root of tan x = 1/x that lies between 10pi and 10pi + pi/2",
       "scheme": [
        [
         "M1",
         "tan p is about p, so p(10pi + p) = 1"
        ],
        [
         "M1",
         "p^2 + 10pi p - 1 = 0, so p = (-10pi + sqrt(100pi^2 + 4))/2 = 0.03180..."
        ],
        [
         "A1",
         "x = 31.4477"
        ]
       ]
      }
     ],
     "source": "2019 P2 Q11",
     "why": "The sign-change test gives the wrong answer first, then has to be used properly for infinitely many roots.",
     "trap": "A change of sign only proves a root when the function is continuous there. Say so."
    },
    {
     "id": "st-3f66a3beb9",
     "topics": [
      "1.9.4",
      "1.9.1",
      "1.5.0",
      "1.7.3"
     ],
     "title": "A quarter-full tank",
     "rank": "S",
     "marks": 13,
     "q": "A tank is a cylinder of radius 0.8 m and length 3 m, lying on its side with its axis horizontal.\nWhen the oil in the tank has depth h m, with h < 0.8, the surface of the oil makes an angle theta radians at the centre of each circular end.",
     "parts": [
      {
       "label": "a",
       "q": "Show that when the tank is one quarter full, theta - sin theta = pi/2",
       "scheme": [
        [
         "M1",
         "the end of the oil is a segment of area (1/2)(0.8^2)(theta - sin theta)"
        ],
        [
         "A1*",
         "this is (1/4) x pi(0.8^2), so theta - sin theta = pi/2, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Use the iteration theta_(n+1) = pi/2 + sin theta_n with theta_1 = 2.3 to find theta_2 and theta_3 to 4 decimal places, and state, with a reason, whether a diagram of the iteration would be a staircase or a cobweb.",
       "scheme": [
        [
         "M1",
         "theta_2 = pi/2 + sin 2.3"
        ],
        [
         "A1",
         "2.3165 and 2.3054"
        ],
        [
         "B1",
         "cobweb: the terms are above and below the root in turn, since the gradient of pi/2 + sin theta is negative here"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Prove that the root is 2.310 to 3 decimal places, and hence find the depth of the oil when the tank is one quarter full.",
       "scheme": [
        [
         "M1",
         "with f(theta) = theta - sin theta - pi/2, f(2.3095) = -0.0006... and f(2.3105) = 0.0010..."
        ],
        [
         "A1",
         "f is continuous and changes sign, so the root lies between 2.3095 and 2.3105 and is 2.310 to 3 decimal places"
        ],
        [
         "M1",
         "h = 0.8 - 0.8 cos(theta/2)"
        ],
        [
         "A1",
         "0.477 m"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Oil is pumped in at a constant rate of 0.02 m^3 per minute. Find the rate at which the depth is increasing at the instant when the tank is one quarter full, in cm per minute to 2 significant figures.",
       "scheme": [
        [
         "M1",
         "V = 0.96(theta - sin theta), so dV/dtheta = 0.96(1 - cos theta)"
        ],
        [
         "A1",
         "dh/dtheta = 0.4 sin(theta/2)"
        ],
        [
         "M1",
         "dh/dt = 0.4 sin(theta/2) x 0.02/(0.96(1 - cos theta)) with theta = 2.310"
        ],
        [
         "A1",
         "0.004555 m per minute, so 0.46 cm per minute"
        ]
       ]
      }
     ],
     "source": "2026 P1 Q7",
     "why": "The geometry has to be set up first, and the numerical answer then feeds a connected rate of change.",
     "trap": "More iteration is not a proof. State the function, both values, that it is continuous, and the conclusion."
    }
   ]
  },
  {
   "key": "proof",
   "name": "Proof",
   "onMock": false,
   "questions": [
    {
     "id": "st-bde9275f6e",
     "topics": [
      "1.1.0",
      "1.2.1",
      "1.2.5"
     ],
     "title": "A sum of two surds",
     "rank": "S",
     "marks": 13,
     "q": "",
     "parts": [
      {
       "label": "a",
       "q": "Prove that, if n is an integer and n^2 is a multiple of 3, then n is a multiple of 3",
       "scheme": [
        [
         "M1",
         "supposes that n is not a multiple of 3, so n = 3k + 1 or n = 3k + 2 for some integer k"
        ],
        [
         "A1",
         "n^2 = 3(3k^2 + 2k) + 1 or n^2 = 3(3k^2 + 4k + 1) + 1"
        ],
        [
         "A1",
         "neither is a multiple of 3, which contradicts the given fact, so n is a multiple of 3"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence prove by contradiction that sqrt(3) is irrational.",
       "scheme": [
        [
         "B1",
         "assumes that sqrt(3) = p/q, where p and q are integers with no common factor"
        ],
        [
         "M1",
         "p^2 = 3q^2, so p^2 is a multiple of 3 and, by part (a), p = 3r"
        ],
        [
         "A1",
         "9r^2 = 3q^2, so q^2 = 3r^2 and q is a multiple of 3 as well"
        ],
        [
         "A1",
         "p and q have the common factor 3, which is a contradiction, so sqrt(3) is irrational"
        ]
       ]
      },
      {
       "label": "c",
       "q": "x = sqrt(2) + sqrt(3)\nFind 1/x in its simplest surd form, and hence prove that x is irrational.",
       "scheme": [
        [
         "B1",
         "1/x = (sqrt(3) - sqrt(2))/(3 - 2) = sqrt(3) - sqrt(2)"
        ],
        [
         "M1",
         "assumes that x is rational. Then 1/x is rational, and so x + 1/x is rational"
        ],
        [
         "A1",
         "x + 1/x = 2 sqrt(3), which would make sqrt(3) rational. This contradicts part (b), so x is irrational"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Show that x is a root of an equation of the form x^4 + ax^2 + b = 0, where a and b are integers to be found, and write down the other three roots.",
       "scheme": [
        [
         "M1",
         "x^2 = 5 + 2 sqrt(6), so (x^2 - 5)^2 = 24"
        ],
        [
         "A1",
         "x^4 - 10x^2 + 1 = 0"
        ],
        [
         "B1",
         "the other roots are -sqrt(2) - sqrt(3), sqrt(3) - sqrt(2) and sqrt(2) - sqrt(3)"
        ]
       ]
      }
     ],
     "source": "2021 Nov P1 Q15",
     "why": "The main idea in part (c), adding the reciprocal, avoids any new divisibility argument but has to be spotted.",
     "trap": "Start with the assumption in words, and say what it contradicts."
    },
    {
     "id": "st-d078313bda",
     "topics": [
      "1.1.0",
      "1.4.3"
     ],
     "title": "Facts about primes",
     "rank": "S",
     "marks": 12,
     "q": "",
     "parts": [
      {
       "label": "a",
       "q": "Prove that if p is a prime number greater than 3 then p^2 - 1 is a multiple of 24",
       "scheme": [
        [
         "M1",
         "p^2 - 1 = (p - 1)(p + 1), and p is odd, so p - 1 and p + 1 are consecutive even numbers"
        ],
        [
         "A1",
         "one of them is a multiple of 4, so the product is a multiple of 8"
        ],
        [
         "M1",
         "of the three consecutive integers p - 1, p, p + 1 one is a multiple of 3, and it is not p"
        ],
        [
         "A1",
         "so (p - 1)(p + 1) is a multiple of both 3 and 8, which have no common factor, and therefore of 24"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Prove that 3 is the only prime number p for which p^2 + 2 is also prime.",
       "scheme": [
        [
         "M1",
         "if p > 3, part (a) gives p^2 + 2 = 24k + 3 = 3(8k + 1), a multiple of 3 that is greater than 3, so it is not prime"
        ],
        [
         "A1",
         "p = 2 gives 6, which is not prime, and p = 3 gives 11, which is prime, so p = 3 is the only one"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Every odd number is of the form 4k + 1 or 4k + 3, where k is an integer.\nShow that the product of any two numbers of the form 4k + 1 is also of the form 4k + 1",
       "scheme": [
        [
         "M1",
         "(4a + 1)(4b + 1) = 16ab + 4a + 4b + 1"
        ],
        [
         "A1*",
         "= 4(4ab + a + b) + 1, which is of the form 4k + 1 as 4ab + a + b is an integer, cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Use proof by contradiction to show that there are infinitely many prime numbers of the form 4k + 3\nYou may wish to consider N = 4 p_1 p_2 p_3 ... p_n - 1",
       "scheme": [
        [
         "B1",
         "assumes that there are only finitely many, p_1, p_2, ..., p_n, and lets N = 4 p_1 p_2 ... p_n - 1"
        ],
        [
         "M1",
         "N = 4(p_1 p_2 ... p_n - 1) + 3 is odd and of the form 4k + 3"
        ],
        [
         "M1",
         "if every prime factor of N were of the form 4k + 1 then, by part (c), N would be too. So N has a prime factor of the form 4k + 3"
        ],
        [
         "A1",
         "that factor must be one of p_1, p_2, ..., p_n, so it divides both N and N + 1, and therefore divides 1. This is a contradiction, so there are infinitely many"
        ]
       ]
      }
     ],
     "source": "2020 Nov P1 Q16",
     "why": "It goes one step past the proof on the specification that there are infinitely many primes.",
     "trap": "Use a different letter for each integer, and end with the conclusion for every prime."
    },
    {
     "id": "st-d47c0632e8",
     "topics": [
      "1.1.0",
      "1.2.2",
      "1.2.4"
     ],
     "title": "A chain of inequalities",
     "rank": "S",
     "marks": 13,
     "q": "",
     "parts": [
      {
       "label": "a",
       "q": "Prove that, for all real numbers a and b, a^2 + b^2 >= 2ab, and state when the two sides are equal.",
       "scheme": [
        [
         "M1",
         "a^2 + b^2 - 2ab = (a - b)^2"
        ],
        [
         "A1",
         "a square is never negative, so a^2 + b^2 >= 2ab, with equality only when a = b"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence prove that, for all real numbers a, b and c, a^2 + b^2 + c^2 >= ab + bc + ca",
       "scheme": [
        [
         "M1",
         "uses part (a) three times: a^2 + b^2 >= 2ab, b^2 + c^2 >= 2bc, c^2 + a^2 >= 2ca"
        ],
        [
         "A1",
         "the total is 2(a^2 + b^2 + c^2) >= 2(ab + bc + ca), and dividing by 2 gives the result"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Prove that, for all positive real numbers a, b and c, (a + b)(b + c)(c + a) >= 8abc",
       "scheme": [
        [
         "M1",
         "part (a) with sqrt(a) and sqrt(b) in place of a and b gives a + b >= 2 sqrt(ab)"
        ],
        [
         "M1",
         "multiplies three such inequalities, which is allowed as every side is positive"
        ],
        [
         "A1",
         "(a + b)(b + c)(c + a) >= 8 sqrt(a^2 b^2 c^2) = 8abc"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Given that a, b and c are positive real numbers with a + b + c = 1, prove that 1/a + 1/b + 1/c >= 9",
       "scheme": [
        [
         "M1",
         "writes 1/a = (a + b + c)/a = 1 + b/a + c/a, and the same for 1/b and 1/c"
        ],
        [
         "A1",
         "the total is 3 + (a/b + b/a) + (b/c + c/b) + (c/a + a/c)"
        ],
        [
         "M1",
         "a/b + b/a = (a^2 + b^2)/(ab) >= 2, by part (a), and the same for the other two brackets"
        ],
        [
         "A1",
         "the total is at least 3 + 2 + 2 + 2 = 9"
        ]
       ]
      },
      {
       "label": "e",
       "q": "Use a counter example to show that the result in part (d) is not always true if a, b and c are real numbers that are not all positive.",
       "scheme": [
        [
         "M1",
         "chooses non-zero values with sum 1 that are not all positive, for example a = -1, b = -1, c = 3"
        ],
        [
         "A1",
         "1/a + 1/b + 1/c = -1 - 1 + 1/3 = -5/3, which is less than 9"
        ]
       ]
      }
     ],
     "source": "2024 P1 Q15",
     "why": "Each part is short, but each one needs the earlier inequality to be applied to something new.",
     "trap": "A square is at least 0, not always positive."
    },
    {
     "id": "st-508cb1bdd7",
     "topics": [
      "1.1.0",
      "1.4.3"
     ],
     "title": "Remainders and squares",
     "rank": "S",
     "marks": 13,
     "q": "",
     "parts": [
      {
       "label": "a",
       "q": "Prove that when a square number is divided by 4 the remainder is 0 or 1",
       "scheme": [
        [
         "M1",
         "n = 2k gives n^2 = 4k^2, and n = 2k + 1 gives n^2 = 4k^2 + 4k + 1"
        ],
        [
         "A1",
         "these are 4(k^2), with remainder 0, and 4(k^2 + k) + 1, with remainder 1, and every integer is one of the two types"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence prove that none of the numbers 11, 111, 1111, 11111, ... is a square number.",
       "scheme": [
        [
         "M1",
         "each number is 100N + 11 for some integer N >= 0"
        ],
        [
         "A1",
         "= 4(25N + 2) + 3, so it has remainder 3 when divided by 4 and, by part (a), it is not a square"
        ]
       ]
      },
      {
       "label": "c",
       "q": "The integers a, b and c satisfy a^2 + b^2 = 4c^2\nProve that a and b are both even.",
       "scheme": [
        [
         "M1",
         "assumes that a and b are not both even, so one or both of them is odd"
        ],
        [
         "A1",
         "if exactly one is odd then, by part (a), a^2 + b^2 has remainder 1 when divided by 4, and if both are odd it has remainder 2"
        ],
        [
         "A1",
         "4c^2 has remainder 0, which is a contradiction in both cases, so a and b are both even"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Prove that if a^2 + b^2 = d^2, where a, b and d are positive integers, then at least one of a and b is a multiple of 3",
       "scheme": [
        [
         "M1",
         "if n = 3k + 1 or n = 3k + 2, then n^2 has remainder 1 when divided by 3, and if n = 3k the remainder is 0"
        ],
        [
         "M1",
         "assumes that a and b are both not multiples of 3, so a^2 + b^2 has remainder 2 when divided by 3"
        ],
        [
         "A1",
         "no square has remainder 2 when divided by 3, which is a contradiction, so the result is true"
        ]
       ]
      },
      {
       "label": "e",
       "q": "Hence prove by contradiction that there are no positive integers a, b and c, with no common factor greater than 1, for which a^2 + b^2 = 3c^2",
       "scheme": [
        [
         "M1",
         "assumes that such integers exist. The right-hand side is a multiple of 3, and from part (d) this needs a^2 and b^2 both to have remainder 0, so a and b are both multiples of 3"
        ],
        [
         "M1",
         "a = 3r and b = 3s give 9r^2 + 9s^2 = 3c^2, so c^2 = 3(r^2 + s^2)"
        ],
        [
         "A1",
         "c^2 is a multiple of 3, so c is as well and 3 divides all of a, b and c. This is a contradiction, so there are none"
        ]
       ]
      }
     ],
     "source": "2026 P1 Q15",
     "why": "Remainders are used five times, and the student has to choose what to divide by.",
     "trap": "Every case has to be covered, and 2k + 1 is odd while k + 1 may not be."
    }
   ]
  },
  {
   "key": "equations",
   "name": "Differential equations",
   "onMock": false,
   "questions": [
    {
     "id": "st-7ddf1230c4",
     "topics": [
      "1.8.6",
      "1.7.5",
      "1.7.3",
      "1.2.10"
     ],
     "title": "Emptying a cone",
     "rank": "S",
     "marks": 13,
     "q": "A container is a hollow cone with its vertex at the bottom. Water runs out through a small hole at the vertex.\nAt time t seconds the depth of the water is h cm, and the surface of the water is a circle whose radius is proportional to h.\nThe volume of water decreases at a rate that is proportional to sqrt(h).\nInitially the container is full, with h = H, and it is empty when t = T.",
     "parts": [
      {
       "label": "a",
       "q": "Show that h^(3/2) dh/dt = -c, where c is a positive constant.",
       "scheme": [
        [
         "M1",
         "V = ah^3 for some constant a > 0, so dV/dt = 3ah^2 dh/dt"
        ],
        [
         "M1",
         "dV/dt = -b sqrt(h), where b > 0 is constant"
        ],
        [
         "A1*",
         "3ah^2 dh/dt = -bh^(1/2), so h^(3/2) dh/dt = -b/(3a) = -c, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence show that h = H(1 - t/T)^(2/5)",
       "scheme": [
        [
         "M1",
         "separates and integrates: (2/5)h^(5/2) = -ct + k"
        ],
        [
         "A1",
         "k = (2/5)H^(5/2), using h = H at t = 0"
        ],
        [
         "M1",
         "h = 0 at t = T gives cT = (2/5)H^(5/2)"
        ],
        [
         "A1*",
         "h^(5/2) = H^(5/2) (1 - t/T), so h = H(1 - t/T)^(2/5), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the percentage of the time T that has passed when half the water has run out.",
       "scheme": [
        [
         "M1",
         "the volume is proportional to h^3, so (h/H)^3 = 1/2"
        ],
        [
         "M1",
         "(1 - t/T)^(6/5) = 1/2, so t/T = 1 - 2^(-5/6)"
        ],
        [
         "A1",
         "awrt 43.9%"
        ]
       ]
      },
      {
       "label": "d",
       "q": "A different container is to be used as a clock. The surface of the water is a circle of radius r cm when the depth is h cm, and water runs out through a hole at the bottom at a rate that is proportional to sqrt(h), as before.\nFind how r must depend on h if the depth is to decrease at a constant rate.",
       "scheme": [
        [
         "M1",
         "dV/dh = pi r^2, so pi r^2 dh/dt = -b sqrt(h)"
        ],
        [
         "M1",
         "dh/dt is constant, so r^2 is proportional to h^(1/2)"
        ],
        [
         "A1",
         "r is proportional to h^(1/4)"
        ]
       ]
      }
     ],
     "source": "2023 P2 Q11",
     "why": "No numbers are given for the cone, and the last part runs the differential equation backwards to design a shape.",
     "trap": "Proportional needs a constant. Write it down, with a minus sign as the depth is falling."
    },
    {
     "id": "st-ce8015c9c5",
     "topics": [
      "1.8.6",
      "1.7.5",
      "1.7.4",
      "1.3.0"
     ],
     "title": "Two families of curves",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nA curve lies in the region x > 0, y > 0. The tangent to the curve at the point P(x, y) meets the x-axis at the point T, and O is the origin.",
     "parts": [
      {
       "label": "a",
       "q": "Show that T has x-coordinate x - y/(dy/dx)",
       "scheme": [
        [
         "M1",
         "the gradient of the tangent is y/(x - x_T), and it equals dy/dx"
        ],
        [
         "A1*",
         "x - x_T = y/(dy/dx), so x_T = x - y/(dy/dx)"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Given that OT is always one third of the x-coordinate of P, show that y^2 = Cx^3, where C is a positive constant.",
       "scheme": [
        [
         "M1",
         "x - y/(dy/dx) = x/3, so dy/dx = (3y)/(2x)"
        ],
        [
         "M1",
         "separates: ∫ (1/y) dy = ∫ 3/(2x) dx"
        ],
        [
         "A1",
         "ln y = (3/2) ln x + k"
        ],
        [
         "A1*",
         "2 ln y = 3 ln x + 2k, so y^2 = e^(2k) x^3 = Cx^3, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "A second family of curves is such that, wherever a curve from the second family meets a curve from the first family, the two curves cross at right angles. Find an equation for the second family of curves.",
       "scheme": [
        [
         "M1",
         "the gradients multiply to give -1, so dy/dx = -(2x)/(3y)"
        ],
        [
         "M1",
         "∫ 3y dy = ∫ (-2x) dx"
        ],
        [
         "A1",
         "(3/2)y^2 = -x^2 + k, so 2x^2 + 3y^2 = A, where A is a positive constant"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the equation of the curve from each family that passes through (1, 1), and show that these two curves do not meet again for x > 0, y > 0",
       "scheme": [
        [
         "B1",
         "y^2 = x^3 and 2x^2 + 3y^2 = 5"
        ],
        [
         "M1",
         "2x^2 + 3x^3 = 5, so (x - 1)(3x^2 + 5x + 5) = 0"
        ],
        [
         "A1",
         "3x^2 + 5x + 5 has discriminant 25 - 60 < 0, so x = 1 is the only solution and the curves meet only at (1, 1)"
        ]
       ]
      }
     ],
     "source": "2019 P2 Q14",
     "why": "The differential equation comes from a geometric property, and the second one from the first.",
     "trap": "The constant goes in when you integrate, not at the end."
    },
    {
     "id": "st-e53ab66e5d",
     "topics": [
      "1.8.6",
      "1.2.9",
      "1.2.2",
      "1.2.10"
     ],
     "title": "Fishing a lake",
     "rank": "S",
     "marks": 14,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe number of fish in a lake, P thousand, t years after fishing begins is modelled by\ndP/dt = (1/10)(P(10 - P) - H)\nwhere the constant H measures how heavily the lake is fished.",
     "parts": [
      {
       "label": "a",
       "q": "Given that H = 16, show that dP/dt = (1/10)(P - 2)(8 - P), and find the values of P for which the number of fish would stay constant.",
       "scheme": [
        [
         "M1",
         "10P - P^2 - 16 = -(P^2 - 10P + 16)"
        ],
        [
         "A1*",
         "= -(P - 2)(P - 8) = (P - 2)(8 - P), which gives the result"
        ],
        [
         "B1",
         "P = 2 and P = 8"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Given that H = 16 and that P = 4 when t = 0, show that P = (8e^(0.6t) + 4)/(e^(0.6t) + 2)",
       "scheme": [
        [
         "B1",
         "1/((P - 2)(8 - P)) = (1/6)(1/(P - 2) + 1/(8 - P))"
        ],
        [
         "M1",
         "(1/6)(ln(P - 2) - ln(8 - P)) = t/10 + k, where t = 0 and P = 4 give k = (1/6) ln(1/2)"
        ],
        [
         "M1",
         "(P - 2)/(8 - P) = (1/2)e^(0.6t)"
        ],
        [
         "A1*",
         "2P - 4 = 8e^(0.6t) - Pe^(0.6t), so P = (8e^(0.6t) + 4)/(e^(0.6t) + 2), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Given instead that H = 16 and that P = 1 when t = 0, find how long it takes for the lake to have no fish left, giving your answer to the nearest month.",
       "scheme": [
        [
         "M1",
         "P < 2, so the integral uses ln(2 - P): (2 - P)/(8 - P) = (1/7)e^(0.6t)"
        ],
        [
         "M1",
         "P = 0 gives e^(0.6t) = 7/4"
        ],
        [
         "A1",
         "t = (5/3) ln(7/4) = 0.933 years, so 11 months"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Find the greatest value of H for which a constant number of fish is possible.\nProve that, if H is greater than this and there are P_0 thousand fish at the start, there will be no fish left after at most (10P_0)/(H - 25) years.",
       "scheme": [
        [
         "M1",
         "dP/dt = (1/10)(25 - H - (P - 5)^2)"
        ],
        [
         "A1",
         "this can be zero only if H <= 25, so the greatest value is H = 25"
        ],
        [
         "M1",
         "if H > 25 then, since (P - 5)^2 >= 0, dP/dt <= -(H - 25)/10 for every P"
        ],
        [
         "A1",
         "so after t years P is at most P_0 - (H - 25)t/10, which reaches 0 when t = (10P_0)/(H - 25), so there are no fish left by then"
        ]
       ]
      }
     ],
     "source": "2024 P2 Q12",
     "why": "The same equation gives survival or extinction depending on the start, and the modulus in the logs changes with it. The last part bounds the time without solving the equation.",
     "trap": "8 - P integrates to -ln(8 - P), and the log changes when P is less than 2."
    },
    {
     "id": "st-9dec939af3",
     "topics": [
      "1.8.6",
      "1.7.5",
      "1.6.1",
      "1.1.0"
     ],
     "title": "When should the milk go in?",
     "rank": "S",
     "marks": 12,
     "q": "A cup of coffee is in a room whose temperature is R °C. The temperature of the coffee, y °C, decreases at a rate that is proportional to the difference between y and R.\nTime t is measured in minutes.",
     "parts": [
      {
       "label": "a",
       "q": "Form a differential equation for y, and show that y = R + (A - R)e^(-kt), where A is the temperature of the coffee when t = 0 and k is a positive constant.",
       "scheme": [
        [
         "B1",
         "dy/dt = -k(y - R), with k > 0"
        ],
        [
         "M1",
         "∫ 1/(y - R) dy = ∫ (-k) dt"
        ],
        [
         "A1",
         "ln(y - R) = -kt + c, since y > R"
        ],
        [
         "A1*",
         "t = 0 and y = A give c = ln(A - R), so y = R + (A - R)e^(-kt), cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "When milk at M °C is added, the temperature of the mixture is 0.9 x (temperature of the coffee) + 0.1M\nTwo people each have a cup of coffee at 90 °C in a room at 20 °C, and each has milk at 5 °C. Black coffee would cool from 90 °C to 55 °C in 10 minutes. The value of k is the same with or without milk.\nAnna adds milk at once and then waits 10 minutes. Bob waits 10 minutes and then adds milk. Find the final temperature of each drink.",
       "scheme": [
        [
         "B1",
         "55 = 20 + 70e^(-10k), so e^(-10k) = 1/2"
        ],
        [
         "M1",
         "Anna: the mixture starts at 0.9(90) + 0.1(5) = 81.5, so it finishes at 20 + 61.5(1/2)"
        ],
        [
         "A1",
         "50.75 °C"
        ],
        [
         "B1",
         "Bob: 0.9(55) + 0.1(5) = 50 °C"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Prove that, whatever the starting temperature of the coffee, the value of k and the waiting time, adding the milk at once gives the hotter drink whenever the milk is colder than the room.",
       "scheme": [
        [
         "M1",
         "with E = e^(-kt), adding milk at once gives R + (0.9A + 0.1M - R)E"
        ],
        [
         "M1",
         "adding it afterwards gives 0.9(R + (A - R)E) + 0.1M"
        ],
        [
         "A1",
         "the difference is 0.1R - 0.1M - 0.1RE + 0.1ME = 0.1(R - M)(1 - E)"
        ],
        [
         "A1",
         "M < R and 0 < E < 1, so this is positive, which proves the result"
        ]
       ]
      }
     ],
     "source": "2024 P1 Q14",
     "why": "The final proof removes every number, and the algebra has to collapse to a product whose sign is clear.",
     "trap": "Write the complete model y = ..., and give temperatures with units."
    },
    {
     "id": "st-a395baeb96",
     "topics": [
      "1.8.6",
      "1.8.7",
      "1.7.2",
      "1.2.8",
      "1.8.0"
     ],
     "title": "A curve trapped between two values",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nThe curve C satisfies the differential equation\ndy/dx = (y ln x)/x^2, x > 0, y > 0\nand passes through the point (1, 1).",
     "parts": [
      {
       "label": "a",
       "q": "Find ∫ (ln x)/x^2 dx",
       "scheme": [
        [
         "M1",
         "by parts with u = ln x and dv/dx = x^(-2): -(1/x) ln x + ∫ (1/x)(1/x) dx"
        ],
        [
         "A1",
         "-(1/x) ln x + ∫ x^(-2) dx"
        ],
        [
         "A1",
         "-(ln x)/x - 1/x + c"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Hence show that an equation of C is y = e^{1 - (1 + ln x)/x}",
       "scheme": [
        [
         "M1",
         "separates: ∫ (1/y) dy = ∫ (ln x)/x^2 dx"
        ],
        [
         "A1",
         "ln y = -(1 + ln x)/x + c"
        ],
        [
         "dM1",
         "x = 1 and y = 1 give 0 = -1 + c, so c = 1 (needs the M1 for separating)"
        ],
        [
         "A1*",
         "y = e^{1 - (1 + ln x)/x}, cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Prove that, for x >= 1, every point of C satisfies 1 <= y < e",
       "scheme": [
        [
         "M1",
         "dy/dx = (y ln x)/x^2 is positive for x > 1, so y increases from its value 1 at x = 1"
        ],
        [
         "A1",
         "so y >= 1 for x >= 1"
        ],
        [
         "A1",
         "for x >= 1, (1 + ln x)/x > 0, so the power of e is less than 1 and y < e"
        ]
       ]
      },
      {
       "label": "d",
       "q": "A second curve satisfies the same differential equation and passes through the point (1, 3). Describe fully the single transformation that maps C onto the second curve.",
       "scheme": [
        [
         "M1",
         "x = 1 and y = 3 give c = 1 + ln 3, so y = 3e^{1 - (1 + ln x)/x}"
        ],
        [
         "A1",
         "stretch parallel to the y-axis, scale factor 3"
        ]
       ]
      }
     ],
     "source": "2022 P2 Q14",
     "why": "The solution needs integration by parts, and is then bounded from the differential equation rather than from a sketch.",
     "trap": "Find the constant before removing the logs, as e^c then multiplies the whole of the right-hand side."
    }
   ]
  }
 ]
};
