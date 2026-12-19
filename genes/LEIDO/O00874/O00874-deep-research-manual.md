# Manual deep research for Leishmania donovani O00874

Automated deep research was unavailable in this checkout:
`just deep-research-falcon LEIDO O00874 --fallback perplexity-lite` first failed
because Falcon was not an available provider, then failed the perplexity-lite
fallback. This file records a manual fallback from the fetched UniProt record
and the cached primary abstract.

## Functional summary

O00874 is the reviewed UniProtKB/Swiss-Prot entry for the 1,339-aa Leishmania
donovani DNA polymerase alpha catalytic subunit. The only L. donovani-specific
paper found was the 1997 Luton and Johnson sequence paper (PMID:9168968), which
isolated and sequenced the genomic gene from strain MHOM/IN/80/DD8, compared
the inferred protein to eukaryotic homologs, reported conservation of
substrate-binding residues identified in the human and yeast enzymes, and noted
a cysteine-rich region within the active-site region that appeared
kinetoplastid-specific.

The UniProt record assigns O00874 to PANTHER family PTHR45861 and subfamily
PTHR45861:SF1, the DNA polymerase alpha catalytic-subunit family. Together with
the Rhea/EC assignment on the UniProt record, this family placement supports
DNA-directed DNA polymerase activity for O00874.

## Existing GOA interpretation

The seeded O00874 GOA snapshot contains PANTHER/TreeGrafter GO_REF:0000118 rows
from PTN000035405, but no GO-Central IBA rows because L. donovani is a zero-IBA
taxon. Those TreeGrafter rows cover chromatin binding, DNA replication origin
binding, single-stranded DNA binding, alpha DNA polymerase:primase complex,
leading strand elongation, lagging strand elongation and mitotic DNA
replication initiation. They are broadly consistent with the conserved
eukaryotic POLA1 role; because the local PAINT TSV for PTHR45861 could not be
cached, the review records the missing IBA as a candidate PAINT/GOA scope
query rather than as a named IBD-node request.

The InterPro2GO rows for nucleotide binding, nucleic acid binding and DNA
binding are parent-level projections from type-B DNA polymerase signatures.
They are directionally true, but nucleotide binding and nucleic acid binding
are too generic when DNA-directed DNA polymerase activity is also available.
The Rhea row on DNA polymerase activity is likewise kept as true but too
general relative to the DNA-directed child.

## Remaining Biology Gaps

The L. donovani enzyme itself has not yet been assayed for polymerase activity,
purified as a parasite alpha-primase complex, or localized by microscopy in the
literature available to this review. The sequence paper highlights a
kinetoplastid-specific cysteine-rich region and a divergent C-terminal zinc
finger, so direct enzymology and mutagenesis would be useful to test whether
those residues alter template binding, primer extension, complex assembly or
inhibitor sensitivity.
