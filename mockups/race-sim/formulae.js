/* What the formula booklet window shows: the parts of the A level Maths booklet, set with KaTeX. [heading, [[note, TeX], ...]] */
window.FORMULAE = [
  ['Pure', [
    ['Mensuration', [['Surface area of a sphere', 'S=4\\pi r^2'], ['Curved surface of a cone', 'S=\\pi r\\times\\text{slant height}']]],
    ['Arithmetic series', [['', 'S_n=\\tfrac12n(a+l)=\\tfrac12n\\left[2a+(n-1)d\\right]']]],
    ['Binomial series', [['', '(a+b)^n=a^n+\\binom n1a^{n-1}b+\\binom n2a^{n-2}b^2+\\dots+\\binom nra^{n-r}b^r+\\dots+b^n\\quad(n\\in\\mathbb N)'], ['', '\\text{where }\\binom nr={}^nC_r=\\dfrac{n!}{r!(n-r)!}'], ['', '(1+x)^n=1+nx+\\dfrac{n(n-1)}{1\\times2}x^2+\\dots\\quad(|x|<1,\\ n\\in\\mathbb R)']]],
    ['Logarithms and exponentials', [['', '\\log_ax=\\dfrac{\\log_bx}{\\log_ba}'], ['', 'e^{x\\ln a}=a^x']]],
    ['Geometric series', [['', 'S_n=\\dfrac{a(1-r^n)}{1-r}'], ['', 'S_\\infty=\\dfrac a{1-r}\\quad\\text{for }|r|<1']]],
    ['Trigonometric identities', [['', '\\sin(A\\pm B)=\\sin A\\cos B\\pm\\cos A\\sin B'], ['', '\\cos(A\\pm B)=\\cos A\\cos B\\mp\\sin A\\sin B'], ['', '\\tan(A\\pm B)=\\dfrac{\\tan A\\pm\\tan B}{1\\mp\\tan A\\tan B}'], ['', '\\sin A+\\sin B=2\\sin\\dfrac{A+B}2\\cos\\dfrac{A-B}2'], ['', '\\sin A-\\sin B=2\\cos\\dfrac{A+B}2\\sin\\dfrac{A-B}2'], ['', '\\cos A+\\cos B=2\\cos\\dfrac{A+B}2\\cos\\dfrac{A-B}2'], ['', '\\cos A-\\cos B=-2\\sin\\dfrac{A+B}2\\sin\\dfrac{A-B}2']]],
    ['Small angle approximations', [['', '\\sin\\theta\\approx\\theta\\qquad\\cos\\theta\\approx1-\\dfrac{\\theta^2}2\\qquad\\tan\\theta\\approx\\theta'], ['', '\\text{where }\\theta\\text{ is measured in radians}']]]]],
  ['Calculus', [
    ['Differentiation, first principles', [['', "f'(x)=\\lim_{h\\to0}\\dfrac{f(x+h)-f(x)}h"]]],
    ['Differentiation', [['', '\\tan kx\\ \\to\\ k\\sec^2kx'], ['', '\\sec kx\\ \\to\\ k\\sec kx\\tan kx'], ['', '\\cot kx\\ \\to\\ -k\\operatorname{cosec}^2kx'], ['', '\\operatorname{cosec}kx\\ \\to\\ -k\\operatorname{cosec}kx\\cot kx'], ['', "\\dfrac{f(x)}{g(x)}\\ \\to\\ \\dfrac{f'(x)g(x)-f(x)g'(x)}{(g(x))^2}"]]],
    ['Integration (+ constant)', [['', '\\sec^2kx\\ \\to\\ \\tfrac1k\\tan kx'], ['', '\\tan kx\\ \\to\\ \\tfrac1k\\ln|\\sec kx|'], ['', '\\cot kx\\ \\to\\ \\tfrac1k\\ln|\\sin kx|'], ['', '\\operatorname{cosec}kx\\ \\to\\ -\\tfrac1k\\ln|\\operatorname{cosec}kx+\\cot kx|'], ['', '\\sec kx\\ \\to\\ \\tfrac1k\\ln|\\sec kx+\\tan kx|'], ['', '\\displaystyle\\int u\\,\\dfrac{dv}{dx}\\,dx=uv-\\int v\\,\\dfrac{du}{dx}\\,dx']]],
    ['Numerical methods', [['Trapezium rule', '\\displaystyle\\int_a^by\\,dx\\approx\\tfrac12h\\{(y_0+y_n)+2(y_1+\\dots+y_{n-1})\\}'], ['', '\\text{where }h=\\dfrac{b-a}n'], ['Newton-Raphson', "x_{n+1}=x_n-\\dfrac{f(x_n)}{f'(x_n)}"]]]]],
  ['Statistics', [
    ['Probability', [['', "P(A')=1-P(A)"], ['', 'P(A\\cup B)=P(A)+P(B)-P(A\\cap B)'], ['', 'P(A\\cap B)=P(A)P(B|A)'], ['', "P(A|B)=\\dfrac{P(B|A)P(A)}{P(B|A)P(A)+P(B|A')P(A')}"]]],
    ['Standard deviation', [['', '\\sqrt{\\dfrac{\\sum(x-\\bar x)^2}n}=\\sqrt{\\dfrac{\\sum x^2}n-\\bar x^2}']]],
    ['Discrete distributions', [['Binomial, B(n, p)', 'P(X=x)=\\binom nxp^x(1-p)^{n-x}\\quad\\mu=np\\quad\\sigma^2=np(1-p)']]],
    ['Sampling distributions', [['For a sample from N(μ, σ²)', '\\dfrac{\\bar X-\\mu}{\\sigma/\\sqrt n}\\sim N(0,1)']]]]],
  ['Mechanics', [
    ['Constant acceleration', [['', 'v=u+at'], ['', 's=ut+\\tfrac12at^2'], ['', 's=vt-\\tfrac12at^2'], ['', 'v^2=u^2+2as'], ['', 's=\\tfrac12(u+v)t'], ['With vectors', '\\mathbf v=\\mathbf u+\\mathbf at\\qquad\\mathbf r=\\mathbf ut+\\tfrac12\\mathbf at^2']]]]]
];
