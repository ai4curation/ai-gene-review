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
```

Full per-entry output is in `selectivity_filter_scan.yaml`.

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

GO annotations for all 338 accessions (QuickGO, 1554 annotations over 255 of them) are
dominated by ion-agnostic terms: `GO:0015276` ligand-gated monoatomic ion channel
activity (256: 254 IEA + 2 IBA), `GO:0034220` monoatomic ion transmembrane transport
(252 IEA), `GO:0016020` membrane (249 IEA), `GO:0005886` plasma membrane (168: 166 IEA
+ 2 IBA), `GO:0038023` signaling receptor activity (160: 158 IEA + 2 IBA), `GO:0005216`
monoatomic ion channel activity (159 IEA), `GO:0006811` monoatomic ion transport
(156 IEA), `GO:0045202` synapse (51 IEA).

There are **zero** cnidarian annotations to any ion-committed or glutamate-committed
molecular function: `GO:0008066`, `GO:0004970`, `GO:0004971`, `GO:0004972`,
`GO:0015277`, `GO:0099094`, `GO:0005234`, `GO:0005261` all return 0 for these
accessions, and a QuickGO query for `GO:0004970` and its descendants across all of
Cnidaria (taxon 6073, descendants) returns 0 hits.

Both negatives were checked against positive controls before being believed, as
`CLAUDE.md` requires: the same `GO:0004970`-with-descendants query returns 11044
annotations with no taxon filter, and the same taxon filter returns 1298028 annotations
for Cnidaria overall and 14667 for `GO:0005216` (monoatomic ion channel activity) with
descendants in Cnidaria. The queries can return a positive; the absence is real.

Only 2 of the 338 carry any IBA at all — *Nematostella* A7SGV8 and A7T3J0, both with
pore motif `DTGN` — and all six of their IBA rows come from `PTN000437926`, the
Eukaryota-level node, carrying `GO:0015276`, `GO:0038023` and `GO:0005886`.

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
   placed at Bilateria or deeper, and the nodes cnidarians descend from carry only
   ion-agnostic terms.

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
