# KCNJ6 (GIRK2, P48051): variant placement and structural context

Reproduce with `uv run analyze_kcnj6.py` in this folder (inline dependencies; network needed).
Inputs: `variants.yaml` (literature variants with sources). Outputs:
`results/kcnj6_variant_analysis.json`, `results/clinvar_kcnj6.tsv`, `results/gnomad_missense.tsv`.
Downloads are cached in `data/` (git-ignored). Run on 2026-11-26 against UniProt P48051 (sequence
version 1), PDB 3SYA, 3SYO, 4KFM (biological assemblies), AlphaFold DB AF-P48051-F1 (v6), ClinVar,
and gnomAD v4 (`gnomad_r4`, ENST00000609713). Every number below is read from the JSON output.

## 1. Residue numbering: human versus mouse

All experimental GIRK2 structures and nearly all functional work use mouse Kcnj6 (P48542, 425 aa).
A global alignment of human P48051 (423 aa) to mouse P48542 gives 98.35% identity with a constant
offset: mouse residue number = human residue number + 2 at all 423 aligned positions.
There are seven substitutions, all in the cytoplasmic domains (T258S, M311I, L342M, S375N, L379V,
L404P, Q407L in human-to-mouse form); the transmembrane and pore regions are identical.
So mouse weaver G156S is human G154S, and mouse L173R is human L171R.
The reference residue of every literature variant matches P48051 (T152, G154, L171).

## 2. Where the disease variants sit

| Variant | Mouse residue | UniProt feature | Sequence context |
|---|---|---|---|
| p.Thr152del | T154 | pore-forming intramembrane 151-157; selectivity filter motif 152-157 | IETET[T]IGYGY |
| p.Gly154Ser, p.Gly154Cys, p.Gly154Arg | G156 | same | TETTI[G]YGYRV |
| p.Leu171Arg | L173 | transmembrane helix M2 (167-188) | EGIIL[L]LIQSV |

The selectivity filter is T152-I153-G154-Y155-G156 (human numbering).
T152, I153, G154 and G156 are identical in all seven other human Kir channels examined
(KCNJ3, KCNJ5, KCNJ9, KCNJ2, KCNJ11, KCNJ1, KCNJ10); position 155 is Tyr in all but KCNJ11 (Phe).
L171 is Leu in five of the seven, Phe in KCNJ3 and Val in KCNJ2.

## 3. Geometry in the experimental structures

Values are from the tetramer of PDB 3SYA (mouse GIRK2 with PIP2); 3SYO (apo) and 4KFM (with G
beta-gamma) agree within 0.8 A. Distances to the pore axis use the four-fold axis fitted through the
centroids of equivalent C-alpha atoms. Residues are named in human numbering.

- **T152** lines the pore: its side chain comes within 3.1 A of the axis and its atoms are 3.2 A from
  two K+ ions in the filter. It contacts T152 and I153 of the neighbouring subunits.
  Deleting it removes one of the five filter positions and shifts every later filter residue by one.
- **G154** has C-alpha 4.8 A from the axis and backbone atoms 3.4 A from a K+ ion. Its backbone
  dihedrals are phi +47, psi +59 (left-handed region), a conformation that glycine adopts readily and
  beta-branched or bulky residues do not. A virtual C-beta built on G154 lies 2.8 A from the
  I153 CG2 atom and 3.1 A from the I153 carbonyl oxygen of the neighbouring subunit, and 3.3 A from the
  Y155 ring of that subunit. Any side chain at 154 therefore clashes with the adjacent subunit's
  filter, which is a structural reason for a widened, non-selective filter. Serine, cysteine and
  arginine all add this clash; arginine also adds a charge next to the ion path.
- **L171** is not pore-lining: its C-alpha is 14.5 A from the axis and its nearest atom 11.8 A.
  It sits on M2 facing the pore helix of the neighbouring subunit, within 3.6 A of I147, 4.7 A of
  L144 and 4.0 A of the filter residue Y155 of that subunit; E148 of the same neighbour is 6.2 A away
  (5.6 A in 4KFM). L171R therefore puts a charged side chain into the hydrophobic contact that holds
  the neighbouring pore helix and filter in place, within reach of E148. This agrees with the
  homology-model proposal of an Arg171-Glu148 interaction (PMID:29852244) and explains how a
  residue outside the filter can abolish selectivity.
- None of the five variant positions contacts PIP2, the Na+ site, or G beta-gamma (no partner-chain
  or ligand contacts within 4 A in 3SYA or 4KFM other than filter K+ ions).

AlphaFold pLDDT is above 93 at all variant positions (96.6 at 152, 93.3 at 154, 96.4 at 171), so
the human model is reliable there. The N-terminal 89 residues (mean 61.1) and the C-terminal
disordered tail 390-423 (mean 57.8), which carries the PDZ-binding motif, are low-confidence.

## 4. ClinVar

