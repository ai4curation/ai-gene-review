# ATP4B (`UniProtKB:P51164`) Curation Notes

## Summary & Phylogenetic Context (`PANTHER:PTHR11523:SF11`)

- **Gene / Product**: Human `ATP4B` (`HGNC:820`, `UniProtKB:P51164`, 291 aa, sequence version 1), encoding the single-pass type II transmembrane regulatory/chaperone **beta subunit of the gastric H+/K+-exchanging ATPase** (`GO:0005889`).
- **PANTHER 19.0 Placement**: Leaf `PTN002479683` inside `PANTHER:PTHR11523:SF11` (*POTASSIUM-TRANSPORTING ATPASE SUBUNIT BETA*, clade root `PTN002609202` at Euteleostomi, 18 leaves). `SF11` arose from vertebrate P2C beta-subunit duplication (`PTN001692362`) alongside catalytic `ATP4A` to drive gastric luminal acidification (`pH ~ 1`, a $10^6$-fold proton gradient) in jawed-vertebrate parietal cells ([source: PMID:29618813 "The gastric proton pump-the H+, K+-ATPase-is a P-type ATPase responsible for acidifying the gastric juice down to pH 1."]; [source: PMID:24307675 "We establish that the stomach loss correlates with the persistent and complete absence of the gastric function gene kit--H(+)/K(+)-ATPase (Atp4A and Atp4B) and pepsinogens (Pga, Pgc, Cym)--in the analysed species."]).
- **Conserved Structural Features (Native `P51164` 1-based coordinates)**:
  - Cytoplasmic N-terminal tail (aa 1–36) containing `Tyr20` (`17-FQRYCWN-23`) clathrin-retrieval/endocytosis motif that recycles pumps from the apical canaliculus back to tubulovesicles upon cessation of acid stimulation, and contacts the phosphorylation (P) domain of `ATP4A` as a luminal-open `E2P` conformational ratchet (`ATP4B-uniprot.txt`).
  - Single transmembrane alpha helix (aa 37–57) bearing the conserved alpha-TM7-packing tyrosine dyad `Tyr44`/`Tyr48` (`42-LYYVAFYV-49`, corresponding to `Tyr39`/`Tyr43` on `ATP1B1` `P05026`).
  - Heavily N-glycosylated luminal/extracellular ectodomain (aa 58–291; 7 `FT CARBOHYD` sites at `Asn99`, `Asn103`, `Asn130`, `Asn146`, `Asn161`, `Asn193`, `Asn222` shielding the pump against luminal `pH 1` HCl and pepsin) stabilized by all **three canonical family disulfide bridges**: `SS1` `Cys131–Cys152`, `SS2` `Cys162–Cys178`, and `SS3` `Cys201–Cys263`, plus the alpha-L7/8-packing `229-YFPYYGK-235` motif (`PTHR11523-bioinformatics/RESULTS.md`).

## Key Literature & Functional Synthesis

1. **Cloning & Molecular Identity (`PMID:1656976`)**: Isolated full-length human gastric mucosal `ATP4B` cDNA encoding the 291-aa polypeptide (`MW = 33,367 Da`). Note that legacy `PINC` `TAS` curation attached `enables GO:0008900` (`P-type potassium:proton transporter activity`) to `ATP4B` from `PMID:1656976`; because `ATP4B` is non-catalytic and lacks transmembrane ion-pumping or ATPase domains (`PMID:32250454`), this row is `MODIFY`ed to `GO:0001671` (`ATPase activator activity`).
2. **Essentiality for Gastric Acid Secretion & Canalicular Morphogenesis (`PMID:10464136`, `PMID:24307675`)**: Targeted disruption of mouse `Atp4b` causes complete achlorhydria, absence of parietal-cell tubulovesicular membranes, and dilated microvilli-poor canaliculi, with histopathology restricted to the stomach ([source: PMID:10464136 "The stomachs of H(+),K(+)-ATPase beta subunit-deficient mice were achlorhydric."]). Across gnathostomes, secondary stomach loss (monotremes, lungfish, chimaeras, agastric teleosts) strictly co-occurs with loss/pseudogenization of `Atp4a` and `Atp4b`, and `ATP4B` is the sole in vivo partner of gastric `ATP4A` (`PMID:24307675`).
3. **Human Extra-Gastric Epithelial Expression (`PMID:25993003`, `PMID:32250454`)**: Endogenous `ATP4A` and `ATP4B` co-localize on luminal/apical membranes of human pancreatic ducts and Capan-1 monolayers, where PPIs inhibit intracellular pH recovery (`PMID:25993003`). Ectopic co-expression of human `ATP4A` + `ATP4B` in FaDu cells reconstitutes active proton pumping, whereas `ATP4B` alone is inactive (`PMID:32250454`).
4. **Crystal Structure & Drug Inhibition (`PMID:29618813`)**: Crystal structures at 2.8 Å in complex with vonoprazan and SCH28080 show drug binding inside the luminal conduit of catalytic `ATP4A` leading to `Glu820`; `GO:1901363` (`heterocyclic compound binding`, `IEA`) on `ATP4B` conflates exogenous drug inhibition of `ATP4A` with a physiological binding activity of `ATP4B` and is `REMOVE`d.

## Audit of `ATP4B-deep-research-affinage.md`

- **Relevance**: `MEDIUM`; **Correctness**: `MISCITED` (unusable GO Slim grounding + non-human teleost gill contamination).
- **Defects recorded in `reference_review.source_defects`**:
  1. `WRONG_STATEMENT` on `molecular_activity`: `- **molecular_activity:** GO:0005215 transporter activity, GO:0140657 ATP-dependent activity` — conflates catalytic `ATP4A` activities onto the non-catalytic `ATP4B` chaperone/regulatory beta subunit (`GO:0001671`).
  2. `WRONG_STATEMENT` on `current_model`: attributes Nile tilapia (*Oreochromis niloticus*) **gill** and renal ionocyte expression (`PMID:32611790`) to the human `ATP4B` narrative (`"expressed at luminal/apical membranes of pancreatic duct cells and of gill and renal collecting-duct ionocytes"`).
  3. `WRONG_STATEMENT` on `pathway`: `- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-168256 Immune System` — `R-HSA-168256` (`Immune System`) extrapolates passive autoantigenicity in mouse autoimmune gastritis (`PMID:17603058`) into an intrinsic immune pathway role.

## Propagation Cleanup Summary

- **PAINT (`PTN000897489`, `GO_REF:0000033`) & InterPro2GO (`IPR000402`, `GO_REF:0000002`)**:
  - `ACCEPT`: `GO:0001671` (`ATPase activator activity`), `GO:1990573` (`potassium ion import across plasma membrane`).
  - `TOO_GENERAL`: `GO:0006813` (`potassium ion transport`, `IEA`), subsumed by `GO:1990573`.
  - `REMOVE`: `GO:0005890` (`sodium:potassium-exchanging ATPase complex`, `IBA` + `IEA`), `GO:0006814` (`sodium ion transport`, `IEA`), `GO:0006883` (`intracellular sodium ion homeostasis`, `IBA`), `GO:0036376` (`sodium ion export across plasma membrane`, `IBA`), and `GO:0030007` (`intracellular potassium ion homeostasis`, `IBA`).
  - `NEW`: `part_of GO:0005889` (`potassium:proton exchanging ATPase complex`, `ISS`, `PMID:29618813`, `UniProtKB:P19156`) and `involved_in GO:0001696` (`gastric acid secretion`, `ISS`, `PMID:10464136`).
