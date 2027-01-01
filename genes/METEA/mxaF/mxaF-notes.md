# mxaF (moxF, MexAM1_META1p4538) — Methylorubrum extorquens AM1 — curator notes

## Identity

- UniProt **P16027** (Swiss-Prot, reviewed, PE 1), 626 aa precursor, signal peptide 1–27.
- `RecName: Methanol dehydrogenase [cytochrome c] subunit 1`, **EC 1.1.2.7**.
- PANTHER **PTHR32303**, subfamily **SF4**; InterPro IPR017512 (PQQ_MeOH/EtOH_DH),
  IPR001479 (Quinoprotein_DH_CS); NCBIfam TIGR03075 (PQQ_enz_alc_DH).
- Large catalytic α subunit of the α2β2 MxaFI heterotetramer; MxaI is the small subunit.

## Re-review, 2026-12-25

Second pass over the existing review. The chemistry was right; the issues were in how
actions matched their stated reasons, and in resting on deep-research files where primary
literature was available.

### Actions changed

| Term | Was | Now | Why |
|---|---|---|---|
| GO:0003824 catalytic activity | KEEP_AS_NON_CORE | **TOO_GENERAL** | The reason argued pure generality; CLAUDE.md forbids KEEP_AS_NON_CORE with that reason. The MF root is imprecise on its own and GO:0052933 (ACCEPT) entails it. |
| GO:0005886 plasma membrane | MARK_AS_OVER_ANNOTATED | **KEEP_AS_NON_CORE** | UniProt *curates* the peripheral inner-membrane attachment on the periplasmic face; that is not an electronic over-reach. It is real but not the compartment where catalysis happens. |
| GO:0016020 membrane | MARK_AS_OVER_ANNOTATED | **TOO_GENERAL** | Once the plasma-membrane row is kept, bare membrane is the canonical "which membrane?" case. |
| GO:0016491 oxidoreductase activity | KEEP_AS_NON_CORE | **MODIFY → GO:0052933** | The row maps UniProt KW-0560, taken from the record that states EC 1.1.2.7 / RHEA:51004 with ECO:0000269|PubMed:11502173, so the row's own evidence reaches the specific term, which the gene already carries. |
| GO:0016614 CH-OH donor oxidoreductase | KEEP_AS_NON_CORE | **ACCEPT** | The row's evidence is the IPR017512 family signature, which supports CH-OH donor oxidation and no more. Per the 2026-11-14 ruling, a row whose evidence stops at the general term is neither MODIFY nor TOO_GENERAL: keep it, ACCEPT if core. Matches the sibling pedE/pedH reviews in this family. |
| GO:0046872 metal ion binding | KEEP_AS_NON_CORE | **MODIFY → GO:0005509** | The keyword comes from the record whose COFACTOR section names Ca(2+) and whose two BINDING features ligate it, so the row's own evidence names the metal. |

Unchanged: GO:0005509, GO:0015945, GO:0030288, GO:0052933, GO:0070968 (all ACCEPT).

### Evidence added

PMID:11502173 (Afolabi et al. 2001, site-directed mutagenesis + 3 Å crystallography of
the *M. extorquens* enzyme) was not cited at all, although UniProt uses it as the
ECO:0000269 evidence for this entry's catalytic activity. It is now a reference with
findings and supports the Ca2+, PQQ, cytochrome c(L) and methanol-oxidation rows:

- [source: PMID:11502173 "the position and coordination geometry of the Ca2+ ion in the active site was altered"]
- [source: PMID:11502173 "the larger Glu303 side chain was coordinated to the Ca2+ ion and also hydrogen bonded to the O5 atom of pyrroloquinoline quinone (PQQ)"]
- [source: PMID:11502173 "Mutations of cytochrome c(L), which is the electron acceptor from MDH"]
- [source: PMID:11502173 "Mutation of the two adjacent cysteine residues that make up the novel disulfide ring in the active site of MDH led to an inactive enzyme"]

**Residue-numbering check.** The paper's active-site base is Asp303 (mature chain);
UniProt's `ACT_SITE 330` is the same residue in precursor numbering (330 − 27 signal
peptide = 303). Recorded in the reference finding so no later reader mixes the two.

The UniProt record itself is now cited for the curated cofactor, subunit and
subcellular-location statements, which are curator free text rather than ARBA or
submitter-imported annotation.

## Points worth keeping

- **GO:0052933 does not distinguish the catalytic metal**, and the relation is worth
  stating precisely, because an earlier draft of this review overstated it. In the GO
  snapshot this repository validates against (`/root/.data/oaklib/go.db`, fetched
  2026-12-25) the term's defining reaction is **RHEA:51004** — `skos:exactMatch`, with
  `EC:1.1.2.7` as its only EC cross-reference. **RHEA:51008**, the methanol-specific
  reaction UniProt assigns to the lanthanide enzyme XoxF1, appears on the same term as a
  `skos:narrowMatch` (and as a `hasDbXref`), and `methanol dehydrogenase activity` is one
  of the term's *narrow* synonyms. Checked against the Rhea API, RHEA:51008 carries
  `EC:1.1.2.7` **as well as** `EC:1.1.2.10`; and `EC:1.1.2.10` has no GO term
  cross-reference at all in that release. So GO *subsumes* the lanthanide reaction under
  this term rather than giving it one of its own. The conclusion is unchanged and better
  grounded: one term covers the Ca-MDH and the Ln-MDH, so the calcium / lanthanide
  distinction has to be carried by the metal-binding rows. (Reported by the coordinating
  session against a 2026-07-26 GO release that lacks the RHEA:51008 dbxref; the EC-mediated
  route above holds in both releases, so that is the formulation used in the reviews.)
- **GO:0030288 is spatially disjoint from GO:0005886** in the ontology. Stated
  precisely, because the distinction matters (see the xoxF1 correction of 2026-12-26):
  what GO *asserts* is `GO:0030288 RO:0002220 (adjacent to) GO:0005886`, and separately
  `adjacent to GO:0009279` (cell outer membrane); `RO:0002220` is `rdfs:subPropertyOf`
  `RO:0002163` (spatially disjoint from), so the disjointness is **entailed, not
  asserted** - `RO:0002163` appears as a predicate nowhere in the snapshot. The
  entailment holds for these specific membranes only.
  The two CC rows on this protein describe an interface from two sides;
  neither refines the other. That is why plasma membrane is kept as non-core rather than
  modified to the periplasmic term or removed.
- **No IBA rows.** Every one of the 11 GOA rows is IEA (ARBA, UniProt keyword and
  subcellular mappings, InterPro2GO, combined-IEA). `just phylo` would have nothing to
  report, and the family's phylogenetic layer is the three PAINT nodes assessed in
  `interpro/panther/PTHR32303/PTHR32303-review.yaml`.
