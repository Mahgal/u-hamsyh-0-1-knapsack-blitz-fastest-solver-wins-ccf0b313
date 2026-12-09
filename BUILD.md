# BUILD — 0/1 Knapsack Blitz

- Official API rechecked 2026-12-09: free entry, status open,
  accepting, deadline 2026-12-11T22:00:00Z.
- Kit RULES.txt read in full, including the four case bounds
  (n*W, n*total value, n<=30, everything fits) and the hidden
  test shapes with their 1-1.6s caps. Entries read /input/<id>.in
  and write /output/<id>.out; stdin/stdout are not used.
- Solver written by hand: per-case cheapest exact method among
  capacity DP (same-weight pruning), value DP, meet in the
  middle (dominated-pair prune), and the all-fit sum. Slice
  comprehensions keep inner DP loops at list speed.
- Evidence: 4 public examples byte-identical (practice about
  0.1s locally); 300 random cases vs brute force agree;
  synthetic brief-shaped worst cases 0.01-0.27s each locally.
- Repository created after the 2026-12-08T08:28:40Z opening.
