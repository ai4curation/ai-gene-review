# IGF1R (human, UniProtKB:P08069) review notes

No provider deep research (Falcon, Perplexity, OpenAI, ...) was run for this review.
These notes replace it: they are built from the UniProt record, the Reactome events and
the cached publications behind the GOA rows (`publications/PMID_*.md`; most are
abstract-only, the full-text exceptions are noted).

## Identity and architecture

- Type 1 insulin-like growth factor receptor, a receptor tyrosine kinase of the insulin
  receptor family. Synthesised as a single proreceptor that is cleaved into alpha and
  beta chains; the mature receptor is a disulfide-linked (alpha-beta)2 heterotetramer.
  [file:human/IGF1R/IGF1R-uniprot.txt "Tetramer of 2 alpha and 2 beta chains linked by disulfide bonds. The alpha chains contribute to the formation of the ligand-binding domain, while the beta chain carries the kinase domain."]
- Plasma membrane, single-pass type I.
  [file:human/IGF1R/IGF1R-uniprot.txt "Cell membrane {ECO:0000269|PubMed:17524361}"]
- Paralog of INSR (and INSRR); half-receptors of IGF1R and INSR heterodimerise into
  hybrid receptors. [file:human/IGF1R/IGF1R-uniprot.txt "Forms a hybrid receptor with INSR"]

## Ligands

- High affinity for IGF1, lower for IGF2 and insulin.
  [file:human/IGF1R/IGF1R-uniprot.txt "Binds IGF1 with high affinity and IGF2 and insulin (INS) with a lower affinity."]
  Reactome instead states similar affinities for IGF1 and IGF2
  [Reactome:R-HSA-2404200 "IGF1R has similar affinities for IGF1 and IGF2"]. Either way
  IGF2 is a physiological IGF1R ligand; GOA has no IGF-II binding row (added as NEW).
- High-affinity IGF-I site requires the two alpha-beta halves together
  [PMID:1846292 "association of the two alpha beta dimers of the insulin-like growth factor I (IGF I) receptor is required for formation of a high-affinity binding site for IGF I"].
- Insulin acts through IGF1R only at high concentration
  [PMID:3003744 "insulin can act through the IGF-I receptor to stimulate DNA synthesis but can also activate this effect through the insulin receptor itself"].
- Hybrid IR/IGF1R receptors behave like IGF receptors
  [PMID:8452530 "hybrids are more likely to be responsive to IGF-I than insulin under physiological conditions"];
  the IR-A vs IR-B isoform changes hybrid ligand specificity
  [PMID:12138094 "Hybrid-Rs(B) bound to and were activated with high affinity by IGF-I, with low affinity by IGF-II, and insignificantly by insulin"].
- IGF1 also binds integrin alphavbeta3 and bridges it to IGF1R (ternary complex)
  [PMID:19578119 "wild type IGF-1 mediated co-precipitation of αvβ3 and IGF1R, whereas the R36E/R37E mutant did not, suggesting that IGF-1 mediates the interaction between αvβ3 and IGF1R"].

## Kinase activity and autophosphorylation

- Kinase activity is required for every IGF-I response tested
  [PMID:7679099 "for all parameters tested, the tyrosine kinase activity of the IGF-I receptor is necessary for activation of the IGF-I-stimulated signal transduction cascade"].
- Intermolecular autophosphorylation at three activation-loop tyrosines
  [PMID:11694888 "the IGF1 receptor is regulated by intermolecular autophosphorylation at three sites within the kinase activation loop"].
- Trans autophosphorylation; tyrosine-specific in purified kinase
  [PMID:11162456 "We conclude that the IGF-I receptor tyrosine kinase is not a dual-specificity kinase and that autophosphorylation of the beta subunit is by a trans mechanism."]
  but contested by a report of C-terminal serine autophosphorylation that creates 14-3-3 sites
  [PMID:12482592 "the isolated dimeric insulin-like growth factor-1 receptor kinase domain (IGFKD) contains a dual specific (i.e. tyrosine/serine) kinase activity"].
  Net: "protein autophosphorylation" is the safe process level; the catalytic MF is
  protein tyrosine kinase / transmembrane receptor PTK.
- Juxtamembrane autoinhibition [PMID:17586502 "the JM region of IGF1R plays an important role in limiting the basal activity of the receptor"].
- Negative regulation by PTP1B [PMID:11884589 "IGF-I induced higher levels of IGF-IR autophosphorylation and kinase activity than were induced in PTP-1B-expressing control cells"].

## Substrates, docking partners and downstream signalling

- IRS1, SHC and p85 bind the activated receptor; IRS1/SHC via the NPEpY (Tyr950 in
  mature numbering; Tyr980 in UniProt numbering) motif
  [PMID:7541045 "IRS-1, SHC, and the p85 subunit of phosphatidylinositol 3-kinase interact directly and specifically with the IGFIR"].
