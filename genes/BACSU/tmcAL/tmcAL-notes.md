# tmcAL (Bacillus subtilis 168, O34513) review notes

## Sources and literature search

No provider deep research was run for this gene. I reviewed TmcAL (formerly YlbM) from the fetched UniProt record (TMCAL_BACSU), the GOA file (three IEA rows), and the literature.

The primary study is Taniguchi et al. 2018 (PMID:30150682, Nat Chem Biol 14:1010-1020). It identified the gene, characterised the reaction, solved the structure and described the deletion phenotype. UniProt cites it for every catalytic activity. Only the abstract is cached.

## Biology

- TmcAL forms ac4C at position 34 of elongator tRNA(Met) [source: PMID:30150682 "Herein, we identified Bacillus subtilis ylbM (renamed tmcAL) as a novel gene responsible for ac4C34 formation."].
- It is a ligase that uses acetate and ATP, not an acetyl-CoA acetyltransferase [source: PMID:30150682 "Unlike general acetyltransferases that use acetyl-CoA, TmcAL activates an acetate ion to form acetyladenylate and then catalyzes ac4C34 formation through a mechanism similar to tRNA aminoacylation."].
- Phenotype: the deletion strain is cold sensitive and misreads AUA codons when tilS is repressed [source: PMID:30150682 "Mistranslation of the AUA codon as Met in the ΔtmcAL strain upon tilS repression suggests that ac4C34 modification of tRNAMet and L34 modification of tRNAIle act cooperatively to prevent misdecoding of the AUA codon."].

## Annotation decisions

- **tRNA modification, MODIFY.** Replaced by GO:0002101 tRNA wobble cytosine modification and GO:0051391 tRNA acetylation.
- **GO:0016879, MODIFY.** Replaced by GO:0016880 acid-ammonia (or amide) ligase activity and the proposed new term.
- **Cytoplasm, ACCEPT.** In a bacterium, cytoplasm is an informative location.

## Gap check for the proposed term

Proposed term: "tRNA(Met) cytidine acetate ligase activity", for RHEA:58144 (EC 6.3.1.22).

Searched on 2026-12-08:
- **File:** the go-ontology working copy at `/home/user/go-ontology/src/ontology/go-edit.obo`.
  - That checkout is on the feature branch `claude/zen-meitner-rsk71c`.
  - File modification time: 2026-12-07 08:07 UTC.
  - Git access to `origin/master` was refused in this isolated worktree.
- **Queries and hits:**
  - `RHEA:58144`, `EC:6.3.1.22`, `cytidine acetate`, `tRNA(Met) cytidine`: no hits.
  - Names containing `acetylcytidine`: the single hit is N4-acetylcytidine amidohydrolase activity, a different reaction.
- **Children of GO:0016880:** none is a tRNA activity.
- **OLS cross-check:** the GO query "tRNA cytidine acetate ligase" returned nothing.
- **Nearest term:** GO:0051392 tRNA cytidine N4-acetyltransferase activity (RHEA:53876). Its definition uses acetyl-CoA and ATP, so it names a different reaction.
- **Parent:** GO:0016880 acid-ammonia (or amide) ligase activity. This is also the broadMatch target staged in `projects/RHEA/rhea2go.sssom.yaml`.
