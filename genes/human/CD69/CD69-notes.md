# CD69 (human, UniProt Q07108) — review notes

Reviewed 2026-12-23. Status DRAFT. All 34 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Type II transmembrane C-type lectin-like receptor, the earliest inducible surface antigen of activated
lymphocytes, present as a disulfide-linked homodimer
[source: PMID:11101293 "The protein, which exists as a disulfide-linked homodimer on the cell surface, crystallizes as a symmetrical dimer, similar to those formed by the related NK cell receptors Ly49A and CD94."]
[source: PMID:8340758 "Protein sequence homology search revealed that CD69 is a new member of the Ca(2+)-dependent (C-type) lectin superfamily of type II transmembrane receptors"].
Two characterised ligand-driven roles: galectin-1 on dendritic cells suppressing Th17 commitment
[source: PMID:24752896 "Functional assays with both human and mouse T cells demonstrated the role of CD69 in the negative effect of galectin-1 on Th17 differentiation."],
and oxidised LDL inducing PD-1 and NR4A receptors through NFAT
[source: PMID:35930205 "CD69-mediated induction of PD-1 and NR4A3 was dependent on NFAT activation."].
A third, structural role is in cis on S1PR1
[source: PMID:37039481 "Thus, our structural findings along with functional analyses demonstrate that CD69 acts in cis as a protein agonist of S1PR1, thereby promoting Gi-dependent S1PR1 internalization, loss of S1P gradient sensing, and inhibition of lymphocyte egress."].

## Sources and limits

- `CD69-uniprot.txt`: FUNCTION, SUBUNIT, INTERACTION, SUBCELLULAR LOCATION, TISSUE SPECIFICITY,
  DEVELOPMENTAL STAGE, INDUCTION, PTM, and the topology, C-type lectin domain and disulfide features.
- Cached publications for all eight GOA PMIDs. Full text cached for PMID:24752896, PMID:25416956,
  PMID:32296183, PMID:35930205 and PMID:37039481; PMID:8340758, PMID:11101293 and PMID:16525420 are
  abstract-only, which each `reference_review` states.
- UniProt REST for the WITH/FROM accessions not named in the INTERACTION block (Q8WZ59 TMEM190,
  O75841 UPK1B, Q5TGU0 TSPO2); the rest were read from the UniProt record itself.
- QuickGO term records for GO:0140313, GO:0030546, GO:0048018, GO:0042803, GO:0001664 to choose the
  replacement for the sequestering row.
- No PANTHER/phylo extract (PANTHER data unreachable); neither IBA row is overruled, and the receptor
  node (PTN009183189) has human CD69 itself among its seeds.
- No provider deep research.

## Decisions

- Core: transmembrane signaling receptor activity (galectin-1 and oxLDL ligands; Th17 commitment and
  inflammatory response) and signaling receptor activator activity in cis on S1PR1 (T cell migration),
  at the external side of the plasma membrane.
- The 15 bare `GO:0005515` rows REMOVE under the protein-binding policy; partners named (S1PR1 from
  PMID:16525420, TMEM190 from PMID:25416956, and thirteen small membrane proteins from HuRI).
- `GO:0140313` molecular sequestering activity MODIFY to `GO:0030546` signaling receptor activator
  activity. This is a lateral correction, not a refinement: the cryo-EM paper that is this row's own
  evidence shows CD69 activating S1PR1 rather than holding it away from its partners or its site.
- `GO:0042802` identical protein binding MODIFY to `GO:0042803` protein homodimerization activity; the
  crystal structure and the interchain disulfide at Cys68 support the specific child.
- `GO:0032991` protein-containing complex KEEP_AS_NON_CORE: the complex is the CD69 homodimer and GO
  has no term for it, so the row cannot be refined.
- `GO:0007165` signal transduction (IBA at the broad PTN008696238) KEEP_AS_NON_CORE; a propagated row
  stops there by construction, so it is not MODIFYed.
- `GO:0071466` cellular response to xenobiotic stimulus (Ensembl Compara from mouse Cd69)
  MARK_AS_OVER_ANNOTATED. The mouse annotation behind it could not be inspected here, so no wrong-gene
  or wrong-reference defect is asserted; no human data support participation in a xenobiotic response.
- No source defects recorded.
