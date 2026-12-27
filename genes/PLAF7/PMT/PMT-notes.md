# PMT manual review notes

No provider deep-research report was generated for this short PMT review. The
review uses the local UniProt record, the three cached PMT publications, the
GOA seed, and local PANTHER-family metadata.

## Evidence synthesis

`PMID:15073329` and `PMID:16704982` are abstract-only in the cache. The first
abstract identifies the parasite `PfPMT` gene product as a SAM-dependent enzyme
that carries out the three methyl transfers from phosphoethanolamine to
phosphocholine, feeding phosphatidylcholine biosynthesis through the
serine-derived SDPM pathway. The second abstract places PfPMT at the Golgi: it
reports non-cytoplasmic confocal staining, immunoelectron-microscopy signal on
membrane structures that only partially overlap with BiP, and complete
colocalization with a Rab6 Golgi marker.

`PMID:24145416` is also abstract-only locally. Its abstract shows that parasites
lacking PMT do not make mature gametocytes or transmit to mosquitoes, supporting
the in-vivo importance of the PMT-dependent phosphatidylcholine route but not a
new direct developmental GO annotation on the PMT enzyme itself. UniProt also
cites this paper for Golgi-membrane and cytoplasm statements, which underlie the
SubCell IEA rows; those localization data are not visible in the cached abstract.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0000234 phosphoethanolamine N-methyltransferase activity` | `ACCEPT` | Direct parasite biochemistry and exact UniProt Rhea/EC curation support the three successive phospho-base methylation reactions. |
| `GO:0006656 phosphatidylcholine biosynthetic process` | `ACCEPT` | PfPMT catalyzes formation of phosphocholine, the product of the serine-derived branch that enters parasite phosphatidylcholine synthesis. |
| `GO:0005794 Golgi apparatus` | `ACCEPT` | Rab6 colocalization supports the root Golgi organelle term. |
| `GO:0000139 Golgi membrane` | `ACCEPT` | UniProt curates PfPMT as a peripheral Golgi-apparatus membrane protein, concordant with the direct Golgi localization paper. |
| `GO:0005737 cytoplasm` | `TOO_GENERAL` | The SubCell row maps a broad UniProt cytoplasm statement; eukaryotic cytoplasm is uninformative beside the accepted Golgi and Golgi-membrane rows. |

## PANTHER and PAINT follow-up

UniProt places Q8IDQ9 in `PTHR44307:SF2`, but `just paint-losses PLAF7 PMT`
reported that Q8IDQ9 is not a leaf of the cached PAINT tree, so the local cache
cannot test for branch-specific IRD or IKR losses.

The immediate PAINT request is not a family-root assertion: local `PTHR44307`
metadata includes bacterial CmoB-like carboxymethyltransferases in the same
`PTHR44307:SF2` subfamily as PfPMT. GO/PANTHER would first need to place PfPMT
in the PAINT tree and then assert `GO:0000234` and `GO:0006656` only on a clade
or split that contains experimentally characterized eukaryotic
phosphoethanolamine methyltransferases and excludes the bacterial tRNA U34
carboxymethyltransferase branch.
