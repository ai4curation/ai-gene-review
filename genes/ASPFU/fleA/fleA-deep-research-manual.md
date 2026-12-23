# Manual deep research: ASPFU fleA

`fleA` / `Q4WW81` / `AFUA_5G14740` encodes the Aspergillus fumigatus lectin
FleA, also called AFL. The automated Perplexity deep-research provider was not
configured in this sparse worker, so this note summarizes the cached local
primary literature used for the GO review.

Kuboi et al. purified a 32 kDa L-fucose lectin from A. fumigatus mycelial mats
and cloned the encoding gene as `AfufleA`; the cached record is abstract-only
but directly establishes that native FleA has L-fucose-lectin activity.

Houser et al. 2013 characterized recombinant AFL/FleA. Hemagglutination and
glycan-array experiments showed a preference for fucose and fucosylated
oligosaccharides, especially Lewis Y; the recombinant protein forms the
six-bladed beta-propeller expected for the fungal fucose-specific lectin
family. The same full-text paper detected AFL by immunoblot in A. fumigatus
conidial lysate after fucose-affinity enrichment, stained conidia with
anti-AFL antibodies, and found dose-dependent, L-fucose-inhibitable IL-8
release from human respiratory epithelial cells treated with purified AFL.

Houser et al. 2015 extended the structural work with AFL complexes containing
several mono- and oligosaccharides and SPR binding measurements. The cached
record is abstract-only, but it is enough to support the statement that the six
FleA binding sites are functionally non-equivalent and bind plant and
human-epithelium oligosaccharides in the micromolar range.

Kerr et al. 2016 supplied the best host-interface evidence. They found that
biotinylated FleA binds human airway mucins in an L-fucose-dependent manner,
that alpha-1,2-, alpha-1,3-, alpha-1,4-, and alpha-1,6-linked fucose-glucose
disaccharides inhibit the interaction, and that three independent A. fumigatus
`fleA` deletions reduce conidial binding to mucin. An endogenous FleA-RFP
fusion localized predominantly to resting conidia, and resting conidia shed
detectable FleA into culture medium. FleA also bound RAW264.7 and primary
human alveolar macrophage surfaces in a fucose-dependent way; fleA deletion
reduced conidial uptake by both RAW264.7 and primary human macrophages, and a
synthetic fucopyranoside inhibitor reduced both wild-type conidial binding and
macrophage phagocytosis. In immunocompetent mice, `fleA` deletion made the
fungus more invasive, so FleA is best framed as a conidial adhesin or
pathogen-associated molecular pattern that is recognized by the host rather
than as a fungal virulence determinant.

UniProt does not report a PANTHER family for Q4WW81, and `fetch-gene` printed
`No PANTHER family found in UniProt data`. There are therefore no local IBA
rows or PAINT tree placements to review for this protein.
