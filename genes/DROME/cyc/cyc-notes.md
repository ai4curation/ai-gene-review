# Research Notes: *Drosophila melanogaster* `cyc` (Cycle, `UniProtKB:O61734`)

## 1. Gene & Protein Identity
- **Symbol / Name**: `cyc` / Protein cycle (`CG8727`; FlyBase `FB:FBgn0023094`; `UniProtKB:O61734`).
- **PANTHER Subfamily**: `PANTHER:PTHR23042:SF99` (*PROTEIN CYCLE*), sister clade within `PTN001126976` to vertebrate `BMAL1` (`SF52`) and `BMAL2` (`SF48`), and paralogous within insects to `tgo` (`SF76`, `UniProtKB:O15945`) and the juvenile hormone receptors `Met` / `gce` (`SF107`, `Q9VYW2` / `Q9VXW7`).
- **Domain Architecture (413 aa)**:
  - Compact 413-aa class II bHLH-PAS subunit: bHLH domain (aa 30–83; canonical E-box-contacting basic residues His35, Ile38, Glu39, Arg43 conserved with human BMAL1 His77, Ile80, Glu81, Arg85), PAS-A (aa 104–175), PAS-B (aa 297–367; crystal structures `PDB:5F5Y`, `5F68`, `5F69`, `5F6A`), and PAC motif (aa 372–413).
  - **Crucial mechanistic contrast with mammalian BMAL1/BMAL2**: Unlike 626-aa human BMAL1 (which carries the C-terminal CRY1-binding transactivation domain), 413-aa *Drosophila* CYC terminates immediately after the PAS-B/PAC fold and lacks an intrinsic transactivation domain; instead, its class I partner `Clk` (`UniProtKB:O61735`) supplies the extensive C-terminal glutamine-rich transactivation domain and recruits `nejire`/CBP (`PMID:9616122`, `PMID:17635913`).

## 2. Core Molecular Mechanism & Key Literature
- **Discovery & Obligate Circadian Clock Role**:
  - Rutila et al. 1998 (`PMID:9630224`) cloned `cyc` via the recessive `cyc01` nonsense allele: `"Homozygous cyc flies are completely arrhythmic. Heterozygous cyc/+ flies are rhythmic but have altered periods, indicating that the cyc locus has a dosage effect on period."` and `"The molecular circadian phenotype of homozygous cyc flies is like homozygous Clk flies presented in the accompanying paper: mutant flies have little or no transcription of the per and tim genes."`
  - Darlington et al. 1998 (`PMID:9616122`) showed that CLK and CYC form an E-box-activating heterodimer repressed by PER and TIM: `"dCLOCK functioned as a heterodimer with a Drosophila homolog of BMAL1. These proteins acted through an E-box sequence in the period promoter."`
- **Direct E-box DNA Binding & PER-TIM On-DNA / Phosphorylation Regulation**:
  - Lee, Bae & Edery 1999 (`PMID:10409723`) demonstrated direct E-box binding by the dCLOCK:CYC heterodimer and showed that PER/TIM inhibit DNA binding without dissociating the heterodimer: `"In this report we show that PER and/or TIM inhibits the binding of a dCLOCK-CYC heterodimer to an E-box-containing DNA fragment that is present in the 5' nontranscribed region of per and acts as a circadian enhancer element."`
  - Yu et al. 2006 (`PMID:16543224`) demonstrated rhythmic in vivo E-box binding regulated by PER/DBT-dependent CLK phosphorylation: `"PER-TIM was previously found to interact with CLK-CYC to repress transcription, and here we show that this interaction inhibits binding of CLK-CYC to E-box regulatory elements in vivo."`
  - Hung et al. 2007 (`PMID:17635913`) demonstrated recruitment of the CBP/p300 coactivator `nejire` (`nej`) to the CLK:CYC complex: `"Reduced CLK.CYC-mediated transcription in a nej hypomorphic mutant indicates an essential function of NEJ/CBP for CLK.CYC activity and a regulation of circadian transcription by availability of the co-activator."`
