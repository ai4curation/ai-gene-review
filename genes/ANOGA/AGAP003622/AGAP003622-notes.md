# Anopheles gambiae AGAP003622 (QTRT1)

## Function and substrate

The human reconstitution assigns the exchange reaction to QTRT1 and identifies the protein paired with it. “Kinetic characterization of the human TGT (hQTRT1.hQTRTD1) using human tRNA(Tyr) and guanine shows catalytic efficiency (k(cat)/K(M)) similar to that of the E. coli TGT. Furthermore, site-directed mutagenesis confirms that the hQTRT1 subunit is responsible for the transglycosylase activity.” [PMID 20354154](https://pubmed.ncbi.nlm.nih.gov/20354154/) “We find that human QTRTD1 (hQTRTD1) co-purifies with polyhistidine-tagged human QTRT1 (ht-hQTRT1) via Ni(2+) affinity chromatography. Cross-linking experiments, mass spectrometry, and size exclusion chromatography results are consistent with the two proteins existing as a heterodimer.” [PMID 20354154](https://pubmed.ncbi.nlm.nih.gov/20354154/)

The human heterodimer prefers free queuine. A substitution in human QTRT1 changes recognition of the precursor preQ1. “The 510-fold lower kcat/Km for preQ1, relative to queuine, with the human TGT indicates that the enzyme preferentially utilizes queuine.” [PMID 21131277](https://pubmed.ncbi.nlm.nih.gov/21131277/) “Furthermore, a human TGT mutant, whose corresponding valine (Val161) was replaced by a cysteine (SDS-PAGE in Supplemetary Figure S11B, lane 3), exhibited a significant improvement in preQ1 recognition (Figure 5) as a substantially lower Km as well as a higher catalytic efficiency were observed.” [PMID 21131277](https://pubmed.ncbi.nlm.nih.gov/21131277/)

The human heterodimer structure resolves the RNA-bound complex. A separate RNA contact belongs to the accessory subunit QTRT2. “Here, we report the crystal structure of human TGT in its heterodimeric form and in complex with a 25-mer stem loop RNA, enabling detailed analysis of its dimer interface and interaction with a minimal substrate RNA.” [PMID 34241577](https://pubmed.ncbi.nlm.nih.gov/34241577/) “Based on a model of bound tRNA, we addressed a potential functional role of the catalytically inactive subunit QTRT2 by UV-crosslinking and mutagenesis experiments, identifying the two-stranded βEβF-sheet of the QTRT2 subunit as an additional RNA-binding motif.” [PMID 34241577](https://pubmed.ncbi.nlm.nih.gov/34241577/)

## Evidence for transfer to the mosquito

The PANTHER 19.0 PTHR43530 alignment places human Q9BXR0 Asp105, Val161 and Asp279 opposite mosquito Q7QAM7 Asp120, Val176 and Asp294, respectively. Both full-length release sequences match their UniProt sequence version 3. Mapping each alignment row to its own full sequence gives unambiguous coordinates for all three sites. The UniProt feature tables identify the first aspartate as proton acceptor and the second as nucleophile. Q7QAM7 lists HAMAP profile MF_00168, and its catalytic annotations cite HAMAP rule MF_03218.

The PAINT gain at PTN002460924 covers 104 leaves. The proposed gain at its eukaryotic child PTN000239101 retains 100 leaves, including this mosquito and the two mammalian seeds, and excludes the four bacterial homologs. PTHR43530:SF1 spans both branches. The human and mosquito sequences meet at the bilaterian node PTN000239104 with 59.5% identity over 388 aligned positions. The path to the mosquito carries no recorded loss. The proposal in the family review therefore preserves the mosquito activity annotation.

Europe PMC searches for AGAP003622 and Q7QAM7, followed by Anopheles gambiae with QTRT1, queuine tRNA-ribosyltransferase or tRNA guanine transglycosylase, did not identify a biochemical or complex-membership assay of this mosquito protein. The human assays and the alignment support both assignments by inference.

## Electronic mapping sources

The reaction in UniRule UR000370983 specifies free queuine and guanosine 34 in tRNA. The reaction identifies the incoming substrate. The evidence for salvage comes from the absence of a de novo pathway in eukaryotes. “Unlike eubacteria, which biosynthesize queuine from its precursor preQ1, eukarya lack a queuine biosynthesis pathway and are required to obtain queuine from diet as a nutrient factor (39) or through a salvage mechanism that is yet to be fully characterized (40).” [PMID 21131277](https://pubmed.ncbi.nlm.nih.gov/21131277/) The two InterPro2GO fold mappings for GO:0006400 establish only a role in tRNA modification.

GO's external mapping files contained the following entries on 2026-12-26.

> EC:2.4.2.64 > GO:tRNA-guanosine(34) queuine transglycosylase activity ; GO:0008479

[EC-to-GO mapping](https://current.geneontology.org/ontology/external2go/ec2go)

> UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737

[UniProt subcellular location-to-GO mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)
