# Do cnidarian members of PTHR18966 carry a potassium-channel selectivity filter?

## Question

Ionotropic glutamate receptors (iGluRs) and potassium channels share a pore-loop fold.
In K+ channels the loop carries the T-x-G-Y-G signature that excludes Na+; in eukaryotic
iGluRs the structurally equivalent position is the Q/R/N site, which sits in a
non-selective cation pore. A prokaryotic intermediate exists: *Synechocystis* GluR0
(UniProtKB:P73797) couples an iGluR-type ligand-binding domain to a `TVGYG` filter.

The claim under test is that cnidarian genomes contain dozens of glutamate-receptor-like
genes **most of which encode the complete K+ selectivity filter motif**. If true, the
molecular function propagated across the family would be on the wrong branch for
cnidarians: a cation-channel activity where a potassium-channel activity belongs.

## Method

`fetch_inputs.sh` downloads every UniProtKB entry in Cnidaria (taxon 6073)
cross-referenced to PANTHER family `PTHR18966` (official name `IONOTROPIC GLUTAMATE
RECEPTOR`, read from `interpro/panther/panther.obo`), seven reference proteins, and the
Pfam `Lig_chan` HMM (PF00060).

`filter_scan.py` aligns all of them to PF00060 with `hmmalign`. PF00060 spans the iGluR
M1-M2-M3 pore region and also matches GluR0 and KcsA, so a single profile aligns
eukaryotic iGluRs, the prokaryotic glutamate-gated K+ channel and a canonical K+ channel
in one frame. The filter position is then read from **HMM match-state coordinates**, not
from any per-sequence offset and not by counting residues along an alignment row.

The anchor column is discovered at run time from four independent references and the
script aborts if they disagree. They do not disagree: the GluA2 Q/R site, the GluN1 N
site, and the first threonine of `TVGYG` in GluR0 and in KcsA all land on **alignment
column 130 = PF00060 match state 56**. The filter is read from that state through the
third match state after it (match states 56-59), inserts included, because the K+ filter
is one residue longer there than the iGluR consensus.

```
                 PF00060 match states 56..59, inserts shown lowercase
  GluA2  P19491  Q . Q . . G . . C      -> QQGC    Q/R site Q607
  GluN1  P35439  N . S . . G . i G      -> NSGIG   N site N616
  GluR0  P73797  T . V . . G . y G      -> TVGYG   T208, glutamate-gated, K+-selective
  KcsA   P0A334  T . V . . G . y G      -> TVGYG   T75,  canonical K+ filter
```

Reproduce with:

```bash
./fetch_inputs.sh work
python3 filter_scan.py work        # needs hmmer (hmmalign) and PyYAML
python3 go_annotation_scan.py work # the GO half; needs PyYAML and network
python3 tree_leaf_scan.py work     # tree membership; needs `just fetch-panther-release`
```

Full per-entry output is in `selectivity_filter_scan.yaml`, `go_annotation_scan.yaml` and
`tree_leaf_scan.yaml`.

## Results

338 cnidarian entries, from 13 species (40 *Actinia tenebrosa*, 32 *Nematostella
vectensis*, 31 *Clytia hemisphaerica*, 30 each *Porites lobata* / *Porites evermanni* /
*Exaiptasia diaphana* / *Desmophyllum pertusum*, 26 each *Pocillopora meandrina* /
*Acropora cervicornis*, 22 *Stylophora pistillata*, 21 *Pocillopora damicornis*, 15
*Paramuricea clavata*, 5 *Hydra vulgaris*). The "dozens of genes per genome" part of the
claim is correct.

| | count |
|---|---|
| cnidarian entries | 338 |
| pore region covered by the alignment | 303 |
| no pore coverage (partial gene models) | 35 |
| **complete K+ filter `[ST]xG[YF]G` at the aligned pore position** | **1** |
| contains `G[YF]G` at the aligned pore position | 2 |

The modal cnidarian pore motif is the AMPA/kainate-like `QQGx` (`QQGG` 46, `QQGA` 36,
`QQGP` 19, `QQGS` 8, and others; 111 entries in total carry `QQG`), followed by the
NMDA-like `NSGIG`/`NSGVG` (16). 73 distinct motifs occur. The complete filter is present
in 1 of 303 covered entries (0.3%), and `G[YF]G` in 2 (0.7%).

**The headline claim is not supported.** The motif is present in a small minority, not in
most members.

### Why a looser scan would say otherwise

Scanning whole proteins instead of the aligned pore position inflates the count, and the
reference controls show it is not merely noisier but wrong:

