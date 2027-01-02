# PLABA OS24 notes

## Summary

OS24 / `PBANKA_0514900` encodes the reviewed *P. berghei* protein `Q04620` /
`OS24_PLABA`, the 24 kDa ookinete surface protein also called Pbs21. Paton et
al. cloned `Pbs21` from an enriched zygote/ookinete cDNA library using a
transmission-blocking monoclonal antibody [source: PMID:8341324 "The gene encoding Pbs21 was cloned by screening a cDNA library prepared from enriched zygotes and ookinetes using the monoclonal antibody 13.1.15, which is capable of blocking subsequent parasite sexual development in the mosquito vector."].

Pbs21 is a 213 aa protein with sequence features expected for a secreted,
anchored cell-surface protein: the abstract reports a putative N-terminal
signal sequence, a putative C-terminal hydrophobic membrane anchor and four
EGF-like domains [source: PMID:8341324 "The Pbs21 gene encoded a protein of 213 amino acids which contained a putative amino-terminal signal sequence and a putative carboxy-terminal hydrophobic membrane anchor."] [source: PMID:8341324 "The amino-acid sequence was characterised by a large number of cysteine residues which were organized into 4 epidermal growth factor-like domains."]. UniProt predicts the
mature chain to end at Asn-190, curates that residue as a GPI-anchor site, and
annotates the first and fourth EGF-like domains as truncated.

The accepted GO cellular-component rows rest on the surface-antigen evidence.
The cached abstract of Paton et al. explicitly places Pbs21 on the surface of
zygotes and ookinetes [source: PMID:8341324 "The sexual stage-specific protein Pbs21 of the rodent malaria parasite Plasmodium berghei, expressed on the surface of zygotes and ookinetes, has been shown to induce an effective and long-lasting transmission blocking immunity."]. Sinden et al. independently describe Pbs21
as an ookinete surface antigen and compare it with the Pfs25/Pgs25/Pgs28
family [source: PMID:7694225 "Induced immunity to the ookinete surface antigen Pbs 21 of P. berghei can totally block the transmission of the parasite from the gametocyte infected host to the vector."] [source: PMID:7694225 "We have cloned the gene encoding Pbs 21 and shown it bears striking structural similarities to Pfs 25, Pgs 25 and more particularly Pgs 28 in that it has a high cysteine content (9.5%), 4 EGF-like domains and hydrophobic amino-'signal'--and carboxyl-'anchor' sequences."]. The generic `GO:0016020` membrane row is true
but too broad beside the more informative InterPro2GO cell-surface row and the
UniProt SubCell plasma-membrane row.

The Pbs21 mRNA is present before protein accumulation [source: PMID:8341324 "This mRNA is synthesised in the precursor cells to female gametes (gametocytes) however the protein is observed only after activation of the gametes, suggesting that translation of the mRNA is controlled by a post-transcriptional process."], and
the Sinden et al. abstract places Pbs21 closer to the P28 branch of the P25/P28
family than to P25 proteins. Tomas et al. later tested the P. berghei P25/P28
pair with single and double knockouts [source: PMID:11483501 "By using single (Sko) and double gene knock-out (Dko) Plasmodium berghei parasites, we show that P25 and P28 share multiple functions during ookinete/oocyst development."].

The P25/P28 double knockout was much more severe than either single knockout:
the cached Tomas abstract reports reduced protection from mosquito-midgut
lethal factors, reduced epithelial traversal and reduced oocyst transformation
in the double knockout, but only mild compromise in either single knockout
[source: PMID:11483501 "P25 and P28 are partially redundant in these functions, since the efficiency of ookinete/oocyst development is only mildly compromised in parasites lacking either P25 or P28 (Sko parasites) compared with that of Dko parasites."]. This review does not add a new biological-process term from that
abstract. The phenotype is partially redundant across two major surface
proteins and does not distinguish a direct execution role in protease
protection, epithelial traversal or oocyst transformation from maintenance of a
protective surface coat that is required for those processes.

## PANTHER and PAINT

Pbs21 has no PANTHER cross-reference in its UniProtKB record, and
`just fetch-gene PLABA Q04620 --alias OS24` reported:

> No PANTHER family found in UniProt data

The candidate PAINT request is to build a Plasmodium P25/P28-family tree around
the GPI-anchored, four-EGF-domain ookinete surface proteins. Pbs21 should group
with Pfs25, Pvs25, Pgs25, Pgs28 and the corresponding P25/P28 paralogs before
PAINT curates the cell-surface and plasma-membrane annotations for the
appropriate Plasmodium sexual-stage surface-protein clades. The cached
abstracts of the Pbs21 and P25/P28 papers do not yet justify propagating a
molecular-function or biological-process annotation.
