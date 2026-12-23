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
  },
  {
   "key": "differentiation",
   "name": "Differentiation",
   "onMock": true,
   "questions": [
    {
     "id": "st-3c2c0252c4",
     "topics": [
      "1.7.0",
      "1.6.1",
      "1.8.0"
     ],
     "title": "First principles without a formula",
     "rank": "S",
     "marks": 12,
     "q": "The function f is defined for all real x, is never zero, and satisfies\nf(x + h) = f(x) f(h) for all real x and h\nGiven also that (f(h) - 1)/h -> 3 as h -> 0",
     "parts": [
      {
       "label": "a",
       "q": "Show that f(0) = 1",
       "scheme": [
        [
         "M1",
         "puts h = 0: f(x) = f(x) f(0)"
        ],
        [
         "A1*",
         "f(x) is not zero, so dividing by f(x) gives f(0) = 1"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Use differentiation from first principles to show that f'(x) = 3f(x)",
       "scheme": [
        [
         "M1",
         "(f(x + h) - f(x))/h = (f(x) f(h) - f(x))/h"
        ],
        [
         "A1",
         "= f(x) x (f(h) - 1)/h"
        ],
        [
         "A1*",
         "as h -> 0 this tends to f(x) x 3, so f'(x) = 3f(x), cso"
        ]
       ]
      },
      {
       "label": "c",
       "q": "By differentiating f(x) e^(-3x), prove that f(x) = e^(3x)",
       "scheme": [
        [
         "M1",
         "d/dx (f(x) e^(-3x)) = f'(x) e^(-3x) - 3f(x) e^(-3x)"
        ],
        [
         "A1",
         "= 3f(x) e^(-3x) - 3f(x) e^(-3x) = 0, so f(x) e^(-3x) is a constant"
        ],
        [
         "A1*",
         "at x = 0 the constant is f(0) = 1, so f(x) = e^(3x), cso"
        ]
       ]
      },
      {
       "label": "d",
       "q": "The function g is defined for all real x and satisfies\ng(x + h) = g(x) + g(h) + 4xh for all real x and h\nGiven that g(h)/h -> 5 as h -> 0, find g(x).",
       "scheme": [
        [
         "M1",
         "(g(x + h) - g(x))/h = (g(h) + 4xh)/h = g(h)/h + 4x"
        ],
        [
         "A1",
         "as h -> 0, g'(x) = 5 + 4x"
        ],
        [
         "M1",
         "g(x) = 5x + 2x^2 + c, and x = h = 0 gives g(0) = 2g(0), so g(0) = 0"
        ],
        [
         "A1",
         "g(x) = 2x^2 + 5x"
        ]
       ]
      }
     ],
     "why": "There is no expression to expand. The limit has to be taken using only the rule the function obeys."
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
         "x^2 - 2x^2 + 4x^2 = 12, so x^2 = 4"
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
     "why": "The condition \"normal passes through O\" has to be turned into algebra, then used again to bound a second expression."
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
     "why": "An angle property proved from a derivative, then a geometric series made of distances along the spiral."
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
     "why": "The rate itself has to be maximised, so a connected-rates answer becomes the thing you differentiate."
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
     "why": "A minimum answers a question about a maximum, and then the whole thing is repeated with letters."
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
     "why": "Counting normals becomes counting the roots of a cubic with two letters in it."
    },
    {
     "id": "st-227e5f88e4",
     "topics": [
      "1.7.3",
      "1.7.2",
      "1.6.3",
      "1.1.0",
      "1.2.6"
     ],
     "title": "Which is bigger?",
     "rank": "S",
     "marks": 12,
     "q": "In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\nf(x) = (ln x)/x, x > 0",
     "parts": [
      {
       "label": "a",
       "q": "Find f'(x), and hence show that f(x) <= 1/e for all x > 0",
       "scheme": [
        [
         "M1",
         "f'(x) = (x(1/x) - ln x)/x^2"
        ],
        [
         "A1",
         "f'(x) = (1 - ln x)/x^2"
        ],
        [
         "A1*",
         "f is increasing for 0 < x < e and decreasing for x > e, so the greatest value of f is f(e) = 1/e, cso"
        ]
       ]
      },
      {
       "label": "b",
       "q": "Without using a calculator to evaluate either number, determine which of e^pi and pi^e is greater.",
       "scheme": [
        [
         "M1",
         "pi is not e, so f(pi) < f(e): (ln pi)/pi < 1/e"
        ],
        [
         "A1",
         "e ln pi < pi, so ln(pi^e) < ln(e^pi) and e^pi is greater"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Find the set of values of the constant k for which the equation ln x = kx has exactly two real roots.",
       "scheme": [
        [
         "M1",
         "the roots are where y = f(x) meets the line y = k"
        ],
        [
         "A1",
         "f(x) -> 0 from above as x -> ∞, and f(x) -> -∞ as x -> 0"
        ],
        [
         "A1",
         "0 < k < 1/e"
        ]
       ]
      },
      {
       "label": "d",
       "q": "Prove that a = 2, b = 4 is the only solution of a^b = b^a in which a and b are positive integers with a < b.",
       "scheme": [
        [
         "M1",
         "taking logs, b ln a = a ln b, so f(a) = f(b)"
        ],
        [
         "A1",
         "f increases up to x = e and then decreases, so a < e < b and a = 1 or a = 2"
        ],
        [
         "A1",
         "a = 1 gives f(b) = 0, so b = 1, which is not greater than a"
        ],
        [
         "A1",
         "a = 2: f is decreasing for x > e, so f(b) = f(2) for at most one b > e, and 2^4 = 4^2 shows that it is b = 4"
        ]
       ]
      }
     ],
     "why": "One graph has to answer a comparison, a root count and a proof about integers."
    },
    {
     "id": "st-cfc8333f27",
     "topics": [
      "1.7.3",
      "1.5.3",
      "1.5.5"
     ],
     "title": "An inverse sine that turns back",
     "rank": "S",
     "marks": 10,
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
         "A1",
         "f'(x) = 2/sqrt(1 - x^2) for 0 < x < 1/sqrt(2), and f'(x) = -2/sqrt(1 - x^2) for 1/sqrt(2) < x < 1"
        ]
       ]
      },
      {
       "label": "c",
       "q": "Hence, or otherwise, solve the equation f(x) = pi/3",
       "scheme": [
        [
         "M1",
         "with x = sin theta, 0 < theta < pi/2, f(x) = arcsin(sin 2theta), which is 2theta up to theta = pi/4 and pi - 2theta after that"
        ],
        [
         "A1",
         "2theta = pi/3 gives x = 1/2"
        ],
        [
         "A1",
         "pi - 2theta = pi/3 gives theta = pi/3, so x = sqrt(3)/2"
        ]
       ]
      }
     ],
     "why": "The square root of a square hides a modulus. Missing it loses half the function and one of the two answers."
    },
    {
     "id": "st-fd2fe0fc3f",
     "topics": [
      "1.7.0",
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
     "why": "The constant is never given. The trick is to eliminate k by treating kx as one number."
    }
   ]
  }
 ]
};
