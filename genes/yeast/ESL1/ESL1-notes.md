# ESL1 (YIL151C, P40456) — curation notes

Journal of research for the AI GO-annotation review of *Saccharomyces cerevisiae* ESL1.
All assertions carry inline provenance. Where a claim is about the paralog ESL2 or the
ESL1/ESL2 pair jointly, that is stated explicitly.

## Identity and domain architecture (from UniProt P40456 + primary literature)

- Standard name **ESL1** = "EST/SMG-like protein 1"; systematic name **YIL151C**; SGD:S000001413.
  1118 aa, 128.7 kDa. UniProt evidence level 1 (protein level). [UniProt P40456]
- Named by Lai et al. 2013, which is the ONLY dedicated functional study of this gene.
  ESL = "EST/SMG-like". The paralog is **ESL2 = YKR096W** (>70% similarity to ESL1 along
  the entire polypeptide). [source: PMID:23893744 "the previously uncharacterized yeast open reading frames Yil151c and Ykr096w, share >70% similarity with each other along their entire polypeptide sequence"]

### Domains
- **PIN (PilT N-terminus) endonuclease domain**, C-terminal. UniProt annotates a PINc
  domain at residues **947–1087** (ECO:0000255, sequence-analysis). InterPro IPR002716
  (PIN_dom); Pfam PF13638 (PIN_4); SMART SM00670 (PINc). [UniProt P40456]
- **14-3-3-like "Est-one-homology" (EOH) domain**, central. Not given explicit FT
  coordinates in UniProt, but described by the primary paper. [source: PMID:23893744 "these two proteins also share extensive similarity ... with human hEST1A/B and Drosophila and Caenohabditis elegans SMG5/6 proteins ... encompassed the region corresponding to the 14-3-3–like Est-one-homology domain (45–51% similarity ...) and the C-terminal PIN endonuclease domain (49–53% similarity ...)"]
- The four acidic catalytic residues of the PIN domain are **conserved** in Esl1/Esl2.
  The ESL1 "nuclease-dead" allele used in the paper carries **D952N and E982Q** (two
  substitutions); the ESL2 nuclease-dead allele carries a single D1123N substitution.
  [source: PMID:23893744 "complete conservation of four critical D/E residues required for nuclease activity of the PIN-domain proteins"] [source: PMID:23893744 "The esl1-nd mutant carries two amino acid substitutions (D952N and E982Q) while the esl2-nd mutant carries a single amino acid substitution (D1123N)"]
- InterPro family assignment: **IPR045153 Est1/Ebs1-like**; PANTHER PTHR15696 (SMG-7 /
  telomerase-binding protein EST1A family). [UniProt P40456 DR lines]
- N-terminal ~1–119 region is disordered (MobiDB-lite); phosphoserines at S170 and S190
  from large-scale phosphoproteomics. [UniProt P40456 FT lines; ECO:0007744|PubMed:18407956]

### IMPORTANT: the task brief's "GRAM/VASt lipid-transfer domain" description is WRONG
The UniProt record and the primary literature both establish ESL1 as a **PIN-domain +
14-3-3-like (EOH) protein of the Est1/SMG family** — there is no GRAM domain, no VASt
domain, and no evidence for lipid binding or lipid transfer. I proceeded on the basis of
the actual UniProt/primary-literature evidence, not the brief's mischaracterization.

## What is KNOWN about ESL1 (experimental, from Lai et al. 2013, PMID:23893744)

All functional data come from a single paper studying esl1Δ, esl2Δ single mutants and
esl1Δ esl2Δ double mutants (and nuclease-dead alleles). Most phenotypes are reported for
the *pair* and are stronger in the double mutant, indicating **functional redundancy**
between ESL1 and ESL2. ESL1-specific single-mutant results are called out below.

1. **NOT NMD; NOT telomere maintenance.** Despite structural orthology to metazoan
   hEST1A/B (SMG5/6), esl1Δ, esl2Δ and esl1Δ esl2Δ mutants have wild-type telomere
   length, normal senescence/ALT kinetics (with est2Δ), normal subtelomeric silencing
   (5-FOA), no TERRA accumulation, and no accumulation of NMD substrates (ade2-1;
   unspliced pre-CYH2). [source: PMID:23893744 "Esl1 and Esl2 were not involved in nonsense-mediated mRNA decay or telomere maintenance pathways"] [source: PMID:23893744 "ESL1 and ESL2 do not seem to have NMD-related functions"] [source: PMID:23893744 "Esl1 and Esl2 are not required for telomerase-dependent or alternative telomere maintenance mechanisms"]
   → The NMD substrate assays directly support removing the IBA-propagated NMD
     annotation (GO:0000184). The telomere-maintenance assays indirectly challenge,
     but do not directly negate, the IBA-propagated telomerase holoenzyme complex
     (GO:0005697), telomeric DNA binding (GO:0042162), and telomerase RNA binding
     (GO:0070034) annotations.

