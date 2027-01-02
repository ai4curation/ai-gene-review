# PNLIP (P16233): structural placement of disease and cohort variants

Reproduce with (from the repository root):

```bash
uv run python genes/human/PNLIP/PNLIP-bioinformatics/01_fetch_data.py   # downloads into data/ (git-ignored)
uv run python genes/human/PNLIP/PNLIP-bioinformatics/02_analyze.py      # writes output/
```

Inputs: UniProt P16233 (entry version 231, sequence version 1), PDB 1N8S (closed lipase-procolipase,
3.04 A), 1LPB (open lipase-colipase with a covalently bound C11 alkyl phosphonate, 2.46 A), 1LPA (open, with
mixed micelles), the AlphaFold DB model and AlphaMissense table for P16233, RefSeq NM_000936.4, ClinVar
(312 records for the gene) and gnomAD v4. The literature variant list is `literature_variants.yaml`; the
secretion and specific-activity percentages in it are copied from Table 2 of PMID:40840699 and were not
measured here. Every number below is read from `output/summary.json`, `output/variant_table.tsv` or
`output/residue_features.tsv`. Not done: no energy calculation (no FoldX/Rosetta ddG), no molecular dynamics,
no multiple-sequence alignment beyond pairwise alignment of eight reviewed PNLIP orthologs and six human
paralogs to the human sequence.

## 1. Numbering

- All residue numbers here are precursor numbers of UniProt P16233 (465 residues, signal peptide 1-16).
- The classical numbering of the structural and mutagenesis literature is the residue numbering of the PDB
  entries. It is not a constant offset from the precursor numbering: aligning the 1N8S, 1LPB and 1LPA lipase
  chains to P16233 gives an offset of 16 for 74 residues and 17 for 375 residues (the PDB files carry an
  insertion code). The classical names were therefore looked up, not computed: Ser169 = Ser152, Asp193 =
  Asp176, His280 = His263, lid disulfide Cys254-Cys278 = Cys237-Cys261, calcium ligands Glu204, Arg207,
  Asp209, Asp212 = Glu187, Arg190, Asp192, Asp195.
- The RefSeq coding sequence translates exactly to the canonical sequence. All 29 literature variants are
  consistent with it: the reference residue matches, and each stated cDNA change gives the stated protein
  change. Two cDNA spellings printed in Table 2 of PMID:40840699 differ from the primary reports:
  `c.661C>T` for T221M does not match the reference base and would give T221S, so the primary report's
  `c.662C>T` (PMID:24262094) is the correct spelling; `c.1256G>A` and the primary reports' `c.1257G>A`
  both turn Trp419 (TGG) into a stop codon.

## 2. What the two crystal forms say about the normal mechanism

- Superposing closed 1N8S on open 1LPB over a rigid core of 227 N-domain CA atoms (RMSD 0.36 A), two
  N-domain segments move by more than 3 A: residues 256-275 (classical 239-258, inside the Cys254-Cys278
  lid; maximum CA shift 28.7 A) and residues 94-99 (classical 77-82, the beta5 loop; maximum 12.8 A). The
  C-terminal PLAT domain moves as a body by a median of 2.0 A.
- The catalytic Ser169 has zero relative side-chain accessibility in the closed form and 0.07 in the open
  form. Residues within 4 A of the bound inhibitor in 1LPB are Gly93, Phe94, Tyr131, His168, Ser169,
  Leu170, Ala195, Pro197, Phe232 and His280.
- Colipase contacts (4 A or closer) in the closed form are all in the PLAT domain: 377, 382-385, 406, 407,
  416, 418, 420, 457, 459. In the open form the same PLAT residues (plus 461) are joined by lid residues
  256, 257, 259, 260, 263, 264 and 265. The lid therefore touches colipase only when it is open.
- Lid residues that are buried when closed become exposed when open (relative accessibility Ile265 0.21 to
  0.72, Ile268 0.04 to 0.59, Trp269 0.08 to 0.49), which is the hydrophobic face presented to the lipid
  interface.

