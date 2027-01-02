# FraE research notes (Cylindrospermum stagnale PCC 7417)

Gene: **fraE** ortholog, ordered locus **Cylst_1328**, *Cylindrospermum stagnale* PCC 7417.
UniProt: **K9WTV4** (K9WTV4_9NOST, unreviewed/TrEMBL), 259 aa, PE=4 (Predicted).
Taxon: NCBITaxon:56107. RefSeq WP_015206874.1; EMBL AFZ23618.1. eggNOG COG1277.
UniProt SubName (EMBL-derived, non-experimental): "ABC-type transport system involved in
multi-copper enzyme maturation, permease component".

## Summary

K9WTV4 is the **FraE ortholog** in *Cylindrospermum stagnale* PCC 7417 of the well-studied
*Nostoc* (Anabaena) sp. PCC 7120 FraE (alr2394; UniProt A0ACD7RSN5). FraE is the third and
least-characterized gene of the **fraC-fraD-fraE** operon in filamentous, heterocyst-forming
cyanobacteria. In PCC 7120 the operon is constitutively expressed, and single mutants of its
genes fragment under nitrogen deprivation and fail to grow diazotrophically despite forming
heterocysts [source: PMID:20487302 "was constitutively expressed as an operon together with two downstream genes, alr2393 (fraD) and alr2394 (fraE)"] [source: PMID:20487302 "Single mutants of these genes showed filament fragmentation under nitrogen deprivation and did not grow diazotrophically, although they formed heterocysts"]. The operon partners FraC and FraD localize to the intercellular septa
and act as structural components of the septal junction that connects adjacent cells in the
filament [source: PMID:20487302 "As shown with GFP fusions, FraC and FraD are also located at the intercellular septa"]. FraE itself has little direct functional characterization; its molecular
classification is essentially domain-based, and no transported substrate is known. The UniProt
SubName "multi-copper enzyme maturation" is an unreviewed EMBL annotation and is not an
experimentally supported substrate assignment; do not over-claim it.

## Orthology evidence

The FraE ortholog assignment for K9WTV4 rests on reciprocal-best-hit homology plus conserved
operon synteny (module genome scan; modules/septal_junction/):

- **Homology (RBH)**: K9WTV4 is the reciprocal best hit of PCC 7120 FraE (A0ACD7RSN5); forward
  E = 7.2e-109, 70.3% identity — the reciprocal best-scoring FraE match in *C. stagnale*.
- **Protein family (broad, non-diagnostic on its own)**: InterPro **IPR032688** "ABC-2 type
  transporter permease protein NosY-like" (ABC2_NosY-like); Pfam **PF12679** "ABC-2 family
  transporter protein" (ABC2_membrane_2); PANTHER **PTHR43471** "ABC Transporter Permease". This
  ABC-2 permease family is broad and present across cyanobacteria, so family membership alone does
  not discriminate the true FraE ortholog.
- **Conserved operon synteny (the decisive evidence)**: the FraC/FraD/FraE best hits carry
  consecutive accessions in *C. stagnale* — **Cylst_1330 (fraC) – Cylst_1329 (fraD) – Cylst_1328
  (fraE)** — reproducing the intact, syntenic fraC-fraD-fraE operon. Because the ABC-2 family is
  non-diagnostic, this conserved operon context is the key evidence that K9WTV4 is the true FraE
  ortholog rather than an unrelated ABC-2 permease paralog.

Provenance sentence (quotable): K9WTV4 is the FraE ortholog of Nostoc sp. PCC 7120 FraE
(A0ACD7RSN5) by reciprocal-best-hit phmmer homology (forward E = 7.2e-109, 70.3% identity) and by
conserved operon synteny of the fraC-fraD-fraE operon (Cylst_1330-Cylst_1329-Cylst_1328 in
C. stagnale).

## Protein family / domain architecture

