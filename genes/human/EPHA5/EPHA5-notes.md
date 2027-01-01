# EPHA5 (P54756) review notes

## Search scope

No provider deep-research file was generated for this gene. Literature was gathered by hand:

- PubMed query `EphA5[Title]` (68 hits on 2026-12-10); titles screened, and the papers below
  fetched into `publications/` with `just fetch-pmid` and read (abstract, or full text where cached).
- PubMed query `REK7 OR EHK-1 OR HEK7` (45 hits on 2026-12-11; PubMed expands the aliases to
  EPHA5, and the newest hits are cancer-association and methylation studies that add no
  molecular-function evidence). Aliases were checked against the UniProt alias list (BSK, EHK1,
  HEK7, TYRO4); REK7 is the rat name used by the Genentech papers.
- QuickGO annotation look-ups for the orthologs that source the ISS rows: mouse Epha5 (Q60629)
  and rat Epha5 (P54757), to identify the experimental papers behind each ISS row.
- The PANTHER/PAINT extract `EPHA5-phylo.yaml` (`just phylo human EPHA5`) for every IBA row.
- Precedent reviews read: EPHA2, EPHA3, EPHA4 (same family; read-only).

Papers read: PMID:7748564, 7898931, 9191074, 10375373, 10064801, 9698392, 12124402, 17448994,
20824214, 24086308, 27533087, 27988259, 35384245, 40489568.

## Identity and domain architecture

EPHA5 is a single-pass type I receptor tyrosine kinase of the Eph family with an Eph
ligand-binding domain, two fibronectin type-III repeats, a tyrosine kinase domain, a SAM
domain and a C-terminal PDZ-binding motif [source: file:human/EPHA5/EPHA5-uniprot.txt "DOMAIN 675..936"]. Aliases: BSK, EHK1, HEK7, TYRO4 (UniProt); rat REK7.

## Ligand class (the key annotation question)

- EphA5 is activated by GPI-linked ephrin-A ligands. The REK7 ligand AL-1 (ephrin-A5) is
  GPI-linked and activates the receptor only in membrane-attached form [source: PMID:7748564 "REK7 on cortical neurons is efficiently activated by transfected cells expressing GPI-linked AL-1, but not by soluble AL-1"]. Note: REK7 is the rat nomenclature and the abstract does not say which
  species' receptor was assayed; UniProt carries the same IDA rows on rat P54757 (QuickGO),
  so the human IDA rows may be an experimental annotation made on the ortholog. Recorded as a
  CHECK-level lead only.
- Ephrin-A1 also activates human EphA5 at the cell surface [source: PMID:10064801 "Activation of the EphA5 receptor using an ephrin-A1 recombinant fusion protein resulted in tyrosine phosphorylation of EphA5 in a time-dependent manner"].
- Structural work: [source: PMID:24086308 "the first structure and dynamics of the EphA5 ligand-binding domain (LBD), which only binds ephrin-A ligands"], and in the same abstract "only EphA4 can
  bind all A and B ephrins".
- Counter-evidence for cross-class binding: [source: PMID:27533087 "We demonstrate that Ephrin B3 directly binds the EphAs EphA2, EphA3, EphA4, and EphA5"]. This is co-immunoprecipitation in
  NSCLC cells; no forward signalling by EphA5 in response to ephrin-B3 is shown.
- Conclusion: GO:0005004 (GPI-linked ephrin receptor activity) is the right ligand-class term.
  GO:0005005 (transmembrane-ephrin) rows are over-annotation. The IBA for GO:0005005 sits at
  the Bilateria node PTN000699977; all four seeds (mouse Epha4, mouse Ephb2, human EPHB1, human
  EPHA10) are paralogs of EPHA5 and the seed clade is the whole vertebrate Eph duplication clade.
  The NAS row (PMID:7898931) cites a 1995 cloning paper whose abstract describes the receptors
  as "orphan receptors"; it cannot support a ligand-class assignment.

## Biological roles

- Axon guidance and bundling: soluble REK7-IgG prevents axon bundling of cortical neurons
  [source: PMID:7748564 "A soluble REK7-IgG fusion protein, produced to analyze the biological role of REK7, prevents axon bundling in cocultures of cortical neurons with astrocytes"].
- Hippocampal topography: expression of a truncated Eph receptor in mouse brain alters the
  hippocamposeptal map [source: PMID:12124402 "expression of a truncated Eph receptor in the mouse brain results in a pronounced alteration of the hippocamposeptal topographic map"]. This is axon
  targeting, not development of the hippocampus as a structure.
- Synaptogenesis and plasticity: [source: PMID:20824214 "ephrin-A5 interaction with the EphA5 receptor following neuron-neuron contact during early development of hippocampus induces a complex program of synaptogenic events"]; [source: PMID:9698392 "results implicate REK7/EphA5 in the regulation of synaptic plasticity in the mature hippocampus"].
- Pancreatic islets (mouse): [source: PMID:17448994 "EphA forward signaling inhibits insulin secretion"]. The source for the human ISS rows on insulin-responsive compartment and
  negative regulation of insulin secretion is this paper (QuickGO, mouse Q60629 IDA). GO:0032593
  is defined as the GLUT4/IRAP storage compartment of muscle and fat; I could not read the full
  text to see what the localisation actually was.
- Haematopoietic stem/progenitor cells: [source: PMID:27988259 "human primitive HSPCs (CD34+CD38-), but not lineage-committed hematopoietic cell populations, express the tyrosine kinase receptors EphA5 and EphA7"].
- Innate immunity (2025, mouse and human cells): [source: PMID:40489568 "EPHA5 phosphorylates EPHB2 and Dectin-1, thus facilitating the recruitment and activation of Syk and subsequent activation of antifungal signaling pathways"]. Not yet in GOA; not proposed as NEW here because it is a
  single recent study.

## Localisation

- Human adult CNS immunohistochemistry: neuronal, cell surface, dendrites, cell bodies
  [source: PMID:10375373 "EphA5, like other members of the Elk/Eph family of receptor tyrosine kinases, was widely distributed in CNS neurons"]; dendritic staining in cortex and Purkinje cells
  [source: PMID:9191074 "Immunohistochemistry for EHK-1 reveals a dendritic staining pattern in cortical neurons and cerebellar Purkinje cells"]. The rough ER and perinuclear rows from PMID:10375373
  are somatic staining in neurons (abstract only), consistent with biosynthetic transit; kept
  non-core under the ER transit policy because they are direct observations on endogenous protein.

## Interactome rows

PMID:35384245 is a systematic AP-MS/BioID atlas of activated RTKs. EphA5 appears among EphA2
partners ("we detected six interactions between EphA2 and another RTK (AXL, EphA3, EphA5,
EphA6, EphA7, and LTK)") and EphB4 among EphA5 high-confidence interactors. Both are Eph-Eph
receptor interactions, so ephrin receptor binding (GO:0046875) is the informative replacement.

## Review round 1 (PR 8230)

- Added `full_text_request` items (FIND_SUPPORT, status OPEN) where a row or source defect depends on text not in the cache: the rough ER and perinuclear IDA rows from PMID:10375373 (the abstract names neither compartment; Europe PMC lists only the SAGE PDF, not an open copy), the insulin-responsive compartment ISS row (PMID:17448994), and the two PMID:7748564 WRONG_EVIDENCE_CODE defects (was human EPHA5 assayed, or only rat REK7?). Actions unchanged; the location rows stay non-core under the defer-to-curator rule, now with the missing support tracked as a request.