## 3. Variants found biallelic in congenital pancreatic lipase deficiency

| Variant | Where | Computed observations | Reported behaviour (PMID:40840699 Table 2) |
|---|---|---|---|
| W102* (c.305G>A) | N-terminal domain, exon 4 | removes residues 102-465, that is the nucleophile Ser169, the rest of the triad and the whole PLAT domain; the stop lies 1031 nt upstream of the last exon junction, so nonsense-mediated decay is predicted | no secretion, no activity |
| R188C (c.562C>T) | N-terminal domain core | buried (relative accessibility 0.03); the guanidinium group makes hydrogen bonds or salt bridges to Asp329, Asp217, the His326 carbonyl and Thr190; Arg is invariant in all 8 orthologs and all 6 human paralogs; AlphaMissense 0.71 | no secretion, no activity |
| T221M (c.662C>T) | N-terminal domain, next to the triad | fully buried (0.00); 3.2 A from the catalytic triad (it packs on Asp193); OG1 hydrogen-bonds the Asp222 amide and the Asn279 carbonyl, the residue before His280; +46.8 A^3 side-chain volume in a packed site; invariant in all 14 homologs; AlphaMissense 0.90 | no secretion, no activity |
| S290N (c.869G>A) | N-terminal domain core | buried (0.02); OG hydrogen-bonds the His326 amide and the Met324 carbonyl; +25.1 A^3; invariant in all 14 homologs; AlphaMissense 0.93 | no secretion, no activity |
| W419* (c.1257G>A) | PLAT domain, exon 12 | removes residues 419-465: the last strands of the PLAT sandwich, the Cys449-Cys465 disulfide and colipase-contact residues 420, 457, 459 and 461; the stop is 80 nt upstream of the last exon junction, so nonsense-mediated decay is also predicted | no secretion, no activity |

All three missense changes are at buried, invariant positions in the catalytic domain core and replace a
side chain whose hydroxyl or guanidinium group is hydrogen-bonded inside the fold. None of them is a
catalytic, calcium-binding, lid or colipase-contact residue. The structural reading is therefore loss of
folding stability, not loss of chemistry in an otherwise folded enzyme, which agrees with the published
finding that these proteins are retained in the cell as detergent-insoluble material.

## 4. Variant classes from chronic pancreatitis cohorts

- **Secretion-defective missense (15% of wild type or less: A174P, G233E, C254R, V454F, with R188C, T221M
  and S290N).** Median relative accessibility in the closed structure 0.015 (range 0.00-0.10) and median
  AlphaMissense score 0.93, against 0.117 and 0.26 for the 19 missense variants secreted at 75% or more.
  A174P puts a proline into a buried position 6.0 A from the triad; G233E puts a glutamate into a fully
  buried glycine 3.6 A from the triad; C254R destroys the Cys254-Cys278 lid disulfide; V454F is a buried
  PLAT-domain valine 7.9 A from colipase whose neighbours include Trp419, the residue truncated in W419*.
- **Protease-sensitive (P245A, I265R, F300L, S304F, F314L, A433T).** These are secreted and mostly
  active. F300, S304 and F314 sit around the Cys302-Cys313 and Cys316-Cys321 disulfide pair; I265 is a lid
  residue that is 3.1 A from colipase in the open form and becomes solvent exposed on opening.
- **Secreted but with 10% or less of wild-type activity on triolein (H92N, C198Y, D264Y; 75% secretion or more).**
  The activity figures are triolein values. H92N is impaired on all three substrates tested in PMID:30789418;
  C198Y and D264Y hydrolyse tributyrin and trioctanoin readily and are reduced only on triolein (see section 7).
  H92 is buried, 5.6 A from the triad, contacts His168 and Gly171 on either side of the nucleophile and
  hydrogen-bonds Trp123. D264 is a lid residue that makes a salt bridge to Arg273 in the closed form and is
  3.7 A from colipase in the open form, so D264Y is the one reported variant that maps onto the
  lid-colipase interface itself. C198Y is the unexplained case: position 198 is tyrosine in four of the
  eight orthologs compared (including rat and mouse), AlphaMissense scores it 0.26, and nothing computed
  here predicts a 90% loss of activity on triolein.

