# DctA paralogs in Pseudomonas putida KT2440

PP_1188 insertions had a fitness score of −2.767 on 10 mM succinate. PP_2056 scored +0.077 and PP_2255 scored −0.167 in the same population. The release contains one matching aerobic succinate carbon-source experiment. Transposon fitness measures competitive growth and can reflect downstream effects. A near-zero score allows for compensation or activity under different conditions. The two aspartate experiments supplied nitrogen and provide no direct measurement of amino acid transport. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/)

| Experiment | Nutrient | PP_1188 | PP_2056 | PP_2255 |
| --- | --- | ---: | ---: | ---: |
| set10IT043 | Succinate, 10 mM carbon source | −2.767 | +0.077 | −0.167 |
| set27IT038 | L-aspartate, 10 mM nitrogen source | −0.240 | −0.048 | −0.223 |
| set27IT039 | L-aspartate, 10 mM nitrogen source | −0.221 | +0.028 | −0.331 |

## Sequence and phylogeny

PP_1188 shares 80.9% full-length identity with the characterized Pseudomonas aeruginosa PA1183 carrier. PP_2056 shares 53.0% identity with PA1183 and PP_2255 shares 48.4%. The pairwise global alignments used BLOSUM62, a gap opening score of −10 and an extension score of −0.5. The denominator includes all alignment columns.

| KT2440 protein | P. aeruginosa PA1183, Q9I4F5 | E. coli DctA, P0A830 | B. subtilis DctA, P96603 |
| --- | ---: | ---: | ---: |
| PP_1188 | 356/440 (80.9%) | 320/440 (72.7%) | 242/441 (54.9%) |
| PP_2056 | 232/438 (53.0%) | 229/437 (52.4%) | 211/437 (48.3%) |
| PP_2255 | 212/438 (48.4%) | 211/436 (48.4%) | 183/437 (41.9%) |

In PANTHER 19.0, PP_1188 grafts to PTN002450823, the PA1183 leaf. PP_2056 grafts to PTN001735365, the Xanthomonas campestris XCC3346 leaf. PP_2255 grafts to PTN002450817, the P. aeruginosa PA0119 leaf. PA0119 and PA1183 are separated by the duplication at PTN008676267. Valentini et al. disrupted PA1183. Their growth results concern that copy. [Valentini et al., Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3165536/)

All three grafts inherit the fumarate, succinate, malate:proton and L-aspartate assertions from PTN000238506, seeded by E. coli DctA (P0A830). Inner membrane and transmembrane transporter assertions trace to PTN001735301. The common ancestry favors a shared transport mechanism. Each substrate call also depends on how well the donor's substrate range transfers to that paralog. [PAINT assertions, 19.0](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

Run `python compare_dct.py` in this directory for the fitness and alignment tables. The script matches experiments by nutrient, oxygen and nutritional role, then selects genes by locus tag. Use `--data-dir` to read local copies of the two release CSVs. From the project environment, add `--panther-db PATH --ibd-gaf PATH` to print each graft, ancestral path and original assertions using the repository's PANTHER 19.0 release database and the 2026-08-28 PAINT snapshot. The three versioned UniProt flat files supply the homolog sequences. [Pinned fitness data](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

The two L-aspartate nitrogen-source scores for PP_1188 were −0.240 and −0.221. PP_2056 scored −0.048 and +0.028, and PP_2255 scored −0.223 and −0.331. These conditions do not assign aspartate uptake to an individual DctA carrier.

## Substrate-pocket comparison

