# RIG-I (RIGI, UniProt O95786) variant placement and structural analysis

All measurements below are computed by the scripts in this folder from public data (UniProt, PDBe/RCSB, AlphaFold DB, ClinVar, gnomAD v4): no result is written into the text or the code by hand. Two things are inputs rather than results, and both are hand-written: the variant list in `variants.yaml` (identity and literature source only) and the panels of PDB entries named in `02_structure_inventory.py`, `03_variant_placement.py` and `05_hel2i_allele_split.py`, chosen from the PDBe SIFTS listing, together with the four residue positions that `05_hel2i_allele_split.py` tests. Its CARD-side scan now takes its upper bound from the UniProt CARD 2 feature rather than a literal. Rerun with

```
uv run python 01_fetch_data.py
uv run python 02_structure_inventory.py
uv run python 03_variant_placement.py
uv run python 04_helicase_closure_and_af.py
uv run python 05_hel2i_allele_split.py
python3 06_check_results_table.py         # asserts the table below matches the TSV; stdlib only, nothing to install
```

(run from this folder; `data/` is git-ignored and recreated by `01_fetch_data.py`. `variants.yaml` holds variant names and their literature sources only, and the hand-written inputs are the ones listed above; `05_hel2i_allele_split.py` runs `06_check_results_table.py` itself at the end, so regenerating the tables also re-checks the figures quoted below against them). Data retrieved 2026-11-26.

## 1. Residue numbering

Author residue numbers in every human RIG-I chain of the structure panel agree with the canonical UniProt O95786 sequence (identity at the same number 0.994 to 1.000; `results/structure_inventory.tsv`). The only substitutions at disease positions are the intended ones: PDB 6GPG carries Phe at position 268 (the C268F variant) and PDB 9KU4 carries Ala at position 373 (the E373A variant) (`results/structure_numbering_mismatches.tsv`). The wild-type residue of every variant analysed matches the canonical sequence. Literature residue numbers for RIG-I therefore refer to the displayed isoform O95786-1 and need no remapping.

## 2. Regions used

Regions are taken from UniProt domain features: CARD1 1-87, CARD2 92-172, CARD-helicase_linker 173-250, Hel1 251-430, Hel2i_region 431-609, Hel2 610-776, pincer_region 777-793, CTD 794-925. `Hel2i_region` is the sequence between the two UniProt helicase domains and `pincer_region` the sequence between the helicase C-terminal domain and the RLR CTR domain; they are positional labels, not independent domain predictions.

## 3. Variant placement

| Variant | Class | Region | Structure-derived site (within 4.5 A) | Min distance to nucleotide / RNA in 5E3H (A) | Orthologue identity (277 vertebrate species) | MDA5 / LGP2 residue | gnomAD v4 allele count | ClinVar |
|---|---|---|---|---|---|---|---|---|
| C268F | disease | Hel1 | nucleotide(6/12 structures) | 3.83 / 20.95 | 0.365 | S333 / A28 | 0 | VCV000189345:Pathogenic |
| E373A | disease | Hel1 | metal_fluoride(1/12 structures); Mg(4/12 structures) | 5.6 / 9.09 | 1.0 | E444 / E132 | 0 | VCV000189344:Pathogenic |
| E510V | disease | Hel2i_region | RNA(8/12 structures) | 33.86 / 2.26 | 0.996 | E579 / E259 | 0 | VCV000802476:Likely pathogenic |
| Q517H | disease | Hel2i_region | none within 4.5 A | 41.84 / 7.34 | 0.91 | E586 / S266 | 0 | not in ClinVar |
| D550A | disease | Hel2i_region | none within 4.5 A | 35.81 / 6.75 | 0.989 | E609 / D289 | 0 | not in ClinVar |
| D550Y | disease | Hel2i_region | none within 4.5 A | 35.81 / 6.75 | 0.989 | E609 / D289 | 0 | not in ClinVar |
| R109C | disease | CARD2 | none within 4.5 A | n/a / n/a | 0.946 | L120 / - | 14 | VCV002782749:Uncertain significance |
| K270A | engineered | Hel1 | nucleotide(6/12 structures); metal_fluoride(2/12 structures); Mg(4/12 structures) | 2.59 / 16.48 | 1.0 | K335 / K30 | 0 | not in ClinVar |
| E373Q | engineered | Hel1 | metal_fluoride(1/12 structures); Mg(4/12 structures) | 5.6 / 9.09 | 1.0 | E444 / E132 | 0 | not in ClinVar |
| T55I | engineered | CARD1 | none within 4.5 A | n/a / n/a | 0.083 | E60 / - | 0 | not in ClinVar |
| R7C | population | CARD1 | none within 4.5 A | n/a / n/a | 0.538 | R12 / - | 394881 | VCV001170307:Benign/Likely benign |
| D580E | population | Hel2i_region | none within 4.5 A | n/a / n/a | 0.415 | D657 / L321 | 203009 | VCV001168118:Benign/Likely benign |
| L639P | clinvar_only | Hel2 | Mg(1/12 structures) | 27.37 / 6.57 | 0.996 | S730 / S379 | 0 | VCV000429298:Likely pathogenic |
| E330K | clinvar_only | Hel1 | RNA(4/12 structures) | 27.95 / 4.11 | 0.249 | L396 / P86 | 0 | VCV002635241:Likely pathogenic |

