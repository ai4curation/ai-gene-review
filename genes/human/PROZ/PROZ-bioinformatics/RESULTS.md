# PROZ catalytic-triad check

## Question

UniProt's CAUTION for human protein Z (PROZ, P22891) states that it "has lost two of
the essential catalytic residues and therefore lacks protease activity", but does not
say which two. GOA nevertheless annotates PROZ with `GO:0004252` serine-type
endopeptidase activity and `GO:0006508` proteolysis, by IBA and by InterPro2GO. To
judge those rows the specific residues are needed, and the project's rules require a
pseudoenzyme argument to carry `residue_claims` with checked positions rather than an
assertion.

## Method

`triad_check.py` aligns the PROZ sequence against its closest annotated paralogue,
coagulation factor X (F10, P00742), whose catalytic triad is annotated with `ACT_SITE`
features, and reads off what PROZ carries at the aligned columns. Both sequences are
read from the UniProt flat files already committed in the gene folders; nothing is
fetched and no result is written into the script. Alignment is Biopython's global
pairwise aligner with BLASTP scoring.

F10 was chosen because the PANTHER tree extract (`PROZ-phylo.yaml`) names it as the
nearest of the PAINT seeds behind the `GO:0004252` row — "The nearest, UniProtKB:P00742
(HUMAN), joins PROZ at PTN008611905 … 33% identity over 375 aligned columns". So the
comparison is against the very paralogue the propagated annotation came through.

## Result

```
F10  length: 488; annotated ACT_SITE positions: [276, 322, 419]
PROZ length: 400
alignment score: 492; aligned blocks: 10

F10 triad position -> PROZ equivalent
  F10 H276: PROZ K218
  F10 D322: PROZ D261
  F10 S419: PROZ M352
```

**Two of the three catalytic residues are absent, and the third is retained:**

| role | F10 | PROZ | status |
|---|---|---|---|
| general base (His) | His276 | **Lys218** | lost |
| orienting acid (Asp) | Asp322 | **Asp261** | retained |
| nucleophile (Ser) | Ser419 | **Met352** | lost |

The nucleophilic serine is the residue that attacks the scissile carbonyl; without it
no acyl-enzyme intermediate can form, so the loss is not a partial impairment but an
abolition of the chemistry. The histidine that deprotonates it is gone too.

All three positions were confirmed against the real sequence with
`ai-gene-review sequence-read residues human PROZ K218 D261 M352`:

```
- Residue 218 of UniProtKB:P22891 (sequence version 2) is K; claimed K: matches the sequence.
  UniProt features: DOMAIN 175-400 (Peptidase S1); DISULFID 203-219; HELIX 217-220.
- Residue 261 of UniProtKB:P22891 (sequence version 2) is D; claimed D: matches the sequence.
  UniProt features: DOMAIN 175-400 (Peptidase S1).
- Residue 352 of UniProtKB:P22891 (sequence version 2) is M; claimed M: matches the sequence.
  UniProt features: DOMAIN 175-400 (Peptidase S1).
```

All three lie inside the annotated Peptidase S1 domain (175-400), so this is loss within
a retained fold rather than absence of the domain.

## Interpretation

This independently identifies the two residues UniProt's CAUTION refers to, and the
pattern — base and nucleophile gone, orienting acid kept — is the signature of a
pseudo-protease that retains the fold for binding while having lost catalysis. It is
consistent with what protein Z is known to do: it has no protease activity of its own and
instead acts as a cofactor, binding SERPINA10 through its C-terminal pseudocatalytic
domain and localising it, via the Gla domain, to the phospholipid surface where factor Xa
is assembled, so the inhibitor is delivered to the protease.

## Caveats

- A pairwise alignment at 33% identity places columns approximately; the conclusion rests
  on two independent lines agreeing — the alignment and UniProt's own curated CAUTION —
  rather than on the alignment alone.
- The analysis shows the residues are absent. That the protein therefore lacks activity is
  UniProt's curated inference (`ECO:0000305`), not something measured here.