K9WTV4 is an integral-membrane **ABC-2-type transporter permease-family** protein (NosY-like),
i.e. the membrane permease component, NOT the ATP-hydrolyzing (nucleotide-binding) ATPase subunit.
UniProt/Phobius predicts six transmembrane helices (residues 21-40, 52-76, 103-124, 130-146,
153-177, 230-254), consistent with a polytopic integral membrane permease. A permease component
of an ABC transporter provides the transmembrane translocation pathway but does not itself
hydrolyze ATP; full "ABC-type transporter activity" (ATP-coupled primary active transport) is a
property of the complete transporter (permease + nucleotide-binding domain), not of the permease
subunit alone.

Provenance for the family assignment used in this review:
K9WTV4 (FraE ortholog, Cylst_1328) is classified by InterPro as IPR032688 "ABC-2 type transporter
permease protein NosY-like" (Pfam PF12679; PANTHER PTHR43471), i.e. an integral-membrane
ABC-2-type transporter permease-family protein that is the permease (not ATPase) component.

## Caveats / knowledge gaps

- K9WTV4 is the *C. stagnale* ortholog of the least-characterized member of the fraC-fraD-fraE
  operon. Its ABC-2 permease classification is domain-based (IEA from IPR032688), and there is no
  direct experimental data specifically on this protein; the functional picture is inferred by
  orthology (ISS) to PCC 7120 FraE.
- No specific transported substrate is known. The UniProt SubName "multi-copper enzyme maturation"
  is an unreviewed EMBL string, not experimental evidence; do not over-claim a substrate.
- Because its operon partners FraC and FraD are structural septal-junction proteins rather than
  canonical substrate transporters, it remains possible that FraE also acts primarily in filament
  integrity / septal-junction context (a purely structural role) rather than as a classical
  substrate-transporting permease. The two GOA IEA annotations (transmembrane transport; ABC-type
  transporter activity) reflect the fold, not a demonstrated transport reaction.

## Existing GOA annotations (IEA, GO_REF:0000002, from InterPro IPR032688)

- GO:0055085 transmembrane transport (BP, involved_in) — general BP consistent with an
  integral-membrane permease fold; domain-based. ACCEPT.
- GO:0140359 ABC-type transporter activity (MF, enables) — the "enables" qualifier over-claims for
  a permease-only subunit, which contributes to but does not independently enable ATP-coupled
  transporter activity. MARK_AS_OVER_ANNOTATED.
  **Superseded in part (see "Re-review 2026-12-25" below):** the parenthetical remedy originally
  recorded here — "with a subunit-level transmembrane transporter activity (GO:0022857)" — was
  withdrawn, because GO:0022857 is an ancestor of GO:0140359 and so adds no coverage. The action
  itself is unchanged.

## Proposed additions (ISS, orthology/domain-based)

- ~~GO:0022857 transmembrane transporter activity (MF) — subunit-level MF for the permease
  component.~~ **Withdrawn at re-review**; see "Re-review 2026-12-25" below. `core_functions`
  now leaves `molecular_function` unset and gives only `contributes_to_molecular_function`.
- GO:0005886 plasma membrane (CC) — polytopic integral cytoplasmic-membrane protein by prediction
  and operon context; since the re-review, also supported by published statements on the PCC 7120
  ortholog.

## Key references

- PMID:20487302 — Merino-Puerto et al. 2010, Mol Microbiol. Establishes the fraC-fraD-fraE operon
  in PCC 7120, its constitutive expression, and mutant phenotypes (fragmentation, no diazotrophic
  growth), plus septal localization of FraC and FraD. PRIMARY for the 7120 ortholog whose function
  is transferred here. Abstract only in cache.
- file:CYLST/FraE/FraE-notes.md — these notes (orthology evidence, family assignment, provenance).

## Re-review 2026-12-25: new primary literature on FraE, and the PANTHER subfamily placement

