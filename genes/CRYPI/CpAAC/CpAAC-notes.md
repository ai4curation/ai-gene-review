# CpAAC nucleotide exchange

King et al. use CpAAC for the product of cgd8_1210 (Q5CW91) in *Cryptosporidium parvum*. UniProt calls the protein ADT_CRYPI and gives the locus as its ORF name. The paper compares recombinant CpAAC with conventional mitochondrial ADP/ATP carriers. [King et al., section 2.1](https://doi.org/10.3390/ijms21238971) · [UniProt record](CpAAC-uniprot.txt)

## What the transport assay measured

In Figure 7A, ATP inside membrane vesicles supported ADP uptake through CpAAC. TDP, TTP, UDP and UTP also supported exchange at rates comparable to those for adenine nucleotides. This directly supports a pyrimidine nucleotide transporter annotation alongside ATP:ADP antiporter activity. Competition alone was less discriminating. Guanosine nucleotides competed for binding in Figure 6 but showed little transport in Figure 7A. The paper leaves the physiological use of the transported pyrimidines open. [King et al., section 2.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7730227/)

## Native location and ATP flux

The study identified the SLC25 family relationship by sequence and measured exchange in reconstituted membranes. It predicts that CpAAC acts in the mitosome. GO classifies the mitosome as a mitochondrion-derived organelle on its own branch. The mitochondrial inner membrane term imported through InterPro therefore takes the evidence further than the study can support. The ADP and ATP process rows can each retain their experimentally established cargo by generalizing to ADP transport and ATP transport. [King et al., sections 2.1–2.3](https://doi.org/10.3390/ijms21238971) · [GO mitosome](https://www.ebi.ac.uk/QuickGO/term/GO:0032047)

The UniProt FUNCTION comment describes ADP import for mitosomal ATP synthesis and ATP export to fuel the cell. King et al. instead propose ATP import because the organelle lacks oxidative phosphorylation. Their exchange assay does not measure net flux in the native organelle. A later experimental study of other *C. parvum* membrane proteins also describes the CpAAC localization as predicted and explicitly leaves it open. [King et al., Discussion](https://doi.org/10.3390/ijms21238971) · [Later assessment of mitosome function, Discussion](https://doi.org/10.1128/mbio.01120-25) · [UniProt FUNCTION comment](CpAAC-uniprot.txt)

## Candidate PAINT request

Q5CW91 belongs to PTHR45635:SF14. In the PANTHER 19.0 snapshot of 2026-08-28, TreeGrafter places the family root AN0 at PTN001942457 in SF14. Its ATP:ADP antiporter IBD assertion has experimental seeds including human P12235 and budding yeast S000004660. The Iowa II coverage diagnostic found zero PAINT leaf rows and the CpAAC GOA export contains no IBA row. A future Iowa II leaf placement would allow a curator to assess inheritance of the antiporter function. Substrate exchange has direct support in CpAAC. The root's membrane and mitochondrial transport assertions require separate evidence about its location. [Family members](../../../interpro/panther/PTHR45635/PTHR45635-entries.csv) · [PAINT assertions](../../../interpro/panther/PTHR45635/PTHR45635-paint.tsv) · [TreeGrafter snapshot](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [Iowa II coverage diagnostic](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

The Falcon and Perplexity research providers were unavailable for this session. The source checks above were performed directly against the papers and database records.
