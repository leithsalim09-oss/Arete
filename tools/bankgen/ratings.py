"""The starting rating of every generated question, by template and its difficulty label ("tpl:label").

The ratings are on the app's grade scale (data.js A.GRADES and papers.js GRADE_R):
  D 1250, C 1400, B 1550, A 1700, A* 1900, S 2050.
Calibration (December 2026): Leith's school class tests (Y2, 40 marks in 50 min: trig solves, R cos,
identity proofs, substitution "show that", a hypothesis test, a pulley) sit at about B to A, 1550 to 1700.
So roughly:
  ~1150-1250  one step, recall, 1-2 marks (D and below)
  ~1300-1450  routine single method, AS level (C)
  ~1500-1600  a standard A level exam question, one method over several steps (B)
  ~1650-1750  methods combined, a "show that", modelling with interpretation (A)
  ~1800-1950  the last questions of a real paper: insight, long chains, awkward algebra (A*)
  ~2000-2100  the hardest real-exam style questions (S)
Each question then gets a small fixed nudge (+-40, from its id) so the ratings form a spread, not steps.
A template missing here falls back to its label (LABEL below) and gen.py prints it, so add it."""

LABEL = {'easy': 1250, 'standard': 1450, 'hard': 1650, 'exam': 1850, 'stretch': 2250}

