# GPR139 (human, Q6DWJ6): does it have G protein-coupled opioid receptor activity (GO:0004985)?

Hypothesis slug: `function-hypothesis-go-0004985`
Source: `genes/human/GPR139/GPR139-ai-review.yaml`, `existing_annotations[10].function_hypothesis`
Seed: GPR139 has G protein-coupled opioid receptor activity (GO:0004985), evidence IDA, reference PMID:40701991.

## Executive judgment

**Partially supported, and the term as stated is one level too broad.**

PMID:40701991 (Li et al. 2025, Nat Commun, PMC12287315) provides genuine IDA-grade evidence that human GPR139 combines with an endogenous opioid peptide and transmits the signal by activating a heterotrimeric G protein. That is exactly what the GO:0004985 definition asks for: "Combining with an opioid (any narcotic derived from or resembling opium), and transmitting the signal across the membrane by activating an associated G-protein." The definition carries no constraint on G protein class, on naloxone sensitivity, or on membership of the OPRM1/OPRD1/OPRK1/OPRL1 family, and GO already uses GO:0004985 outside that family (MRGPRX2 IDA PMID:28288109; NPBWR1 and NPBWR2 TAS PMID:7590751). So the Gq/11 coupling and naloxone insensitivity of GPR139 do not disqualify the term.

The problem is precision. Every opioid ligand demonstrated at GPR139 is prodynorphin-derived. Leu-enkephalin gave no competition in the same assay, ACTH and alpha-MSH bound only modestly without saturation, and beta-endorphin and morphine were not tested. GO:0038048 "dynorphin receptor activity" is a direct `is_a` child of GO:0004985 and matches the experiment exactly. Annotating to GO:0038048 preserves the opioid-receptor assertion through the ontology while dropping the unsupported implication that GPR139 responds to opioids as a class.

