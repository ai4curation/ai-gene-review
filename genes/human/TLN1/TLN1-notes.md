# TLN1 (talin-1, human, Q9Y490) review notes

Automated deep research was unavailable for this review (no provider keys), so no
`-deep-research-*.md` file exists. These notes are based on the UniProt record, the GOA
rows and the cached publications in `publications/` (most TLN1 primary papers are
abstract-only; full text was available for PMID:26923917, 21423176, 23382103, 25468996,
19608030, 35044719, 39009827, 20479219 and 29880641).

## Core biology

- Talin links integrins to actin: "Talin is a major link between integrin and the actin
  cytoskeleton and was shown to play an important role in focal adhesion assembly."
  [PMID:11279249]
- PI(4,5)P2 activates talin: "the interaction between integrin and talin was greatly
  enhanced by PI4,5P(2)-induced talin activation" [PMID:11279249]
- FERM head binds integrin tails: "Talin mediates integrin signaling by binding to integrin
  cytoplasmic tails through its FERM domain" [PMID:16546176]; "Talin‐1 (TLN1) is a
  cytoplasmic adapter protein necessary for integrin‐mediated cell adhesion" [PMID:35044719]
- Required for matrix junction assembly: "talin is essential for the assembly of such
  junctions" (integrin-mediated junctions with the extracellular matrix) [PMID:15494027]
- Vinculin activation: "all of talin VBSs activate vinculin by provoking helical bundle
  conversion of the Vh domain, which displaces the vinculin tail (Vt) domain" [PMID:15070891]
- Platelets: "lack of Talin-1 or Kindlin-3 in platelets has been shown to abrogate integrin
  α IIb β 3 activation with loss of platelet spreading and aggregation in vivo" [PMID:23382103]

## Adhesion rows (judged on human evidence)

- `cell-cell junction assembly` (ARBA IEA, and TAS PMID:15494027): the cited review is about
  junctions with the extracellular matrix, so MODIFY to `GO:0048041 focal adhesion assembly`.
- `adherens junction` (IMP, PMID:26923917): full text read. Talin is used as an FA marker and
  the peripheral colocalization is interpreted as "an increased vinculin presence at AJ"
  [PMID:26923917]. Marked over-annotated for talin.
- `cell-cell adhesion` (IBA, PTN000463398): unlike the sponge case (where the review changed
  a TreeGrafter cell-cell adhesion to cell-matrix adhesion), human talin does take part in
  integrin-mediated cell-cell adhesion: platelet aggregation (GO places GO:0070527 under
  GO:0098609) depends on talin-activated alphaIIb beta3. Kept as non-core.
- Added NEW `GO:0007160 cell-matrix adhesion`. Comparator check (QuickGO, human, exact):
  intracellular integrin partners ITGB1BP1, LIMS1, PPFIA2 carry it; talin does the work
  (binds and activates integrins, links them to actin).

## Protein binding rows

Integrin (ITGB1, ITGB3) and vinculin partners were MODIFIED to `integrin binding` /
`vinculin binding`. Others (EGFR, ERBB2, synemin, ANKRD1, THSD1, ARHGAP31 x2, PIP5K1C, RET x2)
REMOVED as uninformative; removal does not mean the interactions are false.

## Premetazoan context

- Talin is older than animals: "all scaffolding proteins involved in the integrin adhesion
  apparatus (that is, α-actinin, vinculin, paxillin, and talin) are common among unikonts"
  [PMID:20479219]; "Many of the scaffolding proteins (talin, vinculin, paxillin) most likely
  evolved in the common ancestor of amoebozoans and opisthokonts, where they had ancestrally
  different functions" [PMID:20479219].
- Dictyostelium talin already binds an NPxY motif: "it has been shown that the talin homolog
  of the amoebozoan D. discoideum interacts with an NPXY motif (the same motif found in
  integrin β) of the cytoplasmic tail of an adhesion molecule called SibA" [PMID:20479219].
- Capsaspora integrin beta subunits keep the talin-binding motif: "Both motifs are well
  conserved in C. owczarzaki integrin β1–β3" [PMID:20479219].
- Capsaspora adheres via integrins: "We show that integrin β2 and its associated protein
  vinculin localize as distinct patches in the filopodia." [PMID:32857975, abstract only;
  talin not mentioned in the abstract].
- Sponge (Oscarella pearsei): "Full-length Op vinculin and Op vinculin D1 bound Op talin
  peptide"; "In the presence of Op talin peptide, full-length Op vinculin bound to F-actin
  filaments" [PMID:29880641]. See genes/OSCPE/TLN and genes/OSCPE/VIN1.

Summary: ancestral (pre-animal, likely amorphean) = actin-binding cytoskeletal adaptor with an
NPxY-binding FERM head; integrin coupling was likely available in unicellular holozoans
(Capsaspora integrins with NPxY, integrin-mediated substrate adhesion) though talin itself
has not been tested there; talin-vinculin activation is present at the base of animals
(sponge). Animal-specific applications: focal adhesions in tissues, platelet aggregation,
leukocyte adhesion, muscle costameres/myotendinous junctions (N-RAP, synemin partners).

## GO-CAM

`gocams/index.tsv` has no entry for TLN1 / Q9Y490.

## Label note