R = {
    # 1.1.0 Methods of proof
    'proof_consec:standard': 1350, 'proof_consec:hard': 1600, 'proof_exhaust:easy': 1300, 'proof_counter:easy': 1200,
    'proof_contra:exam': 1750, 'proof_contra:easy': 1300, 'proof_contra:standard': 1550, 'proof_ineq:standard': 1400,
    'proof_odd:hard': 1550, 'proof_sq3:exam': 1850, 'proof_sq3:hard': 1700,
    # 1.2.0 Indices
    'ind_form:easy': 1200, 'ind_split:standard': 1350, 'ind_eq:standard': 1400, 'ind_eval:easy': 1150, 'ind_sub:hard': 1500, 'ind_show:standard': 1400,
    # 1.2.1 Surds
    'surd_simp:easy': 1150, 'surd_rat:hard': 1450, 'surd_rat:standard': 1350, 'surd_eq:hard': 1500, 'surd_geo:standard': 1400,
    # 1.2.2 Quadratics
    'q_cts:standard': 1350, 'q_disc:hard': 1550, 'q_disc:standard': 1450, 'q_hidden:hard': 1500, 'q_hidden:standard': 1400, 'q_model:hard': 1550,
    # 1.2.3 Simultaneous equations
    'sim_lq:standard': 1350, 'sim_circle:hard': 1450, 'sim_tangent:exam': 1650,
    # 1.2.4 Inequalities
    'ineq_quad:easy': 1300, 'ineq_both:standard': 1400, 'ineq_k:exam': 1650, 'ineq_region:standard': 1450, 'ineq_frac:exam': 1700,
    # 1.2.5 Polynomials
    'poly_factor:standard': 1400, 'poly_rem:hard': 1550, 'poly_div:easy': 1250, 'poly_sketch:easy': 1250,
    # 1.2.6 Graphs of functions
    'mod_eq:hard': 1650, 'mod_ineq:standard': 1400, 'recip_inter:standard': 1450, 'prop:easy': 1200,
    # 1.2.7 Composite and inverse functions
    'comp_inv:standard': 1500, 'comp_inv:hard': 1600, 'comp_solve:standard': 1400, 'inv_graph:hard': 1650,
    # 1.2.8 Transformations
    'transf:easy': 1450, 'transf_fn:standard': 1550, 'transf_vertex:hard': 1550,
    # 1.2.9 Partial fractions
    'pf_lin:easy': 1300, 'pf_lin:standard': 1450, 'pf_rep:hard': 1600, 'pf_improper:exam': 1700, 'pf_series:exam': 1700,
    # 1.2.10 Functions in modelling
    'model_profit:standard': 1450, 'model_exp_fn:hard': 1650, 'model_mod:exam': 1850,
    # 1.3.0 Straight lines
    'sl_perp:standard': 1350, 'sl_area:hard': 1500, 'sl_basic:easy': 1200, 'sl_model:standard': 1400,
    # 1.3.1 Circles
    'circ_cts:easy': 1250, 'circ_tangent:standard': 1450, 'circ_diam:standard': 1350, 'circ_k:exam': 1700, 'circ_line:exam': 1800, 'circ_tri:hard': 1650,
    # 1.3.2 Parametric equations
    'par_cart:easy': 1300, 'par_cart:hard': 1650, 'par_cart:standard': 1450, 'par_points:standard': 1450, 'par_area:exam': 1850,
    # 1.3.3 Parametric modelling
    'pm_ball:hard': 1650, 'pm_track:exam': 1900, 'pm_line:standard': 1500,
    # 1.4.0 Binomial expansion
    'bin_exp:easy': 1300, 'bin_unknown:hard': 1500, 'bin_unknown2:exam': 1700, 'bin_approx:standard': 1450, 'bin_product:hard': 1550, 'bin_const:exam': 1650,
    # 1.4.1 Sequences
    'seq_rec:easy': 1250, 'seq_unknown:standard': 1450, 'seq_period:standard': 1400, 'seq_period:hard': 1550, 'seq_nth:easy': 1250,
    # 1.4.2 Sigma notation
    'sig_ap:easy': 1350, 'sig_gp:standard': 1450, 'sig_inf:hard': 1450, 'sig_write:standard': 1400, 'sig_mix:exam': 1650, 'sig_find_n:hard': 1550,
    # 1.4.3 Arithmetic series
    'ap_two:standard': 1450, 'ap_proof:standard': 1600, 'ap_ctx:exam': 1750, 'ap_show:hard': 1600,
    # 1.4.4 Geometric series
    'gp_two:standard': 1450, 'gp_inf:hard': 1650, 'gp_n:exam': 1750, 'gp_proof:standard': 1600, 'gp_ctx:exam': 1750,
    # 1.4.5 Sequences in modelling
    'sm_loan:hard': 1800, 'sm_ap:standard': 1550, 'sm_bounce:exam': 1900,
    # 1.4.6 Binomial expansion (rational n)
    'br_exp:standard': 1550, 'br_exp:hard': 1650, 'br_approx:exam': 1650, 'br_pf:exam': 1750, 'br_unknown:exam': 1850,
    # 1.5.0 Trig ratios, sine/cosine rule, radians
    'cos_rule:standard': 1400, 'amb:hard': 1600, 'sector:standard': 1400, 'sector:easy': 1300, 'sector_find:exam': 1750,
    # 1.5.1 Small angles
    'small:hard': 1650, 'small:standard': 1550, 'small_poly:exam': 1850, 'small_ctx:hard': 1700,
    # 1.5.2 Exact values and graphs
    'exact:easy': 1200, 'graph_tr:standard': 1350, 'graph_period:easy': 1200, 'graph_k:hard': 1500,
    # 1.5.3 Reciprocal and inverse trig
    'recip_solve:standard': 1450, 'recip_quad:hard': 1700, 'inverse:hard': 1550, 'inverse_dom:standard': 1550,
    # 1.5.4 Trig identities (AS)
    'id_quad:hard': 1550, 'id_tan:standard': 1500, 'id_show:standard': 1550, 'id_tan2:standard': 1450,
    # 1.5.5 Compound and double angles, R cos
    'harm:exam': 1800, 'harm:hard': 1700, 'dbl_exact:standard': 1550, 'add_exact:standard': 1500, 'add_solve:exam': 1750,
    'dbl_solve:hard': 1650, 'dbl_solve:exam': 1700,
    # 1.5.6 Solving trig equations
    'solve_shift:standard': 1400, 'solve_shift:hard': 1550, 'solve_rad:standard': 1500, 'solve_quad:hard': 1550, 'solve_hence:exam': 1850,
    # 1.5.7 Trig proof
    'tproof:standard': 1550, 'tproof:exam': 1800, 'tproof:easy': 1400, 'tproof:hard': 1700, 'tproof_hence:exam': 1950, 'tproof_contra:exam': 1950,
    # 1.5.8 Trig modelling
    'tide:hard': 1650, 'wheel:exam': 1850, 'harm_ctx:exam': 1900,
    # 1.6.0 Exponentials
    'exp_sketch:easy': 1250, 'exp_grad:standard': 1400, 'exp_inter:hard': 1600,
    # 1.6.1 Exponential models
    'exp_model:standard': 1500, 'exp_model_find:hard': 1650,
    # 1.6.2 Logarithms
    'log_eval:easy': 1200, 'log_solve_basic:easy': 1200, 'log_ln:standard': 1300,
    # 1.6.3 Laws of logarithms
    'laws_single:easy': 1300, 'laws_solve:hard': 1550, 'laws_change:exam': 1720, 'laws_express:standard': 1450,
    # 1.6.4 Exponential equations
    'expeq_one:easy': 1300, 'expeq_two:hard': 1550, 'expeq_quad:exam': 1650, 'expeq_quad:hard': 1600, 'expeq_e:exam': 1750,
    # 1.6.5 Log graphs
    'loggraph_pow:hard': 1650, 'loggraph_exp:exam': 1800,
    # 1.6.6 Exponential modelling
    'half_life:hard': 1650, 'compare_models:exam': 1700, 'growth_rate:hard': 1550,
    # 1.7.0 Differentiation basics
    'fp_poly:standard': 1550, 'fp_trig:exam': 1720, 'second_deriv:standard': 1450, 'inflection:hard': 1650,
    # 1.7.1 Standard derivatives
    'diff_powers:easy': 1250, 'diff_std:standard': 1350, 'diff_ax:hard': 1500, 'diff_tangent:standard': 1450,
    # 1.7.2 Applications
    'opt_box:standard': 1550, 'opt_box:exam': 1750, 'incr:standard': 1450, 'incr_proof:hard': 1550, 'rates:exam': 1750, 'rates:hard': 1650,
    # 1.7.3 Chain, product, quotient
    'chain:easy': 1250, 'chain:standard': 1350, 'product:standard': 1450, 'quotient:standard': 1450, 'mixed_stat:exam': 1600,
    'quotient_show:hard': 1600, 'dxdy:exam': 1700,
    # 1.7.4 Implicit and parametric differentiation
    'implicit:hard': 1700, 'implicit:standard': 1600, 'implicit_stat:exam': 1950, 'param_tangent:hard': 1650, 'param_tangent:standard': 1550,
    'param_stat:exam': 1700,
    # 1.7.5 Forming differential equations
    'de_form:standard': 1500, 'de_form:easy': 1400, 'de_connect:exam': 1900, 'de_verify:standard': 1500,
    # 1.8.0 Integration basics
    'ft_curve:standard': 1400, 'ft_basic:easy': 1200, 'ft_split:standard': 1350,
    # 1.8.1 Standard integrals
    'std_int:standard': 1500, 'std_rev_chain:standard': 1400, 'std_trig_id:hard': 1650, 'std_ln:hard': 1650,
    # 1.8.2 Definite integrals and area
    'def_eval:easy': 1300, 'def_find_k:standard': 1400, 'area_curve_line:hard': 1550, 'area_cross:exam': 1700, 'area_exp:hard': 1550,
    # 1.8.3 Integration as the limit of a sum
    'limsum:standard': 1500, 'limsum2:hard': 1650,
    # 1.8.4 Parts and substitution
    'parts:hard': 1700, 'parts:standard': 1600, 'subst:exam': 1800, 'subst:hard': 1750, 'subst_show:exam': 1950, 'mixed_method:exam': 1900,
    # 1.8.5 Integrating partial fractions
    'pf_int:hard': 1700, 'pf_indef:standard': 1600, 'pf_improper_int:exam': 1950,
    # 1.8.6 Differential equations
    'de_sep:hard': 1700, 'de_model:exam': 1900, 'de_logistic:exam': 1900, 'de_tank:exam': 1850,
    # 1.9.0 Locating roots
    'cos_change:easy': 1250, 'cos_fail:standard': 1450, 'cos_upper:hard': 1550, 'cos_more:standard': 1400,
    # 1.9.1 Iteration
    'iterate:standard': 1500, 'iter_diag:standard': 1450, 'iter_fail:hard': 1650,
    # 1.9.2 Newton-Raphson
    'nr:standard': 1550, 'nr_fail:hard': 1550,
    # 1.9.3 Trapezium rule
    'trap:standard': 1450, 'trap_err:hard': 1550,
    # 1.9.4 Numerical methods in modelling
    'nm_ctx:exam': 1850, 'nm_area:hard': 1650, 'nm_ctx2:hard': 1750,
    # 1.10.0 - 1.10.4 Vectors
    'vbasics:easy': 1150, 'vparallel:standard': 1350,
    'vmag:easy': 1250, 'vangle:standard': 1350, 'v3dangle:hard': 1450,
    'vops:hard': 1550, 'vgeo:exam': 1850, 'vgeo2:standard': 1450, 'vops_par:standard': 1450, 'vops_mag:easy': 1350, 'vops_sub:hard': 1500,
    'vpos:standard': 1500, 'vpara:hard': 1500,
    'vtri:exam': 1750, 'vforce:hard': 1600, 'vcollinear:standard': 1450,
    # 2.1.0 Sampling
    'strat:easy': 1200, 'method:easy': 1250, 'syst:standard': 1300, 'census:easy': 1150,
    # 2.2.0 Data presentation
    'histo:standard': 1450, 'boxplot:standard': 1400, 'cumfreq:standard': 1400,
    # 2.2.1 Correlation and regression
    'reg_interp:standard': 1400, 'reg_log:exam': 1750, 'pmcc_interp:easy': 1250,
    # 2.2.2 Measures of location and spread
    'summ:standard': 1400, 'coding:hard': 1550, 'combine:exam': 1800, 'freqtable:easy': 1250,
    # 2.2.3 Outliers and cleaning
    'outl_sd:easy': 1250, 'outl_clean:standard': 1450, 'outl_iqr:standard': 1300,
    # 2.3.0 Venn diagrams and independence
    'venn_ind:standard': 1450, 'venn_find:hard': 1600, 'mutex:easy': 1300,
    # 2.3.1 Tree diagrams and conditional probability
    'tree:standard': 1450, 'twoway:easy': 1350, 'cond_venn:hard': 1650,
    # 2.3.2 Discrete distributions
    'dist_k:standard': 1400, 'dice_model:easy': 1250, 'assump:standard': 1300, 'dist_table:hard': 1500, 'dist_two:standard': 1400,
    # 2.4.0 Binomial distribution
    'bin_probs:standard': 1400, 'bin_ctx:hard': 1600, 'bin_n:exam': 1700,
    # 2.4.1 Normal distribution
    'norm_p:standard': 1350, 'norm_inv:standard': 1450, 'norm_find:exam': 1800, 'norm_approx:exam': 1700, 'norm_ctx:hard': 1650,
    # 2.4.2 Choosing a distribution
    'select:easy': 1250, 'select_check:hard': 1550, 'select_points:standard': 1450,
    # 2.5.0 Hypothesis testing language
    'lang:standard': 1500, 'lang_pmcc:exam': 1600, 'lang_words:easy': 1200,
    # 2.5.1 Binomial hypothesis tests
    'btest:exam': 1650, 'btest:hard': 1600, 'btest2:exam': 1750,
    # 2.5.2 Normal hypothesis tests
    'ntest:exam': 1700, 'ntest_cr:hard': 1700, 'ntest_n:exam': 1900,
    # 3.6.0 Units
    'si:easy': 1100, 'si_derived:easy': 1150, 'si_calc:standard': 1250,
    # 3.7.0 Kinematics language
    'lang_dist:easy': 1100, 'lang_speed:standard': 1250, 'lang_vec:standard': 1450,
    # 3.7.1 Graphs of motion
    'vt_graph:standard': 1400, 'vt_find:hard': 1550, 'st_graph:easy': 1200,
    # 3.7.2 Constant acceleration
    'suvat:easy': 1200, 'suvat_two:exam': 1700, 'vert:hard': 1550, 'suvat_nth:exam': 1800,
    # 3.7.3 Variable acceleration
    'calc_v:standard': 1450, 'calc_dist:exam': 1650, 'calc_vec:hard': 1600, 'calc_acc:hard': 1550,
    # 3.7.4 Projectiles
    'proj:hard': 1700, 'proj:standard': 1550, 'proj_speed:exam': 1650, 'proj_tri:exam': 1950, 'proj_vec:hard': 1550,
    # 3.8.0 Forces and equilibrium
    'equil:hard': 1550, 'const_vel:easy': 1250, 'first_law_words:easy': 1150, 'equil_slope:standard': 1450, 'equil_vec:standard': 1350,
    # 3.8.1 F = ma
    'f_ma:easy': 1200, 'lift:standard': 1450, 'f_vec:hard': 1550, 'brake:standard': 1400,
    # 3.8.2 Weight and gravity
    'weight:easy': 1100, 'drop:standard': 1350, 'g_value:easy': 1200, 'hang:easy': 1050, 'up_resist:exam': 1650,
    # 3.8.3 Connected particles
    'pulley:standard': 1600, 'table_pulley:hard': 1750, 'tow:standard': 1550,
    # 3.8.4 Resolving forces
    'resultant:hard': 1550, 'resultant_vec:standard': 1450, 'incline_smooth:standard': 1450,
    # 3.8.5 Friction
    'fric_horiz:hard': 1650, 'fric_horiz:standard': 1450, 'fric_incline:exam': 1750, 'fric_limit:exam': 1800, 'fric_mu:standard': 1500,
    # 3.9.0 Moments
    'beam_supports:standard': 1450, 'beam_tilt:exam': 1750, 'beam_nonuni:hard': 1600, 'ladder:exam': 2000, 'moment_simple:easy': 1250,
}


