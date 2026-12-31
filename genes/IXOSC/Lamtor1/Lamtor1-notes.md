# Ixodes scapularis Lamtor1 (p18)

## Identity and placement

A0ACM8DKN1 is the 162-residue LAMTOR1 protein encoded by LOC8041196. UniProt records PeptideAtlas identification and a sequence beginning MGCC. The sequence supports a lipid-anchor prediction. The subcellular-location comment and lipidation keywords are electronic assignments.

In PANTHER 19.0 the entire present sequence matches the older IXOSC leaf B7QH63 (ISCW014082, PTN001002159). Human Q6IAA8 and mouse Q9CQ22 share the bilaterian speciation node PTN000333901 with this leaf. The committed module identifiers table independently records IPR028209 and PTHR13401:SF2 on tick and human p18. To check the match, use PantherRelease.tree("PTHR13401") to resolve the leaf and PantherRelease.sequences("PTHR13401") with its long_id. Lamtor1-tree.tsv records the leaf sequence, the mammalian leaves and their common ancestor. Lamtor1-termini.tsv gives the length and first four sequence characters for each named release leaf and the current UniProt record. All four sequences start MGCC.

PTHR13401-paint.tsv preserves the node, qualifier, GO ID, evidence, seeds, taxon and date from the [pinned PANTHER IBD file](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf). Select rows whose node (GAF column 2) occurs on FamilyTree.lineage("AN65") in PTHR13401. All seven are gains. The root PTN001411879 has the GEF and adaptor gains with contributes_to from human p18. The tick TreeGrafter rows say enables. The recycling and MAPK gains share the single mouse seed MGI:1913758. Complex membership and the amino acid response have both fly and human seeds. The lysosomal membrane gain at PTN001002146 includes mouse and human seeds.

## Evidence for the anchor and the exchange reaction

PMID:19177150 reports that mouse p18 loss displaces the p14–MP1 scaffold and disrupts endosome dynamics. PMID:22227194 reports a defect in integrating late endosomes and lysosomes and reduced tracer degradation. Both claims use the cached abstracts. [Nada et al.](https://pubmed.ncbi.nlm.nih.gov/19177150/) [Takahashi et al.](https://pubmed.ncbi.nlm.nih.gov/22227194/)

In human SHEP cells, GFP-tagged Pdro colocalized with late-endosomal and lysosomal markers. Substituting its two N-terminal cysteines abolished recovery in detergent-resistant membrane fractions. These results support a secondary raft association. Sterol content and efflux also changed on depletion. The human LDL phenotype alone does not establish cholesterol homeostasis as a tick p18 function. [PMID:20544018](https://pubmed.ncbi.nlm.nih.gov/20544018/)

The independent membrane-adaptor transfer rests on p18’s binding to both Ragulator heterodimers, the lipid anchor and the retargeting experiment. A p18 variant targeted to mitochondria redirected RFP-RagB there in p18-null cells. Human HEK-293T and Drosophila S2 depletion experiments specifically implicate TORC1 in the amino acid response. No native tick assay was located. [PMID:29123114](https://pubmed.ncbi.nlm.nih.gov/29123114/) [PMID:20381137](https://pubmed.ncbi.nlm.nih.gov/20381137/)

The signed excerpt for PMID:22980980, Fig. 5G, separates the pentameric RagB GDP-release activity from isolated p18 and the two heterodimers. PMID:29123114 reports no measurable exchange with a different recombinant RagA–RagC preparation, and PMID:30181260 reports RagC GTP release. The inferred tick substrate is the RagA/B member A0ACM8DK00. The UniProtKB TSV query used organism_id:6945 AND xref:panther-PTHR11259 with fields accession,organism_id,gene_names,protein_name,xref_interpro,xref_panther on 2026-12-31. It returned one IPR039397 RagA/B and one IPR039400 RagC/D. The substrate extension denotes an orthology inference. [PMID:22980980](https://pubmed.ncbi.nlm.nih.gov/22980980/) [PMID:30181260](https://pubmed.ncbi.nlm.nih.gov/30181260/)

## Comparator, ontology and model checks

QuickGO annotation/search for human Q6IAA8 and mouse Q9CQ22 on 2026-12-31 found enables GO:0043495 by IDA in both. Human p18 carries contributes_to GO:0005085 by IDA and mouse p18 carries contributes_to GO:0005085 by inference. The human GO:0060090 IDA is also a contribution to the complex. The human part_of Ragulator IDA is a positive control for the query. The generic adaptor term is an ancestor of protein-membrane adaptor activity. The additional exchange row encodes a change in qualifier and supplies a RagA/B substrate and TORC1 process extension. The gocams/index.tsv lookup found no activity for A0ACM8DKN1.

Europe PMC title/abstract search for Ixodes scapularis or blacklegged tick with Lamtor1, Ragulator or “late endosomal/lysosomal adaptor” returned zero hits. Substituting human or mouse returned 79. The open biology question is whether endogenous tick p18 anchors a nutrient-responsive Ragulator at late endosomes and lysosomes.