Three caveats bound the confidence. First, single lab, single paper, published 2025, no independent replication. Second, there is a 100-1000 fold disconnect between binding (Dyn A Ki 12-85 nM against [3H]-JNJ-63533054, Kd ~20 nM) and function (the authors' own words: "potency in the micromolar range", "Despite the high binding affinity of dynorphin to GPR139, it exhibits modest signaling potency"); most transducer assays were run at 40 uM peptide and the habenula calcium puff at 160 uM. Third, the only GPR139 structures (PMID:34916631) show a small, deeply buried hydrophobic pocket that also hosts docked L-Trp and L-Phe, which a 13-17 residue peptide cannot occupy, so the nanomolar radioligand competition is plausibly allosteric rather than orthosteric.

## Evidence matrix

Full table with context and limitation columns: `provenance/out/GPR139_GO0004985_evidence_matrix.csv` (11 rows).

| Citation | Evidence type | Stance | Claim tested | Key finding | Context | Confidence and limitations |
|---|---|---|---|---|---|---|
| PMID:40701991 | Direct assay: [3H]-JNJ-63533054 competition, FITC-Dyn A13 flow cytometry | Supports | GPR139 combines with dynorphin | Radioligand Kd ~20 nM; Dyn A peptides Ki 12-85 nM vs ~66 nM for JNJ-63533054. Leu-enkephalin does not compete; ACTH/alpha-MSH bind modestly, no saturation | HEK293T/17 membranes with human GPR139; also WT and Gpr139 KO mouse brain membranes | High for binding. Radioligand binding was "not completely abolished in Gpr139 KO" brain membranes, so the probe has off-target sites |
| PMID:40701991 | Direct assay: Calcium 5, CalFluxVTN BRET, 15-Galpha BRET fingerprint, NanoBiT arrestin | Supports | Ligand binding activates an associated G protein | 8 PDYN-derived peptides gave GPR139-dependent responses blocked by selective antagonist JNJ-3792165 and not blocked by naloxone; Dyn A ~70% efficacy vs JNJ-63533054; Gq/11 dominant; no beta-arrestin1/2 recruitment | HEK293 / HEK293T-17 heterologous expression, agonists at 10-40 uM | Functional potency micromolar, 100-1000x weaker than binding Ki. Transducer assays used 40 uM peptide |
| PMID:40701991 | Mutant phenotype (Gpr139 KO) plus native slice imaging and electrophysiology | Supports | The dynorphin response requires GPR139 in neurons | Dyn A17 evoked jGCaMP7s Ca2+ signals in WT medial habenula neurons, absent in Gpr139 KO slices and blocked by JNJ-3792165; optogenetic release of endogenous dynorphin from Pdyn+ NAc neurons gave JNJ-3792165-sensitive responses | Mouse MHb and NAc slices; n = 3-11 cells from 3-5 mice per group | Small n; puff application at 160 uM Dyn A17. Establishes receptor identity in situ |
| PMID:29599718 | Direct assay: [35S]GTPgammaS, Ca2+, [3H]JNJ-63533054 binding | Qualifies, removes a competitor | Are POMC peptides the peptide agonists of GPR139? | alpha-MSH and beta-MSH gave no Ca2+ mobilisation or GTPgammaS response to 30 uM; only 40% (ACTH) and 30% (beta-MSH) radioligand displacement at 30 uM | Membranes plus three stable GPR139 lines | Independent refutation of the main competing peptide-ligand claim, concordant with Li et al. |
| PMID:31132229 | Review | Qualifies | Pre-2025 endogenous agonist status | L-Trp, L-Phe and ACTH/alpha-MSH-related peptides were the proposed endogenous agonists; Gq/11 is the primary pathway | Human, rat, mouse CNS | Review level. Shows the opioid-ligand claim is new and not the historical consensus |
| PMID:34916631 | Structural (cryo-EM) | Qualifies | Can the GPR139 pocket hold a 13-17mer? | JNJ-63533054 sits in a small deeply buried hydrophobic pocket (I80 2x57, F85 2x62, F109 3x33, I112 3x36, L275 7x42) shared by docked L-Trp/L-Phe; an acidic wall of seven negatively charged residues on TM2/TM3/TM7 lines the entrance | Human GPR139 with miniGs/q and with Gi | No peptide-bound structure exists. The acidic vestibule suits a polycationic dynorphin, the deep subpocket does not, so the nM competition may be allosteric |
| PMID:32576659 | Direct assay | Qualifies | Transducer profile | GPR139 activates Gq/11 and Gi/o members, stimulates cAMP, inhibits GIRK, and counteracts MOR-mediated inhibition of MHb firing | HEK293T/17 reconstitution, mouse MHb | Independent lab confirmation that GPR139 signalling polarity is opposite to canonical opioid receptors |
| PMID:31416932 | Mutant phenotype and interaction | Competing interpretation | Is the GPR139-opioid link ligand-mediated or receptor-receptor? | GPR139 is coexpressed with MOR, binds MOR, inhibits MOR signalling to G proteins; Gpr139 deletion alters morphine analgesia, reward and withdrawal | C. elegans forward genetics, mouse, heterologous cells | Supports an anti-opioid role via protein-protein allostery, a distinct molecular function |
| PMID:41513185 | Structural/computational plus mutagenesis | Competing interpretation | Generality of orphan GPCR inhibition of MOR | GPR88 and GPR139 allosterically inhibit opioid activity through direct muOR interaction; GPR88-muOR contact maps to TM6 (Q298 6.49) | Striatal primary cultures, MD, mutagenesis | Reinforces that the GPR139-opioid connection already has a non-ligand mechanism GO should capture separately |
| QuickGO, UniProtKB:Q6DWJ6 (accessed 2026-12-20) | Database | Context | Current GO status of human GPR139 | 9 annotations. MF terms are GO:0004930, GO:0008188 and GO:0042802, all IEA. No GO:0004985 and no GO:0038048 | Human GPR139 | The proposed annotation would be the first experiment-backed MF for this gene |
| This analysis (Needleman-Wunsch, BLOSUM62, gap -11/-1) | Computational | Qualifies | Is GPR139 in the opioid receptor sequence family? | Identity to OPRL1 21.5%, OPRK1 21.4%, OPRM1 20.1%, OPRD1 19.1%; nearest human relative GPR142 at 30.7% | UniProt canonical human sequences | Class A background identity. The annotation must rest on ligand evidence and must not be propagated by IBA/ISS |

Computed provenance: `provenance/out/gpr139_pairwise_identity.csv`, figure `provenance/plot_1.png` (left panel, identity bars with the 25% background line; right panel, log-scale comparison of reported binding constants against the peptide concentrations actually used in each assay).

## GO curation implications

All items below are leads requiring curator verification. Full table: `provenance/out/GPR139_GO_decision_table.csv`.

| Term | Aspect | Verdict | Recommended action |
|---|---|---|---|
| GO:0004985 G protein-coupled opioid receptor activity | MF | Partially supported, less precise than the data | Do not add as the primary term. It is inherited automatically through `is_a` from GO:0038048 |
| GO:0038048 dynorphin receptor activity | MF | Supported, preferred | **Add: GPR139 `enables` GO:0038048, IDA, PMID:40701991** in place of GO:0004985 |
| GO:0038046 enkephalin / GO:0004979 beta-endorphin / GO:0038047 morphine receptor activity | MF | Not supported | Do not annotate. Record as explicit negative scope: Leu-enkephalin did not compete; beta-endorphin and morphine untested |
| GO:0008188 neuropeptide receptor activity | MF | Now experimentally supportable | Currently IEA. Subsumed by GO:0038048 through GO:0008528 and GO:0001653; optional to upgrade |
| GO:0007200 phospholipase C-activating GPCR signaling pathway | BP | Supported by new direct data | Add IDA from PMID:40701991 alongside the existing IBA (dynorphin-evoked Gq/11 Ca2+ release, abolished in Gpr139 KO MHb) |
| GO:0038003 G protein-coupled opioid receptor signaling pathway | BP | Supported on the written definition | The definition is ligand-based ("initiated by an opioid binding to its receptor"), so it fits. Flag for curator: the term is conventionally applied to Gi/o canonical signalling, and the GPR139 response is Gq/11 and naloxone insensitive |
| Negative regulation of opioid receptor signaling (BP) plus MOR interaction (MF/CC) | BP/MF/CC | Separate, well-supported function | Curate separately from PMID:31416932, PMID:32576659, PMID:41513185. Do not merge into the GO:0004985 decision |

If the review's prior action was to accept GO:0004985 IDA, that action is **too broad but not wrong**; narrow it to GO:0038048. If the prior action was to remove or reject the term, that is **too strong**; the ligand-based definition and the non-OPR precedents make an opioid-ligand MF defensible, and removal should be replaced by the narrower term.

A corollary that matters for downstream pipelines: GPR139 shares 19-22% identity with the four canonical opioid receptors, which is class A background. The annotation must not seed IBA or ISS propagation, either from the opioid receptor PANTHER family onto GPR139, or from GPR139 onto its paralog GPR142.

## Mechanistic scope

The function under test is immediate and molecular: a plasma-membrane GPCR binds an extracellular opioid peptide and, in the ligand-bound state, catalyses nucleotide exchange on an associated heterotrimeric G protein. Direct gene-product activity, demonstrated in PMID:40701991:

- Physical association with Dyn A 1-13 and Dyn A 1-17 and six other PDYN-derived peptides (radioligand competition, FITC-peptide surface binding on intact cells).
- Ligand-dependent activation of Gq/11 and some Gi/o members measured as Gbetagamma release kinetics, and intracellular Ca2+ mobilisation.
- Absence of beta-arrestin1 and beta-arrestin2 recruitment, which is a property of the receptor rather than a separate function.

Downstream, and therefore outside GO:0004985 or GO:0038048:

- Increased firing and Ca2+ transients in medial habenula neurons. Native validation of the MF, but the BP-level consequence.
- Blunting of MOR-mediated cAMP inhibition, with roughly tenfold potency loss for Dyn A13 at MOR when GPR139 is co-expressed. This is regulation of a second receptor and belongs in a negative-regulation BP term.
- Morphine analgesia, reward and withdrawal phenotypes in Gpr139 null mice (PMID:31416932), and the behavioural and psychiatric phenotypes in PMID:33479510. These are organismal outcomes inferred from loss of function and should not drive the MF call.
- The GPR139-MOR physical interaction (PMID:31416932, PMID:41513185) is a parallel, ligand-independent mechanism. It is the reason GPR139 was called anti-opioid before any opioid ligand was known, and conflating it with opioid receptor activity would double-count the same phenomenon under two mechanisms.

## Conflicts and alternatives

1. **Orthosteric versus allosteric competition.** Dyn A peptides displace a 350 Da radioligand with Ki 12-85 nM, yet activate with micromolar potency. The cryo-EM pocket (PMID:34916631) is too small for a 17mer. The simplest reconciliation is that dynorphin docks at the acidic extracellular vestibule and negatively modulates radioligand binding allosterically. The MF terms survive this reading, because activation in Gpr139 KO-validated neurons is still ligand-driven, but a curator should not infer orthosteric agonism.
2. **Radioligand off-target signal.** [3H]-JNJ-63533054 binding in brain membranes was reduced but not abolished in Gpr139 KO, and the paper notes JNJ-63533054 can activate KOR with low potency. Brain-membrane competition data therefore have a non-GPR139 component.
3. **Aromatic amino acids.** L-Trp and L-Phe act at the same buried pocket at physiological concentrations (PMID:31132229) and were explicitly not tested in PMID:40701991. If ambient L-Trp occupies the pocket in vivo, the relative weight of dynorphin signalling at GPR139 is unknown.
4. **POMC peptides.** The earlier ACTH/alpha-MSH deorphanisation is refuted by PMID:29599718 and by the weak non-saturable binding in PMID:40701991. This is a resolved conflict and it strengthens the dynorphin claim by elimination.
5. **Single-source risk.** The deorphanisation, the native-tissue validation and the mechanistic model all come from one group (Martemyanov lab), which also authored PMID:31416932 and PMID:32576659 and has a standing anti-opioid GPR139 model. No orthogonal lab has reproduced dynorphin binding at GPR139 as of this search.
6. **Species scope.** Binding and heterologous signalling used human GPR139; the KO validation used mouse. GO annotation is on the human protein, so the native-tissue arm is cross-species support, not direct human evidence.

## Knowledge gaps

| Gap | What was checked | Why it matters | What would resolve it |
|---|---|---|---|
| No independent replication of dynorphin binding or activation at GPR139 | PubMed searches on GPR139 opioid, GPR139 structure, GPR139 ligands; QuickGO annotation set for Q6DWJ6 | IDA from a single 2025 paper sets a ceiling on confidence for a claim that redefines a receptor's identity | A second laboratory reproducing [3H]-JNJ-63533054 displacement by Dyn A and Gq activation |
| Binding-versus-function gap unexplained | Extracted the paper's own EC50/Ki statements from PMC12287315 full text | Determines whether dynorphin is an orthosteric agonist or a vestibule-binding allosteric modulator, which changes how the MF should be phrased | Schild analysis, saturation binding of a labelled dynorphin rather than competition against a small molecule, and a peptide-bound cryo-EM structure |
| Is the activation site the same as the L-Trp/JNJ-63533054 pocket? | Read the pocket description in PMC8807744 | If dynorphin and aromatic amino acids compete for one site, physiological L-Trp could occlude opioid signalling | Mutate the buried pocket residues (I112 3x36, F109 3x33, W166/W170 ECL2) and the acidic wall (D84, E105, E108, D268) and test Dyn A versus L-Trp separately |
| Beta-endorphin, Met-enkephalin, endomorphins and morphine untested | Full-text scan of PMID:40701991 ligand panel | Decides whether the broad GO:0004985 or the narrow GO:0038048 is correct | A matched competition and Gq activation panel across all four endogenous opioid peptide families plus morphine |
| Human native-tissue evidence absent | Searched for human GPR139 tissue binding data | The GO annotation is on the human protein; all in situ validation is mouse | Dynorphin-evoked Ca2+ in human iPSC-derived habenular or GPR139-expressing neurons with GPR139 knockout control |
| Physiological dynorphin concentration at GPR139-expressing synapses | Noted assay concentrations (500 nM to 160 uM) | If GPR139 needs micromolar dynorphin, the opioid receptor role may be restricted to high-release conditions | Genetically encoded dynorphin sensor measurements of peak synaptic concentration in MHb and NAc |

## Discriminating tests

1. **Opioid peptide panel under one protocol.** Dyn A 1-8/1-13/1-17, Dyn B, big dynorphin, Met- and Leu-enkephalin, beta-endorphin, nociceptin, endomorphin-1/2 and morphine, each in competition binding and in a Gq BRET concentration-response at GPR139. This single experiment decides GO:0038048 versus GO:0004985 and tests the Leu-enkephalin negative result.
2. **Peptide-bound structure.** Cryo-EM of GPR139 with Dyn A 1-17 and a Gq mimetic. A density in the vestibule rather than the buried pocket would convert the competition result into allosteric modulation and would change the recommended MF phrasing.
3. **Pocket mutagenesis dissociation.** Test whether I112N, F109A, W166A (which abolish or shift small-molecule agonism, PMID:34916631) also abolish dynorphin activation. Separation of the two would place dynorphin at a distinct site.
4. **L-Trp occlusion.** Dyn A concentration-response at GPR139 in the presence of 10-100 uM L-Trp. Rightward shift indicates competition at a shared site and quantifies how much opioid signalling survives in vivo.
5. **Labelled-dynorphin saturation binding** on GPR139 membranes and on Gpr139 KO brain membranes, replacing the [3H]-JNJ-63533054 competition. This removes the off-target component that persists in KO membranes.
6. **Orthogonal genetic control in situ.** Repeat the MHb Ca2+ imaging with acute conditional Gpr139 deletion or rescue in KO, at Dyn A concentrations below 1 uM, to close the gap between the 160 uM puff and the 500 nM firing experiment.
7. **Pdyn knockout.** If GPR139 is a physiological dynorphin receptor, Pdyn null mice should phenocopy part of the Gpr139 null anti-opioid phenotype in morphine analgesia and withdrawal.

## Curation leads (require curator verification)

**Candidate action change.** Replace the seed term with the child term:
`GPR139 (UniProtKB:Q6DWJ6) enables GO:0038048 (dynorphin receptor activity), evidence IDA, reference PMID:40701991.`
Keep GO:0004985 only as the inherited parent, not as an asserted annotation.

**Candidate additional annotations.**
- `GPR139 involved_in GO:0007200 (phospholipase C-activating GPCR signaling pathway), IDA, PMID:40701991` (currently IBA only).
- `GPR139 involved_in GO:0038003 (G protein-coupled opioid receptor signaling pathway), IDA, PMID:40701991`, flagged for GO editorial review because the term is conventionally used for Gi/o canonical signalling.
- Separate curation of the MOR-allosteric function from PMID:31416932, PMID:32576659 and PMID:41513185 as a negative-regulation BP plus a receptor-complex CC. Avoid "protein binding" as the endpoint here; the supported statement is inhibition of MOR G protein signalling through direct interaction.

**Candidate references with exact snippets to verify.**

| PMID | Snippet to verify in the source | Use |
|---|---|---|
| 40701991 | "By conducting a screen of a custom library of neuropeptides, we found that orphan receptor GPR139 binds to and is activated by a series of dynorphin peptides." | Primary support for binding plus activation |
| 40701991 | "In this study we report the identification of a receptor for the opioid peptide dynorphin." | Supports GO:0038048 specifically |
| 40701991 | "Unlike other opioid receptors, GPR139 couples to Gq/11 and avoids beta-arrestin, providing excitatory signaling that homeostatically scales the inhibitory response of neurons to dynorphin." | Transducer scope; justifies not inheriting Gi/o assumptions |
| 40701991 (full text) | "These studies revealed the highest affinity was for Dyn A peptides with Ki in the 12-85 nM range, similar to the ~66 nM Ki of JNJ-63533054 in the same assay" | Affinity values for the annotation note |
| 40701991 (full text) | "Despite the high binding affinity of dynorphin to GPR139, it exhibits modest signaling potency." | The potency caveat, in the authors' own words |
| 40701991 (full text) | "We detected no responses in Gpr139 KO slices, indicating that Dyn A17 selectively engages GPR139 to produce Ca2+ signal." | Native-tissue receptor identity |
| 40701991 (full text) | "These studies revealed no competition from Leu-enkephalin" | Negative scope that argues for the narrow term |
| 29599718 | "In three different host cell lines stably expressing GPR139, alpha-MSH, and beta-MSH did not stimulate calcium mobilization in contrast to L-Trp, JNJ-63533054, and TC-09311." | Removes the competing POMC ligand claim |
| 31416932 | "GPR139 is coexpressed with MOR in opioid-sensitive brain circuits, binds to MOR, and inhibits signaling to heterotrimeric guanine nucleotide-binding proteins (G proteins)." | Separate MOR-allosteric function |
| 34916631 | "The docking results showed that l-Trp and l-Phe share binding site in the buried pocket of JNJ-63533054." | Structural constraint on the orthosteric site |

**Suggested questions for the curator.**
1. Does GO intend GO:0004985 to be purely ligand-based, given the MRGPRX2 and NPBWR1/2 precedents, or should a non-Gi/o receptor get a distinct child term?
2. Should a new term for non-canonical, Gq-coupled opioid peptide signalling be requested, or is GO:0038003 adequate?
3. Is one lab's deorphanisation sufficient for a non-IEA MF on a gene that currently has no experimental MF annotation, or should the annotation wait for replication?

**Suggested experiments.** See the discriminating tests above; tests 1 and 2 are the highest value per unit effort for settling the term choice.

## Limitations of this report

Searches used PubMed and Europe PMC/NCBI BioC open-access full text. The full text of PMID:40701991 was read programmatically (PMC12287315, 67,509 characters); supplementary figures were not accessible, so supplementary values are quoted only where the main text states them. The GPR139 cryo-EM paper was read as PMC8807744 main text; no coordinates were downloaded and no docking was performed, so all structural statements are quotations from that paper rather than my own structural analysis. The only computation I ran myself is the pairwise sequence identity in `provenance/out/gpr139_pairwise_identity.csv` and the figure in `provenance/plot_1.png`. Local `*-bioinformatics` analyses in the AI Gene Review repository were not consulted.
