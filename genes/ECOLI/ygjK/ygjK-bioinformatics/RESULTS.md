# YgjK: what the deposited structures say about an oligomeric state

Script: `pdb_assembly_survey.py`. Output: `results.yaml`. Run on 2026-12-19 with
`python3 -I pdb_assembly_survey.py > results.yaml` (a few seconds; standard library only,
UniProt record as cached in `../ygjK-uniprot.txt`). Everything is fetched at run time from
the RCSB data API; no coordinates are stored here.

## Question

GOA carries `GO:1902687 glucosidase complex` on YgjK (P42592) with evidence IPI, reference
PMID:18586271, assigned by ComplexPortal and dated 2024-08-27. The Complex Portal record
behind it is CPX-2947, "YgjK glucosidase complex", a single protein entry with
stoichiometry 2 — that is, a YgjK homodimer — citing the same structure paper. The cached
publication record for PMID:18586271 is abstract-only and its abstract says nothing about
an oligomeric state, so the question asked here is whether the structural record itself
supports a dimer.

Two chains in an asymmetric unit are not a biological dimer. The survey therefore asks, for
every PDB entry the UniProt record cross-references, how many polymer chains were deposited
and what RCSB lists as the biological assembly, keeping author-defined and software-defined
(PISA) assemblies apart.

## Result 1: eight crystal structures of full-length YgjK, all with two chains per asymmetric unit

The UniProt record cross-references 19 PDB entries. Eight are X-ray structures of the mature
full-length protein (`A/B=23-783` or `A/B=24-783`): 3D3I, 3W7S, 3W7T, 3W7U, 3W7W, 3W7X, 5CA3
and 5GW7. Every one of them deposits exactly two polymer chains of one entity.

## Result 2: seven of those eight declare a monomeric biological assembly

| PDB | Assembly provenance | Oligomeric state |
|---|---|---|
| 3D3I | author_defined_assembly | **dimeric** |
| 3D3I | software_defined_assembly (PISA) | monomeric (×2) |
| 3W7S | author_and_software_defined_assembly | monomeric |
| 3W7T | author_and_software_defined_assembly | monomeric |
| 3W7U | author_and_software_defined_assembly | monomeric |
| 3W7W | author_and_software_defined_assembly | monomeric |
| 3W7X | author_and_software_defined_assembly | monomeric |
| 5CA3 | author_defined_assembly | monomeric |
| 5GW7 | author_and_software_defined_assembly | monomeric |

3D3I is the structure PMID:18586271 reports and the one CPX-2947 cites. It is the only
full-length YgjK entry whose author-defined assembly is dimeric, and for that same entry
PISA returns two separate monomers rather than a dimer. In the seven later entries — from
the same group, including the glycosynthase mutants — the biological assembly is monomeric,
and in six of the seven the depositors and the interface software agree on it.

So the dimer rests on one author-defined assembly that interface analysis contradicts and
that no subsequent deposition of the same protein repeats. This does not settle the
question: a weak or transient dimer can be real, PISA is not infallible, and the full text
of PMID:18586271 may report a solution-state measurement (gel filtration, AUC, SEC-MALS)
that this survey cannot see. It does mean the structural record alone does not support a
constitutive homodimer, and that a full-text check is worth making before the annotation is
relied on.

## Result 3: eleven of the nineteen cross-references are engineered "megabody" scaffolds, not YgjK biology

The remaining entries cover residues 5–487 or 22–498 of YgjK only, and their titles name
other proteins entirely:

- 6XUX, "Crystal structure of Megabody Mb-Nb207-cYgjK_NO"
- 7PQQ, "Structure of thermostabilised human NTCP in complex with Megabody 91"
- 7Q1U and 7Q6Z, Hedgehog acyltransferase (HHAT) with megabody 177
- 8AFE, 8AFH, 8AFL, 8AFM, 8AHL, 8AIA, 8AIX, cryo-EM structures of crescentin filaments

These use the YgjK N-domain as a rigid scaffold fused to a nanobody, to enlarge a small
target for cryo-EM. The multi-chain assemblies RCSB reports for them (decameric,
dodecameric, 24-meric) are the targets' own assemblies — crescentin filaments — and say
nothing about YgjK. They are recorded here because the UniProt entry lists 19 PDB
cross-references without distinguishing them, and because an assembly count read off that
list would otherwise look like evidence that YgjK participates in large complexes.

## What this does and does not establish

Establishes: every crystal form of full-length YgjK has two chains in the asymmetric unit;
the biological assembly is declared monomeric in seven of the eight, with author and
software agreement in six; the one dimeric declaration is the earliest entry and is
contradicted by PISA for that entry; and most of the protein's PDB cross-references are
scaffold constructs in other proteins' structures.

Does not establish: that YgjK is a monomer in solution. No solution-state measurement was
consulted — none is in the cached abstract — and this survey reads deposition metadata, not
coordinates or interface areas computed afresh.
