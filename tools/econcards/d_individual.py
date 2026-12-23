from kit import *

TOPIC = 'Individual economic decision making'
SLUG = 'individual-decision-making'
T = 'behavioural'

CARDS = [
    B('What does traditional economic theory assume about consumers?', 'Consumers are rational: they have full information and choose to maximise their utility.', 'econ', 'def', T),
    B('Define marginal utility.', 'The extra satisfaction gained from consuming one more unit of a good.', 'econ', 'def', T),
    B('State the law of diminishing marginal utility and what it explains.', 'Each extra unit consumed gives less extra satisfaction than the one before. It explains why the demand curve slopes downwards: consumers buy more only at a lower price.', 'econ', 'def', T),
    B('Define bounded rationality.', 'People try to make rational choices but are limited by the information they have, their ability to process it and the time available.', 'econ', 'def', T),
    B('Define bounded self-control.', 'People lack the self-control to act in their own long-term interest, so they overconsume goods like junk food and undersave for retirement.', 'econ', 'def', T),
    B('Define a rule of thumb.', 'A simple shortcut used to make a decision quickly instead of working out the best choice. Example: always buying the same brand.', 'econ', 'def', T, 'biases'),
    B('Define anchoring.', 'When people rely too heavily on the first piece of information they see. Example: a high original price makes a discount look like a bargain.', 'econ', 'def', T, 'biases'),
    B('Define availability bias.', 'When people judge how likely an event is by how easily examples come to mind. Example: buying travel insurance after a news story about a plane crash.', 'econ', 'def', T, 'biases'),
    B('How do social norms affect decisions?', 'People copy what others around them do, so behaviour depends on what is seen as normal. Example: recycling more when told most neighbours recycle.', 'econ', 'def', T, 'biases'),
    B('How do altruism and fairness challenge the rational consumer model?', 'People give money to charity and reject offers they see as unfair even when this leaves them worse off, so they do not act only in their own self-interest.', 'econ', 'def', T),
    B('Define choice architecture.', 'The way choices are presented to people, which affects the decisions they make.', 'econ', 'def', T, 'nudges'),
    B('Define a nudge.', 'A change in choice architecture that steers people towards a better choice while every option stays available and incentives barely change.', 'econ', 'def', T, 'nudges'),
    B('Define default choice and give a UK example.', 'The option that applies if a person does nothing. Example: workplace pension auto-enrolment from 2012, where workers are enrolled unless they opt out.', 'econ', 'def', T, 'nudges'),
    B('Define restricted choice and mandated choice.', 'Restricted choice limits the number of options to make deciding easier. Mandated choice forces people to make a decision, such as stating whether they want to be an organ donor.', 'econ', 'def', T, 'nudges'),
    B('UK example of changing the default to nudge behaviour.', 'Organ donation in England became opt-out in May 2020, so adults are treated as donors unless they record a decision not to be.', 'econ', 'example', T, 'nudges'),
    S('Explain how rules of thumb and irrationality can affect consumers\' demand for goods and services. [15 marks]',
      ['Traditional theory assumes rational consumers who maximise utility with full information',
       'Bounded rationality: consumers lack the time and information, so they use rules of thumb',
       'Rules of thumb such as buying the usual brand make demand less responsive to price, so PED is lower',
       'Anchoring: a high reference price makes consumers demand more of a discounted good',
       'Availability bias: recent vivid events raise demand for goods like insurance',
       'Social norms: consumers buy what others buy, so demand for fashionable goods rises',
       'Bounded self-control: demand for demerit goods such as junk food is higher than is in consumers\' interest',
       'Firms use framing and choice architecture to exploit these biases and raise demand'],
      'econ', 'exam', T, 'twin-2019-p1-q09'),
]
