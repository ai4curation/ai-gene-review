# IKBKG (NEMO / IKK-gamma) review notes

## Research method

No deep-research provider output was available in this environment (no API keys; AGR blocked).
Literature was gathered by hand from PubMed (NCBI eutils) and the cached `publications/` entries.
Extra papers cached for this review: PMID:9657155, PMID:16547522, PMID:19185524, PMID:19033441,
PMID:18313693, PMID:16603398, PMID:19136968, PMID:21455181, PMID:16497931, PMID:16360037,
PMID:12612076, PMID:10839543, PMID:11047757, PMID:11224521, PMID:10911992, PMID:19373245,
PMID:26555174, PMID:23778976. PANTHER tree extracts (`just phylo`) were unavailable, so no IBA row
is challenged.

## Identity and architecture

- NEMO was cloned by complementation of NF-kappaB-unresponsive cells; it "is part of the high
  molecular weight IkappaB kinase complex, and is required for its formation" [source: PMID:9657155 "is part of the high molecular weight IkappaB kinase complex, and is required for its formation"].
- Independently purified as IKK-gamma, the non-catalytic third subunit of IKK: "IKK-gamma interacts
  preferentially with IKK-beta and is required for the activation of the IKK complex" [source: PMID:9751060 "IKK-gamma interacts preferentially with IKK-beta and is required for the activation of the IKK complex"].
- It has no catalytic activity: [source: PMID:23016877 "IKKγ, in contrast, has no catalytic activity, but instead is required for oligomerization and activation of the complex"].
- Coiled-coil protein (CC1, CC2, leucine zipper) with a C-terminal CCHC zinc finger. The N-terminal
  NEMO-binding region binds the IKKalpha/beta C-terminal NBD peptide; the core domain is a dimer
  [source: PMID:18462684 "We demonstrate that the NEMO core domain is a dimer that binds two IKK fragments"].
  Oligomerization (dimer/tetramer) is required for activity [source: PMID:12612076 "We show here that IKKgamma predominantly forms tetramers and interacts with IKKalpha or IKKbeta in this state."].

## Ubiquitin sensing (UBAN + zinc finger)

- NEMO binds K63-linked but not K48-linked chains; point mutants that lose binding cannot recruit
  IKK to TNFR1 or activate NF-kB [source: PMID:16547522 "we show that NEMO binds to Lys 63- but not Lys 48-linked polyubiquitin"].
- Polyubiquitinated RIPK1 recruits IKK via NEMO [source: PMID:16603398 "polyubiquitinated RIP1 recruits IKK through the binding between the polyubiquitin chains and NEMO, a regulatory subunit of the IKK complex"].
- Structural basis: the CC2-LZ (UBAN) region binds K63 and linear (M1) diubiquitin
  [source: PMID:19185524 "its CC2-LZ region interacts with Lys63 (K63)-linked polyubiquitin to recruit IKK to receptor signaling complexes"].
  UniProt states a much higher affinity for linear chains.
- The C-terminal zinc finger is a second ubiquitin-binding domain [source: PMID:19033441 "the zinc finger (ZF) motif, located in the regulatory C-terminal half of NEMO, forms a specific complex with ubiquitin"].
- In TCR signalling NEMO recognizes K63- and M1-ubiquitinated BCL10 [source: PMID:18287044 "This interaction requires the ubiquitin-binding activity of NEMO."] [source: PMID:27777308 "which is required for the association of Bcl10 with the NEMO subunit of the IKK complex"].

## NEMO as a ubiquitin substrate (LUBAC, TRAF6, parkin)

- LUBAC (HOIP/HOIL-1L/SHARPIN) binds NEMO and conjugates linear chains onto the CC2-LZ
  [source: PMID:19136968 "LUBAC activates the canonical NF-kappaB pathway by binding to NEMO"] [source: PMID:21455181 "Coexpression of SHARPIN and HOIP promotes linear ubiquitination of NEMO"].
- TRAF6 polyubiquitinates NEMO downstream of BCL10/MALT1 [source: PMID:15125833 "activate the ligase activity of TRAF6 to polyubiquitinate NEMO"]; NOD2/RIPK2 ubiquitinate K285
  [source: PMID:15620648 "We demonstrate that NOD2 activation leads to ubiquitinylation of NEMO, a key component of the NF-kB signaling complex."].
