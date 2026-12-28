# Human CCDC51 (MITOK)

## Channel and subunit roles

Recombinant MITOK is the conductive subunit. MITOSUR (ABCB8) provides nucleotide regulation. The two together reproduce ATP-sensitive K+ currents, and endogenous MITOSUR coprecipitates with MITOK from human mitochondria (PMID:31435016, Fig. 3 and Extended Data Fig. 6b). The paper also reports Na+ permeation. K+ conductance justifies the potassium-channel annotation without a claim of strict ion selectivity. Neither ATP binding nor ATP hydrolysis by MITOK follows from gating of the assembled channel.

Mitochondrial swelling in isolated organelles and changes in crista morphology report on the mitochondrial matrix and intracristal space. They do not measure whole-cell volume. The mouse/Ensembl-derived rows and human IDAs are separate source assignments.

## Mitochondrial fission

CCDC51 occurs at a subset of fission sites in human cells; depletion reduces fission rates (PMID:39718510). The authors examined ABCB8 depletion separately. Their data argue against channel activity as the explanation for this fission phenotype. Fission is recorded without assigning a membrane-scission enzyme activity or placing ABCB8 in the fission machinery.

## Location evidence and reference correction

Topology and fractionation in PMID:31435016 identify the inner membrane. The Human Protein Atlas also reports a nucleoplasmic pool. In the MitoCoP inventory (PMID:34800366), Table S1B row 166 lists CCDC51 in the Q96ER9-containing protein group.

The ComplexPortal inner-membrane IDA cites PMID:3145016. Its abstract identifies a 1988 rat glucose-transporter study. PMID:31435016 is the mitochondrial-channel paper and differs by one digit. QuickGO by reference showed six ComplexPortal inner-membrane assignments under the short PMID, including the human and mouse channels and their constituent proteins. The same resource cites the mitochondrial-channel paper for assembly and transport. The term is supported; the reference needs correction.

## Ontology and comparator checks

GO:0000266 mitochondrial fission falls under GO:0007005 mitochondrion organization. Exact QuickGO counts for Q96ER9 (human CCDC51), Q3URS9 (mouse Ccdc51) and Q9NUT2 (human ABCB8) were all zero on 2026-12-20. The production GO-CAM index contains no Q96ER9 activity. Direct time-lapse observations separate the fission role from channel-mediated potassium transport.

Human DNM1L (O00429) is a positive comparator with 12 exact mitochondrial fission rows. The ABCB8 regulatory subunit has none.

## Phylogenetic scope

The PANTHER 19.0 tree for PTHR28624 maps all 64 nodes to persistent identifiers and all 33 leaves to PTHR28624:SF1. Its sole human leaf is HGNC:25714 / UniProtKB:Q96ER9. Intersecting column 2 of the 2026-08-28 PAINT IBD.gaf with all 64 persistent identifiers yielded zero records, including zero loss records. Human CCDC51 has no IBA annotations. The potassium current and fission phenotypes therefore have no existing PAINT gain to assess or prune in this release.

## Species and comparator checks

Human MFF and DNM1L both carry experimental GO:0000266 records (MFF, PMID:18353969 and PMID:21149567; DNM1L, PMID:37971521). MFF is a membrane-associated fission factor and DNM1L acts at constriction sites. The regulatory channel partner ABCB8 lacks an exact fission annotation.

In PMID:31435016 the recombinant pore construct used murine Mitok. Figure 4a–b independently tests the effect of human MITOK loss on ATP-sensitive swelling of isolated mitochondria. GO:0005267 in the core summary describes the pore activity; the imported GO:0062156 rows already specify the ATP-sensitive channel.

## Volume and channel-activity corrections

Figure 4a–b of PMID:31435016 measured swelling of isolated mitochondria. The discussion interprets matrix volume from this assay. GO:0006884 describes steady-state volume of a whole cell. The ComplexPortal row assigns whole-cell volume homeostasis to an organelle measurement.

Extended Data Fig. 4 directly tests purified Mitok alone. Figure 2 tests Mitok with MITOSUR. ATP sensitivity requires the regulatory partner, so the two imported enables assertions need one contributes_to replacement for the same GO term. The human mitochondrial co-immunoprecipitation and knockout swelling experiments connect the reconstitution to endogenous CCDC51.

Human KCNJ11 contributes_to inward rectifier potassium channel activity (GO:0005242, IBA); KCNQ1 contributes_to delayed rectifier potassium channel activity (GO:0005251, IDA, PMID:19646991). These other pore subunits provide precedents for annotating a subunit contribution to channel activity.

QuickGO places GO:0062156 under GO:0005267 (potassium channel activity). The production GO-CAM index has no human Q96ER9 activity. The two human exact GO:0062156 rows both use enables. Mouse Ccdc51 also has enables rows, including an IDA to PMID:31435016. Human ABCB8 has no exact GO:0062156 row in the QuickGO query of 2026-12-23.
