# ABAT variant placement: results

Run date 2026-11-26. Every number below is read from `results/summary.json`,
`results/residue_table.tsv`, `results/variant_table.tsv` or `results/genomic_variant_vep.tsv`.
Human numbering is the UniProtKB:P80404 precursor (500 residues) throughout.

## Checklist

- [x] No script has hard-coded inputs or outputs; inputs are `config.yaml`, `literature_variants.yaml`, `genomic_variants.yaml`.
- [x] Scripts were run on a second input (human OAT, P04181, PDB 1OAT; `results-control-OAT/`): Lys292 is 1.46 A from PLP and no Fe-S cluster is reported, as expected.
- [x] The analyses completed; the MANE CDS (ENST00000268251) translates exactly to the UniProt sequence.
- [x] Direct outputs are in `results/`.
- [x] Provenance and justification are given below.
- [ ] No experimental human ABAT structure exists; all structural metrics come from pig liver GABA-AT (PDB 1OHV, 94.8% identical) projected onto the human sequence.
- [ ] No secondary-structure assignment (DSSP not available) and no multiple-sequence alignment tool; conservation is by pairwise projection of ten sequences.
- [ ] Stability (ddG) was not computed; "buried" is a geometric statement, not a measured destabilisation.

## 1. Sequence, numbering and model

- The 28-residue transit peptide is not in any structure. PDB author numbering of pig GABA-AT is mature-protein numbering: author number = UniProt number - 28 for all 461 mapped residues of 1OHV chain A. Human Lys357 is pig Lys329; human Arg220 is pig Arg192.
- Pig and human precursors align over all 500 columns without gaps at 94.8% identity, so pig UniProt numbering equals human numbering.
- AlphaFold model AF-P80404-F1: mean pLDDT 97.2 for residues 29-500 and 36.3 for the transit peptide 1-28.
- Domains (CATH-Gene3D): N-terminal segment 48-108 and C-terminal segment 410-489 form the small domain; 109-409 is the PLP-binding major domain. There is no transmembrane segment and no signal peptide; the only targeting element is the mitochondrial transit peptide 1-28.

## 2. Cofactor sites and the dimer

- Lys357 is 1.41 A from PLP (the Schiff-base lysine). Residues within 4 A of PLP: Cys163, Gly164, Ser165, Asn168, Phe217, His218, Gly219, Glu293, Asp326, Val328, Gln329, Lys357, Asn380, Thr381.
- Each PLP is held by both subunits. Relative to the subunit whose Lys357 forms the Schiff base, Gly164 (3.08 A) and Ser165 (2.76 A) come from the same subunit, and Asn380 (3.67 A) and Thr381 (2.61 A) come from the partner subunit. The UniProt record states the opposite (164-165 "in other chain", 381 same chain). The OAT control shows the same arrangement (Thr322 from the partner subunit).
- Residues contacting the vigabatrin adduct in 1OHW (substrate pocket): Ile100, Phe217, Arg220, Glu298, Gln329, Lys357, Phe379, Asn380, Thr381.
- The [2Fe-2S] cluster is ligated by Cys163 and Cys166 of both subunits (S-Fe 2.2-2.3 A) and sits on the dimer axis. Cys163 is also within 4 A of PLP.
- Cys321 cannot form an interchain disulfide in the native dimer: the Cys321 SG atoms of the two subunits are 37.6 A apart, Cys321 is buried (relative accessibility 0.02) and its nearest partner-subunit atom is 13.5 A away. Its neighbours are Val287, Ala288, His319, Ser316, Phe323 and Asp351, in the hydrophobic core of the major domain.
- The only cysteine pairs closer than 7 A across the interface are the cluster ligands Cys163 and Cys166.

## 3. Missense variants reported in patients

| Variant | Location | dPLP (A) | d partner (A) | RSA monomer / dimer | Identical in 10 homologs | AlphaMissense | Structural reading |
|---|---|---|---|---|---|---|---|
| Arg92Gln | small domain, N-terminal segment | 24.6 | 11.3 | 0.19 / 0.19 | 4 | 0.198 (likely benign) | Partly exposed, far from both active site and interface; no structural explanation |
| Gly106Ser (c.316G>A) | small domain | 17.5 | 4.5 | 0.08 / 0.03 | 10 | not listed here | Buried invariant glycine, but c.316 is the last base of coding exon 4, so the primary effect is expected on the splice donor (see section 4) |
| Pro152Ser | major domain | 14.9 | 10.7 | 0.04 / 0.04 | 7 | 0.766 | Buried proline; fold defect |
| Leu211Phe | major domain core | 12.5 | 8.6 | 0.00 / 0.00 | 7 | 0.739 | Fully buried; contacts Val273, Val287, Ile290, Ile291 (same core as Cys321) |
| Phe213Cys | major domain core | 10.7 | 7.1 | 0.01 / 0.01 | 8 | 0.922 | Fully buried aromatic; contacts Gln296 |
| Arg220Lys | active site, interface | 5.7 | 2.8 | 0.49 / 0.05 | 9 | 0.962 | Substrate-pocket arginine (contacts the vigabatrin adduct); buried only on dimerisation |
| Gln296His | major domain, second shell | 7.0 | 9.3 | 0.01 / 0.01 | 9 | 0.986 | Buried, conserved in E. coli GabT and human OAT; packs against Phe213 and lies next to the PLP-binding Glu293 |
| Arg377Trp | dimer interface | 10.9 | 2.9 | 0.29 / 0.04 | 6 | 0.928 | Contacts Asp237 of the partner subunit (inter-subunit salt bridge) |
| Gly465Arg, Gly465Asp | small domain, C-terminal segment | 12.9 | 8.0 | 0.02 / 0.02 | 7 | 0.970, 0.966 | Buried glycine; a charged side chain cannot be accommodated |
| Leu478Pro | small domain, C-terminal segment | 14.9 | 12.0 | 0.02 / 0.02 | 10 | 0.970 | Buried invariant leucine replaced by proline |
| Phe480Cys (c.1439T>G) | small domain, C-terminal segment | 18.4 | 13.8 | 0.01 / 0.01 | 7 | 0.846 | Fully buried aromatic; reported homozygous in one family (PMID:39281811) without GABA or enzyme confirmation |

