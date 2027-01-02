# ADF1 manual curation notes

## Search and evidence

ADF1 is also called AAF1 and CAD1. The fetched UniProt record maps the reviewed
protein to CAALFM_C306470WA / CaO19.7436 and describes it as an adherence
factor, but it has no PANTHER, Pfam, InterPro, signal-peptide, transmembrane or
GPI-anchor feature that would explain a molecular function or a surface
localization [source: file:CANAL/ADF1/ADF1-uniprot.txt "Name=ADF1; Synonyms=AAF1; OrderedLocusNames=CAALFM_C306470WA;"].

NCBI PubMed search
`((Candida albicans[Title/Abstract]) AND (AAF1[Title/Abstract] OR CAD1[Title/Abstract] OR ADF1[Title/Abstract] OR CaO19.7436[Title/Abstract] OR ORF19.7436[Title/Abstract]))`
on 2026-12-05 returned 6 records. The relevant primary papers were the
Fu/Edwards CAD1/AAF1 cloning paper, the Rieg/Edwards AAF1-null paper, and the
Li/Palecek heterologous S. cerevisiae screen; the remaining hits were two
CAD/CAM dental-material papers and a Yarrowia Aaf1/Aaf2 paper that is relevant
for Aaf1-family domain architecture but does not define C. albicans Aaf1's
molecular activity. Homann et al. was retrieved from the GOA seed rather than
from this title/abstract synonym search.

Manual inspection of P46589 identified the two central Myb/SANT-like
helix-turn-helix regions that Xu et al. 2025 diagrammed for C. albicans Aaf1:
residues 324-360, `FTPEQDDMIVNLKKKGKSWVEIAEITGVGSYLAARNR`, and residues
391-425, `GEIEKWRFICCELNKSTNKNFTDYECREMIRQLFW`
[source: file:CANAL/ADF1/ADF1-bioinformatics/RESULTS.md "Manual inspection of P46589 recovered two Myb/SANT-like helix-turn-helix regions"]. The 2025 Yarrowia study
states that C. albicans Aaf1 contains two tandem SANT domains
[source: PMID:40823848 "C. albicans Aaf1 (adhesion and aggregation factor 1) contains two tandem SANT domains."]. That sequence architecture supports the
probable-transcription-regulator model but is not direct C. albicans
DNA-binding evidence.

Barki et al. cloned a C. albicans fragment that conferred autoaggregation and
adhesion on S. cerevisiae, including buccal epithelial-cell adhesion in the
reduced 3.3-kb subclone [source: PMID:8366054 "A subclone bearing a reduced insert of 3.3 kb retained the ability to autoaggregate, to bind to treated and untreated polystyrene, and to adhere to buccal epithelial cells, unlike appropriate controls."]. Barki et al. then raised an antiserum against the transformed
S. cerevisiae cells and interpreted the phenotype as a candidal surface antigen
[source: PMID:7927663 "The data suggest that the observed adhesion-autoaggregation phenotype is due to the presence of a specific candidal antigen on the outer surface of the transformant cells."].

Fu et al. recloned the same ORF as CAD1/AAF1 in an endothelial-cell adhesion
screen and showed that it likely works as an intracellular regulator of
S. cerevisiae flocculation rather than a surface adhesin [source: PMID:9573092 "The predicted protein encoded by CAD1/AAF1 contained features suggestive of a regulatory factor. Consistent with this finding, immunoelectron microscopy revealed that CAD1/AAF1 localized to the cytoplasm and nucleus but not the cell wall or plasma membrane of the transformed yeasts."].

Rieg et al. made multiple C. albicans aaf1 heterozygous and homozygous mutants.
They found that the null mutants were not defective for endothelial-cell
adhesion and that their growth and virulence differences were heterogeneous
clone effects rather than AAF1-copy-number effects [source: PMID:10377090 "These null mutants adhered to endothelial cells to the same extent as did the parent organism."]. This is the strongest caution against transferring the heterologous
S. cerevisiae adhesion phenotype directly to native C. albicans adhesion.

Li and Palecek recovered AAF1 in a second S. cerevisiae genomic-library screen
for Candida genes that can promote adhesion and pseudohyphal growth. The same
abstract groups AAF1 with genes that upregulate S. cerevisiae endogenous
adhesins, in contrast to EAP1, which they interpreted as a direct heterologous
adhesion factor [source: PMID:16321041 "One C. albicans gene, EAP1, appears to directly mediate adhesion and morphogenesis while the remaining five (EAP2, SWI1, MSB1, AAF1, and TEC1) upregulate expression of endogenous S. cerevisiae adhesins."].

Homann et al. included AAF1 in their deletion collection of C. albicans
transcriptional regulators, which it defined as proteins that bind DNA and
influence transcription rate [source: PMID:20041210 "We defined transcriptional regulators as any protein that binds DNA in and around a gene and influences its transcription rate."]. Homann et al. also identified aaf1 mutants among
fluconazole- or fenpropimorph-resistant knockouts in the main text. Dataset S2
from the same paper states that `aaf1` mutants had weak fluconazole resistance
and reduced colony wrinkling on YEPD, YEPD plus 10% serum, and Spider medium at
37 C, followed by reduced wrinkling in single-cell-derived colonies on Spider
at 30 C.

## Curation decisions

- Keep the molecular-function ND row. The primary papers support a regulatory
  role, and sequence analysis supports a tandem Myb/SANT-like architecture, but
  none identify whether C. albicans Aaf1 directly binds DNA, binds another
  regulator, or acts through another molecular activity.
- Keep the broad transcription-regulation and filamentous-growth rows as the
  only direct C. albicans biological-process signals in GOA.
- Mark the adhesion rows as over-annotated. ADF1/AAF1/CAD1 can induce
  adhesion and flocculation in S. cerevisiae, but the later null-mutant paper
  found no loss of native C. albicans endothelial-cell adhesion, and the
  protein is unlikely to be the surface antigen proposed by the 1993/1994
  papers.
