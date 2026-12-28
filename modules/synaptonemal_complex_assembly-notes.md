# Synaptonemal complex assembly module notes

## 2026-12-05 Creation

### Boundary decision

The module is the assembly of the mammalian synaptonemal complex (SC) in meiotic
prophase I. Four parts, in assembly order:

1. Axial/lateral element assembly: SYCP2, SYCP3.
2. Transverse-filament lattice: SYCP1.
3. Central element initiation: SYCE3, SYCE1, SIX6OS1.
4. Central element elongation: SYCE2, TEX12.

Outside the module (interfaces, not parts): the meiotic cohesin axis on which the axial
element is built; the HORMAD proteins recruited by SYCP2; double-strand break formation
and recombination (SPO11, DMC1, the ZMM proteins); telomere attachment and movement;
SC disassembly. A check of `modules/` on 2026-12-05 for names matching meio, recomb,
cohesin or linc found `dmel_cohesin_complexes`, `homologous_recombination_dsb_repair`,
`linc_complex` and `phage_lambda_red_recombination_replication`; none covers the SC or
meiotic recombination, so nothing is included by `module_ref`.

SYCP2L was considered and left out: it is a paralog of SYCP2 but is not on the SC while
the SC exists (see `genes/human/SYCP2L/SYCP2L-notes.md`).

### Why concrete and mammalian

The tripartite SC is ancient, but its transverse-filament and central-element proteins
are not recognizably homologous across the main model lineages, so the parts are given
as human gene products and the taxon context is Mammalia. No PANTHER family id or PAINT
node is asserted on any annoton; family placement was not needed for a concrete module
and none was established for this one.

### Identifiers

Human accessions were read from the UniProt REST service on 2026-12-05 (query
`gene_exact:<symbol> AND organism_id:9606 AND reviewed:true`):

| Symbol | Accession | UniProt protein name |
|---|---|---|
| SYCP1 | Q15431 | Synaptonemal complex protein 1 |
| SYCP2 | Q9BX26 | Synaptonemal complex protein 2 |
| SYCP3 | Q8IZU3 | Synaptonemal complex protein 3 |
| SYCE1 | Q8N0S2 | Synaptonemal complex central element protein 1 |
| SYCE2 | Q6PIF2 | Synaptonemal complex central element protein 2 |
| SYCE3 | A1L190 | Synaptonemal complex central element protein 3 |
| TEX12 | Q9BXU0 | Testis-expressed protein 12 |
| SIX6OS1 (C14orf39) | Q8N1H7 | Protein SIX6OS1 |

GO terms were looked up in OLS and QuickGO on the same day: GO:0007130 synaptonemal
complex assembly, GO:0051878 lateral element assembly, GO:0000795 synaptonemal complex,
GO:0000800 lateral element, GO:0000801 central element, GO:0000802 transverse filament,
GO:0005198 structural molecule activity, GO:0030674 protein-macromolecule adaptor
activity, GO:0106260 DNA-DNA tethering activity. OLS searches for "central element
assembly" and for a transverse filament assembly process returned no GO term. Cell
types CL:0000656 primary spermatocyte and CL:0000654 primary oocyte and taxon
NCBITaxon:40674 Mammalia were looked up in OLS.

### Molecular function of the parts

All eight proteins are architectural. GO has no "structural constituent of synaptonemal
complex" (the children of GO:0005198 were listed in QuickGO; none is for the SC). The
structural annotons are grounded to the parent GO:0005198 with the specific name as
`preferred_term`, and the term is requested in `proposed_new_terms`. Two further
activities with their own GO terms are modelled as separate annotons because they have
direct evidence: DNA-DNA tethering by SYCP3 (human protein, PMID:24950965) and the
adaptor role of SYCP2 (mouse protein, PMID:16717126, PMID:30657449).

The module validator reports `FUNCTION_UNREVIEWED` for the GO:0005198 annotons of SYCP3,
SYCP2 and SYCE1. Their gene reviews record the structural role as
`proposed_molecular_function` and leave `molecular_function` unset, as the repository
guidelines ask when no fitting term exists, so there is no reviewed GO:0005198 row for
the validator to find. The warnings will clear when GO creates the term and both the
reviews and the module take its id.

### Points where the literature is unsettled

- **Lateral element to transverse filament.** The only reported contact is a yeast
  two-hybrid interaction between SYCP2 and the SYCP1 C terminus (PMID:19034475,
  abstract-only). The first connection therefore asserts order (axial elements form
  without SYCP1, PMID:15937223) and not a mechanism; the missing contact is a
  `knowledge_gaps` entry.
- **What SYCE3 does.** Earlier papers describe central-element proteins as stabilizing
  an SYCP1 lattice. PMID:36635604 reports that SYCE3 disrupts the SYCP1 tetramer
  lattice and rebuilds it with itself. Part 3 follows the later paper.
- **SYCE1-SIX6OS1 placement** in the lattice is unknown (second `knowledge_gaps` entry).

### Evidence base

Most functional evidence is from mouse knockouts; structures and biochemistry are
largely of the human proteins. Six of the cited publications are abstract-only in the
cache (PMID:10678170, PMID:31444302, PMID:19034475, PMID:15937223, PMID:16968740,
PMID:18611960); their quotes are from the abstracts.

### Not done

- Module deep research was not run (by instruction).
- `just render-module` was not run, because it writes under `pages/`, which this
  session was not to touch.
- SYCP1, SYCE2, TEX12 and SIX6OS1 have no gene reviews; reviewing them would let the
  module's annotons be checked against reviewed annotations.

### Validation

`uv run linkml-validate -s src/ai_gene_review/schema/gene_review.yaml -C ModuleReview
modules/synaptonemal_complex_assembly.yaml` reports no issues.
`uv run python -m ai_gene_review.validation.module_validator
modules/synaptonemal_complex_assembly.yaml` passes with the three `FUNCTION_UNREVIEWED`
warnings explained above.
