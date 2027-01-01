# DCV1 (YFR012W) — Curation notes

UniProt: P43595 · SGD: S000001908 · systematic name YFR012W · 202 aa · organism *Saccharomyces cerevisiae* S288C (NCBITaxon:559292)

This is an **understudied ("dark") gene**. The primary deliverable is an honest
`knowledge_gaps` section plus carefully-reasoned `description`/`core_functions`
grounded in domain/orthology/literature — never invented function.

## 1. Identity and naming

- Standard name **DCV1** = "**D**emands **C**dc28 kinase activity for **V**iability protein **1**".
  [UniProt P43595 record: `AltName: Full=Demands CDC28 kinase activity for viability protein 1`]
- SGD gene description: "predicted integral membrane protein whose biological role is unknown"; name reflects a genetic interaction with the *cdc28-as1* (analog-sensitive) allele. [SGD locus page S000001908, fetched 2026-07-05]

## 2. What is KNOWN (with provenance)

### Protein architecture (from the UniProt record, verifiable)
- 202 aa precursor with an N-terminal **signal peptide (1–18)** (ECO:0000255) and a mature chain 19–202.
- **Three predicted transmembrane helices** (91–107, 137–155, 168–189) → **multi-pass (polytopic) integral membrane protein** [UniProt FT lines; `SUBCELLULAR LOCATION: Membrane {ECO:0000305}; Multi-pass membrane protein {ECO:0000305}`].
- Domain assignments: **Pfam PF06687 (SUR7)**; **InterPro IPR009571 (SUR7/Rim9-like_fungi)** and **IPR051380 (pH-response_reg palI/RIM9)**; **PANTHER PTHR28013** ("Fungal pH-response regulator palI/RIM9"), subfamily **PTHR28013:SF3 "PROTEIN DCV1-RELATED"**.
- UniProt evidence level **PE=3 (Inferred from homology)** — i.e., no direct protein-level experimental characterization of function.

### Family / orthology (from PANTHER PTHR28013 member list, `interpro/panther/PTHR28013/PTHR28013-entries.csv`)
- DCV1 sits in the **Sur7/PalI/Rim9 family** of fungal tetraspan plasma-membrane proteins.
- Its **PANTHER SF3 subfamily** groups it with the canonical **pH-response regulator PalI/Rim9** orthologs across fungi: *A. nidulans* palI (O93956), *S. cerevisiae* **RIM9 (Q04734)**, *C. albicans* RIM9, *N. crassa* prr-5, *S. pombe* mac1 (Q10268), etc. So **DCV1 is a S. cerevisiae paralog of RIM9** within the same subfamily.
- PANTHER family description (LLM-generated, EBI): the palI/RIM9 family is "involved in the regulation of pH response in various fungi … essential for the proteolytic cleavage of transcription factors, such as RIM101 … Some members may also function as pH sensors." **NOTE: this is an LLM family blurb, `is_reviewed_llm: false` — treat as a hypothesis, not established fact for DCV1.**
- Paralog by whole-genome duplication (WGD): **TOS7 / YOL019W** (Q08157; PANTHER SF8). [SGD; not in our copy: DCV1 has a paralog, TOS7, that arose from the whole genome duplication]

### Cellular localization
- **Nuclear envelope (GO:0005635)** — **IDA**, assigned by SGD from **PMID:33002606** (date 20201016). [`DCV1-goa.tsv` row]
  - CAVEAT: The cached PMID:33002606 record is **abstract-only** (`full_text_available: false`) and its title/abstract concern the **paralog Tos7 (Yol019w)** localizing to plasma-membrane MCC/eisosome microdomains, not DCV1. I could **not** access the full text (ScienceDirect 403; PubMed MCP OAuth unavailable) to confirm that DCV1/YFR012W was assayed for nuclear-envelope localization. Per curation policy I do **not** REMOVE an experimental (IDA) annotation on paralog grounds — the curator read the full text I cannot see. I ACCEPT it as a localization but flag the verification gap. SGD's own gene summary independently states DCV1 is "specifically localized to the nuclear envelope."
- **IBA (GO_Central) localizations** propagated within PTHR28013:
  - plasma membrane (GO:0005886), cell division site (GO:0032153), growing cell tip (GO:0035838). WITH/FROM includes S. pombe members (PomBase:SPAC13G7.04c, PomBase:SPCC1739.10) and A. nidulans palI (UniProtKB:O93956).
  - **"growing cell tip" (GO:0035838)** = polarized-growth region at the ends of elongated/cylindrical cells (OLS def). This is a **fission-yeast** concept; *S. cerevisiae* is a budding yeast and does not grow by tip extension. This IBA is a **fission-yeast-specific localization over-propagated to budding yeast** and is not appropriate for DCV1.
  - **"cell division site" (GO:0032153)** likewise reflects the S. pombe septation/tip pattern; questionable for budding-yeast DCV1 with no direct evidence.
  - **plasma membrane (GO:0005886)** is family-consistent (Sur7/PalI proteins are PM eisosome/MCC components) and is a defensible IBA localization for a tetraspan PM-family protein, even if DCV1's own IDA points to the nuclear envelope.