2. **Environment-sensing adaptive gene expression.** esl1Δ esl2Δ deregulate ~50–53
   transcripts (≥2-fold) — hexose transporters (HXT3/6/7), hexokinase HXK1, MAL genes,
   JEN1, glycogen genes (GPH1, PGM2), and one-carbon/glycine-regulon genes (GCV1/2/3,
   SHM2, ADE17) — in the direction *opposite* to the environmentally appropriate
   response. [source: PMID:23893744 "absence of Esl1 and Esl2 led to more than two-fold deregulation of ∼50 transcripts, most of which were expressed inversely to the appropriate metabolic response to environmental nutrient supply"] [source: PMID:23893744 "esl1Δ esl2Δ double mutants may have a defect in adapting the expression of hexose and one-carbon metabolism genes to environmentally appropriate requirements"]

3. **Genetic interaction with the Rim101 pH-sensing pathway.** esl1Δ esl2Δ is synthetic
   sick with rim8Δ and dfg16Δ (the arrestin-like adaptor and GPCR of the Rim101 pathway),
   and ESL2 interacts with RIM9/RIM13/RIM20 in an independent screen — supporting a role
   parallel to Rim101 in environmental adaptation. [source: PMID:23893744 "esl1Δ esl2Δ double mutants were synthetic sick with null mutations for Rim8 and Dfg16, which form the environmental-sensing complex of the Rim101 pH response gene expression pathway"]

4. **Genome-stability / stress phenotypes (pair; some nuclease-dependent).** esl1Δ esl2Δ
   show elevated mitochondrial-genome instability (petite formation) and altered
   sensitivity to genotoxins (better on bleomycin/HU, worse on adriamycin). Bleomycin
   resistance is phenocopied by nuclease-dead alleles, implicating the PIN catalytic
   residues in *this* phenotype. [source: PMID:23893744 "ESL1 and ESL2 contribute to maintenance of mitochondrial genome stability"] [source: PMID:23893744 "the nuclease-dead mutants phenocopied the bleomycin sensitivity of the esl1Δ or esl2Δ mutants"]

5. **Synthetic interaction with trf4Δ** (TRAMP-complex poly(A) polymerase); esl1Δ esl2Δ
   deregulate neighboring CUTs/SUTs — but this CUT/SUT change is **nuclease-independent**
   and not directly coupled to the coding-gene changes. [source: PMID:23893744 "loss of Esl1 and of Esl2 lead to impaired genetic fitness with trf4Δ, rim8Δ, and dfg16Δ"] [source: PMID:23893744 "these changes in transcript levels were again independent of Esl1 and Esl2 nuclease domain integrity"]

### ESL1-specific vs pair
- Single-mutant SGA hits attributed to **esl1Δ alone**: synthetic sick with FUS3, DAL81,
  SNX4, and synthetic lethal with TRF4. [PMID:23893744 Table 2]
- Telomere/NMD assays and drug-sensitivity trends were tested on esl1Δ single mutants and
  were negative/weaker than the double mutant. The transcriptome (microarray) and most
  synthetic-sick tetrad validations were done on the **double** mutant, so the ~50-gene
  expression signature is a *joint* ESL1+ESL2 phenotype, not proven ESL1-alone.

## What is NOT known (knowledge gaps)
- **Direct molecular activity of ESL1 is undetermined.** The PIN domain has intact
  catalytic residues, but no biochemical assay of Esl1 (or Esl2) endoribonuclease
  activity has been reported; the key transcriptome phenotype is *largely
  nuclease-independent*. So RNA-endonuclease activity is domain-*suggestive* but unproven
  for ESL1. [source: PMID:23893744 "all other PIN domain-containing proteins characterized to date exert ribonuclease activity in vitro and/or in vivo"] [source: PMID:23893744 "Esl1 and Esl2 may regulate the expression of the altered transcripts in a largely nuclease-independent manner"]
- **Direct RNA/DNA/protein substrates and partners of ESL1 are unknown.** The only
  reported physical interaction motivating the study is a two-hybrid hit with Mdt1/Pin4
  (Uetz et al. 2000, via the paper); no direct target of the EOH or PIN domain is
  established. [source: PMID:23893744 "a large-scale two-hybrid screen (Uetz et al. 2000) had found it to interact with two uncharacterized ... open reading frames"]
