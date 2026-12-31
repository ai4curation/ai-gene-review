# LRCH3 literature notes

## Evidence hierarchy

The strongest direct functional evidence is PMID:29467281. In cultured human RPE
and HEK293T systems, domain mapping placed DOCK7 binding at the LRCH3 LRR region
and MYO6 binding between the LRR and CH regions: [source: PMID:29467281 "These experiments showed both MYO6 and DOCK7 can bind to LRCH3; DOCK7 binds to its leucine‐rich repeats and MYO6 to a region between amino acids 383–648 (Fig 5C)."]
The LRCH3–MYO6 interaction was tested as direct by mammalian two-hybrid assay:
[source: PMID:29467281 "Indeed, our M2H assay confirmed that LRCH3 interacts directly with MYO6; the binding site again mapped to amino acids 363–648 and required both the WWY and RRL motif in the MYO6 CBD, corroborating our earlier SILAC experiments (Figs 1E and 5D)."]

The same study supports a DOCK7-induced septin displacement (DISP) module rather
than a generic binding role. LRCH3's CH-containing region recruited and
oligomerized SEPT7 in a mitochondrial knock-sideways assay [source: PMID:29467281 "Co‐expression of MitoGBD with GFP alone, full‐length GFP‐LRCH3 or GFP‐tagged domain fragments of LRCH3 in RPE cells caused all to relocalise to the mitochondria; however, only relocalisation of full‐length LRCH3 or a fragment containing its calponin homology domain triggered the concomitant recruitment, and oligomerisation, of SEPT7, from its steady state localisation along actin filaments to mitochondria (Figs 6A and EV5C)."] Coexpression with the DOCK7 DHR2
region increased the septin-ring phenotype [source: PMID:29467281 "Strikingly however, the co‐expression of LRCH3 and the DOCK7 DHR2 domain, which contains the LRCH3 and MYO6 binding sites as well as the RAC1/CDC42 GEF activity of DOCK7, caused a very dramatic increase in the number of cells (~80%) containing septin ring structures (Fig 6D)."]

## Interaction and complex boundaries

The DISP model is experimentally well motivated, but its edges are not all
equivalent. LRCH3–MYO6 was supported as direct by mammalian two-hybrid analysis,
whereas LRCH3–DOCK7 topology was mapped by pull-downs and proximity data. Septins
were not recovered in LRCH3 immunoprecipitates, so their relationship is best
described as proximity plus CH-region-dependent relocalization rather than a
proven stable binary interaction [source: PMID:29467281 "As we were unable to observe septins in LRCH3 IPs (the same IP was positive for MYO6 and DOCK7; compare Figs 5C and EV5B), we verified this interaction using a knock sideways approach that targeted GFP‐LRCH3 to mitochondria using a GFP binding domain fused to a mitochondria‐targeting sequence (MitoGBD)."] Most decisive experiments used
expressed proteins in cultured cells; they do not show that MYO6, LRCH3, DOCK7,
and septins form one constitutive endogenous complex in every tissue.

The other seeded interaction references are systematic screens and should remain
corroborative. PMID:24255178 reports a 749-edge mammalian Hippo interaction
network [source: PMID:24255178 "We identified 749 protein interactions, including 599 previously unrecognized interactions, and demonstrated that several interactions with serine and threonine phosphatases were phosphorylation-dependent."]
PMID:25416956 describes a large binary human interactome [source: PMID:25416956 "Here, we describe a systematic map of ?14,000 high-quality human binary protein-protein interactions."] PMID:33961781 is explicitly cell-line-specific AP-MS
[source: PMID:33961781 "Through affinity-purification mass spectrometry, we have created two proteome-scale, cell-line-specific interaction networks."] OpenCell combines
endogenous tagging, imaging, and mass spectrometry [source: PMID:35271311 "We combined genome engineering, confocal live-cell imaging, mass spectrometry, and data science to systematically map the localization and interactions of human proteins."] The newer U2OS map likewise integrates interaction and imaging data
[source: PMID:40205054 "Here we construct a global map of human subcellular architecture through joint measurement of biophysical interactions and immunofluorescence images for over 5,100 proteins in U2OS osteosarcoma cells."] These datasets
support context-specific association with DOCK7, MYO6, or DOCK8, but do not on
their own establish direct binding, regulatory direction, or a stable complex.

## Localization, species, paralog, and isoform boundaries

PMID:20805893 provides direct human localization evidence for an expressed
LRCH3 construct in dividing HeLa cells [source: PMID:20805893 "Similarly, we found that hLRCH3 accumulates at the cleavage furrow from anaphase onset (Figure S6C), albeit without significant cortical accumulation being observed at previous stages of mitosis."] The paper establishes that the four human paralogs share
LRR-plus-CH architecture [source: PMID:20805893 "In human, only four highly-related proteins (hLRCH1-4) simultaneously harbor these two motifs."] Its depletion,
cortical-stability, spindle-positioning, fertility, and stress phenotypes were
obtained for the single Drosophila dLRCH gene, not human LRCH3, and should not be
transferred.

