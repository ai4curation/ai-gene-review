# Manual deep research: ASPFU Q4X169

`Q4X169` / `AFUA_2G11010` is the Aspergillus fumigatus Af293 class 2
dihydroorotate dehydrogenase reviewed in PANTHER as `PTHR48109:SF4`. UniProt
has no `GN Name`; the olorofim-resistance literature calls the gene `pyrE` and
the protein DHODH.

The cached PTHR48109 family review separates the quinone-dependent class 2
enzymes from the soluble class 1A and 1B DHODHs. Q4X169 falls in the class 2
subfamily, while GO-Central PAINT places generic DHODH activity and de novo
pyrimidine biosynthetic-process terms at the shared class 2 node and places
mitochondrial inner membrane at the eukaryotic class 2 node.

Oliver et al. identified F901318, later named olorofim, as a fungal-specific
DHODH inhibitor and modeled A. fumigatus DHODH to predict the inhibitor-binding
site. The cached Oliver record is abstract-only but is sufficient for the target
claim and inhibitor-modeled context.

Buil et al. supplied the strongest species-specific evidence. They selected
A. fumigatus olorofim-resistant isolates, found a dominant PyrE G119 hotspot,
assayed recombinant mutant DHODH, and introduced G119C directly into
A. fumigatus. The Buil methods assayed recombinant A. fumigatus DHODH with
L-dihydroorotic acid and coenzyme Q2, so they directly tested the
quinone-dependent class 2 DHODH reaction.

The Buil PyrE numbering matches Q4X169 at residue level. Q4X169 residues
111-120 read `DAEEAHHIGV`, placing H116, I118, G119, and V120 exactly where
Buil reports the H116 outlier and the G119 resistance hotspot. Buil's G119
site-directed mutagenesis primer changed the wild-type `GGT` in the
`ATT-GGT-GTG-GAA-GCT-CT` codon span, matching Q4X169 residues I118-G119-V120
and the following EAL.

Pinder et al. characterized additional fungal DHODH repertoires and summarized
the class 2 mechanism: olorofim is predicted to bind the quinone channel and
prevent ubiquinone-mediated FMN reoxidation. That paper is background for the
quinone-channel biology rather than primary A. fumigatus AFUA_2G11010 evidence.

I did not find a direct endogenous localization paper for A. fumigatus PyrE.
The mitochondrial-inner-membrane call is therefore inherited from the eukaryotic
class 2 PAINT node and strengthened by the local sequence: Q4X169 residues
72-88 form an uninterrupted hydrophobic N-terminal segment immediately before
the soluble 89-531 construct used for recombinant DHODH assays.