- **Mechanism linking ESL1 to nutrient/pH-adaptive gene expression is unknown** —
  whether it acts on mRNA stability, transcription, or the Rim101 axis, and whether the
  EOH 14-3-3-like domain mediates a regulatory protein-protein interaction (as in
  metazoan SMG5/6→UPF1) is undetermined. [source: PMID:23893744 "provide a basis for future investigations into the detailed mechanisms by which they exert this function"]
- **Redundancy vs ESL2 and ESL1-specific role.** Almost all phenotypes are stronger in
  esl1Δ esl2Δ; the individual, non-redundant contribution of ESL1 is not resolved.
- **Subcellular localization of Esl1 protein not experimentally reported** (no CC data in
  UniProt beyond ND; metazoan orthologs are nucleocytoplasmic but this was not tested for
  Esl1).

## Existing GOA annotations — assessment summary
| GO term | aspect | evidence | verdict |
|---|---|---|---|
| GO:0000184 NMD | BP | IBA | REMOVE — scoped target-specific conflict from two NMD-substrate assays vs an upf1 control (PMID:23893744) |
| GO:0005697 telomerase holoenzyme complex | CC | IBA | UNDECIDED — maintenance phenotypes do not assay physical holoenzyme incorporation |
| GO:0042162 telomeric repeat DNA binding | MF | IBA | UNDECIDED — maintenance phenotypes do not directly assay Esl1 DNA binding |
| GO:0070034 telomerase RNA binding | MF | IBA | UNDECIDED — maintenance phenotypes do not directly assay Esl1 RNA binding |
| GO:0003674 molecular_function (root) | MF | ND | KEEP_AS_NON_CORE (ND placeholder) |
| GO:0005575 cellular_component (root) | CC | ND | KEEP_AS_NON_CORE (ND placeholder) |
| GO:0008150 biological_process (root) | BP | ND | ACCEPT — retained while the direct step underlying the double-mutant phenotypes remains unresolved |

The four IBA annotations are phylogenetic propagations from PTN000403280. The cached PAINT
export seeds the NMD IBD from seven descendants across plants, flies, human, nematode,
zebrafish and yeast, so `SGD:S000002614` (EBS1) is not a single-donor reason to distrust
the ancestral placement, and the Esl1/Ebs1 subfamily split is not a validity test of that
IBD. ESL1 descends from the positive PTN000403280 node; the NMD `REMOVE` rests only on the
target-specific Lai et al. 2013 result that single and double esl mutants do not accumulate
the two tested NMD substrates (`ade2-1`, `pre-CYH2`) relative to an `upf1` control. The same
paper also tested telomere-length, senescence, subtelomeric-silencing and
telomeric-transcript phenotypes; those are relevant negatives, but they do not directly
measure Esl1-TLC1 RNA binding, Esl1-telomeric DNA binding or Esl1 telomerase-holoenzyme
association.

## Deep research (falcon)
`ESL1-deep-research-falcon.md` was generated (Edison, 21 citations, ~29 min). It is
**literature-limited**: falcon could NOT access the key functional paper (Lai et al. 2013)
and therefore relies on domain/family inference (PIN + TPR-like/EOH, Est1/Ebs1-like
family) and on the paralogs Est1/Ebs1. It correctly flags ESL1 as poorly characterized and
notes the mammalian ESL1 = E-selectin ligand 1 (GLG1) name clash (irrelevant to yeast
YIL151C). It does not contradict this review; because it lacked the primary paper, its
inferential telomere/NMD framing is superseded by the direct experimental exclusion of
those functions in Lai et al. 2013, which I read in full. No falcon-only claims were
imported into the review.

## References consulted
- PMID:23893744 — Lai et al. 2013, G3. Primary functional study (full text cached). HIGH.
- UniProt P40456 (ESL1_YEAST) — domain architecture, family, PTMs.
- ESL1-goa.tsv — GOA annotation set.
- ESL1-deep-research-falcon.md — provider deep research (literature-limited; see above).

## Full-gene rereview, 2026-09-20

All nine input rows were assessed; seven GOA rows and all source fields are preserved. The two authored NEW process assertions (regulation of gene expression; cellular response to nutrient levels) were withdrawn. Their former rationale was alignment with core terms. The primary double-mutant transcriptome and genetic data establish physiological effects, but do not identify the step performed by Esl1, and the user requires participation evidence for NEW. These findings remain in the biological description, references and suggested questions. The speculative custom PIN-domain-dependent regulatory MF proposal was also withdrawn; most tested transcript effects were nuclease-independent. No gene-process assertion was invented to eliminate an empty MF slot or a validation warning. No matching GO-CAM target entry was found.

