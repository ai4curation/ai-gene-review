# Asph (`UniProtKB:Q8BSY0`, *Mus musculus*) — Curation Notes

## Identity & Functional Splice-Isoform Classes
- **Gene / Accession**: `Asph` (`UniProtKB:Q8BSY0`, Swiss-Prot reviewed, `SV=1`, 741 aa; `MGI:MGI:1914186`; `NCBITaxon:10090` *Mus musculus*; `PANTHER:PTHR12366:SF33`).
- **Locus & UniProt Isoform Architecture (`PMID:10956665`, `PMID:11773073`, `Asph-uniprot.txt`)**:
  - Single 24-exon ~200 kb genomic locus on mouse chromosome 4 generating catalytic and non-catalytic ER/SR membrane proteins via alternative promoters and 3' exons:
  1. **`ASPH_CATALYTIC` (`Q8BSY0-1`, 741 aa, displayed)**: Full-length type II ER membrane enzyme containing single-pass ER transmembrane helix (`63..83`), luminal EF-hand-like acidic Ca2+-binding motif (`100-DADGDGDFDVDDAK-113`), five luminal TPR repeats (`324..540`), and C-terminal Fe(II)/2-oxoglutarate-dependent `Asp_Arg_Hydrox` DSBH dioxygenase domain (`IPR007803`) conserving `Ser651`, `His662`, `Gly664`, `Arg671`, `His673`, `Asp704`, `His708`, and `Arg718`. Selective targeted deletion of the catalytic exons (sparing junctin and humbug; `PMID:11773073`) abolishes liver Factor X EGFD beta-hydroxylation and causes shortened snout, palatal ridge defects, soft-tissue syndactyly, and increased `ApcMin` intestinal adenoma multiplicity, modeling human Traboulsi syndrome (`PMID:24768550`).
  2. **`ASPH_JUNCTIN` (`Q8BSY0-2`, 207 aa)**: Striated-muscle sarcoplasmic reticulum junctional membrane isoform (`VSP_056792`, `VSP_056793`, `VSP_056794`) that binds calsequestrin-2 (`CASQ2`) and ryanodine receptors (`RYR1`/`RYR2`) and mediates reversible Ca2+-depletion-dependent `CASQ2` polymer disassembly (`PMID:22123818`; C2C12 knock-in EHI/MHS variants in `PMID:35697689`).
  3. **`ASPH_HUMBUG` (`Q8BSY0-3`, 212 aa)**: Non-catalytic 3'-truncated ER membrane isoform (`VSP_060973`, `VSP_060974`, `VSP_060975`) retaining the ER transmembrane anchor and luminal acidic Ca2+-binding motif (`115-DADGDGDFDVDDAK-128` in `Q8BSY0-3`, corresponding to canonical `100-DADGDGDFDVDDAK-113`).

## GO Disposition Summary (Harmonized with Human `ASPH`)
- **`ACCEPT` (core)**:
  - `GO:0062101` (`peptidyl-aspartic acid 3-dioxygenase activity`; `EXP`, `IBA`, `IEA`, `ISO`, `ISS`), `GO:0042264` (`peptidyl-aspartic acid hydroxylation`; `IDA` `PMID:11773073`), `GO:0005509` (`calcium ion binding`; `ISO`), `GO:0032237` (`activation of store-operated calcium channel activity`; `ISO`), `GO:0051480` (`regulation of cytosolic calcium ion concentration`; `IBA`, `ISO`), `GO:0005783` (`endoplasmic reticulum`; `IBA`, `IEA`, `ISO` — root organelle policy), `GO:0005789` (`endoplasmic reticulum membrane`; `IEA`, `ISO`, `ISS`), `GO:0032541` (`cortical endoplasmic reticulum`; `IEA`, `ISO`), `GO:0033017` (`sarcoplasmic reticulum membrane`; `EXP`, `IEA`).
- **`MODIFY`**:
  - `GO:0055074` (`calcium ion homeostasis`; `ISO` from human `Q12797-8`) -> `GO:0051480` (`regulation of cytosolic calcium ion concentration`).
- **`KEEP_AS_NON_CORE`**:
  - Developmental phenotypes of catalytic-exon knockout (`PMID:11773073`): `GO:0007389` (`pattern specification process`; `IMP`), `GO:0035108` (`limb morphogenesis`; `IMP`), `GO:0060021` (`roof of mouth development`; `IMP`), `GO:0060325` (`face morphogenesis`; `IMP`).
  - Downstream/coupled ER/SR Ca2+-signaling and polymer-disassembly processes: `GO:0010524` (`positive regulation of calcium ion transport into cytosol`; `ISO`), `GO:0048015` (`phosphatidylinositol-mediated signaling`; `ISO`), `GO:0071277` (`cellular response to calcium ion`; `ISO`), `GO:0090316` (`positive regulation of intracellular protein transport`; `ISO`), `GO:1901879` (`regulation of protein depolymerization`; `IDA` `PMID:22123818` for junctin-dependent `CASQ2` polymer decondensation).
- **`MARK_AS_OVER_ANNOTATED`**:
  - `GO:0008285` (`negative regulation of cell population proliferation`; `IGI` `PMID:11773073` — indirect `ApcMin` adenoma modifier effect), `GO:0033198` (`response to ATP`; `ISO` — assay agonist P2Y purinergic stimulation in `PMID:15302852`), `GO:0045893` (`positive regulation of DNA-templated transcription`; `ISO` — indirect NFAT readout downstream of CRAC Ca2+ entry), `GO:0070588` (`calcium ion transmembrane transport`; `ISO` — junctate/junctin are regulatory channel adaptors rather than ion-conducting pores).
- **`TOO_GENERAL`**:
  - `GO:0005737` (`cytoplasm`; `IDA` `PMID:22123818`) and `GO:0016020` (`membrane`; `IEA`, `ISS`): uninformative given `GO:0005789` and `GO:0033017`.
- **`REMOVE`**:
  - `GO:0005886` (`plasma membrane`; `IEA`, `ISO` — propagated cortical ER-PM junction conflation from `PMID:21062895`), `GO:0031647` (`regulation of protein stability`; `IDA` `PMID:22123818` — misannotation of reversible `CASQ2` macromolecular depolymerization `GO:1901879`), `GO:0045862` (`positive regulation of proteolysis`; `IEA`, `ISO` — propagated from unvalidated human `PMID:18387192` screen), and `GO:0005515` (`protein binding`; `IPI` `PMID:22123818`) per `protein_binding_policy`.
- **`NEW` (non-redundant)**:
  - `GO:0036140` (`[protein]-asparagine 3-dioxygenase activity`; `ISS` from `UniProtKB:Q12797`, `PMID:31659163` on `Q8BSY0-1`), `GO:0005506` (`iron ion binding`; `ISS` from `UniProtKB:Q12797`, `PMID:31659163` on `Q8BSY0-1`).
- **Upstream GOA curation note**:
  - Mouse GOA omits `GO:0036140` and `GO:0005506` on `Q8BSY0` and carries un-isoform-qualified rows mixing catalytic `Q8BSY0-1` with non-catalytic junctin (`Q8BSY0-2`) and humbug (`Q8BSY0-3`).
