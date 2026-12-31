# Ixodes scapularis Lamtor2

## Identity and evolutionary placement

A0ACM8DJY5 is the 128-residue tick p14 protein. Its UniProt record reports PeptideAtlas protein-level identification and a genomic sequence reference. Neither record measures activity. PANTHER 19.0 PTHR13323: The older IXOSC leaf B7Q5U4 (AN73, PTN000999958) and human p14 descend from the bilaterian speciation node PTN000330339. The current tick model and the older leaf differ in sequence. IPR037587 and IPR004942 independently distinguish the Lamtor2-like protein from the MP1 partner. The family records are in interpro/panther/PTHR13323, with taxon 2759 on the ancestral gains. The gene is LOC8036330.

## Experimental scope

In PMID:20381137, anti-FLAG isolation of RagB or RagD from human HEK-293T cells recovered the p14 and MP1 partners. Depleting either fly ortholog in S2 cells blocked the amino acid response of TORC1. PMID:29123114 resolves their shared Rag-binding surface in human Ragulator. PMID:11266467 identifies the endosomal pair with tagged constructs in HeLa cells. Independent structural evidence places this pair on the p18 lysosomal tether. Together those observations support the lysosomal membrane in the assembled state. The free tick protein's location is unknown.

IPR037587 cites PMIDs 20381137 and 22980980 in the InterPro entry and explicitly describes mTORC1 activation. The nucleotide-exchange experiment in PMID:22980980 distinguishes p14–MP1 from the full pentamer. PMID:29123114 and PMID:30181260 distinguish substrate- and assay-dependent behavior. PMID:12479806 assigns endosomal MP1 recruitment to p14 itself.

## Comparator and term checks, 2026-12-31

QuickGO annotation/search by geneProductId, comparing exact goId and qualifier across human Q9Y2Q5 and Q9UHA4 and fly Q9V8I2. Both human partners have part_of GO:0071986 by IDA, contributes_to GO:0005085 and GO:0060090 by IDA, located_in GO:0005765 by TAS and is_active_in GO:0005765 by IDA. Fly Q9V8I2 has part_of GO:0071986 by IMP and contributions to both molecular functions by ISS. The human and fly exact-term hits for GO:0071986 are positive controls. Both human partners have GO:1904263 by IDA and fly Q9V8I2 by IMP. Human and fly proteins have GO:0071230 by IMP. QuickGO places GO:1902533 above GO:1904263 and GO:0005774, GO:0098588 and GO:0005737 above GO:0005765. GO:0071986 itself does not entail GO:0005765. The gocams/index.tsv lookup found no activity for A0ACM8DJY5.

A Europe PMC title/abstract query for Ixodes scapularis or blacklegged tick with Lamtor2, Lamtor3, Ragulator, MAPKSP1 or ROBLD3 found zero results. The same query with human or humanized returned 56. The biological gap concerns native assembly and localization.

## Tree provenance

Lamtor2-family-evidence.tsv records the PANTHER 19.0 tree nodes. To reproduce the selection with the project release database, load family PTHR13323 with ai_gene_review.etl.panther_release.PantherRelease().tree('PTHR13323'). The tick placement is AN73 and the human Q9Y2Q5 leaf is AN20. tree.mrca('AN73', 'AN20') returns AN6. For each selected AN, tree.ptn_of[AN] supplies the persistent identifier and tree.nodes[AN] supplies the event, taxon and leaf label.

The lysosomal membrane ISS row uses the human structural study PMID:29123114 as its donor reference. Xpress-p14 and myc-MP1 imaging in HeLa cells in PMID:11266467 provides an independent localization observation. The authors derived the MP1 construct from a mouse embryonic library.

## Rag substrate and process

The tick input A0ACM8DK00 is annotated with the gene name RagA-B and the RagA/B signature IPR039397. Human RagB Q5VZM2 and RagA Q7L523 share that signature. The ISS extension identifies the predicted tick substrate of the assembled Ragulator GEF and the TORC1 process supported by the fly phenotype. The nucleotide-exchange experiment in PMID:22980980 used the mammalian proteins.