The full text of Lai et al. [PMID:23893744](https://doi.org/10.1534/g3.113.006924) was read, including methods and Figures 2–6. Figure 2 measures ade2-1 and pre-CYH2 RNA abundance against upf1-null positive controls in single and double esl deletions. These direct NMD-substrate negatives support the retained REMOVE for canonical NMD under the tested conditions; they do not prove every substrate or condition negative. Telomere assays instead measure length, senescence/alternative lengthening, subtelomeric silencing and transcript abundance. They do not measure Esl1–DNA or Esl1–TLC1 binding or physical holoenzyme membership. The three corresponding REMOVE calls become UNDECIDED: relevant physiological negatives create an indirect conflict with the inherited function, but do not establish molecular or complex loss. Root has requested a neutral focused adjudication; no duplicate was launched.

The actual PANTHER tree was retrieved by POST for PTHR15696. Accession P40456 is explicitly leaf PTN007651903 below ancestral PTN000403280. Related IRD node PTN008560932 is outside this lineage. Its NOT rows mention the same root as their evidence and must not be mistaken for target-lineage losses. Exact path and target/ancestral rows are retained in [ESL1-paint-lineage.json](ESL1-paint-lineage.json) and interpreted in [the lineage note](ESL1-paint-lineage.md).

The complete Falcon report was read and added to references with its substantive limitations: it explicitly lacked the dedicated Lai paper, incorrectly treated Esl1 as the only yeast PIN-bearing EST/SMG family member, and framed NMD/telomere roles largely by analogy. Primary target data supersede that omission; the report remains useful for comparative domains and for distinguishing conserved architecture from assayed nuclease activity. Exact cache searches found no OpenScientist report for ESL1/YIL151C/P40456. Gene-specific abundance and phosphorylation findings formerly quoted as primary-paper text actually originate in UniProt; their attribution was corrected, and the two primary caches are explicitly marked abstract-only.

Description, core narrative and knowledge gaps now avoid categorical loss of all NMD/telomere-related molecular functions. All source fields and quoted supporting text were checked.


## Focused OpenScientist incorporation, 2026-09-20

Read the full telomerase-association report, HTML rendition and all three CSV artifacts. Its recommendations exceed its evidence: IBA-only is not an annotation failure, zero STRING experimental score is not a negative assay, and identical database scores do not trace the database source. The sequence matrix lacks executable code, sequence versions and aligned sequences; neither its reported global identity nor an uninspected subfamily name establishes interface loss. The positive IBD PTN000403280 is an actual ancestor of P40456/PTN007651903, and the related loss node is outside that lineage. NMD-substrate negatives cannot refute a separate binding/complex function by analogy.

The report explicitly did not read primary full texts. Newly fetched [PMID:22544908] Fig.4 and assay Results establish purified KlEst1–Ter1 UV crosslinking despite failed EMSA, not an Esl1 negative. The previously reviewed full target paper [PMID:23893744] tests telomere outcomes, not physical Esl1 binding or complex incorporation. Retain UNDECIDED for all three telomerase assertions and record an expert/interface or direct-assay follow-up. No repeat OpenScientist call, no new process/nuclease term, and no change to the scoped canonical-NMD judgment.

## 2026-10-01 current-GOA / IBA review

- Refreshed ESL1 from current UniProt/GOA before editing. Current GOA still has
  the same seven live rows: four `PANTHER:PTN000403280` IBA transfers plus the
  three SGD ND root placeholders. No new current-GOA rows appeared and no
  historical source signatures needed retirement.
- Checked `interpro/panther/PTHR15696/PTHR15696-paint.tsv`. The four live IBA
  rows remain rooted at `PANTHER:PTN000403280`. The NMD row remains a
  target-specific conflict because Lai et al. tested `ade2-1` and `pre-CYH2`
  RNA accumulation against an `upf1` control, while the three telomerase
  association/binding rows remain `UNDECIDED` because the target telomere
  phenotypes do not directly assay Esl1 binding or complex incorporation.
- Backfilled deterministic `supporting_entities` from current GOA onto the four
  IBA rows. The extra donor accessions do not change the IBA assessment: the
  review is about PTN000403280's placement above P40456, not the extant donor
  count.
- UniProt v157 no longer carries the `GO:0000184` NMD cross-reference, but the
  row remains live in GOA and the cached PAINT export re-dated the NMD IBD to
  2026-08-28, so this was recorded as a UniProt-side xref difference rather
  than a retired source assertion.
- Searched recent literature for exact yeast ESL1/YIL151C/Est1-SMG updates and
  found no newer ESL1-specific primary paper after Lai et al. A newer broad
  paralog-abundance/localization resource lists the ESL1-ESL2 pair, but does
  not justify a new GO row or a change to the open molecular-mechanism gaps.