## 5. Population data

- gnomAD v4 constraint: pLI 0.00, observed/expected loss-of-function 0.86 (upper bound 1.09), missense
  observed/expected 0.88. The gene tolerates heterozygous loss of function.
- 103 high-confidence predicted loss-of-function variants with 403 alleles in total and no homozygotes;
  cumulative allele frequency 3.3e-4. The most frequent are c.906_907del (p.Ala303LeufsTer26, 70 alleles)
  and c.464_470del (p.Ala155ValfsTer49, 43 alleles).
- Adding the secretion-defective missense alleles seen in gnomAD (R188C 40, S290N 36, V454F 29, C254R 16,
  T221M 7, G233E 2 alleles) gives a combined loss-of-function allele frequency of 4.1e-4, a carrier
  frequency of about 1 in 1200, and an expected 0.17 biallelic individuals per million under random mating.
  This is a lower bound: uncharacterised missense alleles are not counted.
- ClinVar holds 14 pathogenic and 4 likely pathogenic single-gene records. Only T221M is submitted with
  the condition pancreatic triacylglycerol lipase deficiency; the others (for example Ser8Ter, Trp33Ter,
  Gly93Ter, Trp269Ter, Arg273Ter, Tyr343Ter, Ser405Ter, Trp419Ter) have no condition provided. R188C is
  listed as of uncertain significance.

## 6. Conclusions that the reviews use

1. The reported deficiency alleles are null alleles: two stop codons predicted to trigger
   nonsense-mediated decay and three missense changes at buried, invariant, hydrogen-bonded core positions.
   No reported deficiency allele is a catalytic-site, calcium-site, lid or colipase-interface substitution.
2. Burial and AlphaMissense separate secretion-defective from secreted missense variants in this small set.
3. D264Y is the only reported variant on the lid-colipase interface; it was found in a heterozygous
   cohort carrier, not in a deficiency patient.
4. The low activity reported for C198Y is not explained by conservation, burial or AlphaMissense.
5. Population constraint and carrier arithmetic fit a rare, recessive, loss-of-function condition.

## 7. Follow-up on C198Y (added after the OpenScientist run)

An OpenScientist hypothesis job (`../PNLIP-hypotheses/c198y-secreted-low-activity/openscientist.md`) was
asked whether Tyr198 blocks the acyl groove in the human sequence context. It was not given this file. Its
report refutes that mechanism and corrects the premise; the corrections were checked against the full text
of PMID:30789418 and hold.

- The loss of activity is substrate specific. PMID:30789418 states that C198Y and D264Y "readily hydrolyzed
  tributyrin and trioctanoin but showed diminished activity against triolein". The single activity figure in
  `literature_variants.yaml` (from Table 2 of PMID:40840699) is the triolein value.
- C198Y was seen once, in a control, and is absent from gnomAD v4 (allele count 0 in `variant_table.tsv`).
- Geometry: the report measures position 198 at 7.81 A from the bound inhibitor in 1LPB, the same value as
  `dist_inhibitor_open` in `variant_table.tsv`, with the side chain pointing to solvent. That is too far for a
  steric block of the acyl chain.
- What remains is an untested idea: an extra exposed aromatic side chain on the face that adsorbs to the
  lipid interface could change behaviour on long-chain emulsions only. For D264Y the same substrate pattern
  fits its position on the lid-colipase interface (section 4).

Conclusion 4 in section 6 therefore stands in a narrower form: the triolein-specific defect of C198Y is not
explained by conservation, burial, AlphaMissense or distance to the acyl groove. Neither variant is a
deficiency allele, and nothing here changes the recessive loss-of-function reading of the disease alleles.