- IEA: plasma membrane (InterPro IPR009571 → GO:0005886, GO_REF:0000002) and membrane (UniProt SubCell SL-0162 → GO:0016020, GO_REF:0000044). The generic "membrane" (GO:0016020) is uninformative given 3 TM helices are known; plasma-membrane IEA duplicates the IBA.

### Genetics / phenotype
- **Disruption/deletion phenotype (UniProt DISRUPTION PHENOTYPE, ECO:0000269|PMID:22042866): "Leads to lethality in absence of CDC28."** i.e. *dcv1Δ* is synthetically lethal / sick with loss of Cdc28 (CDK1) activity — the source of the gene name. PMID:22042866 (Zimmermann et al. 2011 PNAS) is a genome-wide chemical-genetic array screen mapping the *CDC28* genetic network (107 strong interactors); DCV1/YFR012W was one of the hits. Cached record is abstract-only and the abstract does not name DCV1, but UniProt curators cite it specifically for this phenotype.
- *dcv1Δ* is **non-essential** in S288C. Reported deletion phenotypes are pleiotropic and subtle (per SGD high-throughput phenotype data): altered metal-ion accumulation (Na+, Cd, Ni resistance), MMS sensitivity, decreased chronological lifespan/competitive fitness, reduced peroxisomal transport. These are dispersed HTP screen readouts, not a coherent molecular function.

## 3. What is NOT known (knowledge gaps)

- **Molecular function: unknown.** No enzymatic activity; no direct binding partner established for DCV1 itself. The Sur7/PalI family has **no catalytic activity** — members are scaffolding/sensor tetraspan membrane proteins. GOA carries only the root MF (GO:0003674) with ND.
- **Biological process: unknown.** GOA carries only the root BP (GO:0008150) with ND. Whether DCV1 participates in the **Rim101 (PalI/Rim9) alkaline-pH response** — the process characterised for its RIM9 paralog — is **untested for DCV1**; the subfamily assignment is suggestive but not evidence. The *cdc28*-dependence phenotype is a genetic interaction, not a defined pathway role.
- **Localization** is only partly resolved: an SGD IDA says nuclear envelope, while family/IBA evidence points to plasma membrane/eisosome. These are not obviously reconcilable and the primary IDA source could not be verified here.
- **Redundancy with paralog TOS7** is untested (no reported *dcv1Δ tos7Δ* double-mutant phenotype).

## 4. Reasoning for annotation actions

