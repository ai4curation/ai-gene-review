# Curation Notes for *Saccharomyces cerevisiae* `ATP20` (`UniProtKB:Q12233`)

## 1. Gene & Sequence Identity
- **Organism**: *Saccharomyces cerevisiae* S288C (`NCBITaxon:559292`)
- **Gene symbol**: `ATP20` (`SGD:S000006224`, `YPR020W`, `YP9531.14`; Chromosome XVI)
- **UniProtKB**: `Q12233` (`ATPN_YEAST`, reviewed Swiss-Prot, `PE 1`, sequence version 1, 115 aa)
- **PANTHER 19.0**: `PANTHER:PTHR12386:SF12` (*ATP SYNTHASE SUBUNIT G 2, MITOCHONDRIAL-RELATED*), leaf `PTN000273176`
- **Conserved Fo Subunit g Motifs (`RESULTS.md`)**:
  - Matrix amphipathic wedge helices `gH1` and `gH2` (`Pro48` at `gh2_p43`), N-terminally acetylated on `Met1` and reversibly phosphorylated on `Ser3` and `Ser62` ([PMID:17761666]), where phosphomimetic `Ser62Glu` inhibits Complex V dimerization while `Ser62Ala` permits normal dimerization.
  - Single tilted transmembrane helix `gH3` (`KD18 = 1.011` across `88-105`) with `Asn83` (`gh3_e72`), polar `Gln93` (`gh3_e82`, conservative Saccharomycetaceae equivalent of metazoan/plant `Glu82`), aromatic belt `Phe97`-`Tyr98`, and the canonical transmembrane `GxxxG` dimerization motif `GEIIG` (`Gly101-Glu102-Ile103-Ile104-Gly105`).
  - Intermembrane-space C-terminal hook conserving `Arg106-Arg107` and `Gly111-Tyr112`.

## 2. Foundational Experimental & Cryo-EM Literature
- **[PMID:9857174]** (Arnold et al. 1998): Discovered dimeric yeast mitochondrial F1Fo-ATP synthase on blue-native PAGE and identified three dimer-specific Fo subunits — subunit e/Tim11 (`Atp21p`), subunit g (`Atp20p`), and subunit k (`Atp19p`) — demonstrating that subunits e and g are non-essential for monomeric ATPase catalysis yet indispensable for Complex V dimerization.
- **[PMID:10336613]** (Boyle et al. 1999): Cloned `ATP20` (`YPR020W`) on Chromosome XVI, confirmed association of hexahistidine-tagged subunit g with yeast F1Fo-ATP synthase, and showed ~30% reduced respiratory and ATP synthesis rates in `atp20Δ` cells.
- **[PMID:11823415]** (Paumard et al. 2002): Landmark ultrastructural EM study proving that `atp20Δ` and `tim11Δ` (`atp21Δ`) mutants lose Complex V dimers/oligomers and replace tubular cristae with giant concentric onion-like inner-membrane structures.
- **[PMID:15970598]** (Bustos & Velours 2005): Site-directed mutagenesis of the conserved `GxxxG` (`Gly101-Glu102-Ile103-Ile104-Gly105`) motif in yeast subunit g (`Atp20p`), proving that altering the `GxxxG` motif causes loss of subunit g, loss of Complex V supramolecular dimers/oligomers, and anomalous onion-like mitochondrial morphology, while `Cys109`-`Cys28` disulfide cross-linking demonstrates direct membrane proximity of subunits g and e.
- **[PMID:16551625]** (Bornhövd et al. 2006): Demonstrated that destabilizing Complex V dimeric/oligomeric supracomplexes via subunit e or g mutations decreases mitochondrial membrane potential (`Δψ`).
- **[PMID:17761666]** (Reinders et al. 2007): Mitochondrial phosphoproteomics and `Ser62Ala`/`Ser62Glu` genetics demonstrating that reversible phosphorylation of `Ser62` on `Atp20p` regulates F1Fo-ATP synthase dimer assembly.
- **[PMID:19528297]** (Rabl et al. 2009): Established genetic and ultrastructural antagonism between crista-junction MICOS subunit `Fcj1` (`Mic60`) and crista-tip positive-curvature subunits `Su e`/`Su g` (`Atp21p`/`Atp20p`) during cristae and crista-junction formation.
- **[PMID:20219971]** (Wagner et al. 2010): Mapped stepwise assembly of dimeric yeast F1Fo-ATP synthase from monomeric Complex V via sequential incorporation of `Su e`/`Su g` (`Atp21`/`Atp20`) followed by stabilizing subunits `Su k` (`Atp19`) and `Su i` (`Atp18`).
- **[PMID:20691145]** (Förster et al. 2010): Reconstituted purified monomeric yeast `MFoF1` (containing `Atp20p` and all subunits except `Atp19p`/subunit k) into proteoliposomes, proving full ΔpH/Δψ-driven oligomycin-sensitive ATP synthesis (`120 s^-1`).
- **[PMID:29074581]** (Guo, Bueler & Rubinstein 2017): 3.6-Å cryo-EM atomic structure of dimeric *S. cerevisiae* Fo resolving the BAR-like membrane-bending wedge domain formed by subunits `e`, `g` (two matrix surface amphipathic α-helices + `GxxxG` transmembrane α-helix), and N-terminal subunit `b` (`Atp4p`), alongside the offset proton half-channels at `Atp6p` (`Arg176`) and the `c10`-ring (`Glu59`).