The focused DISP study itself provides a useful paralog control: [source: PMID:29467281 "Although other LRCH family members such as LRCH1 were identified in the MYO6 and DOCK7 BioID data sets, no interaction between LRCH1 and MYO6 was observed, although LRCH1 did co‐immunoprecipitate DOCK7 (Fig EV4A and B)."] Thus LRCH1's
DOCK8-regulatory biology and functions reported for LRCH2 or LRCH4 are not
evidence for LRCH3. The reviewed literature does not establish an
LRCH3-isoform-specific function: expressed full-length LRCH3 constructs and
partner isoforms used in interaction datasets identify what was tested, not a
function unique to one of the four UniProt LRCH3 isoforms.

## Bottom line for later synthesis

The best-supported human LRCH3 role is an adaptor/regulatory role in the
MYO6–LRCH3–DOCK7 DISP module that reorganizes septin structures in cultured
cells. Direct LRCH3–MYO6 binding, domain-resolved partner recruitment, and the
septin-remodeling phenotype are supported; direct actin binding, universal
endosomal localization, a constitutive four-component complex, and transfer of
other LRCH-paralog functions are not.

## Re-review, 2026-12-25

**Cytoplasm (two rows) relabelled `TOO_GENERAL`.** The IEA vocabulary mapping and the
curator's IC inference from `GO:0032185` were both ACCEPTed. Both claims are true and
both are soundly made — the IC reasoning in particular is good, since a protein that
displaces septins from actin filaments and assembles cytosolic septin rings must be on
the cytoplasmic side. But this review accepts `located_in GO:0005829` cytosol on HPA
immunofluorescence, and GO places cytosol under cytoplasm with the same qualifier, so
the specific term already entails both rows. `TOO_GENERAL` judges the term, not the
evidence. `core_functions.locations` already named cytosol and is unchanged.

**Bare protein binding (six rows) now `REMOVE`.** Migrated from
`MARK_AS_OVER_ANNOTATED` under the protein-binding policy. DOCK7 is reported by five
datasets and MYO6 by three, including OpenCell's endogenous tagging, and none of it is
doubted; `GO:0005515` simply records no function. The seventh row, the focused
PMID:29467281 one, keeps `MODIFY` to `GO:0030674` protein-macromolecule adaptor
activity, which the paper earns by mapping MYO6 and DOCK7 to distinct regions of LRCH3
and concluding it is their linker [source: PMID:29467281 "The observations that MYO6 and LRCH3 both bound to the same site on DOCK7, but MYO6 and DOCK7 bound distinct sites on LRCH3 imply that LRCH3 is the linker between MYO6 and DOCK7."].

**Cytosol IBA checked against the tree.** `just phylo human LRCH3` puts PAINT node
PTN002699691 at the LRCH3 orthologue group at Euteleostomi, 12 leaves in 12 species and
one subfamily, with LRCH3 seven steps below it across no duplication and no PAINT loss,
and LRCH3 itself as the seed. Unlike the LRCH1 cytoplasm row this one carries a term
specific enough to be informative, so it stays `ACCEPT` and the check is now recorded
in `reason`.

**The `GO:0032991` NEW row was reconsidered and kept.** Proposing a root-level term is
uncomfortably close to proposing bare protein binding. It is kept because the claim
that LRCH3 is a subunit of a complex is directly demonstrated by pull-downs and domain
mapping, and the root term is the only existing class that can carry it; the `reason`
now says explicitly that it is a placeholder for the proposed DISP complex term and
should be replaced once that exists. Septins are not asserted as subunits: they were
absent from LRCH3 immunoprecipitates.

**`GO:0031106` septin ring organization kept as non-core** below the `ACCEPT`ed parent
`GO:0032185`. The ring morphology is a gain-of-function readout of overexpressed LRCH3
plus the DOCK7 DHR-2 domain, which is a real but context-specific output rather than
the normal form of septin organization. The relationship between the two rows is a
deliberate call, not an inconsistency.

**No ciliary role is recorded, and the absence was checked rather than assumed.**
PubMed title/abstract searches for LRCH3 or LRCH1 against cilium or intraflagellar
transport return nothing. That shape of query is lossy for this family — "LRCH3 AND
septin" also returns nothing, although PMID:29467281 establishes exactly that link in
its full text — so the control was run: the same query shape returns 414 hits for
"IFT88 AND cilium". The zero is therefore a real absence of indexed titles and
abstracts, not a broken query. Septins do form the diffusion barrier at the ciliary
base, so a ciliary connection is a reasonable hypothesis, but nothing in the
literature supports annotating one.

**Other recent LRCH3 papers add no function.** PubMed returns a circRNA study of the
mouse host gene in pulmonary arterial smooth muscle pyroptosis (PMID:38570000), a
melanoma fusion-partner survey (PMID:32123303), a bovine GWAS (PMID:30852025) and a
PM2.5 multi-omics mediation study (PMID:42916268). None reports an LRCH3 molecular
function and none is cited.