| scan over the whole protein | cnidarian entries matching |
|---|---|
| `GYG` anywhere | 88 / 338 (26%) |
| `G[YF]G` anywhere | 107 / 338 (32%) |
| `[ST].G[YF]G` anywhere | 24 / 338 (7%) |
| `T.G[YF]G` anywhere | 13 / 338 (4%) |
| `TVGYG` anywhere | 1 / 338 (0.3%) |

No variant reaches "most". And the controls show such a scan miscalls known receptors:
rat and human GluA2 (P19491, P42262) and mouse GluA1 (P23818) each match
`[ST].G[YF]G` through an `SKGYG` at position 750 (743 in GluA1) — inside the S2
ligand-binding lobe, ~140 residues from the pore, whose own motif is `QQGC`. A
whole-protein scan therefore scores a mammalian AMPA receptor as having a K+ selectivity
filter. Any count of this motif has to be made at the aligned pore position.

### The two real hits

Both are *Clytia hemisphaerica* (Hydrozoa), and both combine a eukaryotic iGluR domain
architecture with a K+-channel pore:

- **UniProtKB:A0A7M5V5Q6** (510 aa, sequence version 1) — `TVGYG` at **246-250**, in
  context `...MLGLYWSFVTM T246 V247 G248 Y249 G250 DIVAVSFFGRVLSVIWMFVGL...`. Reading
  from the record: two Gene3D `3.40.190.10` (Periplasmic binding protein-like II) hits,
  `SUPFAM SSF53850` and `SUPFAM SSF81324` (Voltage-gated potassium channels),
  `Pfam PF07885` (`Ion_trans_2`), `InterPro IPR015683` (Ionotropic_Glu_rcpt) and
  `IPR013099` (K_chnl_dom), with TRANSMEM at 197-218, 265-285 and **431-453**. The
  S1-M1-pore-M3-S2-M4 order, including an M4 after S2, is the eukaryotic iGluR
  architecture, not the two-TM GluR0 one. The S2 lobe is recognisable (`EVAVVRD` at
  ~300, matching GluR0's `EVAVVRD`).
- **UniProtKB:A0A7M5WVY6** (580 aa, sequence version 1) — `AVGYG` at **251-255**. The
  `GYG` is present but the filter threonine is replaced by **alanine (A251)**; the
  hydroxyl of that threonine forms the innermost K+ coordination site, so this is not a
  complete filter. Same signature set as above.

Both carry the 6-residue `TXVGYG` form (`T245-T246-V-G-Y-G` and `T250-A251-V-G-Y-G`
respectively) described for AvGluR1 by Janovjak et al. 2011 (PMID:21407198).

Neither has any GO annotation: QuickGO returns 0 annotations for both accessions
(*Clytia* is not in GOA).

### What the family's cnidarian members actually have annotated

Re-derive this section with `python3 go_annotation_scan.py work`, which writes
`go_annotation_scan.yaml`; every figure below comes from that file.

GO annotations for all 338 accessions (QuickGO: 2,105 annotations over 319 of them) are
dominated by ion-agnostic terms: `GO:0015276` ligand-gated monoatomic ion channel
activity (325: 319 IEA + 6 IBA), `GO:0034220` monoatomic ion transmembrane transport
(319 IEA), `GO:0016020` membrane (319 IEA), `GO:0005886` plasma membrane (242: 232 IEA
+ 10 IBA), `GO:0038023` signaling receptor activity (228: 222 IEA + 6 IBA), `GO:0005216`
monoatomic ion channel activity (222 IEA), `GO:0006811` monoatomic ion transport (222
IEA), `GO:0045202` synapse (66 IEA).

Of the terms that commit to **which ion passes** — `GO:0004971`, `GO:0004972`,
`GO:0015277`, `GO:0099094`, `GO:0005261` — **all are zero** on these accessions, both as
exact ids and expanded to their descendants. A QuickGO query for `GO:0004970` and its
descendants across all of Cnidaria (taxon 6073, descendants) likewise returns 0 hits. The
scan lists all 27 distinct terms that do occur, so the negative covers the whole corpus
rather than a top-N view.

That taxon-level query transitively covers three of the five ion-committed terms —
`GO:0004971`, `GO:0004972` and `GO:0015277` are descendants of `GO:0004970`, as is
`GO:0022849` — while `GO:0099094` and `GO:0005261` are not in that subtree and are covered
at accession level only.

Three further terms commit to the **gating ligand** rather than the ion, and the scan
groups them separately: `GO:0004970` and `GO:0005234` are zero too. (`GO:0005234`'s label
is *extracellularly glutamate-gated ion channel activity*; it sits under `GO:0015276`, not
under `GO:0005261`, so grouping it with the ion-committed terms would be wrong.)

`GO:0008066` glutamate receptor activity is **not** zero: four members (`A7RPU4`,
`A7RLA0`, `A7SFF8`, `A7T1G4`) carry it by IBA from the Eumetazoan node `PTN001826301`.
It is ion-agnostic — defined by the gating ligand, not the permeant ion — so it does not
bear on the selectivity question, and the family review assesses it `SOUND`.

Both negatives were checked against positive controls before being believed, as
`CLAUDE.md` requires, and `go_annotation_scan.py` fails if any control returns zero: the
same `GO:0004970`-with-descendants query returns 11,044 annotations with no taxon filter,
the same taxon filter returns 1,298,028 annotations for Cnidaria overall, and 14,667 for
`GO:0005216` (monoatomic ion channel activity) with descendants in Cnidaria.

Ten of the 338 carry IBA rows, 40 in total — 22 from `PTN000437926` (Eukaryota:
`GO:0015276`, `GO:0038023`, `GO:0005886`) and 18 from `PTN001826301` (Eumetazoa:
`GO:0008066`, `GO:1904315`, `GO:0035249`, `GO:0050804`, and `GO:0098839` on two members).

> **Correction, 2026-12-19.** An earlier version of this section reported 1,554
> annotations over 255 entries, 6 IBA rows, and zero for all eight committed terms
> including `GO:0008066`. Those figures came from an unpaginated QuickGO read that
> stopped silently at 200 rows per batch. The ion-selectivity conclusion is unchanged —
> the seven ion-committed terms really are zero — but the original count was an artifact
> of exactly the kind this analysis was supposed to guard against. `go_annotation_scan.py`
> now paginates to exhaustion and aborts if a batch's row count disagrees with its
> reported hit count.

## Conclusion

1. The motif claim is false as stated for this entry set: 1 of 303 cnidarian entries with
   pore coverage carries a complete K+ selectivity filter, not most of them. The most
   likely source of a "most" figure is a motif scan run over whole proteins rather than
   the aligned pore position — a scan that also calls mammalian AMPA receptors positive.
2. The underlying phenomenon is nevertheless real but rare, and already published: one
   *Clytia* protein does combine the eukaryotic iGluR architecture with a complete
   `TVGYG` filter, which is the AvGluR1 configuration of PMID:21407198.
3. Presence of the motif does not establish K+ selectivity. The one receptor of this kind
   that has been characterised was reported to have "functional properties intermediate
   between bacterial and eukaryotic glutamate-gated ion channels" (PMID:21407198,
   abstract). Only electrophysiology on A0A7M5V5Q6 itself would settle its selectivity.
