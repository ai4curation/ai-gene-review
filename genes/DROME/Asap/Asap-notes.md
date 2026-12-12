# Curation Notes for *Drosophila melanogaster* Asap (`UniProtKB:A1Z7A6`, `PANTHER:PTHR45854:SF3`)

## 1. Gene & Family Identity
- **FlyBase symbol**: `Asap` (`FBgn0050372`, `CG30372`; *ArfGAP with SH3 domain, ankyrin repeat and PH domain*).
- **UniProtKB**: `A1Z7A6` (canonical isoform `A1Z7A6-1`, 1,155 aa, sequence version 1).
- **PANTHER subfamily**: `PTHR45854:SF3` (single pro-ortholog of vertebrate `ASAP1`, `ASAP2`, and `ASAP3` in *Drosophila*).

## 2. Domain Architecture & Native `A1Z7A6` Residue Coordinates
`Asap` (`1,155 aa`) preserves the ancestral full-length ASAP domain architecture (`BAR–PH–ArfGAP–ANK–Pro-rich–SH3`), demonstrating that `ASAP3` (`SF1`) lost the C-terminal Pro-rich/SH3 region secondarily in jawed vertebrates:
- **N-BAR domain** (`~22–249`), **PH domain** (`~311–414`, retaining the canonical `PI(4,5)P2`-coordinating basic triad `Lys319`, `Arg332`, `His346`), **C4-type Zn2+-finger Arf-GAP domain** (`~429–546`, coordinating `Zn2+` via `Cys442`, `Cys445`, `Cys463`, `Cys466` and providing the invariant catalytic arginine finger **`Arg471`**), **ankyrin repeats** (`~563–690`), **proline-rich linker**, and **C-terminal SH3 domain** (`~1096–1154`).

## 3. Primary Experimental Biology in *Drosophila*
1. **Syncytial cell-cycle coupled Arf1 recycling, Golgi organization, and cleavage furrow ingression (`PMID:27535433`, Rodrigues et al. 2016 *Curr Biol*)**:
   - `Asap` is essential and specifically required for **cleavage furrow ingression** (`GO:1990386`) during early syncytial divisions by promoting **`Arf1` (`ARF79F`) accumulation at the Golgi** (`GO:0034067`) and maintaining **Golgi organization** (`GO:1903358`) during interphase so Golgi membranes can supply furrow membrane biosynthesis.
   - Crucial subcellular localization nuance: `"Although Asap lacked Golgi enrichment, it was necessary and sufficient for Arf1 accumulation at the Golgi, Focus-forming region, and conserved Arf1-GAP activity, suggesting that Asap recycles Arf1 to the Golgi from post-Golgi membranes"` (`PMID:27535433`). Thus `Asap` localizes to the **cytosol** (`GO:0005829`) and **plasma membrane / cleavage furrow** (`GO:0005886`)—and is transiently sequestered into the **nucleoplasm / nucleus** (`GO:0005634`) at prometaphase/metaphase nuclear-envelope fenestration to allow Golgi breakdown and furrow regression—rather than being a resident Golgi protein!
2. **Pupal retinal epithelial morphogenesis & adherens junction localization (`PMID:21976699`, Johnson et al. 2011 *Dev Biol*; `PMID:20368978`, Raghu et al. 2009)**:
   - `Asap` localizes to the **cytosol** and **apical adherens junctions** (`GO:0005912`, `GO:0045177`) via physical association with `Cindr` (`CD2AP`/`CIN85` ortholog) and signals through **`Arf1`/`ARF79F`** (and genetically interacts with `Arf6`) to pattern interommatidial cells during **compound eye morphogenesis** (`GO:0001745`).

## 4. Audit of FlyBase MOD Description & Existing GOA Rows
- **`Asap-deep-research-flybase.md`** (`FB:FBgn0050372`): Two-sentence curator note (`"ArfGAP with SH3 domain, ankyrin repeat and PH domain (Asap) encodes a GTPase activating proteins for Arf family GTPases. Arf proteins regulate actin dynamics, cell shape, and cell positioning within epithelia such as the eye."`). Rated `relevance: MEDIUM`, `correctness: VERIFIED`: claims checked against `PMID:12618308`, `PMID:21976699`, and `PMID:27535433` are accurate as far as they go (aside from a minor plural typo `"a GTPase activating proteins"` and omission of the syncytial cleavage-furrow and mitotic nuclear-sequestration roles discovered in `PMID:27535433`).
- **GOA refinements**:
  - `GO:0005737` (`cytoplasm`, `IDA` in `PMID:21976699` and `PMID:27535433`): `MODIFY` -> `GO:0005829` (`cytosol`), with `IEA` `GO:0005737` marked `TOO_GENERAL`.
  - `GO:1903829` (`positive regulation of protein localization`, `IMP`, `PMID:27535433`): Lateral correction (`MODIFY`) -> `GO:0034067` (`protein localization to Golgi apparatus`) because `PMID:27535433` demonstrated direct execution of `Arf1` recycling/localization to the Golgi apparatus rather than indirect regulation.
  - `GO:0005634` (`nucleus`, `IDA` `PMID:27535433` + `IEA` `GO_REF:0000044`): `KEEP_AS_NON_CORE` because nuclear entry during prometaphase/metaphase is a transient mitotic sequestration mechanism that suspends cytoplasmic Arf1 recycling (`PMID:27535433`).