P3 = ('ps_', 'mx_', 'tws_', 'twm_')  # Paper 3 kinds, 26 Dec 2026
FLOORS = [0, 1100, 1250, 1400, 1550, 1700, 1900, 2050]  # the grade floors in grades.js


def rating(it):
    """starting rating for one generated question, with its +-40 nudge"""
    key = it['tpl'] + ':' + it['difficulty']
    base = R.get(key)
    if base is None:
        print('no rating for', key, '- using its label')
        base = LABEL.get(it['difficulty'], 1500)
    if it['tpl'] == 'mixed_stat':
        # the template mixes kinds: a 5-mark xe^-x or x^2 e^x is B, x ln x a little higher, e^ax / x (quotient rule) is A
        q = it['q']
        base = 1750 if ('/x' in q and 'e^' in q) else 1650 if 'ln(x)' in q else 1600
    nudge = int(it['id'][:4], 16) % 81 - 40
    if not it['topic'].startswith('1.') and not it['tpl'].startswith(P3): return base + nudge
    # Pure and the Paper 3 kinds written from the real papers: the kind sets the grade, so the nudge never carries a question over a grade line (26 Dec 2026)
    lo = max(f for f in FLOORS if f <= base); hi = min([f for f in FLOORS if f > base] + [9999]) - 1
    return min(max(base + nudge, lo), hi)
