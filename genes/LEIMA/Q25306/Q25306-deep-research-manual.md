# Q25306 / LACK manual deep-research fallback

Automated Falcon and Perplexity-lite deep research were unavailable for this
review, so the literature synthesis below was assembled from the cached primary
papers.

## Literature synthesis

LACK was cloned as a protective *Leishmania major* antigen and recognized as a
36 kDa WD-repeat protein that is expressed in both parasite life-cycle stages
[source: PMID:7725103 "A conserved 36-kilodalton member of the tryptophan-aspartic acid repeat family of proteins was identified that was expressed in both stages of the parasite life cycle."].

Gene-targeting of the four-copy *lack* locus established that a single intact
copy is enough for promastigote growth but not for robust mammalian-stage
fitness: single-copy parasites were severely attenuated in BALB/c mice and in
macrophages, and complete loss of LACK could not be recovered [source: PMID:14657221 "single copy lack1 or lack2 parasites remained essentially avirulent, even when introduced into highly immunodeficient mice"]. The same study localized a
GFP-LACK fusion throughout the *L. major* promastigote cytosol [source: PMID:14657221 "fluorescent imaging of L. major promastigotes expressing a GFP-LACK fusion protein (Fig. 2 B) demonstrated LACK throughout the parasite cytosol."].

LACK is a ribosome-associated RACK1 ortholog. Choudhury et al. showed that LACK
co-sediments with monosome and polysome fractions, and that two LACK copies
make parasites more resistant to inhibitors of translation initiation and
elongation than one-copy LACK/- parasites [source: PMID:21677780 "LACK co-sedimented in monosome and polysome fractions with the 60S ribosomal stalk protein PO"] [source: PMID:21677780 "LACK/LACK and LACK/TbRACK1 lines were more resistant to translation inhibitors than LACK/- L. major."]. The canonical eukaryotic RACK1 motif is RDK, but
Leishmania LACK carries RDG at the orthologous residues [source: PMID:30842271 "The RDK motif is highly conserved among eukaryote RACK1s, including those from Homo sapiens, Saccharomyces cerevisiae, Cryptococcus neoformans, and the trypanosomatid protozoan parasite Trypanosoma brucei (9, 11). Intriguingly, despite the close evolutionary relatedness of T. brucei and L. major, the orthologous motif in LACK is RDG."]. Replacing one *L. major* LACK copy with
the related *T. brucei* RACK1 restored host-temperature growth and virulence but
altered translation-inhibitor sensitivity, arguing that LACK's ribosomal
scaffold activity, not just WD-repeat identity, is tuned for Leishmania
translation.

The major downstream phenotype identified for LACK-deficient parasites is loss
of mitochondrial cytochrome c oxidase expression under mammalian heat stress.
Cardenas et al. found that LmCOX4 protein, COX activity, oxygen consumption,
mitochondrial membrane potential, ATP production, and macrophage parasitization
were all impaired in LACK/- parasites at 35 C; expressing LmCOX4 restored the
intracellular-parasitization defect [source: PMID:25582232 "overexpression of LmCOX4 overcomes the intracellular virulence defect of LACK/- L. major."]. The
2019 ribosome-binding-motif mutant first resolved wild-type LACK to the 40S
ribosomal subunit [source: PMID:30842271 "Consistent with other RACK1 family members (15), WT LACK also shows preferential cosedimentation with 40S subunit fractions (Fig. 4A, fractions 5 and 6) compared to the free 60S subunit fractions (Fig. 4A, fractions 7 to 8)."], then showed that changing LACK
RDG34-36 to DDE does not abolish polysome association or global translation but
still disrupts COX-subunit expression, mitochondrial function, and virulence, so
the quality of LACK's ribosomal interaction appears to govern translation of a
restricted fitness program rather than total protein synthesis [source: PMID:30842271 "although disruption of LACK's putative ribosome-binding motif does not grossly perturb ribosome association or global protein synthesis, it nonetheless impairs COX subunit expression, mitochondrial function, and virulence."].

## PANTHER and PAINT notes

Q25306 is a reviewed PTHR19868 RACK1-family member in the cached PANTHER member
CSV. PTHR19868 has six root PTN000458645 IBDs, for GO:0005634 nucleus,
GO:0005829 cytosol, GO:0005080 protein kinase C binding, GO:0043022 ribosome
binding, GO:0072344 rescue of stalled cytosolic ribosome, and GO:2001125
negative regulation of translational frameshifting. The GO:0005829 seed list
includes UniProtKB:Q4Q7Y7, which should be checked as a possible L. major
reference-proteome duplicate of Q25306. The seeded LEIMA GOA snapshot contains
only InterPro-derived electronic rows and no GO-Central IBA rows for Q25306. A
local `just paint-losses LEIMA Q25306` run reported "Q25306 is not a leaf of
this tree; losses not checked", so the absent IBA rows appear to be a PAINT
tree-member/export-scope question rather than a curated PAINT loss on the
*Leishmania* branch.
