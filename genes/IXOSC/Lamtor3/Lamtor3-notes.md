# Ixodes scapularis Lamtor3

## Identity and evolutionary placement

A0ACM8E0M0 is the 124-residue tick MP1 protein. Its UniProt record reports PeptideAtlas protein-level identification and a genomic sequence reference. Neither record measures activity. PANTHER 19.0 PTHR13378: TreeGrafter places the current tick sequence at the internal protostome node PTN002667231 (AN57). The human MP1 leaf and AN57 descend from bilaterian PTN000332765, below the eukaryotic gains at PTN001001460. The release has no named IXOSC leaf in this family. The family records are in interpro/panther/PTHR13378, with taxon 2759 on the ancestral gains. The gene is LOC8029458.

## Experimental scope

In PMID:20381137, anti-FLAG isolation of RagB or RagD from human HEK-293T cells recovered the p14 and MP1 partners. Depleting either fly ortholog in S2 cells blocked the amino acid response of TORC1. PMID:29123114 resolves their shared Rag-binding surface in human Ragulator. PMID:11266467 identifies the endosomal pair with tagged constructs in HeLa cells. Independent structural evidence places this pair on the p18 lysosomal tether. Together those observations support the lysosomal membrane in the assembled state. The free tick protein's location is unknown.

IPR015019 describes regulation of the TOR pathway. The TreeGrafter row can be refined separately because the underlying PAINT gain names TORC1 and the fly assay distinguishes the direction. PMID:12479806 also distinguishes the mammalian MP1 ERK scaffold from the p14 adaptor. The proposed GO:0060090 row addresses MP1’s surface in assembled Ragulator.

## Comparator and term checks, 2026-12-31

QuickGO annotation/search by geneProductId, comparing exact goId and qualifier across human Q9Y2Q5 and Q9UHA4 and fly Q9VJD2. Both human partners have part_of GO:0071986 by IDA, contributes_to GO:0005085 and GO:0060090 by IDA, located_in GO:0005765 by TAS and is_active_in GO:0005765 by IDA. Fly Q9VJD2 has part_of GO:0071986 by IMP and contributions to both molecular functions by ISS. The human and fly exact-term hits for GO:0071986 are positive controls. Both human partners have GO:1904263 by IDA and fly Q9VJD2 by IMP. Human and fly proteins have GO:0071230 by IMP. QuickGO places GO:1902533 above GO:1904263 and GO:0005774, GO:0098588 and GO:0005737 above GO:0005765. GO:0071986 itself does not entail GO:0005765. The gocams/index.tsv lookup found no activity for A0ACM8E0M0.

A Europe PMC title/abstract query for Ixodes scapularis or blacklegged tick with Lamtor2, Lamtor3, Ragulator, MAPKSP1 or ROBLD3 found zero results. The same query with human or humanized returned 56. The biological gap concerns native assembly and localization.

## Tree provenance

Lamtor3-family-evidence.tsv records the PANTHER 19.0 tree nodes. To reproduce the selection with the project release database, load family PTHR13378 with ai_gene_review.etl.panther_release.PantherRelease().tree('PTHR13378'). The tick placement is AN57 and the human Q9UHA4 leaf is AN16. tree.mrca('AN57', 'AN16') returns AN3. For each selected AN, tree.ptn_of[AN] supplies the persistent identifier and tree.nodes[AN] supplies the event, taxon and leaf label.

The lysosomal membrane ISS row uses the human structural study PMID:29123114 as its donor reference. Xpress-p14 and myc-MP1 imaging in HeLa cells in PMID:11266467 provides an independent localization observation. The authors derived the MP1 construct from a mouse embryonic library.

## Scope of the TOR and exchange-factor assignments

The IPR015019 mapping establishes regulation of TOR signaling. The positive TORC1 role supported by the TreeGrafter row and the fly depletion experiment (PMID:20381137) entails GO:0032006 and GO:1902533.

The PTHR13378 PAINT gains include GO:0060090 for MP1. They contain no gain of GO:0005085. Human MP1 has a contributes_to exchange-factor annotation, but the isolated p14–MP1 dimer did not accelerate RagB GDP release in the published subassembly comparison (PMID:22980980, Fig. 5G). The tick Lamtor2 review corrects the qualifier on an imported exchange-factor claim. For tick Lamtor3 the structural evidence identifies the shared Rag-recruiting surface (PMID:29123114), and we propose the adaptor contribution. The individual contribution of tick MP1 to nucleotide exchange remains untested.
