# SAE1 (Q9UBE0) — curation notes

De-novo review, December 2026. No deep-research provider was available here (no API
keys), so the literature below was read by hand from the cached `publications/` entries
and PubMed. Nothing in this file or the gene folder is provider output.

## The enzyme

SAE1 is one subunit of the heterodimeric SUMO E1; UBA2/SAE2 is the other. UniProt states
the shared function: "The heterodimer acts as an E1 ligase for SUMO1, SUMO2, SUMO3, and
probably SUMO4. It mediates ATP-dependent activation of SUMO proteins followed by
formation of a thioester bond between a SUMO protein and a conserved active site cysteine
residue on UBA2/SAE2." and that the pair "corresponds to the two domains that are encoded
on a single polypeptide chain in ubiquitin-activating enzyme E1". The enzyme was
identified as the SUMO-1 activating enzyme by two groups in 1999 [source: PMID:10187858 "In vitro, recombinant SAE1/SAE2 (SUMO-1-activating enzyme) was capable of catalyzing the ATP-dependent formation of a thioester linkage between SUMO-1 and SAE2."] [source: PMID:9920803 "In this complex, hUba2 bound SUMO-1 and this complex had the activity of the SUMO-1 activating enzyme."]. Reactome models the two steps separately, placing both in the
nucleoplasm [source: Reactome:R-HSA-2990833 "The UBA2:SAE1 complex catalyzes the formation of a thioester bond between SUMO1 and cysteine-173 of UBA2"] (Reactome:R-HSA-2993780).

## enables vs contributes_to for this subunit

The heterodimer is one enzyme, so the question is what each subunit brings.

- The catalytic cysteine is on UBA2 (Cys173). SAE1 has none.
- SAE1 nevertheless forms part of the adenylation active site. In the structures of the
  SUMO E1 reaction intermediates, "SAE1 Arg21 in helix H2 contacts the ATP γ phosphate
  and is important for adenylation in other E1s", and mutating it is disabling:
  "Mutation of Arg21, the RLW motif, or deletion of the N-terminal 27 amino acids of
  SAE1, which removes helices H1 and H2, abrogated adenylation but had no affect on
  achieving the closed conformation during thioester bond formation" [PMID:20164921].

So SAE1 is more than a scaffold — it supplies catalytic-site residues — but it cannot
perform the reaction by itself. GOA already uses `contributes_to` on SAE1's
`GO:0019948` rows, which is the right call, and the review's core function uses
`contributes_to_molecular_function`. UBA2's rows, reviewed separately, use `enables`
(it carries the catalytic cysteine); the two reviews are deliberately asymmetric on this
point and say so.

## Rows removed, and why

Three rows treat this SUMO enzyme as a ubiquitin enzyme or as an activator of an enzyme:

- `GO:0004839` ubiquitin activating enzyme activity (TAS, PMID:10187858, assigned by
  UniProt). The cited paper reports SUMO-1 activation and nothing about ubiquitin; the
  ubiquitin E1 is UBA1. Recorded as a `WRONG_TERM` source defect with `REPOINT` to
  `GO:0019948`.
- `GO:0016567` protein ubiquitination (IEA from GO:0004839). Derived from that row and
  falls with it.
- `GO:0008047` enzyme activator activity (TAS, PMID:9920803, assigned by PINC). What
  SAE1 activates is SUMO, a small ubiquitin-like protein, not an enzyme. The annotation
  looks like a reading of the enzyme's name, "SUMO-1 activating enzyme", as activator
  activity. SAE1/UBA2 does recruit the E2 through the C-terminal ubiquitin-like domain
  [PMID:15660128], but that is a specific interaction, not generic enzyme activation.
  PMID:9920803 is marked MISCITED for this row.

`GO:1903749` (obsolete positive regulation of protein localization to mitochondrion, HMP,
PMID:24270810, ParkinsonsUK-UCL) came from a genome-wide high-content RNAi screen for
regulators of parkin translocation. The cached abstract does not mention SAE1 or
sumoylation. Removing the cell's only SUMO E1 removes all sumoylation, so a hit in such a
screen says the gene is required, not what the protein does; the term is also retired.
Marked as over-annotated.

`GO:0033235` positive regulation of protein sumoylation was MODIFYed to `GO:0016925`
protein sumoylation: the E1 performs the step rather than regulating it.

## Other calls

- `GO:0008641` ubiquitin-like modifier activating enzyme activity (IEA, InterPro
  IPR000011/IPR035985) is `TOO_GENERAL` beside the asserted `GO:0019948`. The signatures
  cover the whole E1 superfamily and cannot separate a ubiquitin E1 from a SUMO E1, so
  there is no row-level evidence for the specific child and MODIFY is not available.
- `GO:0043008` ATP-dependent protein binding (IDA, PMID:10187858) was MODIFYed to
  `GO:0019948`: the ATP-dependent engagement of SUMO in that experiment is the adenylation
  step itself.
- The fifteen bare `GO:0005515` rows: nine are the SAE1-UBA2 pair and were MODIFYed to
  `GO:0044388` small protein activating enzyme binding plus `GO:0046982` protein
  heterodimerization activity (both already on the gene with their own evidence). The six
  Y2H hits with transcription factors (CRX, PAX5, PAX6, PAX8, NFYC, MEOX2) were removed
  under the protein-binding policy; several are plausible sumoylation substrates, but a
  two-hybrid hit shows binding only, and the E1 does not select substrates — UBE2I and
  the E3s do.
- `GO:0005737` cytoplasm (IBA, is_active_in) is kept as non-core, not accepted: in a
  eukaryote the term says little, and a propagated row cannot resolve the compartment.

## Phylogeny

`just phylo human SAE1` wrote `SAE1-phylo.yaml` for PTHR10953 (1090 leaves).
`just paint-losses` reports no IRD or IKR on the lineage (the PAINT tree itself was not
available to that tool). The three IBA rows differ instructively:

- `GO:0016925` protein sumoylation and `GO:0031510` SUMO activating enzyme complex are
  seeded at `PTN000102043`, a Eukaryota speciation node, with SAE1 itself among the
  seeds and the other seeds orthologous to it. Both accepted.
- `GO:0005737` cytoplasm is seeded at `PTN000102040`, the family root at LUCA, "with 1090
  leaves in 134 species and 38 subfamilies", where 23 of the other seeds are paralogs —
  the ubiquitin, NEDD8 and ATG E1s. That node cannot say where SAE1 acts, which is a
  second reason (besides the cytoplasm policy) for keeping that row as non-core rather
  than accepting it.
