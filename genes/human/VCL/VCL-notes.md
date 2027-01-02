# VCL (vinculin, human, UniProt P18206) -- review notes

Automated deep research was unavailable for this gene (no deep-research provider
keys in this environment). These notes were written manually from the UniProt
entry (VINC_HUMAN), the cached publications cited by GOA (see
`full_text_available:` in each `publications/PMID_*.md`), and three cached
papers on premetazoan vinculin (PMID:29880641, PMID:32857975, PMID:20479219).

## Identity and structure

- 1134-aa metavinculin (isoform 2, displayed) / 1066-aa vinculin (isoform 1);
  member of the vinculin/alpha-catenin family (PANTHER PTHR46180; InterPro
  IPR006077, IPR017997). Single gene on 10q
  [source: PMID:2116004 "the human vinculin gene was mapped to chromosome 10q11.2-qter"].
  Metavinculin (68-residue tail insert) is muscle-specific (UniProt).
- Head (Vh, D1-D4) + proline-rich hinge + tail (Vt). Head-tail interaction
  autoinhibits; the tail carries the F-actin binding site
  [source: PMID:7816144 "an intramolecular association between the 95K head and 30K tail domains of vinculin masks an F-actin binding site present in the carboxy-terminal tail domain"];
  [source: PMID:7816144 "Vinculin itself neither cosediments with nor crosslinks F-actin."].

## Molecular activities

- **Actin filament binding** (tail; cryptic in the closed molecule)
  [source: PMID:7816144 "Cosedimentation and crosslinking assays, and direct visualization by transmission electron microscopy, reveal an interaction between F-actin and a bacterially expressed fusion protein containing amino acids 811-1066 of vinculin"].
  GOA has only generic `actin binding` (IDA, PMID:16803572, abstract-only) and a
  NOT `actin binding` (IDA, PMID:7816144). The NOT row reflects the
  autoinhibited full-length protein in vitro; the same paper establishes a
  cryptic F-actin site, so the NOT row misrepresents the gene product. Proposed
  NEW `actin filament binding` (GO:0051015).
- **Talin binding** (D1 head; activates vinculin)
  [source: PMID:15070891 "all of talin VBSs activate vinculin by provoking helical bundle conversion of the Vh domain, which displaces the vinculin tail (Vt) domain"];
  review [source: PMID:10320934 "Talin has two or more actin-binding sites, and three binding sites for the cytoskeletal protein vinculin."].
- **alpha-actinin binding** (D1)
  [source: PMID:15988023 "alpha-Actinin interacts with vinculin through the binding of an alpha-helix (alphaVBS) present within the R4 spectrin repeat of its central rod domain to vinculin's N-terminal seven-helical bundle domain (Vh1)"].
- **alpha-catenin binding**
  [source: PMID:9700171 "The 326-509 internal domain was found to bind vinculin."].
- **beta-catenin binding** (requires vinculin A50; binds beta-catenin N-terminus)
  [source: PMID:20086044 "the reduced surface E-cadherin expression could be rescued by introduction of vinculin, but not of a vinculin A50I substitution mutant that is defective for β-catenin binding"].
- **Arp2/3 complex binding** (hinge)
  [source: PMID:12473693 "Binding of the Arp2/3 complex to vinculin is direct and does not depend on the ability of vinculin to associate with actin."].
- **SH3 domain binding** (proline-rich hinge binds SoHo-family adaptors)
  [source: PMID:9885244 "The interaction between vinexin and vinculin was mediated by two SH3 domains of vinexin and the proline-rich region of vinculin."];
  CAP/SORBS1 [source: PMID:17082770 "The interactions, which occur at cell–ECM adhesions, require the first two SH3 domains of CAP and the proline-rich motifs of paxillin and vinculin."].
- Pathogen mimicry of talin: Shigella IpaA and Rickettsia Sca4 bind and activate
  vinculin [source: PMID:17932491 "Talin, alpha-actinin, and the invasin IpaA of Shigella flexneri sever vinculin's head-tail interaction by inserting an alpha-helix into vinculin's N-terminal four-helical bundle"];
  [source: PMID:21841197 "sca4 binds to and activates vinculin through two vinculin binding sites"].
  Real, but host-pathogen; generic `protein binding` rows removed.