- Parkin increases linear ubiquitination of NEMO for stress protection
  [source: PMID:23453807 "increases linear ubiquitination of NF-κB essential modulator (NEMO), which is essential for canonical NF-κB signaling"].
  Parkin binding [source: PMID:17314283 "parkin interacts with and promotes degradation-independent ubiquitylation of IKKgamma/NEMO"] makes NEMO a substrate of a ligase, not a member of a ligase complex.

## DNA damage (nuclear NEMO)

- Genotoxic stress drives SUMO-1 modification and nuclear localization of free NEMO, then
  ATM-dependent ubiquitination and export [source: PMID:14651848 "genotoxic stress causes nuclear localization of IKK-unbound NEMO via site-specific SUMO-1 attachment"] [source: PMID:16497931 "regulated nuclear shuttling of NEMO links two signaling kinases, ATM and IKK, to activate NF-kappaB by genotoxic signals"]. PMID:16497931 carries a 2021 Expression of Concern.
- PIDD/RIPK1 complex promotes NEMO sumoylation [source: PMID:16360037 "a complex between PIDD, the kinase RIP1, and a component of the NF-kappaB-activating kinase complex, NEMO, is formed"].
- A nuclear pool is therefore real but stimulus-specific; the main site of action is the cytosol.

## Cell death (NF-kB-independent)

- NEMO restrains RIPK1 from engaging caspase-8 early after TNF stimulation, independent of
  transcription, requiring its ubiquitin-binding domain [source: PMID:19373245 "NEMO prevents receptor interacting protein-1 (RIP1) from engaging CASPASE-8 before NF-kappaB-mediated induction of antiapoptotic genes"].
- In liver, NEMO prevents RIPK1-kinase-driven hepatocyte apoptosis and HCC
  [source: PMID:26555174 "NEMO prevents hepatocarcinogenesis by inhibiting RIPK1 kinase activity-driven hepatocyte apoptosis through NF-κB-dependent and -independent functions"].
- The old "FIP-3" paper (PMID:9927690) reported apoptosis upon NEMO overexpression; this is an
  overexpression artifact and opposite in sign to the loss-of-function data.
- IKK supports anoikis resistance [source: PMID:23778976 "we propose that the IKK complex functions as a key mediator of detachment-induced autophagy and anoikis resistance in epithelial cells"]; the mouse
  IMP behind the ISS/IEA "anoikis" rows therefore supports negative regulation of anoikis.

## Disease

- Incontinentia pigmenti: [source: PMID:10839543 "Here we show that most cases of IP are due to mutations of this locus"]; mouse model [source: PMID:10911992 "completely blocks NF-kappa B activation by proinflammatory cytokines"].
- EDA-ID / immunodeficiency from hypomorphic (often zinc finger) mutations [source: PMID:11224521 "We describe mutations in the putative zinc-finger domain of NEMO that result in an X-linked primary immunodeficiency"] "A novel X-linked disorder of immune deficiency and hypohidrotic ectodermal dysplasia is allelic to incontinentia pigmenti" (PMID:11047757).

## Annotation problems found

- **PMID:24561039 (Hehnly & Doxsey 2014, Rab11 endosomes in mitosis)**: three UniProt rows put
  IKBKG at spindle pole, mitotic spindle and in establishment of vesicle localization. I read the PMC
  full text (PMC4030695): the paper studies Rab11 and its effector "FIP3" ("we depleted Rab11 or
  FIP3 using previously characterized siRNAs"; "HeLa-GFP-FIP3 (kind gift from Dr. Rytis Prekeris"),
  i.e. Rab11 family-interacting protein 3 (RAB11FIP3, UniProtKB:O75154). NEMO/IKK is never
  mentioned. "FIP-3" is a legacy alias of NEMO (14.7K-interacting protein 3, PMID:9927690). QuickGO
  shows RAB11FIP3 has no annotation from this paper while IKBKG has three. Legacy-alias mis-mapping;
  rows removed with a WRONG_GENE_PRODUCT source defect.
- PMID:27777308 "defense response to bacterium" IDA: the abstract (TCR/BCL10 linear ubiquitination)
  has no bacterial component; full text could not be retrieved (PMC returned the abstract only). Left
  UNDECIDED with a CHECK query.
- 181 bare protein-binding rows: removed under the protein-binding policy; informative content
  (IKK complex membership, polyubiquitin binding, adaptor activity) is captured on other rows.
