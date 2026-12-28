"""Questions left out of the Pure mock bank, and labels put right (28 Dec 2026, docs/mock-bank/real-layouts.md).

Run by gen.py after every module, so the modules stay as they were written."""
import re

# could not come up: outside the 9MA0 specification, or a puzzle that no paper has set
OFF_SPEC = {
    'fh_fp_harder': 'spec 1.7.0 asks for sin x, cos x and small whole-number powers from first principles, not roots',
    'fb_deduce_ineq': 'e^x against x^e and the like: the question it names is a surd quotient',
    'fg_iter_converge_proof': 'convergence proved from the size of g\'(x)',
    'mks_iter_fail': 'failure explained from the size of g\'(x)',
    'fg_nr_sqrt_proof': 'a proof that Newton-Raphson overestimates a square root',
    'fc_exp_equal_powers': 'a 6-mark proof hung on a 2-mark question',
}
# fair practice, but no paper sets it: Skill drills, so they stay out of papers
DRILLS = {
    'fd_sim_cubes',
    'mks_rt_eq',       # sec x = 3 on its own, with 4 marks
    'mks_lg_eval',     # values of logs (mks_lg_combo stays: B papers on logs need it)
    'mks_sd_x',        # a surd with no setting (mks_sd_square stays, for the same reason)
    'mks_ix_base', 'mks_e_eq',       # one-line equations
}
# fair questions with a different shape from the real one they named: the spec point is the source
SPEC = {
    'fa_tangent_kite': 'Spec 3.2 with 5.1 (two tangents to a circle and an arc)',
    'fb_gp_trig': 'Spec 4.4 with 5.6 (a geometric series with a trig ratio)',
    'mkB144_infinity_n': 'Spec 4.4 with 6.5 (sum to infinity, then the number of terms)',
    'mkB184_root_two_step': 'Spec 8.5 (a given substitution, plain numerator)',
}
# the one version in each family that has the real paper's own numbers: it would spoil the paper
SAME_NUMBERS = {
    'mk155_rform_seq': ('cos x,   cos x + sin x,   cos x + 2 sin x', 'S₉'),
    'mk163_ab': ('log_2(x + 8)',),
    'mk110_cases': ('(n + 1)^3 - n^3',),
    'mk175_mint': ('radius 5 mm', '4 minutes later', 'is 3 mm'),
    'mk175_cuboid': ('20 m by 10 m', '5 m.'),
    'mk175_deflate': ('radius of the balloon is 40 cm',),
    'mk186_delay': ('3V/((2t - 1)(t + 1))',),
    'mk186_coaster': ('H cos(0.25t)/40',),
    'mk186_logistic': ('V(25 - V)/10',),
}

def text(it): return '\n'.join([it['q']] + [p['q'] for p in it.get('parts', [])])

def fix(items):
    out, copies = [], {k: 0 for k in SAME_NUMBERS}
    for it in items:
        tpl = it.get('tpl')
        if tpl in OFF_SPEC: continue
        if tpl in SAME_NUMBERS and all(s in text(it) for s in SAME_NUMBERS[tpl]):
            copies[tpl] += 1
            continue
        if tpl in DRILLS: it['style'] = 'skill'
        if tpl in SPEC: it['source'] = SPEC[tpl]
        # "layout of 2023 P1 Q12" often named a question on another topic: the spec point is the true source
        it['source'] = re.sub(r'; (?:"[^"]*" )?layout of .*\)$', ')', it.get('source') or '') or it.get('source')
        out.append(it)
    assert all(n == 1 for n in copies.values()), copies
    return out
