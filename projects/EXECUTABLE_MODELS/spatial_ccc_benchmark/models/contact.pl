% Notch-Delta lateral inhibition on a hexagonal sheet, for rdc
% (https://github.com/ihh/rdc). Rates are illustrative, in arbitrary units.
%
% n(D, H) is one cell. D = 1: Delta-high (it can send). H = 1: Notch target
% genes such as HES1 are on (it has received). `gap` is a site with no cell.
% simulate.py puts the fact  signal(S).  in front; S = 0 cuts the signal.
world(hex).
cell(gap).
cell(n(D, H)) :- bit(D), bit(H).
bit(0). bit(1).

% THE PLANTED SIGNAL: each touching Delta-high neighbour switches HES on.
% The 0.02 is a leak that needs no neighbour.
n(D, 0) => n(D, 1) @ R :- tally(n(1, _), N), signal(S), R is 0.02 + 5.0 * S * N.
% HES switches off by itself.
n(D, 1) => n(D, 0) @ 1.0.
% HES represses Delta in the same cell; without HES, Delta comes back.
n(1, 1) => n(0, 1) @ 5.0.
n(0, 0) => n(1, 0) @ 0.1.

color(gap, '#000000'). color(n(1, 0), '#eb6834'). color(n(0, 1), '#2a78d6').
color(n(0, 0), '#dddddd'). color(n(1, 1), '#8a5ab5').
init(n(0, 0), 1).
