# sucC (P0A836) notes

## 2026-11-11 first review

Written as part of the evolutionary review of the succinyl-CoA synthetase families; the E. coli subunits are PAINT seeds for both families. See genes/yeast/LSC2/LSC2-bioinformatics/RESULTS.md.

- Genes and operon [source: PMID:3543212 "The newly defined genes express polypeptides of 41 kDa (sucC) and 31 kDa (sucD), corresponding to the beta and alpha subunits of succinyl-CoA synthetase, respectively."].
- Structure: alpha2beta2 [source: PMID:8144675 "The quaternary organization of the E. coli enzyme is an alpha 2 beta 2 heterotetramer."]; CoA and the phosphohistidine on the alpha subunit [source: PMID:8144675 "One molecule of coenzyme A is bound to each alpha-subunit at a typical nucleotide-binding motif, and His-246 of each alpha-subunit is phosphorylated."]; nucleotide on the beta subunit [source: PMID:10625475 "X-ray diffraction data revealed an ADP-Mg(2+) complex bound in the ATP-grasp fold of the N-terminal domain of each beta-subunit"].
- Nucleotide use: ATP preferred, GTP accepted [source: PMID:22751660 "This contrasts with Escherichia coli SCS, which uses GDP/GTP but prefers ADP/ATP"]. UniProt gives Km 70 uM for ATP and 394 uM for GTP, kcat 2684 and 1471 per minute (attributed to PMID:10353839), so kcat/Km with GTP is about a tenth of that with ATP. GDP-forming activity is therefore kept as a non-core secondary activity, not accepted as core and not removed.
- Position 20 of the beta subunit is Pro; changing it to Gln, the residue of GTP-specific animal subunits, improves GTP use [source: PMID:10353839 "A mutant protein designed to probe nucleotide specificity (P20betaQ) had a Km(app) for GTP that was more than 5 times lower than that of wild-type SCS"].
- Evolutionary reading: the E. coli enzyme shows the dual-specificity bacterial state. It is the reason PAINT can defend GDP-forming activity at the LUCA node of the alpha family, and it is not a guide to S. cerevisiae, whose enzyme does not use GTP [source: PMID:9874242 "utilize ATP but not GTP for succinyl-CoA synthesis"]; other fungal enzymes are unassayed.
- cytoplasm (HDA) modified to cytosol; GO:0042709 marked too general beside GO:0009361; protein binding rows with the partner subunit removed under the policy.
- metal ion binding (IEA) modified to magnesium ion binding.
- PMID:7040388 has no abstract and no cached full text; its EXP row is accepted on the UniProt attribution only.

### Not done

- Fitness data: just fetch-fitness failed (the fitness browser was unreachable and no local FEBA database is installed).
- Most cited papers are abstract-only in the cache.

### OpenScientist deep research (added after the review)

`just deep-research-openscientist ECOLI sucC` completed and is stored as sucC-deep-research-openscientist.md. It agrees with every action in the review and changed none (it was later found to contain errors; see the 2026-11-12 section). It added two references that were then cached and checked: solubility and the His246 substitution [source: PMID:2548486 "No activity was detected after the histidine residue at the phosphorylation site of the alpha-subunit was replaced by aspartate"], and anaerobic repression of the operon [source: PMID:9209026 "is provided by the arcA and fnr gene products"]. The run was given the gene name, so it is a second reading of the literature, not independent evidence.

## Retrospective audit corrections (2026-11-12)

A retrospective audit of the succinyl-CoA synthetase reviews found the points below. No annotation action changed in this file. Earlier statements in these notes that were wrong have been corrected in place and are listed here.