- IRS2 [PMID:8662806 "IRS-2 interacts directly with the IR and the insulin-like growth factor I receptor"].
- SH2 partners at pY1316: p85 and SHP2/Syp [PMID:7642582 "p85 and Syp may bind directly to the IGF-I receptor at tyrosine 1316"];
  CRK-II SH2 at the juxtamembrane region [PMID:9480911 "the SH2 domain of Crk-II preferentially binds the peptide encoding the juxtamembrane region of the IGF-I receptor"];
  CSK SH2 [PMID:10026153 "the SH2 domain of CSK binds to the tyrosine-phosphorylated form of IGF-IR and IR"].
- 14-3-3 binds C-terminal phosphoserines [PMID:9111084 "14-3-3 interacts with phosphoserine residues within the COOH terminus of the IGFIR"].
- C-terminal PDZ-binding motif (...QSSTC-COOH) binds the LARG PDZ domain
  [PMID:11724822 "Interaction of MBP-LARG-PDZ domain with GST–IGF-1 receptor β-subunit in vitro."];
  holdup fragmentomics measured binding of many PDZ domains to receptor C-terminal
  peptides [PMID:36115835 "Here we measured with unprecedented coverage and sensitivity ~65,000 PDZ-PBM affinities"].
- Two main arms: PI3K-AKT and RAS-MAPK [Reactome:R-HSA-2404192 "triggers the activation of two major signaling pathways: the SOS-RAS-RAF-MAPK (ERK) pathway and the PI3K-PKB (AKT) pathway"].
- PI3K association requires receptor PTK activity [PMID:7692086 "the association required PTK activity and tyrosine phosphorylation of the receptors"].
- Anti-apoptotic signalling and ASK1/JNK inhibition [PMID:12556535 "IGF-IR signaling suppresses the ASK-1-mediated stimulation of JNK/p38 and the induction of programmed cell death"].
- Downregulation: beta-arrestin recruits MDM2 [PMID:15878855 "beta-arrestin, otherwise known to be involved in the regulation of G protein-coupled receptors, serves as an adaptor to bring the oncoprotein E3 ubiquitin ligase MDM2 to the IGF-1R"].

## Claims treated with caution

- Nuclear IGF1R as a LEF1 co-activator [PMID:22261717 "nuclear IGF1R associates with the transcription factor LEF1"]: single-lab cancer-cell
  observation; not adopted as a core function or location.
- Amyloid-beta oligomer handling (PMID:19406747, PMID:22635104), megalin-mediated IGF-I
  transport (PMID:16306401), brown-fat thermogenesis (PMID:26910308), bacteremia SNP
  association (PMID:16886151): downstream physiology, knockout phenotypes or genetic
  association; judged non-core or over-annotations.
- Estrogen-receptor-driven IGF1R activation (PMID:10749889, Reactome:R-HSA-9634584).

## Disease

- IGF1 resistance (IGF1RES): intrauterine and postnatal growth retardation with raised
  IGF1. [file:human/IGF1R/IGF1R-uniprot.txt "A disorder characterized by intrauterine growth retardation, poor postnatal growth and increased plasma IGF1 levels."]

## 2026-12-07: core functions consolidated

The separate kinase core function (GO:0004714) was removed because it is entailed by GO:0005010 insulin-like growth factor receptor activity, which is_a GO:0004714 transmembrane receptor protein tyrosine kinase activity (itself is_a GO:0004713). Its protein autophosphorylation process and its supporting quotes were moved into the receptor-activity core function.

## 2027-01-02: GO:0043235 split, and the resulting validation warning

The two `GO:0043235` signaling receptor complex rows now take different actions, and
`just validate` reports one warning as a result:

```
⚠ Inconsistent review actions for term GO:0043235 (signaling receptor complex): MODIFY (IDA); TOO_GENERAL (IDA)
```

This is the documented `inconsistent_review_actions` limitation — the check compares
action names only — and the split is deliberate. Both rows agree the term is imprecise
and that `GO:0140308` insulin-like growth factor binding receptor complex is the right
term for IGF1R; they differ on whether each row's *own* evidence reaches it, which is
what the 2026-11-14 maintainer ruling turns on:

- **PMID:8452530 row — `MODIFY`.** Its evidence is a purified IGF-I-binding receptor
  tetramer (type I and hybrid), which does characterise the complex.
- **PMID:23382219 row — `TOO_GENERAL`.** Its evidence is a screen of cytoplasmic NPxY
  motifs binding PX-FERM sorting nexins, i.e. cargo recognition. It does not itself
  characterise the receptor complex, so under the ruling it is not a `MODIFY`; the
  deeper term is asserted on the other row instead. This matches the same PMID:23382219
  row in the human INSR, human INSRR and mouse Insr reviews, all of which are
  `TOO_GENERAL`.

`GO:0140308` was also re-checked against a live service (OLS, 2027-01-02): it is
current, not obsolete, and its label is exactly "insulin-like growth factor binding
receptor complex", which the offline caches could not confirm.
