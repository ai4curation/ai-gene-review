# Tbp in Ixodes scapularis

Tbp A0ACM8DS60 (303 aa, XP_029827343.1) and A0ACM8FPW5 (281 aa, XP_042143686.1) both map to LOC8030625. The UniProt records identify alternative translations. They do not distinguish their promoter roles. See Tbp-uniprot.txt and Tbp-mappings.txt. The tick qPCR study (PMID:23427655) does not distinguish those protein models.

The tree and alignments distinguish canonical Tbp from the separately encoded Trf2 at LOC8028757. The older canonical tick protein B7PSA7 has 276 identities across 276 aligned residue pairs with the current record, with gaps. It shares a speciation ancestor with fly TBP and also with fly TRF1. The latter matters for Pol III tRNA transcription: in fly, TBP supports U6 transcription and TRF1 supports tRNA transcription (PMID:23955442, excerpt below). Comparable promoter functions cannot be inferred from the family name alone. Reproduce the comparison from the repository root with `uv run python genes/IXOSC/Tbp/compare_tbp_family.py`. Output is in Tbp-family-comparison.txt.

The TFIIA promoter-recognition module on main models canonical Tbp at TATA DNA. QuickGO definitions checked 2026-12-28 distinguish GO:0000979 (Pol II core promoter) from GO:0000978 (upstream cis-regulatory site). GO:0001006 is a child of GO:0000992 and covers the U6-type upstream promoter. Rules ARBA00028975, ARBA00092969 and ARBA00088486 include FF:000002 plus Arthropoda. ARBA00089073 uses that FunFam plus Ecdysozoa. Checked the conditionSets in each UniProt ARBA JSON record. These conditions select a fold and clade, without testing promoter choice.

Europe PMC searches on 2026-12-28 included Ixodes with the gene name, accession and RefSeq protein, and donor searches for TBP, TFIIA, U6, TRF1 and tRNA. The tick expression paper and the reconstitution, structure and depletion papers answer different questions. No tick assay assigning this translation to tRNA versus U6 promoters was identified.

## Primary evidence

- PMID:23427655 (abstract) — “We tested candidate genes that were predicted from I. scapularis genome data to encode glyceraldehyde 3-phosphate dehydrogenase (gapdh), ribosomal protein L13A (l13a), TATA box-binding protein (tbp), ribosomal protein S4 (rps4), glucose 6-phosphate dehydrogenase (gpdh), and beta-glucuronidase (gusb).”
- PMID:8413604 (abstract) — “The 2.5 A crystal structure of a TATA-box complex with yeast TBP shows that the eight base pairs of the TATA box bind to the concave surface of TBP by bending towards the major groove with unprecedented severity.”
- PMID:24958592 (results) — “To investigate the factors that are specifically required for transcription from TCT-dependent RP gene promoters, we used an RNAi depletion assay in Drosophila S2 cells to screen candidate proteins for transcriptional activity with TCT-dependent promoters but not a TATA-dependent promoter.”
- PMID:24958592 (results) — “Conversely, depletion of TBP caused a decrease in TATA transcription but not TCT transcription (Fig. 1B).”
- PMID:7958898 (abstract) — “Drosophila transcription factor IIA (TFIIA) is composed of three subunits (30, 20, and 14 kD) that function during initiation of transcription.”
- PMID:7958898 (abstract) — “In contrast, the holo-dTFIIA (L/S) binds TBP with high affinity. The dTFIIA-L/S complex also binds cooperatively with TBP to TATA box DNA sequences, generating an extended DNase footprint pattern.”
- PMID:27112515 (abstract) — “RNA polymerase III-transcribed U6 snRNA genes have gene-external promoters that contain TATA boxes. U6 TATA sequences are bound by TFIIIB that in Drosophila contains the three subunits TBP, Brf1, and Bdp1.”
- PMID:23955442 (abstract) — “Moreover, U6 transcription in vitro effectively utilizes TBP, whereas TBP cannot substitute for TRF1 to promote tRNA transcription in vitro. Thus, in fruit flies, different classes of RNA polymerase III promoters differentially utilize TBP and TRF1 for the initiation of transcription.”
- PMID:1480467 (abstract) — “Using the gel shift assay to monitor initiation complex assembly on a yeast tRNA gene, we show that TBP is required for the TFIIIC-dependent assembly of TFIIIB.”