- No GO term exists for paxillin binding (QuickGO search 2026-10-01), so the
  paxillin IPI row (PMID:9054445) cannot be converted.
- Cadherin binding: vinculin reaches cadherins through alpha- and beta-catenin,
  not by binding the cadherin tail itself
  [source: PMID:20086044 "Vinculin, a well-known component of cell-matrix adhesions, is also present at the cytoplasmic domains of cadherins"].
  `cadherin binding` (HDA from the E-cadherin proximity interactome, ISS) is an
  over-annotation.

## Processes and locations

- Cell-matrix adhesions: focal adhesions, costameres, podosomes; strengthens
  integrin-talin-actin linkage
  [source: PMID:21423176 "We find that myosinII promotes enrichment of proteins that strengthen the integrin-actin linkage (migfilin, filamins, vinculin)."].
  Not required to assemble focal adhesions
  [source: PMID:10320934 "whereas vinculin (-/-) ES cells are able to do so"]; regulates
  adhesion dynamics and migration
  [source: PMID:15494027 "whereas vinculin appears to be important in regulating adhesion dynamics and cell migration"].
- Cell-cell junctions: required for E-cadherin surface stability in MCF10A cells
  via beta-catenin [source: PMID:20086044 "Thus, vinculin regulates cell-surface E-cadherin expression by binding to β-catenin."];
  alpha-catenin-vinculin interaction organizes the apical junctional complex
  [source: PMID:9700171 "These results indicate that the alphaE-catenin-vinculin interaction plays a role in the assembly of the apical junctional complex in epithelia."].
  Note PMID:9700171 genetics was in mouse F9 vinculin-null cells; binding data used
  chick gizzard lysate.
- Endothelium: force-dependent partitioning between FA (talin) and AJ
  (VE-cadherin) [source: PMID:26923917 "Thrombin stimulated the vinculin association with FA protein talin and suppressed the interaction with AJ protein, VE-cadherin."];
  [source: PMID:25753039 "ZO-1 down-regulation triggered redistribution of vinculin from cell–cell junctions to focal adhesions"].
- Lamellipodial protrusion via Arp2/3 recruitment
  [source: PMID:12473693 "Compared with WT vinculin, expression of this mutant in vinculin-null cells results in diminished lamellipodial protrusion and spreading on fibronectin."].
- Platelet aggregation HMP (PMID:23382103) is correlative (lower vinculin in MDS
  platelets among many proteins) -> over-annotation.
- Maintenance of blood-brain barrier NAS (PMID:30280653): the cached full text of
  this review does not mention vinculin at all -> over-annotation.
- Reactome granule-lumen / extracellular-region TAS rows derive from
  degranulation/platelet-release proteomics; vinculin is a cytoplasmic protein
  without a signal peptide -> over-annotation.

## GO-CAM

`gocams/index.tsv` has no row for VCL (human P18206) or mouse/rat Vcl
(checked 2026-10-01). No GO-CAM role to reconcile.

## IBA rows

All IBA rows come from PANTHER node PTN005285701 (vinculin/alpha-catenin
family node with Dictyostelium donors). Locations (cytoplasm, cytoskeleton,
plasma membrane, focal adhesion, adherens junction, cell-cell contact zone) and
cell adhesion are well grounded, and P18206 itself appears among the donors for
several -- expected, not circular. The beta-catenin binding IBA has P12003
(chicken vinculin) and a Dictyostelium member as donors; Dictyostelium
alpha-catenin-like proteins bind the beta-catenin homolog Aardvark, so the node
may be capturing an alpha-catenin-type activity. Human vinculin has its own
experimental support (Peng 2010), so the IBA is accepted for VCL, but the node
placement is worth checking because sponge vinculin did not bind a
beta-catenin peptide (below).

## Premetazoan / evolutionary context

- Vinculin/alpha-catenin family proteins predate animals
  [source: PMID:29880641 "VIN proteins link actin filaments to membrane proteins at the plasma membrane and are found in all animals and their close outgroups (choanoflagellates, chytridomycetes, apusozoa, amoebozoa)"].
