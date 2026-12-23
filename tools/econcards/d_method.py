from kit import *

TOPIC = 'Economic methodology and the economic problem'
SLUG = 'methodology'
T = 'method'

_F = 'font-family="Inter, sans-serif"'
_ppf = {'type': 'svg', 'alt': 'Production possibility frontier between capital goods and consumer goods: point A on the frontier is productively efficient, point U inside shows unemployed resources, point X outside cannot be reached now, and PPF2 shows economic growth',
        'svg': ('<svg viewBox="0 0 380 290" xmlns="http://www.w3.org/2000/svg">'
                '<line x1="56" y1="246" x2="56" y2="14" stroke="#8DA3AB" stroke-width="1.5"/><line x1="56" y1="246" x2="360" y2="246" stroke="#8DA3AB" stroke-width="1.5"/>'
                f'<text x="12" y="130" fill="#8DA3AB" font-size="12" {_F} transform="rotate(-90 12 130)" text-anchor="middle">Capital goods</text>'
                f'<text x="208" y="276" fill="#8DA3AB" font-size="12" {_F} text-anchor="middle">Consumer goods</text>'
                '<path d="M56 70 Q230 70 250 246" fill="none" stroke="#E7EEF0" stroke-width="2.4"/>'
                '<path d="M56 30 Q290 30 320 246" fill="none" stroke="#B9ADFF" stroke-width="2.4"/>'
                f'<text x="236" y="236" fill="#E7EEF0" font-size="13" {_F} text-anchor="end">PPF1</text><text x="314" y="236" fill="#B9ADFF" font-size="13" {_F} text-anchor="end">PPF2</text>'
                '<circle cx="192" cy="114" r="4.5" fill="#F0A89F"/><circle cx="130" cy="180" r="4.5" fill="#F0A89F"/><circle cx="250" cy="92" r="4.5" fill="#F0A89F"/>'
                f'<text x="198" y="106" fill="#F7D6CF" font-size="13" {_F}>A</text><text x="138" y="174" fill="#F7D6CF" font-size="13" {_F}>U</text><text x="258" y="86" fill="#F7D6CF" font-size="13" {_F}>X</text>'
                '</svg>')}

CARDS = [
    B('Define scarcity.', 'Unlimited wants but limited resources to satisfy them, so choices must be made.', 'econ', 'def', T),
    B('Define opportunity cost.', 'The value of the next best alternative given up when a choice is made.', 'econ', 'def', T),
    S('Name the four factors of production and the reward each earns.', ['Land earns rent', 'Labour earns wages', 'Capital earns interest', 'Enterprise earns profit'], 'econ', 'recall', T),
    B('What are the three basic economic questions?', 'What to produce, how to produce it and for whom to produce it.', 'econ', 'def', T),
    B('What is the difference between a positive and a normative statement?', 'A positive statement is a factual claim that can be tested with evidence. A normative statement is a value judgement about what ought to be, which cannot be tested.', 'econ', 'def', T),
    B('Why is economics a social science rather than a natural science?', 'It studies human behaviour, which cannot be tested in controlled experiments, so economists build models that assume other things stay the same.', 'econ', 'def', T),
    S('With the help of a diagram, explain what a production possibility frontier shows.',
      ['The PPF shows the maximum combinations of two goods an economy can produce with its resources and technology',
       'Point A on the frontier is productively efficient: all resources are fully used',
       'Point U inside the frontier shows unemployed resources',
       'Point X outside cannot be reached with current resources',
       'Moving along the frontier shows the opportunity cost of producing more of one good',
       'An outward shift from PPF1 to PPF2 shows economic growth'], 'econ', 'diagram', T, dia=_ppf),
    B('Why is every point on a PPF productively efficient but not every point allocatively efficient?', 'Every point on the frontier uses all resources fully, but only one point produces the combination of goods that best matches what consumers want.', 'econ', 'def', T),
]
