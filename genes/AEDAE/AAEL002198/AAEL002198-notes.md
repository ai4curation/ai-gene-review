# Aedes aegypti DC2 (AAEL002198)

AAEL002198 is the VectorBase locus for A0A1S4F0Z5 in the LVP_AGWG reference proteome. The 149-residue entry Q1HQG5 maps to the same NCBI Gene record (5573938) and has the same sequence checksum. Both sequences have IPR042416 (OSTC) and three predicted transmembrane segments. The OSTC signature distinguishes DC2 from other proteins with the broader OST3/OST6-related domain. KCP2 (AAEL007634) is a different protein in the same module. [Aedes OST-A identifiers](../../../modules/aedes_osta_accessory-source-analysis/identifiers.tsv)

## Evidence for docking

Shrimal et al. tested whether DC2 helps the STT3A-containing transferase engage nascent polypeptides. [source: PMID:28860277 "Here, we have analyzed the functional association between the STT3A complex and the protein translocation channel using human embryonic kidney–derived cell lines (HEK293) that were genetically modified to not express STT3A, DC2, or KCP2."] The deletion analysis distinguished the interface with the enzyme from the interface with the channel. [source: PMID:28860277 "Deletion mutagenesis revealed that a conserved motif in the C-terminal tail of DC2 is critical for assembly into the STT3A complex, whereas the lumenal loop and the N-terminal cytoplasmic segment are necessary for the functional interaction between the STT3A and Sec61 complexes."]

The STT3B association proposed in earlier work was tested using endogenous proteins in native complexes. [source: PMID:28860277 "Antisera that recognize DC2 or KCP2 did not detect a specific band in the vicinity of the STT3B complex when extracts from WT cells were analyzed, indicating that neither protein is a subunit of the STT3B complex."] DC2 loss also destabilized KCP2, limiting the attribution of the whole glycosylation phenotype to the loss of DC2 alone. The peptide assay tests intrinsic transfer activity. [source: PMID:28860277 "Here we have shown that DC2- and KCP2-deficient STT3A complexes retain normal peptide glycosylation activity."]

Braunger et al. examined a mammalian ribosome–translocon complex translating bovine opsin. The structure supplies independent evidence for the geometry of the contact. [source: PMID:29519914 "The three remaining TMs located at the interface between STT3A TMs 10–13 and Sec61 were assigned to DC2."] This supports docking by the mosquito homolog. The donor uses PTHR13160:SF9 and the target uses SF4, so the inference rests on the shared OSTC signature, topology, and the experimentally characterized metazoan architecture.

## Scope of the annotations

The live InterPro IPR042416 description specifies transfer to an asparagine residue on the nascent chain. Its current process mapping is GO:0009101. The copy of interpro2go in this checkout instead lists the obsolete GO:0006486 for this signature. The fetched GOA row was reviewed as deposited. The gene directory includes the relevant [InterPro description and mappings](AAEL002198-bioinformatics/IPR042416.txt).

PANTHER 19.0 places the incoming TreeGrafter node PTN008546384 at the Anopheles gambiae leaf AGAP008475 (A0A1S4GZ30). Neither Aedes accession occurs as a leaf in that reference tree. The actual PAINT gains for generic OST membership, adaptor activity and protein N-linked glycosylation are at the eukaryotic root PTN000322702, all seeded by human OSTC (Q9NRP0). These are three gains from one comparator. The following lookup reproduces the distinction from the repository root with the PANTHER release database available.

```python
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease().tree("PTHR13160")
assert tree is not None
for node in ("PTN008546384", "PTN000322702"):
    print(node, tree.nodes[tree.an_of[node]])
for accession in ("A0A1S4F0Z5", "Q1HQG5", "Q9NRP0"):
    leaf = tree.find_leaf("UniProtKB:" + accession)
    print(accession, tree.ptn_of[leaf] if leaf is not None else "absent")
```

QuickGO exact-term lookup on 2026-12-31 for GO:0030674 returned human Q9NRP0 by IDA (PMID:28860277, with inputs STT3A and the Sec61 complex) and IBA, and Anopheles A0A1S4GZ30 by IBA alone. Neither Aedes accession had an exact row. The human IDA is the positive comparator for the new ISS annotation. GO:0030674 describes the work of bringing macromolecules together. Neither OST-A membership nor the N-glycosylation process asserts that function. The repository GO-CAM index had no entry for these four accessions. The existing Aedes OST-A module explicitly models the adaptor at its dc2 step. [QuickGO exact-term annotations](https://www.ebi.ac.uk/QuickGO/annotations?goId=GO%3A0030674&goUsage=exact&geneProductId=Q9NRP0,A0A1S4GZ30,A0A1S4F0Z5,Q1HQG5)

QuickGO gives the path GO:0160226 (OST-A) is_a GO:0008250 (oligosaccharyltransferase complex), which is part_of GO:0005789 (ER membrane). Membership in OST-A therefore already locates DC2 in the ER membrane. The generic membrane row is TOO_GENERAL. The ER membrane remains the site of docking in core_functions.locations. GO:0006487 is a descendant of glycoprotein biosynthetic process. [QuickGO relationship path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0160226/paths/GO%3A0005789?relations=is_a,part_of)

A Europe PMC title/abstract search on 2026-12-31 for “Aedes aegypti” with AAEL002198, OSTC, DC2, A0A1S4F0Z5 or Q1HQG5 returned zero records. A title/abstract query for DC2 and STT3A returned PMID:28860277. Native docking in mosquito cells remains an inference. [Aedes OST-A docking module](../../../modules/aedes_osta_accessory.yaml)

## Evidence for an explicit ER membrane location

On 2026-12-31 QuickGO returned human OSTC (Q9NRP0) with the exact located_in GO:0005789 annotation by IDA from PMID:21768116. The same query returned no exact annotation for Aedes A0A1S4F0Z5 or Q1HQG5, or Anopheles A0A1S4GZ30. The donor annotation is recorded as transfer provenance. [QuickGO exact-term annotations](https://www.ebi.ac.uk/QuickGO/annotations?goId=GO%3A0005789&goUsage=exact&geneProductId=Q9NRP0,A0A1S4GZ30,A0A1S4F0Z5,Q1HQG5)

The ISS location has experimental support independent of the ontology path through OST-A. Shrimal et al. detected DC2 in the STT3A complex in wild-type HEK293 microsomes (Fig. 4D). Braunger et al. assigned three transmembrane helices to DC2 at the mammalian STT3A–Sec61 interface. The Aedes OSTC sequence has the corresponding three-pass topology predicted by UniProt. The native mosquito compartment remains inferred. [Shrimal et al.](https://pubmed.ncbi.nlm.nih.gov/28860277/) [Braunger et al.](https://pubmed.ncbi.nlm.nih.gov/29519914/)
