# B7PP17 / DRE2 curation notes

## Setup

- `just fetch-gene IXOSC B7PP17` created the B7PP17 seed review, GOA and
  UniProt files. The reviewed UniProt record names B7PP17 as an Anamorsin
  homolog / Fe-S cluster assembly protein DRE2 homolog encoded by ORF
  `ISCW019144`, and places it in InterPro `IPR007785`, PANTHER `PTHR13273` and
  subfamily `PTHR13273:SF14`.
- Automated deep research was unavailable in this runtime: Falcon reported
  `Provider 'falcon' not available`, and the Perplexity-lite fallback reported
  `Provider 'perplexity' not available`.
- `just fetch-gene-pmids IXOSC B7PP17` found no PMIDs in the seeded review,
  because all eight GOA rows were seeded from GO_REF-backed IBA or IEA rows.
- PubMed and Europe PMC searches for `B7PP17`, `ISCW019144`, `ISCI019144`,
  `Ixodes anamorsin`, and `Ixodes DRE2` did not find a publication that
  directly assays the I. scapularis protein. The only Ixodes paper found by
  ORF name mentions `Anamorsin homolog | ISCW019144` in an infection-response
  expression table, not as a molecular characterization.
- `just paint-losses IXOSC B7PP17` reported no IRD or IKR loss on the B7PP17
  lineage. After fetching the pinned PANTHER 19 release into the local
  `.cache`, `just phylo IXOSC B7PP17` placed the B7PP17 leaf nine speciation
  steps below the PTHR13273 Eukaryota root, with zero duplications on the path
  to both seeded PAINT rows.

## Functional synthesis

B7PP17 is a conserved anamorsin/Dre2 protein. UniProt/HAMAP predicts a
cytosolic and mitochondrial intermembrane-space protein with a SAM-like
N-terminal domain, two C-terminal Fe-S-binding sites, and twin Cx2C motifs:
[source: file:IXOSC/B7PP17/B7PP17-uniprot.txt "DOMAIN: The C-terminal domain binds 2 Fe-S clusters"].

The yeast and human primary literature supports the family-level assignment to
an early cytosolic Fe-S assembly electron-transfer chain. Netz et al. showed
that yeast Tah18 and Dre2 form an electron-transfer chain in cytosolic Fe-S
biogenesis and that human NDOR1-CIAPIN1 could replace yeast Tah18-Dre2
[source: PMID:20802492 "Electrons are transferred from NADPH via the FAD- and FMN-containing Tah18 to the Fe-S clusters of Dre2."]. Banci et
al. then resolved the human interaction mechanism, finding that the anamorsin
linker forms a stable complex with NDOR1 while the C-terminal [2Fe-2S] domain
contacts the FMN-binding region for electron transfer
[source: PMID:23596212 "the C-terminal region of anamorsin, containing the [2Fe-2S] redox center, transiently interacts through complementary charged residues with the FMN-binding site region of Ndor1 to perform electron transfer"].
HAMAP predicts a second B7PP17 site-B [4Fe-4S] cluster, but the human Cx2C
C-terminal domain was reported to bind [2Fe-2S]
[source: PMID:21700214 "the C-terminal domain binds a [2Fe-2S] cluster through a previously unknown cysteine binding motif in Fe/S proteins"], so the site-B cluster type needs direct testing before proposing a new `GO:0051539` 4 iron, 4 sulfur cluster binding row on B7PP17.

The mitochondrial intermembrane-space row is plausible because the predicted
C-terminal twin Cx2C motif is a substrate motif for the MIA40-ERV1 disulfide
relay. The human anamorsin import study showed that Mia40 forms disulfide bonds
in the twin Cx2C motif and that anamorsin enters mitochondria
[source: PMID:21700214 "Mia40 specifically introduces two disulfide bonds in a twin CX(2)C motif of the C-terminal domain"]. The abstract only raises the possibility of an IMS role in
cytosolic Fe-S assembly, so this review keeps the IMS location as real but
non-core until tick-specific localization or function is known.

## PAINT candidate

PTHR13273 currently has IBD annotations only for `GO:0016226` iron-sulfur
cluster assembly and `GO:0005737` cytoplasm at `PTN000328118`; B7PP17 receives
both as IBA rows and has no local PAINT loss. Given the NDOR1/anamorsin and
Tah18/Dre2 literature and the UniRule/HAMAP `MF_03115` rule, the eukaryotic
anamorsin node is a candidate for PAINT propagation of:

- `GO:0009055` electron transfer activity
- `GO:0051537` 2 iron, 2 sulfur cluster binding
- `GO:0051539` 4 iron, 4 sulfur cluster binding only if the predicted site-B
  cluster is experimentally confirmed to be [4Fe-4S] rather than [2Fe-2S] as in
  the human Cx2C domain

I did not add a `GO:0005829` cytosol row because the automated cytoplasm rows do
not resolve the core cytosolic CIA activity to cytosol in tick cells. I also did
not add a ribonucleotide reductase cofactor-maturation row because the predicted
RNR role in the B7PP17 UniProt record is HAMAP-propagated and no direct Ixodes
or arthropod evidence shows that output.
