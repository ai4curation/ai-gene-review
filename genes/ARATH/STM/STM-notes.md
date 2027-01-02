# STM review notes

Review scope: Arabidopsis thaliana STM / SHOOT MERISTEMLESS, UniProt Q38874,
At1g62360. Files reviewed: `STM-ai-review.yaml`, `STM-goa.tsv`,
`STM-uniprot.txt`, `STM-deep-research-falcon.md`, local cached publications
referenced by GOA, and PANTHER family context `PTHR11850`.

Key synthesis:

- STM is a class I KNOX/TALE homeobox transcription factor. UniProt states it is
  required for shoot apical meristem formation and probably binds the DNA
  sequence 5'-TGAC-3' [source: file:ARATH/STM/STM-uniprot.txt "Required for shoot apical meristem (SAM) formation during embryogenesis"] [source: file:ARATH/STM/STM-uniprot.txt "Probably binds to the DNA sequence 5'-TGAC-3'"].
- STM suppresses differentiation and promotes cell division in the meristem
  independently of WUS [source: PMID:12070094 "STM suppresses differentiation independently of WUS and is required and sufficient to promote cell division"].
- STM contributes to CLV3/stem-cell homeostasis with WUS at later developmental
  stages [source: PMID:12068101 "At later developmental stages, WUS promotes the level of CLV3 expression, together with STM"].
- STM/KNOXI activity activates cytokinin biosynthesis, including AtIPT7 induction
  and increased cytokinin levels [source: PMID:16139212 "activation of cytokinin biosynthesis mediates KNOXI function in meristem maintenance"].
- STM nuclear localization depends on BLH/BELL partner heterodimerization
  [source: PMID:16513846 "STM is targeted into the nuclear compartment through heterodimerization with BLH partner proteins"].
- STM trafficking is regulated by FTIP3/FTIP4 and is tied to nuclear recycling,
  plasma membrane localization, and intercellular trafficking [source: PMID:29742441 "This facilitates STM recycling to the nucleus"] [source: PMID:29742441 "STM localizes substantially to the plasma membrane, which promotes intercellular trafficking"].
- Generic `protein binding` rows were not treated as core functions. Targeted
  KNOX-BELL interaction evidence was modified to `protein heterodimerization
  activity`; high-throughput generic interaction rows were removed or marked
  over-annotated where they did not add mechanistic STM evidence.
- The RNA-binding GOA row was removed. The accessible PMID:17965274 text supports
  MPB2C as an RNA and HD motif binding protein, and UniProt describes STM RNA
  binding as "By similarity", not direct Arabidopsis STM evidence.

## 2026-12-04: re-review of REMOVE actions

- The RNA-binding row (IDA, PMID:17965274) is now UNDECIDED, not REMOVE. The cached text of the paper lacks the results section, so an RNA-binding assay on STM cannot be excluded. UniProt made RNA binding rows from this paper on the same day for MPB2C of tobacco and Arabidopsis, for maize KN1 and for STM (QuickGO, checked 2026-12-04). Its STM entry points both ways: the function comment states RNA binding by similarity to maize KN1, and the subunit comment cites this paper for the statement that binding to MBP2C reduces RNA binding capacity. The full text is in PubMed Central (PMC2174720) but could not be retrieved for this review.