- Fungal generalisation corrected. The earlier note said fungi have a single beta subunit that does not use GTP. Only the S. cerevisiae enzyme has been assayed [source: PMID:9874242 "utilize ATP but not GTP for succinyl-CoA synthesis"], and some early-diverging fungi keep a SUCLG2-type beta gene [source: file:yeast/LSC2/LSC2-bioinformatics/RESULTS.md "Early-diverging fungi (Mortierellomycota, Basidiobolus, Rozella) keep a SUCLG2-type beta gene with Gln at position 20, so the G-type beta gene was lost within fungi and not in the common ancestor of all fungi."]. The GO:0004776 reasons now name the S. cerevisiae enzyme only.
- Position 20 is not a predictor of nucleotide preference. Thermus aquaticus has Pro at this position and prefers GDP/GTP [source: PMID:22751660 "A water molecule and Pro20β in T. aquaticus take the place of Gln20β"]. What E. coli shares with the ADP-forming eukaryotic lineage is ADP use [source: file:yeast/LSC2/LSC2-bioinformatics/RESULTS.md "E. coli SCS has Pro20 and uses both nucleotides, with a preference for ADP (PMID:22751660), so what the A-type lineage shares with the bacterial enzyme is ADP use, not ADP specificity."].
- "ADP-forming activity is the ancestral state" removed from the GO:0004775 IBA reason. PAINT places the ADP-forming term at the root of the beta family (PTN000212531) and both the ADP- and GDP-forming terms at the LUCA node of the alpha family (PTN000122012, which is one step below the alpha-tree root). Whether the ancestor also used GDP stays an open question.
- Reverse direction in vivo. Two papers were cached and added. sucCD can be deleted (the deletion strain grows in LB) because sucAB is a second route to succinyl-CoA [source: PMID:16445752 "either sucAB or sucCD is enough to produce succinyl-CoA that is essential for cell viability"]. Insertions that abolish succinyl-CoA synthetase prevent aerobic growth on acetate or 2-oxoglutarate, and anaerobic growth needs methionine and lysine [source: PMID:2496297 "unable to grow aerobically on acetate or alpha-ketoglutarate"]. The 1989 paper also reports a 5-aminolevulinate requirement and attributes it to succinyl-CoA; that explanation is not used, because E. coli makes 5-aminolevulinate from glutamate [source: PMID:2254275 "exclusively from glutamate via the five-carbon pathway, which also occurs in plants and some bacteria including Escherichia coli"].
- The OpenScientist report is now marked UNVERIFIED. It presents heme synthesis through 5-aminolevulinate synthase as an E. coli use of succinyl-CoA, which is wrong for E. coli (see above). The earlier statement that it agrees with every action is still true of the actions; it is not a statement that the report is free of errors.
- cytoplasm (HDA, PMID:16858726). The earlier summary said the subunits were identified in the cytosolic fraction. The cached abstract does not name the subunits or a fraction for them [source: PMID:16858726 "the cytosolic and membrane protein complexes of Escherichia coli were separated"]. The summary and reason now say so; the MODIFY to cytosol rests on the IDA cytosol rows.
- Paper titles are no longer used as supporting quotes (PMID:19402753 and PMID:7040388).
- Reference verdicts for the high-throughput papers in which the subunits are not visible in the cached text (PMID:16606699, PMID:16858726, PMID:18304323, PMID:19402753) changed from VERIFIED to UNVERIFIED.
- Succinate site. Succinate binds the C-terminal domain of the beta subunit; the structural evidence is from the pig GTP-specific enzyme [source: PMID:27487822 "Succinate binds in the carboxy-terminal domain of the β-subunit."].
- Description: "Bacteria have a single beta subunit" changed to "E. coli, like most bacteria, has a single beta subunit"; some bacteria have two beta-subunit genes.
- The OpenScientist finding that Pro20 governs the preference for ADP over GDP is now a separate finding marked DISPUTED.
- Review status changed from INITIALIZED to DRAFT; no row is pending.

## Reconciliation with the Pseudomonas reviews (2026-11-18)

- GO:0046872 metal ion binding (IEA): MODIFY (to GO:0000287) changed to TOO_GENERAL. The row's own evidence is the ATP-grasp signature InterPro:IPR011761, which stops at metal ion binding and does not identify the metal. The Mg2+ evidence [source: PMID:10625475 "X-ray diffraction data revealed an ADP-Mg(2+) complex bound in the ATP-grasp fold of the N-terminal domain of each beta-subunit"] belongs to the separate GO:0000287 row, which is kept. Under the current guideline MODIFY needs the row's own evidence for the deeper term, and a term that is imprecise on its own beside a more specific asserted term is TOO_GENERAL. The line "metal ion binding (IEA) modified to magnesium ion binding" in the first review above is superseded. The P. aeruginosa and P. putida sucC reviews use the same action.
- No other change. GO:0004776 stays KEEP_AS_NON_CORE here and ACCEPT in the Pseudomonas reviews; that is a species difference (measured tenfold preference for ATP in E. coli, no preference reported for P. aeruginosa), as is GO:0042709 TOO_GENERAL beside the IDA-supported GO:0009361.


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `sucC-phylo.yaml` (`PTHR11815:SF10`, leaf `PTN000212663`, 388 aa; `P20` at `PANTHER:PTHR11815#nucleotide_base_position_20`).
- Audited all 5 GOA `IBA` rows and aligned `propagation_review` with `interpro/panther/PTHR11815/PTHR11815-review.yaml`:
  - `GO:0004775` (`succinate-CoA ligase (ADP-forming) activity`, `PTN000212531` LUCA root, 5 steps, path length 0.84): `ACCEPT` (`NO_FAILURE_CORE`), self-seeded by `UniProtKB:P0A836` (`SUPPORTS_TRANSFER`) alongside 1:1 Gammaproteobacteria ortholog *P. aeruginosa* `SucC` (`UniProtKB:P53593`, 76.8% identity over 384 columns) and A-type eukaryotic beta subunits.
  - `GO:0005829` (`cytosol`, `PTN000212645` Eubacteria speciation node, 4 steps, path length 0.681): `ACCEPT` (`NO_FAILURE_CORE`), sole seed `UniProtKB:P0A836` (`SUPPORTS_TRANSFER`).
  - `GO:0006099` (`tricarboxylic acid cycle`, `PTN000212531`): `ACCEPT` (`NO_FAILURE_CORE`), self-seeded by `UniProtKB:P0A836` (`SUPPORTS_TRANSFER`) alongside 6 eukaryotic orthologs (nearest *S. pombe* `PomBase:SPCC1620.08`, 43.5% identity over 384 columns).
  - `GO:0006104` (`succinyl-CoA metabolic process`, `PTN000212531`): `ACCEPT` (`NO_FAILURE_CORE`), seeded by 4 eukaryotic orthologs in `PTN000212530` (nearest tomato `SUCB` `UniProtKB:Q84LB6`, 45.2% identity over 383 columns).
  - `GO:0042709` (`succinate-CoA ligase complex`, `PTN000212531`): `TOO_GENERAL` (`TERM_SCOPING_PROBLEM`, `failure_modes: [GRANULARITY_MISMATCH]`), entailed by crystal-structure `IDA` `GO:0009361` on *E. coli* `SucC`.
