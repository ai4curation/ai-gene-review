# quiC1 notes

These notes replace the ones carried over from the retired duplicate folder `quiC1_qsuB`. Those had been
written for a *C. glutamicum* qsuB request that was answered with this P. putida protein. They had no
sources, and two of their verdicts disagreed with the review: they called protocatechuate biosynthesis
accurate and Mg²⁺ binding confirmed. The review keeps both as non-core (see below). The old text is in
the Git history of this folder and of `genes/PSEPK/quiC1_qsuB/`.

- Q88JU3 (PP_2554, QuiC1) is a 3-dehydroshikimate dehydratase. It converts 3-dehydroshikimate to
  protocatechuate [source: PMID:27706847 "catalyzing the conversion of 3-dehydroshikimate to protocatechuate"].
- The enzyme acts in quinate and shikimate catabolism. In the same paper, knock-out of the
  *P. aeruginosa* quiC1 ortholog impairs growth on either substrate [source: PMID:27706847 "important for growth on either quinate or shikimate"]. The paper's P. putida contribution is the structure of this
  protein, not the knock-out.
- The review keeps `GO:0046279` protocatechuate biosynthetic process as non-core. Protocatechuate is an
  intermediate that feeds downstream aromatic degradation, so the quinate and shikimate catabolic-process
  terms are the informative ones.
- The review keeps `GO:0000287` magnesium ion binding as non-core. The IDA row reflects the Mg-bound
  crystal structure (PDB 5HMQ). Mg²⁺ is one of several divalent cations that activate the enzyme, and the
  review records Co²⁺ as preferred.