ClinVar holds 152 small variants named on NM_002240 (230 records for the gene including large
copy-number variants). Only four are pathogenic or likely pathogenic, and they are exactly the
literature variants: p.Thr152del (Pathogenic), p.Gly154Ser, p.Gly154Arg and p.Leu171Arg (Likely
pathogenic). p.Gly154Cys has no pathogenic classification in this set. Three further missense variants carry
conflicting classifications of pathogenicity (p.Asp15Asn, p.Pro276Leu, p.Leu404Pro); all three are in
the cytoplasmic domains, none in the pore. All four lie in the filter or
M2. The 70 missense variants of uncertain significance are spread over the cytoplasmic and
extracellular regions (19 N-terminal, 32 C-terminal, 13 extracellular loops, 5 transmembrane, 1 in
the filter: p.Thr152Ile). All nine truncating variants (nonsense or frameshift) are classified as of
uncertain significance; none is pathogenic.

## 5. gnomAD

gnomAD v4 constraint for KCNJ6: pLI 0.995, LOEUF 0.46 (9 observed versus 34.2 expected
loss-of-function variants), missense observed/expected 0.44 (236 versus 531.3), missense Z 5.46.
The gene is constrained against both classes. Of 257 distinct missense variants with a non-zero
allele count, the fraction of positions hit is lowest in the pore helix plus filter (6 of 19
positions, 0.32) and M2 (7 of 22, 0.32) and highest in the N-terminal domain (55 of 89, 0.62).
No missense variant is seen at T152 or L171. At G154 a single allele of p.Gly154Cys is present.
Within the filter (150-157) only I153T (2 alleles), G154C (1) and Y157H (1) occur.

## 6. Interpretation

1. Disease variants cluster in a 20-residue stretch that forms the K+ selectivity filter and its
   supporting M2 contact. They do not touch the G beta-gamma, PIP2 or Na+ sites. This is a
   pore-property mechanism, not a regulatory-site mechanism.
2. The pattern is that of altered function, not loss of function: no truncating variant is
   classified pathogenic, although the gene is loss-of-function constrained. That fits the functional
   data (non-selective, constitutively open channels for mouse G156S, human G154C and mouse L173R)
   and the mouse genetics (weaver is semidominant and severe; the Girk2 null is viable and
   morphologically normal). Constraint against loss of function shows that reduced dosage is selected
   against, but it does not show that haploinsufficiency causes Keppen-Lubinsky syndrome.
3. The single gnomAD allele of p.Gly154Cys agrees with the mild phenotype reported for that variant
   and argues against treating all substitutions at G154 as equivalent.
4. Not computed here: effects on surface expression or heteromer assembly, and any energetic
   prediction of filter stability. Functional data exist for G154S (mouse weaver and the human
   channel, PMID:35411015), G154C (PMID:43080660), L171R (as mouse L173R, PMID:29852244) and the
   deletion (as mouse T154del, PMID:34881429). No functional data were found for p.Gly154Arg; its
   mechanism is inferred from its position.

## 7. Expression and mouse-knockout figures behind the lipodystrophy question

Reproduce with `uv run expression_check.py` (output `results/kcnj6_expression_check.json`). Run on
2026-12-05 against the GTEx Portal API v2 (dataset `gtex_v8`, ENSG00000157542.9) and the IMPC Solr
cores. This re-derives figures first reported in a provider hypothesis report; it was written after
that report and is not independent of the question it asked.

- GTEx v8 bulk median expression of KCNJ6 over 54 tissues: cerebellar hemisphere 8.31 TPM, cerebellum
  7.46, frontal cortex 4.83, cortex 4.16, pituitary 3.81, hypothalamus 1.77. Subcutaneous adipose is
  0.025 TPM and visceral omentum 0.007 TPM. The highest tissue outside brain, pituitary and nerve is
  pancreas at 0.13 TPM. The highest brain value is 333 times the higher adipose value.
- Subcutaneous adipose ranks 26th of 54, at the all-tissue median (0.024 TPM): KCNJ6 is close to
  absent from most non-neural tissues, and adipose is typical of them, not unusually low.
- IMPC Kcnj6 null homozygotes: 213 parameters tested, 33 significant genotype-phenotype calls, of
  which 30 are behavioural or neurological, 2 homeostasis or metabolism and 1 haematopoietic. No
  significant call concerns fat, lean mass or body weight. Body composition: fat mass p = 0.815
  (effect size -0.40), fat/body weight p = 0.764, lean mass p = 0.519.
- Not checked: the single-cell figures (CELLxGENE census, GTEx single-nucleus) in the same report.

Reading. Bulk expression makes an adipose cell-autonomous origin of the lipodystrophy unlikely,
since a toxic cation leak can only harm cells that express the channel; it does not exclude
expression in a rare adipose-lineage population that bulk data would miss, which is what the
unverified single-cell figures address. The IMPC result shows that losing GIRK2 does not change body
composition in mice, but the disease alleles are gain of function, so the null is not a model of
them and this is weak evidence either way.

Two limits of these data. GTEx bulk tissue is adult, so it says nothing about expression during
adipogenesis or in preadipocytes, which is a separate blind spot from the rare-population one. And
the `smallest_p_values` list in the JSON output includes `p = 0.0` entries for histopathology
parameters (adrenal gland, brain, epididymis); those are placeholders for categorical calls, not
continuous p-values, and nothing above relies on them.