All three KT2440 carriers match NCBIfam NF002461 (dctA), PRINTS PR00173 and the C4-dicarboxylate FunFam 1.10.3860.10:FF:000001. PP_1188 and PP_2255 also match NF009587 (dctA). Of the KT2440 proteins, only PP_1188 matches IPR023954 and HAMAP MF_01300. Among the three KT2440 carriers, PP_2255 is the only one lacking both PS00713 and PS00714. The family assignments support a shared DctA role. The three characterized controls all match NF002461, PR00173, the same FunFam, IPR023954 and MF_01300. E. coli P0A830 has NF009587 and both PROSITE sites. B. subtilis P96603 has both sites but lacks NF009587. PA1183 (Q9I4F5) has NF009587 and PS00714 alone. The PA1183 growth phenotype links it to utilization of succinate, fumarate and malate despite the missing PS00713 match. [Valentini et al.](https://doi.org/10.1128/JB.05074-11)

The two PROSITE patterns cover separate regions. Matching their published version 1 patterns to E. coli P0A830 gives residues 36–51 for PS00713 and 295–318 for PS00714. These align to PP_2255 residues 36–51 and 296–319, respectively. F306 is at position 11 of the second pattern, which allows phenylalanine. The terminal N319 falls outside its required Q/H. In the first pattern the terminal L51 falls outside P/S. Thus neither missing match identifies an effect of F306. Substrate-specific judgments below use the aligned pocket and growth evidence. [PS00713](https://prosite.expasy.org/PS00713.txt) · [PS00714](https://prosite.expasy.org/PS00714.txt)

The PROSITE records give the following version 1 patterns.

| Signature | Pattern |
| --- | --- |
| PS00713 | `P-x(0,1)-[GP]-[DES]-x-[LIVMF](2)-x-[LIVMA]-[LIVM]-[KREQS]-[LIVMG]-[LIVM]-[LIVMF]-x-[PS].` |
| PS00714 | `P-x-G-x-[STA]-x-[NT]-[LIVMCP]-D-[GA]-[STANQF]-x-[LIVM]-[FY]-x(2)-[LIVM]-x(2)-[LIVM]-[FY]-[LIV]-[SA]-[QH].` |

The columns below use native GltPh (O59010, sequence version 1) numbering for the aspartate-binding pocket in PDB 2NWX. The script projects each position onto each sequence with the same global alignment used above. Entries give the residue and its one-based position. HP1 and HP2 are re-entrant hairpins. [Boudker et al., structure with aspartate](https://www.rcsb.org/structure/2NWX)

| Accession | R276 | S278 | T314 | V355 | G359 | D394 | R397 | T398 | N401 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q9I4F5 | S268 | S270 | T306 | V347 | G351 | S381 | R384 | A385 | N388 |
| P0A830 | S267 | S269 | T305 | V346 | G350 | S380 | R383 | A384 | N387 |
| P96603 | S264 | S266 | T302 | V343 | G347 | S377 | R380 | A381 | N384 |
| Q88NL9 | S269 | S271 | T307 | V348 | G352 | S382 | R385 | A386 | N389 |
| Q88L79 | S265 | T267 | T303 | V344 | G348 | S378 | R381 | A382 | S385 |
| Q88KN5 | A268 | S270 | F306 | I347 | A351 | G381 | R384 | A385 | N388 |

PP_1188 matches all three DctA controls at all nine positions. The arginine corresponding to GltPh R397 is conserved in every sequence compared. In E. coli DctA, S380 aligns to GltPh D394 and R383 aligns to R397. The published S380D substitution impaired C4-dicarboxylate transport. [E. coli DctA mutagenesis](https://pubmed.ncbi.nlm.nih.gov/25135747/)

PP_2056 has T267 and S385 at the aligned GltPh S278 (HP1) and N401 (TM8) positions. All three DctA controls have serine and asparagine there. PP_2255 has F306, A351 and G381 at the aligned GltPh T314 (TM7), G359 (HP2) and D394 (TM8) positions. The three DctA controls have threonine, glycine and serine there. PP_2255 also has A268 and I347 at the GltPh R276 (HP1) and V355 (HP2) equivalents. The controls have serine and valine, respectively. A268 lacks the serine hydroxyl, while I347 retains a hydrophobic side chain. These changes identify differences within the substrate pocket of descendants of PTN000238506. Their effects on substrate range or coupling have not been measured. E. coli and B. subtilis DctA agree at all nine positions despite different aspartate assay outcomes, so the alignment does not resolve aspartate transport.
