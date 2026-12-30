% Dictyostelium extracellular cAMP relay on a lattice, for rdc
% (https://github.com/ihh/rdc). Hand-written from the module
% modules/dicty_extracellular_camp_relay.yaml; NOT generated from it.
%
% A site is c(CAMP, Cell): 0..7 units of extracellular cAMP, and at most one
% amoeba, which does not move. Rates are illustrative, in arbitrary units.
%
% run.py prepends the scenario: an active(Element) fact for each module
% element that is not knocked out, and the rates of the two OFF switches.

cell(c(N, A)) :- between(0, 7, N), amoeba(A).
amoeba(none). amoeba(rest). amoeba(on). amoeba(ref(K)) :- between(1, 8, K).

% PHYSICS (not in the module): extracellular cAMP diffuses.
c(N, A) + c(M, B) => c(N1, A) + c(M1, B) @ R :-
    N > 0, M < 7, N1 is N - 1, M1 is M + 1, R is 4.0 * N.

% camp_reception: secreted cAMP above a threshold switches a resting cell on.
c(N, rest) => c(N, on) @ 4.0 :-
    N >= 2, active(car1_activity), active(galpha2_activity).

% aca_activation, and its PROVIDES_INPUT_FOR edge back to camp_reception:
% an activated cell makes and secretes cAMP.
c(N, on) => c(N1, on) @ 24.0 :-
    N < 7, N1 is N + 1, active(crac_activity), active(aca_activity).

% camp_degradation -| camp_reception: PdsA removes extracellular cAMP.
c(N, A) => c(N1, A) @ R :-
    N > 0, N1 is N - 1, R is 1.0 * N, active(pdsa_activity).

% camp_degradation -| aca_activation: RegA switches a cell off again, and so
% may a second mechanism, receptor adaptation, that the module does not have.
% One clause, not two: this rdc revision counts two one-cell reactions with the
% same outcome and the same rate only once.
c(N, on) => c(N, ref(8)) @ R :-
    rega_reset(A), receptor_reset(B), R is A + B, R > 0.

% NOT IN THE MODULE: a switched-off cell needs time before it can respond.
c(N, ref(K)) => c(N, ref(K1)) @ 0.4 :- K > 1, K1 is K - 1.
c(N, ref(1)) => c(N, rest) @ 0.4.

color(c(_, on), '#ffd166').
color(c(_, ref(_)), '#2a6f97').
color(c(N, rest), C) :- nth0(N, ['#0d1b2a','#1b2f33','#29433c','#375745','#456b4e','#537f57','#619360','#6fa769'], C).
color(c(_, none), '#000000').
init(c(0, rest), 1).
% Brushes for rdc's viewer: a dab of cAMP starts a wave; bare ground blocks one.
palette(c(7, rest)). palette(c(0, none)).
