# CASD1 curation notes

## Experimental evidence

Golgi membrane and topology. [source: PMID:26169044 "To analyse the subcellular localization and topology of CASD1, a full-length variant, containing an N-terminal V5 and a C-terminal Myc epitope, was expressed in the murine fibroblast cell line LM-TK−."] [source: PMID:26169044 "Under conditions that allowed antibody access to all cellular compartments (0.2% Triton X-100), both tags were detectable and showed co-localization with the Golgi marker α-mannosidase II (α-Man II)."]

Sugar nucleotide as acceptor and positional interpretation. [source: PMID:26169044 "This form was produced in baculovirus-infected Sf9 insect cells, either as wild-type variant (sCASD1-wt) or as active site serine mutant (sCASD1-S94A)."] [source: PMID:26169044 "Together, these data demonstrate that the isolated SGNH-like domain of CASD1 displays SOAT activity in vitro and transfers acetyl groups from acetyl-CoA to CMP-Neu5Ac, resulting in the formation of CMP-Neu5,9Ac2."] [source: PMID:26169044 "Although our data demonstrates that CASD1 mediates 9-O-acetylation, we cannot rule out the possibility that the enzyme initially transfers the acetyl group to the C7 position of Sia followed by migration to position C9 in a non-enzymatic step."]

CASD1 in human HAP1 cells. [source: PMID:26169044 "To confirm that CASD1 plays a crucial role in the formation of 9-O-acetylated sialoglycans, we generated a CASD1 knockout in the near-haploid human cell line HAP1 using the CRISPR/Cas9 (clustered regularly interspaced short palindromic repeats/CRISPR-associated 9) system48."] [source: PMID:26169044 "Whereas parental HAP1 cells expressed 9-O-acetylated sialoglycans in the Golgi apparatus, 9-O-acetylation was completely lost in HAP1ΔCASD1 cells (Fig. 5d)."]

Independent localization and ganglioside measurements. [source: PMID:20947662 "Expression of the Cas1 protein tagged with enhanced green fluorescent protein in mammalian and insect cells directed the protein to the medial and trans-cisternae of the Golgi."] [source: PMID:34208013 "Our data indicate a role of CASD1 in GD2 O-acetylation in BC cells and confirm a CASD1-dependent pathway for both 9-OAcGD2 and 9-OAcGD3 in SUM159PT BC cells and in CHO cells."]

Donor supply and two O-acetylation routes. [source: PMID:41917001 "Initially, we targeted SLC33A1 in the near-haploid human cell line HAP1 by introducing a microdeletion in exon 1, leading to a premature stop codon and a massive truncation of the translation product (Supplementary Fig. 1)."] [source: PMID:41917001 "Expression of ST8SIA1 in HAP1-ΔSLC33A1 cells yielded GD3, but not its 9-O-acetylated counterpart (Fig. 1b; left panel)."] [source: PMID:41917001 "The defect was rescued by the expression of human SLC33A1 (Fig. 1b, top right image), providing evidence that SLC33A1 is a crucial component of the Golgi-resident O-acetylation machinery."] [source: PMID:41917001 "Together, our data provide strong evidence that CASD1 has dual functionalities and catalyzes 7,9-di-O-acetylation through SLC33A1-dependent luminal acetylation and SLC33A1-independent transmembrane acetylation."]

Conservation in mammals. [source: PMID:30597004 "We observed a complete loss of 9-O-acetylation of sialic acid on the surface of myeloid, erythroid and CD4+ T cells in Casd1-deficient mice."]

## Annotation and family checks

QuickGO returned GO:0046381 on mouse CMAH (Q61419), another enzyme converting CMP-Neu5Ac, and GO:0006055 on human CMAS (Q8NFW8), which makes CMP-Neu5Ac. The exact GO:0046381 term was absent from the human CMAS results.

GO:0046381 has GO:0009225 nucleotide-sugar metabolic process and GO:1901135 carbohydrate derivative metabolic process among its ancestors. GO:0005975 is not on that path. The production GO-CAM index has no Q96PB1 activity.

Human H446 maps to match column 147 (one-based); all 23 leaves under PTN000338697 have histidine there. S94, D270 and H273 have no match columns in the release alignment.

The family review separates the deuterostome PAINT gains from the plant wall-polysaccharide branches. The dedicated module follows donor supply and O-acetylation downstream of the CMP-sugar import step already covered by sialic_acid_metabolism.

Manual primary-literature review. The configured Perplexity provider was unavailable.

7-O product and acceptor specificity. [source: PMID:20947662 "Overexpression of the Cas1 protein in combination with α-N-acetyl-neuraminide α-2,8-sialyltransferase 1 (GD3 synthase) resulted in an up to 40% increased biosynthesis of 7-O-acetylated ganglioside GD3."] Cellular GD3 composition identifies the 7-O product but does not identify the substrate at the transfer step. The purified-domain study above allows C7-to-C9 migration.

Transmembrane donor access. [source: PMID:41917001 "Collectively, these data indicate that the CTMR of CASD1 functions as an SLC33A1-independent TM SOAT with direct access to cytosolic acetyl-CoA."] H446 conservation across the animal and plant branches does not assign an acceptor. The reproducible within-clade comparison is in CASD1-bioinformatics/RESULTS.md.