- Integrin adhesome scaffolds are ancient
  [source: PMID:20479219 "Many of the scaffolding proteins (talin, vinculin, paxillin) most likely evolved in the common ancestor of amoebozoans and opisthokonts, where they had ancestrally different functions (as in present day amoebozoans)."].
- Capsaspora (unicellular filasterean): vinculin localizes with integrin beta2 in
  adhesive filopodia (abstract-only; antibody specificity not inspectable)
  [source: PMID:32857975 "We show that integrin β2 and its associated protein vinculin localize as distinct patches in the filopodia."].
- Sponge Oscarella pearsei vinculin (repo review genes/OSCPE/VIN1/): binds talin,
  talin peptide releases F-actin binding
  [source: PMID:29880641 "Thus, binding of talin to Op vinculin D1 releases autoinhibition for F-actin binding, similar to the behavior of vertebrate vinculin."];
  did not bind a beta-catenin peptide
  [source: PMID:29880641 "Moreover, Op vinculin bound talin but not β-catenin"];
  localizes to cell-cell contacts and filopodia in tissue.
- Caveat on the beta-catenin negative: the sponge beta-catenin peptide
  corresponded to the alpha-catenin-binding region of beta-catenin, whereas human
  vinculin binds the beta-catenin N-terminus (PMID:20086044, M8P mutant). So the
  sponge result does not directly test the vinculin-beta-catenin interface
  characterised in mammals.

**Synthesis (ancestral vs animal-specific):**
- Ancestral (premetazoan): talin-activated, autoinhibited actin filament binding
  and the talin/integrin cell-substrate linkage (sponge biochemistry; Capsaspora
  filopodial co-localization with integrin; adhesome gene content).
- Animal-specific (plausible, not demonstrated): coupling to cadherin-catenin
  junctions via alpha-catenin and beta-catenin, apical junction assembly, and
  tissue-level roles (endothelial barrier, intercalated disc, costamere with
  metavinculin). Sponge vinculin sits at cell-cell contacts, so recruitment to
  cell-cell junctions dates at least to the sponge-bilaterian ancestor; the
  beta-catenin interface is untested outside bilaterians in a matched assay.

## Decisions summary

See VCL-ai-review.yaml. Key: protein binding rows converted to talin binding,
alpha-actinin binding, Arp2/3 complex binding, SH3 domain binding where the
paper supports it; others removed. NOT actin binding removed; NEW actin filament
binding. Cadherin binding marked over-annotated (indirect via catenins).

## Vinculin recruitment and actin reinforcement

