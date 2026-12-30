# GCDH (Q92947) review notes

Deep research (`GCDH-deep-research-falcon.md`) did NOT appear within the 8-minute poll window,
so this review is grounded in the UniProt record (`GCDH-uniprot.txt`), the seeded GOA
(`GCDH-goa.tsv`), the cached Reactome entry, and cached publications. No deep-research file
was fabricated.

## Verified core biology

- GCDH is the mitochondrial-matrix, FAD-dependent **glutaryl-CoA dehydrogenase** (EC 1.3.8.6),
  a member of the acyl-CoA dehydrogenase family. It catalyses the **oxidative decarboxylation
  of glutaryl-CoA to crotonyl-CoA + CO2**, transferring electrons via FAD to the
  electron-transfer flavoprotein (ETF → ETFDH → respiratory chain).
  [source: file:human/GCDH/GCDH-uniprot.txt "Catalyzes the oxidative decarboxylation of glutaryl-CoA to crotonyl-CoA and CO(2) in the degradative pathway of L-lysine, L-hydroxylysine, and L-tryptophan metabolism. It uses electron transfer flavoprotein as its electron acceptor."] (FUNCTION)
- Acts in the **degradative pathway of L-lysine, L-hydroxylysine and L-tryptophan** metabolism.
  UniProt PATHWAY: lysine degradation; tryptophan metabolism.
- **Homotetramer**, mitochondrion matrix. Precursor with a 44-residue N-terminal mitochondrial
  transit peptide cleaved on import (mature chain 45-438). [UniProt SUBUNIT/SUBCELLULAR LOCATION;
  Reactome R-HSA-71046]
- Isoform Short (Q92947-2) is **inactive** (alternative C-terminus replacing the FAD/substrate
  C-terminal helix region). [PMID:8541831 abstract; UniProt]
- Deficiency causes **glutaric aciduria type 1 (GA1, MIM:231670)** — progressive dystonia/
  athetosis, striatal (basal ganglia) degeneration, macrocephaly, encephalopathic crises.
  Extensive GA1 missense variant catalogue in UniProt.

## Evidence for specific annotations

- **GO:0004361 glutaryl-CoA dehydrogenase activity** (IDA PMID:8541831, IBA, IEA): core MF.
  Cloned/expressed human enzyme with kinetic constants; disease mutant <1% activity. ACCEPT.
- **GO:0050660 FAD binding** (IBA/IEA): cofactor is FAD; multiple FAD-binding residues in
  UniProt features; crystal structures 1SIQ etc. with FAD. ACCEPT.
- **GO:0005759 mitochondrial matrix** (TAS Reactome, IEA): matrix localization. ACCEPT.
- **GO:0005739 mitochondrion** (IDA PMID:37198486, IDA HPA, HTP PMID:34800366, TAS): ACCEPT.
- **GO:0019477 L-lysine catabolic process** (IMP PMID:37198486, IEA): core BP.
  PMID:37198486 shows GCDH is the crotonyl-CoA-producing enzyme in lysine catabolism; GCDH
  depletion abolishes lysine-induced crotonylation. ACCEPT.
- **GO:0005634 nucleus** (IDA PMID:37198486): a moonlighting/context-specific pool.
  "GCDH most frequently co-localized with the mitochondrial marker COX IV, but >20% of total
  GCDH localized to nuclei in GSCs" — nuclear GCDH-CBP complex crotonylates histones. This is a
  cancer-cell (glioblastoma stem cell) context, not the canonical mitochondrial-matrix function.
  KEEP_AS_NON_CORE.
