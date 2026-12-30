# TEP1 notes

## Manual review

Automated Falcon deep research was already present and was used as a recall
checklist. The final review uses the seeded GOA papers, the UniProtKB/Swiss-Prot
entry, and the existing PTHR11412 family review as exact evidence.

TEP1 is a VectorBase no-IBA candidate in PTHR11412. The family review already
marks the ancestral `GO:0004866` endopeptidase-inhibitor IBD as too deep for
complement-like thioester proteins. The PANTHER entries place the three A.
gambiae TEP1 alleles C9XI63, C9XI66, and Q9GYW4 in the PTHR11412:SF136
CD109-labeled subfamily, which is biologically suspicious because mosquito TEP1
is a soluble complement-like opsonin rather than a GPI-anchored vertebrate
CD109-like TGF-beta signaling coreceptor.

The PAINT table has a Bilateria `GO:0045087` innate immune response IBD at
PTN008967591 seeded by Drosophila TEPs and the A. gambiae TEP1 S1 allele
Q9GYW4, but C9XI63 currently gets no IBA. That looks like a candidate
PAINT/export follow-up distinct from the InterPro2GO `GO:0004866` removal.

The two `GO:0005515` IPI rows describe real interactions with LRIM1/APL1C and
SPCLIP1. They are nevertheless removed under the repository protein-binding
policy because the asserted term is bare protein binding.