- **Cytoplasmic Assembly & Nuclear Import of CLK**:
  - Maurer, Hung & Weber 2009 (`PMID:19376119`) showed that CYC binds hypophosphorylated CLK in the cytoplasm to promote its nuclear import: `"Here we report that Drosophila CLK and CYC proteins not only interact in the nucleus, where they activate circadian transcription, but also in the cytoplasm of Drosophila S2R+ cells."` and `"CYC also promotes nuclear import of CLK, which is required for hyper-phosphorylation of the CLK protein."`
- **Downstream Behavioral & Physiological Clock Outputs**:
  - Sleep homeostasis & stress sensitivity (`PMID:12015603`): `"cyc(01) mutants showed a disproportionately large sleep rebound and died after 10 hours of sleep deprivation, although they were more resistant than other clock mutants to various stressors."`
  - Peripheral fat-body / neuronal clock coordination in feeding and starvation resistance (`PMID:18840359`): `"Flies lacking clocks in these tissues, in particular in the fat body, also display increased food consumption but have decreased levels of glycogen and a higher sensitivity to starvation."`
  - Cardiac aging & time-restricted feeding (`PMID:25766238`): `"We used temporal gene expression profiling and validation through classical genetics to identify the TCP-1 ring complex (TRiC) chaperonin, the mitochondrial electron transport chain complexes, and the circadian clock as pathways mediating the benefits of TRF."`

## 3. External Source Audit (`cyc-deep-research-flybase.md` & `PTHR23042` PAINT)
- **FlyBase MOD Gene Description (`file:DROME/cyc/cyc-deep-research-flybase.md`)**:
  - Emitted text: `"cycle (cyc) is a circadian clock gene. It encodes a transcription factor of the BHLH-PAS family and activates transcription of key clock genes as well as downstream clock-regulated genes."`
  - **Audit Verdict**: `relevance: HIGH`, `correctness: VERIFIED`. Every statement is accurate (`PMID:9630224`, `PMID:9616122`), though the summary is terse, uncited, undated, and omits obligate heterodimerization with `Clk` (`O61735`), E-box (`5'-CACGTG-3'`) target specificity, cytoplasmic promotion of CLK nuclear import (`PMID:19376119`), and the structural absence of a C-terminal transactivation domain on CYC itself.
- **PAINT `PTN000548496` Over-Propagation of `GO:0034751` (`aryl hydrocarbon receptor complex`)**:
  - `cyc-goa.tsv` carries `IBA GO:0034751` from `PTN000548496|UniProtKB:P27540`. In *Drosophila*, the Spineless (`ss`, AHR ortholog) heterodimerization partner is **Tango** (`tgo`, `UniProtKB:O15945` in `SF76`), NOT Cycle (`cyc` in `SF99`), which heterodimerizes specifically with `Clk`! Action: `REMOVE` with `propagation_review` and `source_defects`.
- **GOA Row-Level Decisions**:
  - `ACCEPT`: `GO:0000977`, `GO:0000978`, `GO:0000981`, `GO:0005634`, `GO:0005654` (12 Reactome `Circadian Clock` steps), `GO:0005667`, `GO:0006357`, `GO:0007623` (except `PMID:15312644` preview of mammalian Rora/Bmal1 — check consistent `ACCEPT` on `GO:0007623` since `cyc` genuinely is a core circadian rhythm factor!), `GO:0032922`, `GO:0045944`, `GO:0046982`.
  - `NEW`: `GO:0070888` (`E-box binding`, `IDA`, `PMID:10409723` & `PMID:16543224`).
  - `MODIFY`: all 3 `GO:0005515` `IPI` rows (`PMID:9616122`, `PMID:19376119`, `PMID:30995488`, all `with=UniProtKB:O61735` `Clk`) -> `GO:0046982`.
  - `TOO_GENERAL`: `GO:0003677`, `GO:0003700`, `GO:0006355`, `GO:0007622` (subsumed by `GO:0008062` & `GO:0045475`), `GO:0045893`, `GO:0046983`.
  - `KEEP_AS_NON_CORE`: `GO:0005737` (`cytoplasm`, supported by `PMID:19376119`), `GO:0008062` (`eclosion rhythm`), `GO:0045475` (`locomotor rhythm`), `GO:0045187` (`regulation of circadian sleep/wake cycle, sleep`), `GO:0003053` (`circadian regulation of heart rate`), `GO:0042594` (`response to starvation`), `GO:0048148` (`behavioral response to cocaine`).