This section was added during a re-review of the four cyanobacterial FraE orthologs
(CYLST, FISTH, NOSP7, TRIV2) and records evidence that the first pass did not have.

### FraE has since been localized and phenotyped in the PCC 7120 ortholog

The earlier review rested on the 2010 operon paper plus domain architecture, and stated that
FraE had "little direct functional characterization". Two papers published after that framing
change the picture for the *Nostoc* sp. PCC 7120 ortholog (alr2394):

- A 2021 study localized FraE directly and separated its role from that of FraC and FraD
  [source: PMID:33846119 "Using a superfolder-green fluorescent protein (GFP) fusion, we found in this study that FraE is mainly localized to the poles of the heterocysts, consistent with the requirement of FraE for constriction of the heterocyst poles to form the ... heterocyst neck."].
  The same study measured the fraE mutant: calcein transfer was only modestly reduced
  [source: PMID:33846119 "A fraE insertional mutant was impaired by 22% to 38% in transfer of fluorescent calcein from vegetative cells to heterocysts."] and heterocyst-septum nanopore number was close
  to wild type, in contrast to the near-complete loss in the fraC fraD mutant [source: PMID:33846119 "The number of these nanopores was 76% and 6% of the wild-type number in fraE and fraC fraD mutants, respectively."]. The authors' own conclusion separates FraE from the septal-junction role
  [source: PMID:33846119 "Our results show that FraE is mainly involved in heterocyst maturation, whereas FraC and FraD are needed for the formation of the large nanopores of heterocyst septa, as they are for vegetative cell nanopores."] and places it at a different site [source: PMID:33846119 "FraC and FraD are components of the septal junctions along the filament, whereas here we show that FraE is mainly present at the heterocyst poles."].
- A 2011 paper states unambiguously that a fraE mutant fragments, which the 2010 abstract only
  implied through its collective phrase "Single mutants of these genes" [source: PMID:21819458 "In Anabaena sp. strain PCC 7120, inactivation of sepJ or genes in the fraC operon (fraC, fraD and fraE) produce filament fragmentation."]. The same abstract again lists only the other three
  proteins as septal [source: PMID:21819458 "SepJ, FraC and FraD are cytoplasmic membrane proteins located in the filament's intercellular septa that are needed for intercellular exchange of the fluorescent tracer calcein (622 Da)."].
- A 2018 expert review confirms the membrane topology of all three operon products and, at the
  time it was written, recorded the absence of any FraE localization [source: PMID:30577420 "The three proteins encoded in this operon are integral membrane proteins, and FraC and FraD are septal proteins"] [source: PMID:30577420 "(Unfortunately, no information on the subcellular localization of FraE is available.)"]. That second statement is superseded by the 2021 GFP fusion above and is
  recorded as OVERTURNED in the review's reference findings.

All of this is evidence on the PCC 7120 ortholog. **No experiment has been performed on K9WTV4 or on
any C. stagnale fra gene.** Every functional statement in this review that goes beyond K9WTV4's own
sequence, domain content and operon position is transferred by orthology, and the organism-specific
inferences stop at the membrane: the heterocyst-pole localization, the neck-constriction
requirement and the mutant phenotypes are PCC 7120 observations, not C. stagnale observations.

### PANTHER subfamily placement: FraE is not in the NosY clade