PDB 5E3H is human RIG-I (residues 232-925) with double-stranded RNA and ADP-BeF3. Full per-structure distances are in `results/variant_structure_distances.tsv`; residues lining the nucleotide, magnesium, RNA and zinc sites across twelve ligand-bound structures are in `results/functional_site_residues.tsv`.

## 4. Findings by variant class

### ATPase-site variants (C268F, E373A)

- Cys268 lies in the P-loop (UniProt ATP-binding site 264-271) and is 3.83 A from the bound nucleotide in 5E3H. It is not conserved as cysteine: only 36.5 percent of 277 vertebrate RIG-I orthologues have Cys here and most have Ser, as does human MDA5. The position tolerates small residues; the disease change introduces a bulky aromatic side chain into the nucleotide pocket.
- Glu373 is the glutamate of the DECH box (motif II, 372-375). It is 100 percent conserved, and sits 3.08 A from the BeF3 gamma-phosphate mimic and 4.05 A from the magnesium ion in 5E3H, the position of the catalytic base for ATP hydrolysis. Loss of the carboxylate (E373A) or its charge (the engineered E373Q) removes hydrolysis without removing the nucleotide-binding P-loop.
- The Walker A lysine Lys270 (engineered K270A, a signalling-dead control) contacts nucleotide, metal fluoride and magnesium. The contrast is the point: K270A cannot bind ATP and is inactive, whereas the disease variants keep (E373A) or mimic (C268F) the ATP-bound state and are hyperactive.
- Helicase closure (`results/helicase_closure.tsv`): after superposing Hel1 on the ADP-BeF3 reference 5E3H, the Hel2 C-alpha RMSD is 0.87 A for the nucleotide-free C268F structure 6GPG and 1.16 A for the nucleotide-free E373A structure 9KU4, that is, both variants sit in the closed, ATP-state arrangement of the two RecA-like domains without nucleotide. Nucleotide-free wild-type structures 4BPB, 2YKG and 3ZD6 are open (9.24, 9.38 and 12.37 A). Caveat: the closed state is not unique to the variants, because wild-type RIG-I with hairpin RNA and no nucleotide (5F9F) is also closed (1.12 A); crystal form and RNA ligand contribute, so this measurement is consistent with, but does not by itself prove, a variant-induced closed state.
- In 6GPG the Phe268 side chain packs against Tyr246, Gln247 and Leu250 (the region just upstream of the Hel1 domain) and Leu449, i.e. it fills part of the pocket normally occupied by the adenine nucleotide.

### Hel2i gate variants (E510V, Q517H, D550A, D550Y) and the CARD2 latch variant R109C

- Glu510, Gln517 and Asp550 are more than 30 A from the nucleotide (5E3H: 33.86, 41.84 and 35.81 A). They cannot affect catalysis directly.
- Glu510 contacts the bound RNA in 8 of 12 ligand-bound structures (minimum distance 2.26 A in 5E3H) and packs against Arg546, Asn549 and Asp550. Asp550 contacts Glu510 and Tyr566 and is 6 to 8 A from RNA; Gln517 is 7 to 8 A from RNA and packs against Phe539, Thr542 and Ser543. The three positions thus form one surface patch of the helicase insertion domain that faces the RNA duplex in the active state.
- In the autoinhibited state, modelled from duck full-length apo RIG-I (PDB 4A2W; 55.7 percent identical to human over the aligned region, residues mapped to human numbering by pairwise alignment, `results/duck_apo_card2_hel2i_interface.tsv`), the same patch faces the CARDs: the residue equivalent to Gln517 contacts CARD2 Glu113 and linker residue Leu185, and the residues equivalent to Glu510 and Asp550 contact Lys181 of the CARD2-helicase linker. Arg109 of CARD2 contacts Hel2i residues 520-524, 531, 535, 536 and 539. Arg109 is therefore on the CARD2 side, and Gln517/Glu510/Asp550 on or next to the Hel2i side, of the interface that holds the CARDs away from MAVS.
- **The three Hel2i positions do not share one mechanism.** `05_hel2i_allele_split.py` measures the actual minimum heavy-atom distances rather than reporting contacts inside a cutoff, and they fall into three different situations (`results/hel2i_allele_split.tsv`; duck distances in 4A2W mapped to human numbering, RNA distances as the median over the twelve ligand-bound chains):

| Position | min to CARD2 (4A2W, chain A / chain B) | min to CARD-helicase linker (A / B) | median min to RNA | reading |
|---|---|---|---|---|
| Arg109 (CARD2) | 4.97 / 4.93 (within CARD2) | 7.42 / 7.41 | not in these structures | the dominant CARD2-side anchor: 50 atom pairs within 4.5 A of Hel2i at 2.43 A in chain A and 52 at 2.40 A in chain B, in both copies more than three times the next residue (`results/duck_card_anchor_ranking.tsv`) |
| Glu510 | 10.17 / 10.19 | 2.97 / 3.07 | 3.10 (2.26-8.61) | a direct RNA reader; too far from CARD2 to act on the interface itself |
| Gln517 | 4.44 / 4.36 | 3.55 / 3.24 | 7.53 (6.66-10.94) | the only one of the three that reaches CARD2, and the weakest member of that interface; not an RNA contact |
| Asp550 | 8.31 / 8.36 | 3.99 / 3.95 | 6.61 (5.85-14.84) | touches neither CARD2 nor RNA; packs against the linker and inside the Hel2i fold, so its effect must be indirect |

