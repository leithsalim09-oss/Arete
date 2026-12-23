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
         "∫ 2 sin^2 theta dtheta = ∫ (1 - cos 2theta) dtheta = theta - (1/2) sin 2theta"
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
     "why": "The inverse function has to be read as an area against the y-axis, with no hint that this is the way in."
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
         "by parts again: ∫ 2e^(-x) cos 2x dx = -2e^(-x) cos 2x - ∫ 4e^(-x) sin 2x dx"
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
     "why": "Parts twice that comes back to itself, areas that change sign, then a geometric series built from the integral."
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
         "2 [2t^3 - 2t^5/5] from 0 to sqrt(3) = 2(6 sqrt(3) - (18 sqrt(3))/5)"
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
     "why": "A self-crossing curve, the shortcut y = tx, and limits in t that run backwards."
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
         "by parts: [x ln x - x] from 1 to 2"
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
     "why": "The limit of a sum has to be built rather than recognised, and the last part hides the same sum inside a product."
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
         "(1/n) [ln u - ln(u + 1)] from u = 1 to u = a^n"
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
         "A1",
         "this is less than 2 for every a > 1 and ln is an increasing function, so I_3(a) < (1/3) ln 2"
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
     "why": "The power is a letter throughout, so the substitution, the partial fractions and the logs all have to be done in general."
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
     "marks": 10,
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
         "(3k - 2)(k + 2) = 0"
        ],
        [
         "A1",
         "k = 2/3 only, since 0 < k < 2"
        ]
       ]
      }
     ],
     "why": "The limit alpha is never found as an angle: everything has to be carried through sin alpha = k/2."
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
         "by parts again: I = [e^u sin u - e^u cos u] from 0 to pi - I"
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
         "[x cos(ln x)] from 1 to e^(pi/4)"
        ],
        [
         "A1",
         "(1/sqrt(2)) e^(pi/4) - 1 oe"
        ]
       ]
      }
     ],
     "why": "Part (d) only opens up if you spot the partner of the derivative used in (c)."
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
         "multiplies top and bottom by cos x: int_0^(pi/4) cos x/(cos x + sin x) dx = I"
        ],
        [
         "A1",
         "pi/8 + (1/4) ln 2"
        ]
       ]
      }
     ],
     "why": "Neither integral can be done alone. The last part looks like partial fractions but that route is not on the specification."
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
         "(x - p) is a repeated factor: (x - p)^2 (x + 2p) = 0"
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
         "(p^4/4 - 3p^4/2 + 2p^4) - (4p^4 - 6p^4 - 4p^4) = 3p^4/4 + 6p^4"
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
     "why": "All in terms of p, a repeated factor to spot, and a geometric series that comes from the geometry."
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
         "∫ (2 + 2 cos 2theta) dtheta = 2theta + sin 2theta"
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
     "why": "No substitution is given and nothing says the two curves meet twice. The last part needs the picture: a different curve sets each end of the range."
    }
   ]
  }
 ]
};
