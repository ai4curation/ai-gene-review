# Manual deep research for PFKA

Automated Falcon/Perplexity deep research was unavailable for this review, so
the synthesis below was assembled from the seeded UniProt record and the
cached primary abstract.

Lopez et al. cloned the single-copy *Leishmania donovani* `pfk` gene and
characterized the expressed protein as an ATP-dependent
6-phosphofructokinase. The enzyme was biochemically ATP-dependent even though
its sequence was most similar to inorganic-pyrophosphate-dependent PFKs;
PPi had no effect, and AMP allosterically activated fructose-6-phosphate
turnover [PMID:12180974].

UniProtKB/Swiss-Prot Q9BIC6 curates the matching ATP-dependent Rhea/EC
reaction, EC 2.7.1.11, for beta-D-fructose 6-phosphate phosphorylation by ATP,
and it places the enzyme in glycolysis. Lopez et al. also reported a
C-terminal tripeptide that conforms to an established glycosome-targeting
signal, matching the UniProt glycosome location and the terminal peroxisomal
targeting-signal feature [PMID:12180974].

The seeded *L. donovani* GOA snapshot contains no GO-Central IBA rows for
Q9BIC6 even though its UniProt record places the protein in PTHR45770. The
InterPro API returned 404 for PTHR45770 during `fetch-gene`, so no local
PANTHER family metadata were available for review. The direct LdPFK
biochemistry makes this a candidate PAINT/GOA scope check rather than a
biological objection to ATP-PFK/glycolysis propagation if the family has an
active PAINT model.
