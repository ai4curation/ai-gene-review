# GR curation notes

## Evidence summary

GR/O15770 is the single-copy P. falciparum glutathione reductase. The UniProt
record is reviewed, curates EC 1.8.1.7 and Rhea `RHEA:11740`, and places the
protein in PANTHER `PTHR42737:SF2` (`GR-uniprot.txt`). Sarma et al. report the
2.6 A PfGR crystal structure and describe the enzyme as a homodimeric
flavoenzyme catalyzing `NADPH+GSSG+H(+) <==> NADP(+)+2 GSH` [PMID:12729762].

Kanzok et al. is abstract-only in the local cache. Its visible abstract focuses
on the P. falciparum Trx/TrxR system and GSSG reduction in
glutathione-reductase-deficient cells, not on the GR assay behind the GeneDB
IDA row. The exact `GO:0004362` activity is retained because it is
independently established by the Sarma structure/kinetics paper and by the
Swiss-Prot catalytic-activity curation.

The old `GO:0006979 response to oxidative stress` ISS row cites Gardner et
al.'s chromosome sequencing paper. That paper is abstract-only in the local
cache and covers P. falciparum chromosomes 1, 3-9 and 13, whereas
`PF3D7_1419800` is on chromosome 14, so this looks like an unresolved blanket
GeneDB genome-annotation citation rather than verified PfGR evidence.

Kehr et al. directly studied PfGR targeting in live P. falciparum blood-stage
parasites. They identified a 138 bp N-terminal extension, showed that the
leader targets GFP to both the parasite cytosol and apicoplast, and then showed
that mutating the downstream Met47 start codon sends the leader-bearing GR-GFP
construct only to the apicoplast [source: PMID:21203490 "These results confirm that ATI leads to the dual localization of GR."]. That resolves the older
`GO:0005737 cytoplasm` row to cytosol while keeping the apicoplast rows.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0004362 glutathione-disulfide reductase (NADPH) activity` | `ACCEPT` | Exact NADPH-dependent GSSG-to-GSH reaction, supported by PfGR structure/kinetics and the UniProt EC/Rhea reaction. |
| `GO:0005737 cytoplasm` | direct row `MODIFY` to `GO:0005829 cytosol`; UniProtKB-SubCell row `TOO_GENERAL` | The Kehr experiment resolves the cytoplasmic pool to cytosol; the propagated keyword row stops at cytoplasm by construction. |
| `GO:0006979 response to oxidative stress` | `KEEP_AS_NON_CORE` | Correct antioxidant context, but less direct than GSSG reduction, glutathione metabolism and cell redox homeostasis; the row's broad genome-annotation evidence does not support modifying it to the PAINT child `GO:0034599 cellular response to oxidative stress`. |
| `GO:0016491 oxidoreductase activity` | `TOO_GENERAL` | Generic class-I oxidoreductase/FAD-binding signatures; the exact GR activity is accepted. |
| `GO:0016668 oxidoreductase activity, acting on a sulfur group of donors, NAD(P) as acceptor` | `TOO_GENERAL` | Correct parent of the exact GR activity. |
| `GO:0020011 apicoplast` | `ACCEPT` | Alternative translation initiation creates a leader-bearing apicoplast isoform. |
| `GO:0045454 cell redox homeostasis` | `ACCEPT` | GSSG reduction maintains the high GSH:GSSG ratio. |
| `GO:0050660 flavin adenine dinucleotide binding` | `KEEP_AS_NON_CORE` | PfGR is an FAD-dependent flavoenzyme; cofactor binding is subordinate to the exact reductase activity. |
| `GO:0098869 cellular oxidant detoxification` | `KEEP_AS_NON_CORE` | PfGR indirectly supports the glutathione antioxidant system by regenerating GSH from GSSG, but the term is a broad downstream context rather than a direct oxidant-detoxifying activity. |
| `GO:0006749 glutathione metabolic process` | `NEW` | GR catalyzes the GSSG-to-GSH recycling step of glutathione metabolism. |

## PANTHER and PAINT follow-up

O15770 is in the PANTHER `PTHR42737:SF2` glutathione reductase subfamily. The
existing PTHR42737 family review records `PTN002448883` as a sound GR-subfamily
PAINT node for `GO:0005829 cytosol`, `GO:0004362 glutathione-disulfide
reductase (NADPH) activity`, `GO:0050660 flavin adenine dinucleotide binding`,
`GO:0006749 glutathione metabolic process`, `GO:0034599 cellular response to
oxidative stress` and `GO:0045454 cell redox homeostasis`.

The current PLAF7 GOA seed for GR has no IBA rows. If O15770 falls below
`PTN002448883` in the current PANTHER tree, it is a concrete case to include in
the PLAF7 IBA-export follow-up: PAINT has the relevant experimentally grounded
node, the reviewed UniProt entry has the PANTHER family assignment, and the
species is the P. falciparum 3D7 reference proteome.