- MF root (GO:0003674) ND, BP root (GO:0008150) ND → **ACCEPT** (correctly reflect "function unknown"; these are the honest state of knowledge).
- GO:0005635 nuclear envelope IDA (PMID:33002606) → **KEEP_AS_NON_CORE** (experimental, SGD-curated; keep, defer to curator, note verification gap; it is a localization, not a core function).
- GO:0005886 plasma membrane IBA and duplicate IEA (GO_REF:0000002) → both **MARK_AS_OVER_ANNOTATED** (family-consistent PM localization but no DCV1-specific evidence; DCV1's own IDA is nuclear envelope; kept consistent across evidence types for the same term).
- GO:0032153 cell division site IBA → **REMOVE**. NB (per PR review): GO:0032153 is NOT lineage-specific — the S. cerevisiae bud neck is a bona fide cell division site — so the justification is weak single-source phylogenetic propagation (one S. pombe donor, PomBase:SPCC1739.10) with no DCV1-specific division-site evidence, NOT a taxon mismatch. Failure mode set to SOURCE_EVIDENCE_WEAK + COMPARTMENT_OR_COMPLEX_MISMATCH (LINEAGE_OR_TAXON_MISMATCH reserved for GO:0035838 growing cell tip, which genuinely is a tip-growth concept absent in budding yeast).
- GO:0035838 growing cell tip IBA → **REMOVE** (fission-yeast polarized-tip-growth concept; not applicable to budding yeast S. cerevisiae).
- GO:0016020 membrane IEA (SubCell) → **MARK_AS_OVER_ANNOTATED** (uninformative generic parent; the protein's PM/multi-pass membrane status is already captured more specifically).

No `protein binding` annotations present (good).

## 5. Sources consulted
- UniProt P43595 (`DCV1-uniprot.txt`) — architecture, family, disruption phenotype.
- GOA (`DCV1-goa.tsv`) — 8 annotations.
- PANTHER PTHR28013 member CSV + metadata (`interpro/panther/PTHR28013/`).
- SGD locus page S000001908 (WebFetch 2026-07-05) — description, paralog, phenotypes.
- PMID:33002606 (Tos7 paper, abstract-only cache) — paralog localization.
- PMID:22042866 (Zimmermann 2011 PNAS, abstract-only cache) — CDC28 genetic-network screen (source of DCV1 name/phenotype).
- OLS (GO term defs for GO:0035838, GO:0032153, GO:0005635).
- Falcon deep research: completed (`DCV1-deep-research-falcon.md`, ~29 min, 16 refs). **Concordant** with this review: it finds no DCV1-specific experimental characterization; all function is family-level inference (Sur7/PalI/Rim9 tetraspanner, plasma-membrane/MCC-eisosome, Rim101 pH-response by analogy to RIM9's auxiliary role in the Rim21–Dfg16–Rim9 sensor complex). Its citations are reviews / other-gene primary papers (Athanasopoulos 2019 FEMS Microbiol Rev; Obara 2012 JBC on Rim21; Douglas 2012 mBio on Sur7) — none are DCV1-specific, so they are used as background only and not added as `supporting_text` (falcon file: quote-tokens are not validator-verified per project guidance).
</content>
</invoke>

## 2026-09-21 full-gene re-review

All8 original source assertions preserved. Actual PTHR28013 v19 root PTN001997363 has PM/division-site/growing-tip IBDs and lies above exact DCV1 leaf PTN001997377. No loss found. One donor is not weak evidence, and a nuclear-envelope pool is not proof of PM exclusion. Both PM rows and division/tip rows are UNDECIDED pending full source and target-context adjudication. GO:0035838 defines the end of an elongated cell; budding yeast cannot be excluded solely by its species name. Broad membrane restored ACCEPT. SGD nuclear-envelope IDA PMID:33002606 retained ACCEPT because the location is coherent and source-specific; CC status does not make a term noncore.

The PMID:33002606 official cached abstract and PubMed record were checked. Full text could not be retrieved from publisher/author searches; a title about TOS7 is not evidence that DCV1 was untested. Citation uncertainty remains explicit and no wrong-gene assertion is made. The PMID:22042866 CDC28 screen phenotype is documented by UniProt but full target-specific evidence remains unverified, so its reference review was qualified. No molecular activity or cell-cycle participation was manufactured from viability necessity. Exact global/repository OpenScientist target checks were negative. Focused report registered for source imaging and secondary locations.

The complete existing Falcon output and its separate summary-table artifact were also read. It bases PM/Rim101 proposals on Sur7/Rim9 analogies, does not reconstruct the actual PAINT tree, and misses both PMID:33002606 and PMID:22042866. Its statement that no direct cell-biological characterization was found is a search limitation, not evidence against the curated nuclear-envelope experiment. It supplies no direct division-tip imaging or target pathway mechanism; the focused request therefore covers unresolved source evidence rather than duplicating a settled finding.


## Recovery PR follow-up (2026-09-22)

Restored readable GO/PMID/PTN identifiers in curation prose. For DCV1, core
localization cites the recorded UniProt topology and SGD-attributed observation;
the unrelated Rim101 report sentence no longer supports plasma-membrane location.
For YAR1, unanswered report questions are not positive evidence. For SSQ1, the
located Nop1 association remains recorded while its generic binding label is removed.
The annotation changes apply only to the relevant gene; no inherited location is
rejected solely from its best-characterized compartment.

## 2026-10-01 focused DCV1 IBA adjudication

Read the cached OpenScientist report for `secondary-membrane-division-site-and-tip-localization`
and fetched the report's new DCV1-specific primary lead, PMID:36601911. The PubMed
abstract directly reports that Dcv1 is uniformly plasma-membrane localized in
vegetative cells, becomes rear-localized rather than front/tip-localized in
pheromone-responding cells, and that `dcv1Δ` mislocalizes plasma-membrane lipids
and polarity/trafficking proteins.

Consequences for the three IBA rows are asymmetric:

- `GO:0005886 plasma membrane` is now accepted. The PTN001997363 plasma-membrane
  assertion is still on the exact DCV1 target path, and direct Dcv1-GFP imaging
  independently supports the same compartment.
- `GO:0035838 growing cell tip` is removed. The best budding-yeast polarized-growth
  state in the available evidence is the pheromone shmoo, and Dcv1 sits at the
  rear of those cells, opposite the pheromone receptor and growth front.
- `GO:0032153 cell division site` remains unresolved. PMID:36601911 resolves
  plasma membrane and shmoo-front exclusion, but it does not test bud-neck or
  cytokinesis-plane enrichment, so the fission-yeast-seeded IBA still needs a
  direct Dcv1/septin or Dcv1/Myo1 imaging test.

The SGD nuclear-envelope IDA from PMID:33002606 is retained. The full text is still
not cached, but a Tos7-focused title is not evidence of a wrong-gene annotation.
The new PM paper means the old accepted ND biological-process row is now unresolved:
Dcv1 has target-specific evidence for a mating front-rear polarity role, but the
full paper should be curated before proposing an exact BP term.

## ND re-check (2026-12-31)

- PubMed searched 2026-12-31 through E-utilities: (DCV1 OR YFR012W) AND (yeast OR cerevisiae), All Fields: 1 hit, PMID:36601911 (2023).
- Literature on S. cerevisiae Dcv1 identifies a biological process: dcv1 deletion mislocalizes polarity and trafficking proteins and plasma-membrane lipids in pheromone-responding cells, with defects in pheromone-gradient tracking and cell fusion (PMID:36601911). The SGD ND for BP dates from 2013, so it is stale (nd_case STALE) and the row is REMOVE, replacing the earlier UNDECIDED. The specific process term (polarity establishment in mating, or cell fusion) is left for curation from the full text.
