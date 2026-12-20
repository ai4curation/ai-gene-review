# P. falciparum 3D7 GMP synthase

PF3D7_1012600 (Q8IJR9, chromosome 10) is the GMP synthase in the guanylate branch downstream of IMP. Bhat and colleagues measured ordered binding of ATP and then XMP in the synthetase domain. The glutaminase domain supplies nitrogen from glutamine. Later structural and kinetic studies showed how these activities are coupled within one protein. The 3D7 accession identifies the reviewed locus. The cited biochemical abstracts identify the species without specifying an isolate. [Kinetics, PMID:17868038](https://pubmed.ncbi.nlm.nih.gov/17868038/) · [Structural study, PMID:26592566](https://pubmed.ncbi.nlm.nih.gov/26592566/) · [Domain coupling, PMID:32358899](https://pubmed.ncbi.nlm.nih.gov/32358899/)

## Nitrogen donor

GO:0003921 specifies free ammonium. GO:0003922 specifies glutamine and releases glutamate. The NMR study detected external ammonia in GMP, including when glutamine was present. This establishes a capacity of the purified enzyme. The experiment does not assign flux from external ammonia to GMP synthesis in parasite cells. UniProt records the ammonia reaction as an in vitro activity of uncertain physiological relevance. The glutamine-dependent reaction is the experimentally supported core. [NMR study, PMID:21413787](https://pubmed.ncbi.nlm.nih.gov/21413787/) · [Ammonium reaction](https://www.ebi.ac.uk/QuickGO/term/GO:0003921) · [Glutamine reaction](https://www.ebi.ac.uk/QuickGO/term/GO:0003922) · [UniProt entry](https://www.uniprot.org/uniprotkb/Q8IJR9/entry)

## Automated mapping

ARBA00027112 outputs GMP metabolic process. Its first condition set combines IPR001674, IPR004739 and IPR014729. Q8IJR9 carries all three signatures. The GMP synthase C-terminal and glutamine amidotransferase signatures in that set identify the biosynthetic enzyme. InterPro2GO maps IPR001674 to GMP biosynthesis. This supports refining the ARBA row for this particular protein, without changing the rule for its other condition sets. [ARBA rule](https://rest.uniprot.org/arba/ARBA00027112.json) · [InterPro2GO mappings](../../../rules/arba/_interpro2go.txt)

## Phylogenetic and reference checks

PANTHER 19.0 places Q8IJR9 in PTHR11922:SF2. PAINT node PTN000229987 carries IBD assertions for the ammonium reaction, GMP biosynthesis and cytosol. The parasite accession itself is a seed for GMP biosynthesis. Human and E. coli proteins seed the cytosol assignment. The enzyme assays cited above do not directly localize the parasite protein. The family review also supports the glutamine-dependent activity across this family. [Family review](../../../interpro/panther/PTHR11922/PTHR11922-review.yaml) · [Archived IBD rows](../../../interpro/panther/PTHR11922/PTHR11922-paint.tsv) · [3D7 tree placement](GMPS-phylo.yaml)

Both GeneDB ISS rows cite the survey of chromosomes 1, 3–9 and 13, which omits chromosome 10. Neither row supplies a similarity donor in the GOA snapshot. The citation remains unverified for this locus. The primary kinetic paper independently identifies the GMP-producing reaction. [Chromosome survey, PMID:12368867](https://pubmed.ncbi.nlm.nih.gov/12368867/) · [GOA snapshot](GMPS-goa.tsv)

The enzyme corresponds to the XMP-to-GMP reaction in the purine nucleotide interconversion module (`gmps_activity`). This branch can start from salvaged purines. No annotation for building a purine ring de novo follows from this reaction. [Purine nucleotide interconversion module](../../../modules/purine_nucleotide_interconversion.yaml)