- So the earlier summary of this folder, that one Hel2i surface is "used twice" and that substitutions in it both release the CARDs and degrade RNA proofreading, was too coarse: it is true of the surface as a whole and false of each allele taken singly. E510V removes an RNA contact, Q517H perturbs the gate at its weakest point, and D550A/D550Y act from inside the fold. An independent OpenScientist run on the same deposited coordinates reached the same split and the same three CARD2 distances to two decimal places (`../RIGI-hypotheses/hel2i-gate-sms2-variants/openscientist.md`); it was given no access to this folder, which its own report records. The agreement is claimed for the split and those three distances and for nothing wider. The RNA medians differ (3.10 against 2.55 A for Glu510, 7.53 against 7.20 for Gln517, 6.61 against 6.39 for Asp550) because this script measures twelve ligand-bound chains and the run measured thirty-one across eleven entries, and the Arg109 anchor figures differ slightly, 50 atom pairs at 2.43 A here against 51 at 2.40 A there. That last difference is now accounted for: 4A2W holds two copies of RIG-I, and the run's 2.40 A is chain B's value exactly, while an earlier version of this script silently measured chain A alone. Both copies are now reported above, and chain B gives 52 pairs at 2.40 A, so one pair is still unexplained and is most likely parser-level (altloc or hydrogen handling, or the treatment of a pair at exactly 4.5 A). Nothing reported here turns on it: Arg109 leads the next residue by more than three times in both copies. A half-open range in the Hel2i enumeration, fixed separately, was not the cause; correcting it left every output byte-identical.
- The strongest candidate for an allele that directly breaks the autoinhibitory interface is therefore **R109C**, on the CARD2 side, not any of the Hel2i substitutions. That cuts against its weak population and ClinVar standing (14 alleles in gnomAD v4, a variant of uncertain significance), and the tension is left standing rather than resolved here.
- What the published biophysics supports is the gate itself, and at the level of the surface rather than the residue: hydrogen-deuterium exchange and single-molecule work on E510V and Q517H report a loosened latch-gate engagement in apo RIG-I (PMID:35580046). Nothing here was tested experimentally; these are measurements on static structures.

- Glu510 (99.6 percent), Asp550 (98.9 percent), Gln517 (91.0 percent; His in 24 species) and Arg109 (94.6 percent) are conserved among vertebrate RIG-I orthologues. Note that His at position 517 is the wild-type residue in 24 vertebrate species, so Q517H is not incompatible with RIG-I function in other sequence contexts.
- The AlphaFold model of human RIG-I does not reproduce the duck CARD2-Hel2i arrangement at these residues (Arg109 contacts CTD Ser844 in the model; `results/alphafold_card_contacts.tsv`), and CARD-helicase placement in the model should not be used as evidence for the autoinhibited interface.

### Population and constraint data

- gnomAD v4 constraint for RIGI (ENST00000379883): pLI = 2.1e-28, loss-of-function observed/expected = 0.90 (90 percent interval 0.76-1.07; 92 observed, 102 expected), missense observed/expected = 0.90, missense Z = 1.39. The gene is fully tolerant of heterozygous loss of function, so haploinsufficiency cannot explain a dominant disease; the disease alleles must act by gain of function.
- C268F, E373A, E510V, Q517H, D550A and D550Y are absent from gnomAD v4 (allele count 0). R109C, reported as a gain-of-function lupus nephritis allele, has 14 alleles in about 1.46 million, and is classified as of uncertain significance in ClinVar; it cannot be a fully penetrant early-onset allele.
- ClinVar (909 records overlapping the gene) classifies E373A and C268F as pathogenic and E510V as likely pathogenic for Singleton-Merten syndrome 2. Two further missense variants are classified likely pathogenic by single submitters without a publication: L639P (Hel2, packing against Hel2i His557/Ala558 and Tyr715; Leu639 99.6 percent conserved) and E330K (Hel1 surface, poorly conserved, AlphaFold pLDDT 58.5, 3 to 7 A from RNA). Q517H, D550A and D550Y are not in ClinVar.

## 5. Limits

- No free-energy or dynamics calculation was done; statements about mechanism are inferences from static contacts.
- The autoinhibited interface rests on a 3.7 A duck structure and a sequence alignment, not on a human apo structure.
- Conservation uses pairwise alignments of UniProt entries named RIGI/DDX58 (one per species, mostly unreviewed); it is not a curated orthologue set.
- The variant list covers published and ClinVar P/LP missense variants found on 2026-11-26; the variant in the anifrolumab case report PMID:40913606 could not be included because only the title is available.
