# P100/11E / PGFS notes

## Literature

- `just fetch-gene LEIMA P22045` seeded four electronic rows: UniPathway
  `GO:0001516` prostaglandin biosynthetic process, UniProtKB-SubCell
  `GO:0005737` cytoplasm, InterPro2GO `GO:0016491` oxidoreductase activity, and
  ARBA `GO:0016616` oxidoreductase activity acting on the CH-OH group of donors
  with NAD or NADP as acceptor.
- `just fetch-gene-pmids LEIMA P22045` found no GOA PMIDs because all four
  existing rows are electronic. Manual curation cached the two UniProt-cited
  P100/11E papers, `PMID:2918000` and `PMID:12633659`; both local publication
  records are abstract-only.
- The configured `just deep-research LEIMA P22045 --provider perplexity`
  provider was unavailable in this checkout, so this note records the manual
  synthesis from the reviewed UniProt record, cached abstracts and local
  PANTHER files.
- Samaras and Spithill 1989 cloned the original `P100/11E` cDNA and showed that
  it encodes a promastigote-enriched L. major reductase-superfamily gene product
  with the IPKS motif found at aldose/aldehyde-reductase active sites.
- Kabututu et al. 2003 cloned the L. major, L. donovani and L. tropica
  prostaglandin F2-alpha synthase cDNAs and showed that their recombinant
  34-kDa proteins catalyze reduction of 9,11-endoperoxide prostaglandin H2 to
  prostaglandin F2-alpha. The same abstract reports PCR, western and
  immunofluorescence evidence that PGFS protein and gene are present in Old
  World Leishmania and that the protein localizes to the promastigote cytosol.
  Leishmania promastigote prostaglandin production was heat-sensitive and
  aspirin/indomethacin-insensitive, consistent with an enzymatic pathway
  distinct from mammalian cyclooxygenase inhibition.
- UniProt records the corresponding Rhea reaction, pathway and subunit:
  prostaglandin F2alpha + NADP(+) = prostaglandin H2 + NADPH + H(+) under
  RHEA:45312, lipid metabolism/prostaglandin biosynthesis, and a monomeric
  quaternary state.

## Annotation decisions

- Accept `GO:0001516` because P100/11E directly catalyzes the PGH2 to
  PGF2-alpha step of prostaglandin biosynthesis.
- Mark seeded `GO:0005737` cytoplasm as `TOO_GENERAL` and add a `GO:0005829`
  cytosol row because the primary localization result resolves PGFS to the
  promastigote cytosol.
- Mark generic `GO:0016491` oxidoreductase activity as `TOO_GENERAL` beside the
  more specific `GO:0016616` NAD(P)-dependent CH-OH oxidoreductase parent.
  P100/11E carries faster in vitro activity toward nonphysiological synthetic
  aldo/keto-reductase substrates, but the curated physiological activity is the
  prostaglandin H2 reductase reaction.
- Add the exact `GO:0036130` prostaglandin H2 endoperoxidase reductase activity
  term for RHEA:45312; the review closes P22045's ancestor-only ARBA
  `GO:0016616` annotation gap with the existing exact GO term.

## PAINT scope

- UniProt maps P22045 to PTHR43827:SF3. `just fetch-panther-paint PTHR43827
  --extra-uniprot P22045` retrieved IBD rows for cytosol and aldehyde reductase
  activity at PTN000198921 and bacterial reductase rows at PTN000199421.
  Inspecting the PANTHER 19.0 tree placed P22045 at leaf PTN001713014 under
  PTHR43827:SF3 and outside both IBD nodes, so there is no candidate PAINT
  propagation request for this accession.
- `just paint-losses LEIMA P22045` reported no IRD or IKR loss on the P22045
  lineage. `just phylo LEIMA P22045` could not run because the local
  PANTHER19.0 SQLite database was not present.
