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

## Adaptor specificity and amino acid response

CAAX-retargeted p14 recruited MP1 to the plasma membrane in HeLa cells (PMID:11266467). The endosomal targeting experiment assigned that adaptor role to p14 (PMID:12479806). Lipid-modified p18 anchors the pair in native Ragulator (PMID:29123114). PTHR13323 assigns GO:0043495 at PTN000999949 with the fission yeast seed SPBC1778.05c. QuickGO lists human p14 and fly p14 with enables GO:0043495 by IBA.

The tick p14 export contains five electronic annotations and no TreeGrafter row. PTN000999949 carries both GO:0071230 and GO:1904263 from FB:FBgn0034350 and UniProtKB:Q9Y2Q5. The p14 perturbations in fly S2 cells and human patient cells establish the stimulus-specific response (PMID:20381137). The Rag-recruiting surface in human Ragulator supplies the mechanistic link (PMID:29123114). GO:1904263 specifies pathway direction. GO:0071230 specifies the stimulus. Neither term entails the other.

The organism-wide UniProtKB PTHR11259 query on 2026-12-31 returned two accessions, recorded in Lamtor2-tick-rag-family.tsv. A0ACM8DK00 has IPR039397 (RagA/B), and A0ACM8DKC5 has IPR039400 (RagC/D). Searching UP001735580 for PTHR11259 returned the same two proteins. A separate taxon 6945 search for IPR039397 returned A0ACM8DK00 alone. These records distinguish the predicted tick RagA/B substrate of the GDP-release assay from the RagC/D partner. Direct exchange was measured on mammalian RagB (PMID:22980980).

The InterPro IPR037587 entry maps LAMTOR2 to GO:0060090 and describes the Ragulator complex. The imported enables GO:0060090 row describes p14 itself. The is_a path from GO:0043495 through GO:0030674 to GO:0060090 makes that general assignment true but redundant. The shared Rag-recruiting surface belongs to assembled Ragulator (PMID:29123114). The separate GO:0043495 ISS row draws on mouse p14 retargeting in human HeLa cells (PMID:11266467, Fig. 10) and the requirement for p14 in endosomal MP1 targeting (PMID:12479806). The first paper identifies the mouse p14 sequence as AJ277386. The reviewed UniProtKB entry Q9JHS3 links AJ277386 to Mus musculus Lamtor2 and cites PMID:11266467. On 2026-12-31 QuickGO listed mouse Q9JHS3 with enables GO:0043495 by IBA. PANTHER 19.0 places Q9JHS3 at AN25 (PTN000330355). Its common ancestor with the legacy tick leaf AN73 is AN6 (PTN000330339).
