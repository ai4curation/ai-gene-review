% A ligand that diffuses from fixed source cells, on a hexagonal sheet, for rdc
% (https://github.com/ihh/rdc). Rates are illustrative, in arbitrary units.
%
% c(N, Cell): N = 0..7 units of free ligand at the site, and what sits there:
%   gap       no cell (ligand still passes)
%   src       makes the ligand
%   other     neither makes nor senses it
%   rcv(A)    has the receptor; A = 1 when its target gene is on
% simulate.py puts two facts in front: signal(S), where S = 0 cuts the signal, and
% loss(L), the rate at which ligand is lost, which sets how far it gets.
%
% Range: a unit hops to each of 6 neighbours at rate 4, so D = 6 (spacing^2 per
% unit time), and it is lost at rate 0.5 by default, so the decay length is sqrt(6/0.5) = 3.5
% cell spacings. The target needs two units at once, so it falls off faster.
world(hex).
cell(c(N, A)) :- between(0, 7, N), kind(A).
kind(gap). kind(src). kind(other). kind(rcv(0)). kind(rcv(1)).

c(N, A) + c(M, B) => c(N1, A) + c(M1, B) @ R :-
    N > 0, M < 7, N1 is N - 1, M1 is M + 1, R is 4.0 * N.
c(N, A) => c(N1, A) @ R :- N > 0, N1 is N - 1, loss(L), R is L * N.
c(N, src) => c(N1, src) @ 40.0 :- N < 7, N1 is N + 1.

% THE PLANTED SIGNAL: ligand at the site switches the target on (0.02 is a leak).
c(N, rcv(0)) => c(N, rcv(1)) @ R :- signal(S), R is 0.02 + 0.3 * S * N * (N - 1).
c(N, rcv(1)) => c(N, rcv(0)) @ 0.5.

color(c(_, src), '#eb6834'). color(c(_, rcv(1)), '#2a78d6').
color(c(_, rcv(0)), '#b7d3f6'). color(c(_, other), '#dddddd'). color(c(_, gap), '#000000').
init(c(0, rcv(0)), 1).