GO:0008093 is "cytoskeletal adaptor activity" in current QuickGO; the local term cache still
has the older label "cytoskeletal anchor activity", which gives one validation warning.

## Tension exposes vinculin-binding sites in the rod

Del Rio et al. stretched an isolated talin rod fragment and counted bound
vinculin heads by fluorescence. They observed up to one bound head without load
and up to three at 12 pN. Margadant et al. followed the separation of
two fluorophores at opposite ends of talin-1 in CV1-cell adhesions. Myosin
inhibition reduced end-to-end extension. The cellular assay establishes
contractility-dependent stretch. The rod-fragment assay shows that stretching
can expose further binding sites. [Rod measurements, PMID:19179532](https://pubmed.ncbi.nlm.nih.gov/19179532/) · [Live-cell imaging, PMID:22205879](https://pubmed.ncbi.nlm.nih.gov/22205879/)

Ciobanasu et al. reconstituted the next step with human talin and vinculin.
Actomyosin recruited vinculin to a talin-coated surface, and full-length
vinculin promoted continued actin-filament recruitment. [Reconstitution, PMID:24452080](https://pubmed.ncbi.nlm.nih.gov/24452080/) · [Talin–vinculin module](../../../modules/talin_vinculin_actin_reinforcement.yaml)

## How the actin-binding sites carry load

Owen et al. applied load to purified human talin-1 ABS3 bound to an actin filament. With filament polarity determined independently, attachments lasting longer than 0.48 seconds occurred only for pointed-end-directed force in that assay. The difference in lifetimes between directions exceeded 100-fold above 10 pN. [source: PMID:35245171 "We used a previously described single-molecule assay (21, 22) to characterize the binding of human ABS3 (human talin-1 residues 2,293 to 2,541 expressed as a HaloTag fusion protein) to F-actin (Fig. 1B)."] (Results, Figures 1 and 2) [source: PMID:35245171 "ABS3 binding events longer than 0.48 s only occurred when force was applied toward the F-actin pointed (−) end (Fig. 2C)."] [source: PMID:35245171 "The difference in binding lifetimes was most striking for forces above 10 pN for which the difference in lifetimes was >100-fold (Fig. 2D)."]

Kumar et al. placed the sensor between the head and rod of mouse talin-1 and expressed it in talin1-null fibroblasts. The sensors concentrated at focal adhesions, with a detectable cytosolic pool. [source: PMID:27161398 "In the pBluescript II(-)(ΔSalI, ΔNotI) vector, the TS module was ligated into mouse talin1 fragment (1–3,217 bp) immediately after amino acid 447, where a SalI–NotI linker had been introduced."] (Methods and Figure 1) [source: PMID:27161398 "Both talin-CS and talin-TS constructs were transfected into talin1−/− fibroblasts."] [source: PMID:27161398 "The sensors localized efficiently at FAs marked by paxillin, with some present in the cytosol (Fig. 1 D)."]

Weakening ABS3 left mean tension across talin at focal adhesions close to that in the wild-type sensor. The substitutions only partially reduced binding. [source: PMID:27161398 "Hence, three point mutations (K2443D, V2444D, and K2445D) that reduce actin binding at ABS3 by ∼75% (Gingras et al., 2008) were introduced into talin-TS."] (Results, Figure 5) [source: PMID:27161398 "This mutated construct showed normal localization to FAs (Fig. S5 H) and a similar FRET index compared with wild-type talin-TS (Fig. 5, D and E)."] Weakening ABS2 reduced both binding in vitro and force across talin in focal adhesions. [source: PMID:27161398 "Talin (K922E, Q923E, Q930E, K1500E, R1510E, and K1522E) showed an ∼60% decrease in F-actin binding compared with wild type (Fig. S5 M)."] (Results, Figure 5) [source: PMID:27161398 "When these mutations were introduced into talin-TS, this construct localized to FAs (Fig. S5 N); however, force on talin in FAs was substantially reduced (Fig. 5, D and E)."] These measurements identify ABS2 as a major load-bearing site in the tested fibroblasts.

In the same cells, the ABS3 mutant showed a much smaller difference in talin tension between peripheral and central adhesions. The ABS2 mutant retained the spatial difference. [source: PMID:27161398 "We find that talin in focal adhesions is under tension, which is higher in peripheral than central adhesions."] (abstract and Results, Figure 6B–C) [source: PMID:27161398 "Talin-TS with mutated ABS3 showed a marked reduction in the difference in tension between central and peripheral FAs (Fig. 6 B)."] [source: PMID:27161398 "In contrast, mutation of ABS2, despite the overall reduction in tension, preserved the difference between central and peripheral (Fig. 6 C)."] Only the ABS2 mutation abolished the talin tension response to substrate stiffness. [source: PMID:27161398 "Mutation of ABS2 abolished stiffness sensing without significantly changing the cell spreading area, whereas mutation of ABS3 had no effect (Fig. 6, E and F; and Fig. S5 U)."] (Results, Figure 6E–F) Whether the directional bond seen with purified ABS3 explains this spatial pattern in cells remains open.

The human cytoplasm IBA uses is_active_in. The HPA cytosol IDA uses located_in. The latter establishes localization and leaves the activity of soluble talin unresolved. The current QuickGO label for GO:0008093 remains “cytoskeletal adaptor activity” (checked 2026-12-30).
