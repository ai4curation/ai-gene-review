# Ixodes Cbp20 / NCBP2 review notes

A deep-research-perplexity-lite run for IXOSC/B7P877 with alias NCBP2 failed
because only the claude_code provider was available in the wrapper.

`just fetch-gene-pmids IXOSC B7P877` found no publication IDs in the seeded GOA
review. I searched PubMed/web for NCBP2, CBP20, cap-binding complex, pre-mRNA
splicing, mRNA export, nonsense-mediated decay and primary miRNA processing and
cached representative primary papers for the conserved CBP20/CBP80 functions.

## Conserved cap-binding complex activity

- B7P877 is a reviewed 152-amino-acid Ixodes scapularis Cbp20 protein assigned
  by UniProt to the PANTHER `PTHR18847` 20 kDa nuclear cap-binding protein
  family and `PTHR18847:SF0` nuclear cap-binding protein subunit 2 subfamily.
  Its UniProt record infers a nuclear Cbp20/Cbp80 cap-binding-complex function
  by similarity.
- The PANTHER 19.0 placement puts B7P877 at leaf `PTN001821419`, eight
  speciation steps below the `PTHR18847` Eukaryota root with no duplication on
  the target path. `just paint-losses IXOSC B7P877` reported no IBD or IKR loss
  on the gene lineage.
- Mazza et al. solved the human CBC structure bound to an m7GpppG cap analog and
  showed that cap binding folds CBP20's N- and C-terminal extensions around the
  cap dinucleotide [source: PMID:12374755 "Comparison with the structure of uncomplexed CBC shows that cap binding induces co-operative folding around the dinucleotide of some 50 residues from the N- and C-terminal extensions to the central RNP domain of the small subunit CBP20"].
- Izaurralde et al. purified human CBC as a two-subunit CBP80/CBP20 complex and
  showed that CBC depletion blocks an early step in adenoviral pre-mRNA splicing
  in HeLa extracts [source: PMID:8069914 "Extracts immunodepleted of CBC do not efficiently splice an adenoviral pre-mRNA owing to blockage of an early step in splicing complex formation"].
- Visa et al. used human CBP20 antibodies to follow the orthologous Chironomus
  tentans protein on Balbiani ring pre-mRNPs and showed that CBP20 binds nascent
  transcripts early and remains on the 5' end during passage through the nuclear
  pore [source: PMID:8601613 "We demonstrate that CBP20 binds to the nascent pre-mRNA shortly after transcription initiation, stays in the RNP particles after splicing has been completed, and remains attached to the 5' domain during translocation of the RNP through the nuclear pore complex (NPC)"].
- Ishigaki et al. tied mammalian CBP20 to NMD-susceptible mRNPs before CBC is
  replaced by eIF4E [source: PMID:11551508 "Data indicate that NMD takes place in association with CBP80. We defined other components of NMD-susceptible mRNP as CBP20, PABP2, eIF4G, and the NMD factors Upf2 and Upf3"].

## Primary miRNA processing

- The ARBA primary-miRNA-processing row is plausible but secondary for Ixodes
  Cbp20. Arabidopsis cbp20/cbp80 mutants have lower miRNA levels and higher
  pri-miRNA levels [source: PMID:18829588 "Here, we show that cbp20 and cbp80 mutants have reduced miRNA levels and increased pri-miRNA levels"], and C. elegans
  cbp-20/ncbp-2 and cbp-80/ncbp-1 depletion gives a comparable block at the
  primary miRNA stage [source: PMID:20436454 "Moreover, pre- and mature miRNAs become depleted, whereas primary miRNA transcripts accumulate"].

## siRNA and antiviral immunity

- UniProt's homology-inferred function text states that Cbp20 participates in
  siRNA processing and restricts viral RNA production by similarity. I did not
  find direct Ixodes evidence for that claim or add a GO biological-process row
  for antiviral RNAi, but the vector relevance makes it a useful experimental
  question for future tick-virus challenge studies.

No paper I found directly assays Ixodes Cbp20, but the PANTHER tree contains no
duplication or loss event that would make the tick protein diverge from the
well-supported eukaryotic NCBP2/CBP20 functions.