Del Rio et al. measured binding of the vinculin head to a talin rod fragment
under load. Ciobanasu et al. tested the contribution of the actin-binding tail
by comparing full-length human vinculin with the head fragment on talin-coated
islands. In Figure 5, cables dispersed after head recruitment, whereas actin
filaments continued to accumulate after full-length vinculin bound. This gives
separate readouts for recognition of stretched talin and reinforcement of the
actin attachment. [Vinculin-head binding, PMID:19179532](https://pubmed.ncbi.nlm.nih.gov/19179532/) · [Full-length comparison, PMID:24452080](https://pubmed.ncbi.nlm.nih.gov/24452080/) · [Talin–vinculin module](../../../modules/talin_vinculin_actin_reinforcement.yaml)

## Force direction after vinculin binds actin

Reconstitution with human vinculin places filament attachment downstream of talin recruitment. The full-length construct sustained actin recruitment on the talin-coated surface. [source: PMID:24452080 "pGEX-6P2-mCherry-α-actinin-1, pGEX-6P2-α-actinin-1, pGEX-6P1-EGFP-vinculin-1-851 (Vh) and pGEX-6P1-EGFP-full-length-vinculin were constructed by PCR amplification of the human cDNAs and subcloning of the resulting cDNAs in the EcoRI and NotI sites of pGEX-6P2-mCherry, EcoRI and NotI sites of pGEX-6P2 (GE Healthcare), and SalI and NotI sites of pGEX-6P1-EGFP (for vinculin 1–851 and full-length)."] (Methods and Figure 5) [source: PMID:24452080 "In contrast, the binding of vinculin was followed by the continuous recruitment of actin filaments (Fig. 5a,c,d, Supplementary Movie 6)."]

Huang et al. measured the lifetime of the vinculin–actin attachment in an optical trap. At the optimum for pulling toward the pointed end, the mean lifetime was tenfold longer than for pulling toward the barbed end. These numbers apply to the purified system. The abstract does not identify the construct species. [source: PMID:28818948 "Using a single-molecule optical trap assay, we found that vinculin forms a force-dependent catch bond with F-actin through its tail domain, but with lifetimes that depend strongly on the direction of the applied force."] (abstract) [source: PMID:28818948 "Force toward the pointed (-) end of the actin filament resulted in a bond that was maximally stable at 8 piconewtons, with a mean lifetime (12 seconds) 10 times as long as the mean lifetime when force was applied toward the barbed (+) end."]

Chirasani et al. tested a chicken tail fragment and found that the double mutant retained actin binding in the biochemical assay. [source: PMID:38097542 "For stability and interaction studies, Vt (comprising the chicken sequence 879-1066) was cloned into a pQlinkH vector (Addgene, Cambridge, MA)."] (Methods and Figure 4) [source: PMID:38097542 "All DAFS Vt variants, E1015A, E1021A, and E1015A-E1021A were constructed using a Q5 site-directed mutagenesis kit (New England Biolabs, Ipswich, MA)."] [source: PMID:38097542 "Overall, our biochemical data showed that the single and double DAFS Vt variants did not perturb interactions with F-actin."]

The same study measured load at focal adhesions with a tension sensor in vinculin-null mouse embryonic fibroblasts. The wild-type sensor carried about 2.5 pN, compared with 1.3 pN for the double-mutant sensor. This assay measured force across the sensor. The inference about the lifetime of the mutant bond comes from the model. [source: PMID:38097542 "Constructs encoding single and double DAFS Vcn variants tagged with the FP mVenus (VcnVenus) were created and transiently expressed in Vcn−/− mouse embryonic fibroblasts (MEFs)."] (Results and Figure 6) [source: PMID:38097542 "To determine whether DAFS variants affect the loads experienced by Vcn, Vcn tension sensors (VcnTSs) harboring none, one or both DAFS variants were created and transiently expressed in Vcn−/− MEFs."] [source: PMID:38097542 "VcnTS supports significant tension (~2.5 pN), indicated by the reduced FRET efficiency (~20%), as expected."] [source: PMID:38097542 "Remarkably, with the successive inclusion of DAFS variants, FRET efficiency increases, indicating that Vcn load was reduced at FAs, with a minimal load of 1.3 pN for VcnTS E1015A-E1021A (Fig. 6c–o)."]

GO:0051015 already captures the filament-binding activity. The force measurements refine its mechanism. In an exact-term QuickGO comparison, human ACTN1 carries GO:0051015 by IDA and human TLN1 carries it by IEA. The talin–vinculin module already describes recruitment of vinculin to stretched talin and reinforcement of actin anchoring.

## Does platelet vinculin bind β-dystroglycan directly?

UniProt curated reciprocal binding annotations for human VCL and DAG1 from the
same paper. Those records identify the intended pair. The abstract of Cerecedo
et al. describes immunoprecipitation, energy transfer and microscopy in adherent
human platelets, but does not say which assay tested that pair. The public
full-text fetch did not recover the figures [PMID:18341635].

Thompson et al. identified vinexin as a dystroglycan partner in an SH3-domain
screen and reported that it can link dystroglycan to vinculin in myoblasts
[PMID:20016072]. The vinculin–vinexin interaction itself was mapped to the
proline-rich region of vinculin and two SH3 domains of vinexin [PMID:9885244].
A shared complex could therefore explain a platelet pull-down if the two
proteins were recovered together. Whether the platelet data independently
support direct contact remains open. The GO:0002162 row requests the original
panel, the protein pair tested and the relevant controls.