The first pass described FraE as "NosY-like", following the name of InterPro IPR032688 ("ABC-2
type transporter permease protein NosY-like"). That name is the signature's name, not a functional
assignment, and the subfamily placement contradicts a NosY reading:

UniProt's PANTHER cross-reference places K9WTV4 in subfamily PTHR43471:SF10 ("SLL1107 PROTEIN"), not
in the NosY subfamily PTHR43471:SF1 ("ABC TRANSPORTER PERMEASE PROTEIN NOSY-RELATED") nor in the
NatB subfamily PTHR43471:SF3 ("ABC TRANSPORTER PERMEASE PROTEIN NATB"); in the PANTHER 19.0
reference tree for PTHR43471 the SF10 and SF1 clades descend from the family root node AN0, which
is a duplication node, and each of the five clades below it is placed at LUCA, so FraE and NosY are
ancient paralogs rather than orthologs.

Two consequences follow. First, the characterized functions in this family - NosY (copper
chromophore assembly for nitrous oxide reductase, SF1) and NatB (ABC permease of the NatAB sodium
extrusion system, SF3) - sit in clades FraE does not belong to, and must not be read onto FraE.
Second, PTHR43471:SF10 - the clade FraE is placed in, whose nearest reference-proteome members are
the uncharacterized *Synechocystis* sp. PCC 6803 protein P74719 (sll1107) and a *Gloeobacter
violaceus* protein - contains no experimentally characterized member at all. The fold assignment is
sound; the functional assignment behind the "NosY-like" name is not available to FraE.

The family-level judgement is recorded once, in
`interpro/panther/PTHR43471/PTHR43471-review.yaml`: the family is HETEROGENEOUS, and GO:0140359
ABC-type transporter activity is scoped SUBFAMILY_ONLY to SF1 and SF3, the two clades where the
ABC transport system each permease belongs to has actually been identified.

Note also that none of the four FraE proteins is a leaf of the PANTHER 19.0 reference tree for
PTHR43471 (51 leaves, none of them a Nostocales protein): the family and subfamily assignment comes
from HMM scoring, not from tree membership.

### No PAINT data exists for this family

`just phylo CYLST FraE` writes nothing for K9WTV4: the GOA file contains no IBA rows, so there
is no phylogenetic row to read or to dispute. `ai-gene-review fetch-panther-paint PTHR43471`
confirms why - the family has 83 PTN nodes and zero node-level PAINT annotations (no IBD, IRD or
IKR rows), so nothing descends to any member as IBA and the family review carries no node
assessments.

### What is still unknown

No substrate has been shown to be transported by FraE in any organism, no nucleotide-binding
(ATPase) partner has been identified for it, and the molecular step it performs during
heterocyst-pole constriction is undetermined; the fraC-fraD-fraE operon encodes no ATPase of its
own, since all three products are integral membrane proteins, and PANTHER subfamily PTHR43471:SF10
contains no experimentally characterized member whose function could be transferred.

### Annotation decisions after re-review (replacing the first pass)

- GO:0055085 transmembrane transport (BP, involved_in, IEA) - ACCEPT. Unchanged. The fold-level
  process claim is the best-supported molecular statement available and nothing contradicts it.
- GO:0140359 ABC-type transporter activity (MF, enables, IEA) - MARK_AS_OVER_ANNOTATED. Unchanged
  action, stronger argument: beyond the subunit-vs-complex point, no ATP-coupled transporter that
  FraE belongs to has been identified in any organism.
- GO:0022857 transmembrane transporter activity - the first pass proposed this as a NEW row. It is
  **withdrawn**. GO:0022857 is an ancestor of GO:0140359, which the gene already carries, so the
  row added an ancestor of an existing term rather than coverage; and asserting that the permease
  subunit alone `enables` GO:0022857 repeats, at a vaguer level, exactly the over-claim the row was
  introduced to avoid. With no substrate and no ATPase partner known, no subunit-specific molecular
  function can be asserted, so `core_functions.molecular_function` is now left unset and only
  `contributes_to_molecular_function` is given, following the convention used elsewhere in this
  repository for accessory and permease subunits.
- GO:0005886 plasma membrane - retained as a NEW row, with the support upgraded from pure domain
  inference to published statements on the orthologous protein.
- No process term for heterocyst development, intercellular communication or septal-junction
  function is proposed. The reasoning is in the review's `reason` fields: FraE's involvement rests
  on a mutant failing and on co-localization with the structure that fails, with no identified step
  that FraE performs, and the evidence is in PCC 7120 rather than in C. stagnale.
