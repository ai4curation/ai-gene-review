# Aedes aegypti QTRT1 (AAEL010993)

## Mosquito evidence

The expression study compared Aedes reproductive tissues. “Tissues-specific expressional studies revealed higher transcript levels for tRNA-modifying enzymes in the ovaries for Aedes aegypti, but not male reproductive tissues.” [PMID 35181477](https://pubmed.ncbi.nlm.nih.gov/35181477/) Its QTRT1-specific result was reported alongside the accessory subunit. “Both Q transferase subunits (i.e., QTRT1 and QTRT2) had higher expression in the ovaries than the whole body.” [PMID 35181477](https://pubmed.ncbi.nlm.nih.gov/35181477/)

Tyrosine tRNA carries a downstream derivative of queuosine. “Both digestion products indicate that manQ is at position 34 of Tyr tRNA in A. aegypti.” [PMID 39105593](https://pubmed.ncbi.nlm.nih.gov/39105593/) A second study tested microbiome-dependent queuosine in larvae. “Mosquito eggs were collected from laboratory-reared Aedes aegypti (Rockefeller strain) mosquitoes.” [PMID 42436262](https://pubmed.ncbi.nlm.nih.gov/42436262/) “Oligonucleotide analysis indicated that K12 larvae have Q present at the Asn tRNA wobble position. At the same time, this was not detected in ∆queA larvae, suggesting that the modification status at the anticodon was indeed affected by the Q-deficient microbiome.” [PMID 42436262](https://pubmed.ncbi.nlm.nih.gov/42436262/) These experiments identify the expressed gene or the modified RNA. Assignment of the base-exchange activity to the Aedes protein rests on orthology.

Europe PMC returned no hits for the literal locus AAEL010993 or accession A0A6I8TJV6. Searching Aedes aegypti with QTRT1, queuine tRNA-ribosyltransferase or tRNA guanine transglycosylase recovered the tissue and tRNA studies above. I found no direct test of catalysis, complex assembly or subcellular localization for Aedes QTRT1.

## Human enzyme and mosquito sequence

The human reconstitution separates the catalytic and accessory subunits. “Kinetic characterization of the human TGT (hQTRT1.hQTRTD1) using human tRNA(Tyr) and guanine shows catalytic efficiency (k(cat)/K(M)) similar to that of the E. coli TGT. Furthermore, site-directed mutagenesis confirms that the hQTRT1 subunit is responsible for the transglycosylase activity.” [PMID 20354154](https://pubmed.ncbi.nlm.nih.gov/20354154/) “We find that human QTRTD1 (hQTRTD1) co-purifies with polyhistidine-tagged human QTRT1 (ht-hQTRT1) via Ni(2+) affinity chromatography. Cross-linking experiments, mass spectrometry, and size exclusion chromatography results are consistent with the two proteins existing as a heterodimer.” [PMID 20354154](https://pubmed.ncbi.nlm.nih.gov/20354154/) The structure places the heterodimer on a minimal RNA substrate. “Here, we report the crystal structure of human TGT in its heterodimeric form and in complex with a 25-mer stem loop RNA, enabling detailed analysis of its dimer interface and interaction with a minimal substrate RNA.” [PMID 34241577](https://pubmed.ncbi.nlm.nih.gov/34241577/)

Human substrate kinetics distinguish free queuine from preQ1. “The 510-fold lower kcat/Km for preQ1, relative to queuine, with the human TGT indicates that the enzyme preferentially utilizes queuine.” [PMID 21131277](https://pubmed.ncbi.nlm.nih.gov/21131277/) A human mutant identifies a residue involved in recognition. “Furthermore, a human TGT mutant, whose corresponding valine (Val161) was replaced by a cysteine (SDS-PAGE in Supplemetary Figure S11B, lane 3), exhibited a significant improvement in preQ1 recognition (Figure 5) as a substantially lower Km as well as a higher catalytic efficiency were observed.” [PMID 21131277](https://pubmed.ncbi.nlm.nih.gov/21131277/)

I aligned full-length Aedes A0A6I8TJV6 (444 residues, sequence version 1), human Q9BXR0 (403 residues, sequence version 3) and Anopheles Q7QAM7 (415 residues, PANTHER 19.0 reference sequence). The three-way alignment projects global pairwise BLOSUM62 alignments onto the Aedes sequence (Biopython PairwiseAligner, gap open −10, extension −0.5). Aedes and human match at 228 of 401 paired residues. Aedes and Anopheles match at 336 of 414. The aligned sites in Aedes/human/Anopheles numbering are Asp141/105/120, Val197/161/176 and Asp315/279/294. UniProt assigns the first and last Aedes aspartates as proton acceptor and nucleophile by HAMAP rule MF_03218. The profile cross-reference is MF_00168.

## Electronic mappings and PAINT

The TreeGrafter PANTHER 19.0 node table contains this line for the Anopheles QTRT1 leaf.

```text
PTHR43530:AN60	PTHR43530:SF1  GO:0005829;GO:0008479;GO:0101030;  	PTN000239138
```

[TreeGrafter release 19.0, PAINT_Annotations/PAINT_Annotatations_TOTAL.txt](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

The released GO:0008479 IBD is at PTN002460924. The PTHR43530 family review proposes moving the gain to PTN000239101, the eukaryotic branch containing the Anopheles leaf. A0A6I8TJV6 is absent from the release tree. The project’s Aedes inventory found zero IBA annotations. Candidate PAINT request: assess the Aedes ortholog below the eukaryotic gain if the species is included, checking its branch for losses. GO:0005829 occurs in the graft table. The current family PAINT slice contains no IBD for that location. Mammalian localization leaves several possible distributions in mosquitoes. “Our search of mouse EST and cDNA data bases identified a homologue of the Escherichia coli TGT and three spliced variants of the queuine tRNA guanine transglycosylase domain containing 1 (QTRTD1) gene.” [PMID 19414587](https://pubmed.ncbi.nlm.nih.gov/19414587/) “Confocal and immunoblot analysis suggest that TGT weakly interacts with the outer mitochondrial membrane possibly through association with Qv1, which was found to be stably associated with the organelle.” [PMID 19414587](https://pubmed.ncbi.nlm.nih.gov/19414587/)

GO’s EC and UniProt subcellular-location mappings were checked on 2026-12-26.

> EC:2.4.2.64 > GO:tRNA-guanosine(34) queuine transglycosylase activity ; GO:0008479

[EC-to-GO mapping](https://current.geneontology.org/ontology/external2go/ec2go)

> UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737

[UniProt subcellular location-to-GO mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)