- **GO:0033539 fatty acid beta-oxidation using acyl-CoA dehydrogenase** (IDA PMID:25416781, IBA):
  MISLEADING for GCDH. GCDH acts in amino-acid (lysine/Trp) catabolism, NOT fatty-acid
  beta-oxidation. PMID:25416781 (METTL20/ETFβ) only uses GCDH as an ETFβ electron-acceptor test
  case ("reduced its ability to receive electrons from the medium chain acyl-CoA dehydrogenase
  and the glutaryl-CoA dehydrogenase"); it does not assay GCDH in fatty-acid beta-oxidation.
  This is family-level over-propagation. MARK_AS_OVER_ANNOTATED (IDA; do not REMOVE experimental)
  and REMOVE for the IBA (electronic phylo inference on a clearly wrong branch for GCDH).
- **GO:0000062 fatty-acyl-CoA binding** (IBA/IEA): GCDH binds glutaryl-CoA (a dicarboxylyl-CoA),
  not a fatty-acyl-CoA. Family-level term; loosely defensible as CoA-thioester binding but
  imprecise. MARK_AS_OVER_ANNOTATED.
- **GO:0046949 fatty-acyl-CoA biosynthetic process** (IBA/IEA): WRONG — GCDH is catabolic
  (produces crotonyl-CoA by decarboxylation) and does not biosynthesise fatty-acyl-CoA. The
  product crotonyl-CoA is a short-chain enoyl-CoA, not a fatty-acyl-CoA, and the direction is
  catabolic. REMOVE the IEA; MARK_AS_OVER_ANNOTATED the IBA (defer to phylo review, but flag).
- **GO:0003995 acyl-CoA dehydrogenase activity** (IEA): parent/family MF, correct but less
  precise than GO:0004361. MODIFY → GO:0004361.
- **GO:0016627 oxidoreductase activity, acting on the CH-CH group of donors** (IEA InterPro):
  correct broad parent of the dehydrogenase activity. ACCEPT (broad IEA OK).
- **GO:0006637 acyl-CoA metabolic process** (IEA): broad but correct (glutaryl-CoA is an
  acyl-CoA). ACCEPT as non-core / broad.
- **GO:0009063 amino acid catabolic process** (IEA): correct broad parent (lysine/Trp
  catabolism). ACCEPT.
- **GO:0019395 fatty acid oxidation** (IEA): WRONG branch — GCDH is amino-acid catabolism, not
  fatty-acid oxidation. Electronic Ensembl-ortholog transfer of a family-level term. REMOVE.

## Notes on references
- PMID:25416781 title/abstract are about METTL20/ETFβ; it is genuinely relevant to GCDH only as
  showing GCDH donates electrons to ETFβ. It does NOT support the fatty-acid beta-oxidation term.
- PMID:34800366 is a large mitochondrial-proteome dataset (HTP); GCDH identity is in supplementary
  data, consistent with mitochondrial localization.


## Full IBA re-review, 2026-09-20 (supersedes earlier exclusions)

All 26 source rows reviewed and preserved. The old claims that crotonyl-CoA is not a fatty-acyl-CoA and that catabolism cannot produce a biosynthetic product are withdrawn. ChEBI:15473 has ancestor ChEBI:37554; ChEBI:57378 has parent ChEBI:177898. PMID:17176108 identifies enzyme-product release as turnover-limiting. PMID:37198486 Results directly describe GCDH production of crotonyl-CoA used by CBP. Both binding rows and both fatty-acyl-CoA biosynthesis rows become ACCEPT. GCDH supplies the acyl-CoA; CBP writes the histone mark, so no NEW histone-modification term is proposed.

Actual PTHR42807 target Q92947/PTN002533783 descends from PTN005130278 for all five IBAs. The beta-oxidation IBD uses human GCDH itself, correctly reflecting target experimental grounding. Neither donor count nor a supposed lipid-enzyme wrong branch explains this case. Both beta-oxidation rows and broad fatty-acid oxidation become UNDECIDED pending focused adjudication. PMID:25416781 cache lacks Methods/Results; indexed Figure5 distinguishes glutaryl-CoA/GCDH and octanoyl-CoA/MCAD. PMID:21974953 is a relevant rat specificity study, available only as abstract here. Do not turn this access limit into a claim of absent alternative activity. Existing mitochondrial, nuclear, lysine, catalytic and cofactor assignments remain; the nucleus is a context-specific pool. Exact source metadata are untouched.

No existing human-hypothesis OpenScientist report was found: the three exact-symbol cache hits are bacterial Pseudomonas module briefs. A focused human oxidation request is registered. Live ontology and actual-lineage checks are recorded in the project evidence artifact.


## 2026-11-04 — Current catalytic and compartment synthesis

One mitochondrial matrix core represents glutaryl-CoA dehydrogenation/decarboxylation and its direct crotonyl-CoA product. Amino-acid catabolism and fatty-acyl-CoA production are complementary facets rather than a claim that a complete fatty-acid beta-oxidation cycle was demonstrated. The actual ontology paths and source distinctions are collected in the source guide and compact evidence archive.

The current source assessment preserves measured alternative-substrate activity while leaving physiological fatty-acid utilization unresolved ([PMID:11024031](https://pubmed.ncbi.nlm.nih.gov/11024031/)). The three incoming fatty-acid process assertions therefore remain source-specific uncertainties. The GCDH experiment in [PMID:25416781](https://pubmed.ncbi.nlm.nih.gov/25416781/) and legitimate target self-evidence in PAINT correct two earlier hypotheses without rewriting the historical report.

The human tumor-cell nuclear pool is retained outside the single mitochondrial core; its metabolic contribution is distinct from CBP’s transfer reaction ([PMID:37198486](https://pubmed.ncbi.nlm.nih.gov/37198486/)). Natural long and short products are documented separately from mature-chain and engineered constructs. Product-specific gaps remain questions rather than inferred activities.

All prior journal text, generated hypothesis artifacts, original review objects and history records remain preserved. The compact archive locates the old quotation associations and current complete source contexts; current reference assessments specify what was actually read.

## 2026-11-04 — Process specificity and resolved assay scope

The original protocol now resolves the beta-oxidation citation’s assay scope; the two associated process judgments are marked over-annotated. The separate rat-derived broad oxidation claim retains its uncertainty. Crotonyl-CoA formation remains a direct product-forming role: the ontology explicitly includes comparable amino-acid-catabolic intermediates in fatty-acyl-CoA biosynthesis. Amino-acid and acyl-CoA parent terms are refined through verified descendants, with lysine, hydroxylysine and tryptophan scope preserved. The four previous excerpts and all original machine fields remain unchanged.

## 2026-11-05 — Broad-process redundancy and oxidation scope

Acyl-CoA metabolism is true but already entailed by the retained, more specific product-forming process, so its judgment becomes TOO_GENERAL. The separate rat-derived oxidation context remains unresolved after considering the selected additional primary literature. Its broader scope is not decided by overreach of the iterative beta-oxidation child. Direct crotonyl-CoA production, the single catalytic core, both natural products and all original contexts remain unchanged. One short introductory clause supplements the inherited process rationale without repeating or replacing the existing assay excerpt.