4. There is no wrong-branch GO propagation to correct. See `../PTHR18966-review.yaml`
   for the PAINT node analysis: every ion-committed molecular function in this family is
   placed at Bilateria or deeper, and the molecular functions the nodes cnidarians
   descend from carry are all ion-agnostic.
5. One PAINT change *is* requested, and it is not about ion selectivity. The Eumetazoan
   node also exports `GO:0098839` postsynaptic density membrane, which PAINT stops with
   leaf IRDs on two of the four cnidarian leaves. All four sit in the same subfamily
   (`PTHR18966:SF422`), the term's 21 donors are vertebrate throughout, and the other two
   leaves (`A7RPU4`, `A7T1G4`) do carry the term by IBA. The review asks for one IRD at
   `PTN008567312`, the branch holding every cnidarian leaf below that node, in place of
   the two leaf rows. `PTN008567312` is not the family's whole cnidarian presence in the
   tree: of the 12 *Nematostella* leaves PANTHER 19.0 places in this family, eight sit
   outside `PTN001826301` altogether and never receive the term. That breakdown comes from
   `tree_leaf_scan.py`, which reads the git-ignored PANTHER release tree and aborts unless
   its leaf counts match the committed `PTHR18966-tree-nodes.yaml`.

## Limitations

- UniProt-based, so it covers 13 cnidarian species. *Hydractinia symbiolongicarpus* has
  no UniProt proteome and is not represented here, and *Hydra vulgaris* contributes only
  5 entries, far fewer than its genome contains. A claim resting on those two genomes is
  not directly tested by this analysis, though the 13 species sampled here include 32
  *Nematostella* and 31 *Clytia* entries and show no trace of the pattern.
- Membership is PANTHER's `PTHR18966` cross-reference. Querying instead by InterPro
  `IPR015683` returns 339 cnidarian entries and by Pfam `PF00060` returns 299, so the set
  is not sensitive to this choice. Adding the K-channel domain `IPR013099` to the
  `IPR015683` query returns exactly three entries: the two *Clytia* proteins above plus
  *Nematostella* A7RKK2, a 283-aa partial model whose pore motif is `VRSYG` and which has
  no `GYG`.
- 35 entries have no pore coverage. These are partial gene models; they are reported
  separately rather than counted either way.
- The analysis is sequence-only. It cannot distinguish a filter that works from a
  sequence that merely looks like one.