- Every reference residue above matches the canonical sequence, and each printed cDNA change gives the printed protein change on the MANE CDS (checked for c.888G>T, c.1129C>T and c.316G>A as well).
- Asp237Asn (ClinVar likely pathogenic) is the other half of the Arg377 contact: Asp237 goes from 0.72 accessible in the monomer to 0.00 in the dimer and touches Arg377 of the partner subunit. Arg377Trp and Asp237Asn therefore hit the same inter-subunit salt bridge from opposite sides.
- Class comparison: the 13 positions with patient or ClinVar pathogenic/likely pathogenic missense variants have median accessibility 0.02 (8 of 13 below 0.1), against 0.26 for the 11 positions with homozygous missense variants in gnomAD and 0.19 for all 379 gnomAD missense positions.
- Three mechanistic classes follow from position: active-site (Arg220Lys, Gln296His), dimer-interface (Arg377Trp, Asp237Asn; Arg220 is both) and buried fold positions (Pro152, Leu211, Phe213, Gly331, Gly465, Leu478). Arg92Gln fits none of them.

## 4. Truncating and splice variants

- c.1278C>A gives a stop at codon 426 in coding exon 14 of 15, 103 nt upstream of the last exon-exon junction (CDS position 1381): nonsense-mediated decay is predicted by the 50-nt rule. If any protein were made it would lack residues 426-500, including Gly465 and Leu478.
- The exon-level deletion written c.199-?_316+?del removes coding exon 4 exactly (CDS 199-316, 118 nt), shifts the frame and stops at codon 74, which is p.Asn67Valfs*8. A 33-nt deletion "c.199-231del" would be in frame and is not this allele.
- c.168+1G>A is the donor site of coding exon 2 (junction after CDS position 168).
- c.316G>A (published as p.Gly106Ser) changes the last nucleotide of coding exon 4 (CDS 199-316), the same exon that is removed by the exon-level deletion. It belongs with the splice alleles; no RNA study was reported.
- ClinVar lists 28 pathogenic or likely pathogenic nonsense, frameshift and canonical splice variants, with premature stops from codon 8 to codon 433, and 14 deletions or copy-number losses that remove exons or the whole gene; they do not cluster in one region.

## 5. The "Arg497His" allele maps to a synonymous change on the canonical protein

- The canonical sequence has alanine, not arginine, at position 497.
- The coordinate printed in PMID:30644311 (chr16:8875215 G>A) has reference base G in GRCh37 and lies in ABAT. On the MANE Select transcript ENST00000268251 (the P80404 sequence) it is c.1431G>A, p.Thr477=, a synonymous change 50 nt into the last coding exon. It is p.Arg497His only on the non-canonical transcript ENST00000569156.
- In GRCh38 the same coordinate is outside ABAT.
- ClinVar holds NM_020686.6(ABAT):c.1431G>A (p.Thr477=) with conflicting classifications. gnomAD v4 lists the change under the non-canonical transcript as p.Arg497His with allele count 158 and no homozygotes, which is more than the summed allele count of all 78 high-confidence loss-of-function variants (134).

## 6. Population constraint

- gnomAD v4: pLI 5.5e-11, LoF observed/expected 0.70 (90% CI 0.55-0.89), missense Z 0.42. ABAT tolerates heterozygous loss of function.
- 78 high-confidence LoF variants, summed allele count 134 of at most 1,461,894 alleles: cumulative allele frequency 9.2e-5, carrier frequency about 1 in 5,455, no homozygotes. Biallelic LoF by itself predicts about 1 birth in 119 million.
- p.Gln56Arg is the major allele worldwide (allele frequency 0.67, 297,905 homozygotes).

## Interpretation

1. Patient missense variants concentrate in buried positions, the substrate pocket and the dimer interface, which fits loss of enzyme function through misfolding, loss of catalysis or loss of the dimer that builds each active site from both subunits. Nothing in the positions suggests a gain of function or a dominant-negative class, and population data show that heterozygous loss is tolerated.
2. The UniProt feature "DISULFID 321 Interchain" (from PMID:15528998) is not compatible with the pig dimer structure. Loss of activity in Cys321 mutants is better explained by disruption of the buried core that also holds Leu211. Whether the human enzyme carries the [2Fe-2S] cluster seen in pig is expected from conservation of Cys163 and Cys166 in mammals (not in E. coli GabT or human OAT) but has not been shown directly.
3. Arg92Gln is the one recurrent patient allele with no structural explanation, and it is also the allele with the highest residual activity in cell assays. Its pathogenicity rests on genetics and enzyme assay, not on structure.
4. The two brothers reported as the first adult survivors carry a change that is synonymous on the canonical ABAT protein and have no GABA measurement. Their diagnosis is unproven; an effect on splicing has not been tested.
