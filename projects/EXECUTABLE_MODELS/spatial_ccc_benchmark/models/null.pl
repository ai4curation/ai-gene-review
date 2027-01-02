% No signalling: cells keep fixed types and only their positions change. For rdc
% (https://github.com/ihh/rdc). simulate.py starts it from the shuffled cells of
% a signalling run, so the mix of types matches, and puts one fact in front:
%   mode(mixed).   neighbours swap places: types end up in random order
%   mode(clonal).  a cell divides into a neighbour's place: daughters keep the
%                  type, so types form patches although nobody signals
world(hex).
cell(gap).
cell(t(K)) :- between(0, 3, K).
t(A) + t(B) => t(B) + t(A) @ 1.0 :- mode(mixed), A =\= B.
t(A) + t(B) => t(A) + t(A) @ 1.0 :- mode(clonal), A =\= B.
color(gap, '#000000'). color(t(0), '#dddddd'). color(t(1), '#eb6834').
color(t(2), '#2a78d6'). color(t(3), '#b7d3f6').
init(t(0), 1).
