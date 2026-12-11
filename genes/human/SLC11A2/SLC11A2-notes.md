# SLC11A2 curation notes

`just deep-research-perplexity-lite human SLC11A2` was attempted for this review but
the local provider registry only exposed `claude_code`, so the literature synthesis
below is manual and limited to the cached primary publications, UniProt text and
Reactome event summaries used by the seeded rows.

SLC11A2/DMT1 is the broadly expressed proton-coupled divalent-metal symporter. It
supports core ferrous-iron uptake at the apical membrane of enterocytes and export
of transferrin-cycle iron from endosomes. PMID:39824808 directly assayed purified
human DMT1 and NRAMP1, showing Mn2+ and Fe2+ uptake into proteoliposomes and
metal-coupled H+ flux. Earlier isoform work established apical/endosomal routing:
PMID:12475959 reports that GFP-tagged DMT1A localizes to late endosomes and
lysosomes, GFP-tagged DMT1B localizes to early endosomes, and both localize to the
apical plasma membrane in polarized MDCK cells.

DMT1 can transport a broad range of divalent metals in experimental systems.
PMID:12662899 supports pH-dependent Cd2+ transport by human Nramp2; PMID:12127992
supports H+-dependent Pb2+ transport by DMT1 expressed in yeast and higher Pb uptake
in DMT1-overexpressing HEK293 cells; PMID:12734107 supports DMT1-dependent apical
Cu1+ uptake in Caco-2 cells; and PMID:17109629/PMID:39824808 support Fe2+, Mn2+,
Co2+, Cd2+, Ni2+ and Zn2+ transport biophysically. Fe2+ and Mn2+ are the core
physiological substrates; the toxic-metal and non-iron uptake rows are retained only
as non-core transport activities unless they are generic parents or simple metal
binding rows.

Several SLC11A2 rows rest on localization screens. The 2014 Wolff et al. abstract
supports DMT1 in the mitochondrial outer membrane, but the NK-cell membrane proteome
(PMID:19946888), the lysosomal membrane proteome (PMID:17897319) and the HPA
mitochondrion row from GO_REF:0000052 do not identify SLC11A2 in the cached abstract.
Those rows are left unresolved unless an independent cached primary paper directly
supports the same compartment.