## 3. Audit of SGD MOD Description & UniProt `FT:MUTAGEN` Defect
- **SGD MOD Description (`file:yeast/ATP20/ATP20-deep-research-sgd.md`)**:
  - Verbatim text: `"Subunit g of the mitochondrial F1F0 ATP synthase; reversibly phosphorylated on two residues; unphosphorylated form is required for dimerization of the ATP synthase complex, which in turn determines oligomerization of the complex and the shape of inner membrane cristae"`
  - **Audit**: `relevance: HIGH`, `correctness: VERIFIED`. Concise, completely accurate uncited summary; traces `Ser3`/`Ser62` phosphorylation and unphosphorylated `Ser62` dimerization requirement to `PMID:17761666`, and dimerization/oligomerization/cristae-shape determination to `PMID:9857174`, `PMID:11823415`, and `PMID:19528297`.
- **UniProtKB `Q12233` `FT:MUTAGEN` Citation Defect (`file:yeast/ATP20/ATP20-uniprot.txt`)**:
  - Lines 159-164 of `ATP20-uniprot.txt` record `MUTAGEN 62` (`S->A: No effect on ATP synthase dimerization.` and `S->E: Inhibits ATP synthase dimerization.`) with `/evidence="ECO:0000269|PubMed:9857174"` (Arnold et al. 1998)! In reality, Arnold et al. 1998 (`PMID:9857174`) identified subunit g by N-terminal Edman sequencing (residues 1-13) and `atp20Δ` deletion, whereas `Ser62` phosphorylation and `S62A`/`S62E` mutagenesis were discovered 9 years later by Reinders et al. 2007 (`PMID:17761666`, already cited on `MOD_RES 62` right above!). Recorded as `UNIPROT` `WRONG_REFERENCE` (`REPOINT` `PubMed:9857174` -> `PubMed:17761666`).

## 4. GOA Review Summary (25 Rows: 14 `ACCEPT`, 8 `MODIFY`, 1 `MARK_AS_OVER_ANNOTATED`, 1 `TOO_GENERAL`, 1 `REMOVE`)
- **14 `ACCEPT`**: `GO:0005739` (6 rows: `HDA` `PMID:16823961`, `HDA` `PMID:24769239`, `IBA`, `IMP` `PMID:16551625`, `IMP` `PMID:17761666`, `IMP` `PMID:20219971`), `GO:0005743` (`IDA` `PMID:4256832`), `GO:0042407` (`IMP` `PMID:19528297`), `GO:0042776` (`IBA`), `GO:0045259` (`IBA`, `IMP` `PMID:10336613`, `NAS` `PMID:20691145`), `GO:0046933` (`contributes_to`: `IBA`, `IDA` `PMID:20691145`).
- **8 `MODIFY`**:
  - 5 rows on compartment-neutral `GO:0015986` (both duplicate `IDA` `PMID:20691145` rows assigned by `ComplexPortal` and `SGD`, plus `IEA` `GO_REF:0000002`, `IMP` `PMID:10336613`, `IMP` `PMID:9857174`) -> `MODIFY` to `GO:0042776` (`proton motive force-driven mitochondrial ATP synthesis`).
  - 3 `IMP` rows on overly general `GO:0065003` (`protein-containing complex assembly`, citing `PMID:16551625`, `PMID:17761666`, `PMID:20219971`) -> `MODIFY` to `GO:0033615` (`mitochondrial proton-transporting ATP synthase complex assembly`), because each cited paper specifically assayed assembly of dimeric/oligomeric mitochondrial F1Fo-ATP synthase complexes.
- **1 `MARK_AS_OVER_ANNOTATED`**: `GO:1902600` (`IEA` `GO_REF:0000108` `proton transmembrane transport`), preserving ontology entailment from accepted `contributes_to` `GO:0046933` while flagging over-attribution of direct proton translocation to non-channel subunit g.
- **1 `TOO_GENERAL`**: `GO:0031966` (`IEA` `SL-0171` `mitochondrial membrane`), subsumed by `GO:0005743` (`mitochondrial inner membrane`).
- **1 `REMOVE`**: `GO:0015078` (`IEA` `InterPro:IPR006808` `proton transmembrane transporter activity`).
