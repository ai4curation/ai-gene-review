# ADAM9 research and curation notes

## Scope and provenance — 2026-12-08

Human ADAM9 is HGNC:216, UniProt Q13443 (819 amino acids), with native alternative products Q13443-1 and Q13443-2. The ClinGen project records autosomal recessive ADAM9-related retinopathy (MONDO:0800398), Definitive, assertion CGGV:assertion_c648ec73-186d-4680-93ea-29f5fdf91812-2022-09-01T160000.000Z. This disease association motivates review; it does not independently establish a GO molecular function or process.

Native `just fetch-gene human ADAM9` seeded 70 annotations. The complete native annotation identities, evidence, references, support entities and alternative products are preserved. No new gene-product-to-term relation is inferred from a disease phenotype. The default Falcon deep-research attempt failed authentication; the Perplexity-lite fallback failed with insufficient quota (HTTP 401). No provider report was generated. This journal documents manual primary-source research instead.

The coordinator is the sole writer in the registered Orca worktree `clingen-eif2b1-recovery-20261027`, on branch `cmungall/clingen-adam9-20261208`. Read-only annotation and synthesis helpers return proposals for coordinator assessment; they do not write to the Git index. The retained Python runtime is reused without installation or synchronization. Existing immutable source caches are materialized from retained Git before fetching missing sources. The shared PTHR11905 family member CSV is reused byte-for-byte from retained ADAM22 head f95d5bebc95e77f091dab82d92d6cda2829e9b17 (PR #7973), SHA-256 7f1f662bf2044919562da740eab66f2cee2b19c6debc9670c283410fe0789cdf. The family metadata remains the version at the ADAM9 base commit. Family membership is context, not a substitute for target-specific function.

## Mechanistic synthesis

ADAM9 combines an extracellular zinc-dependent protease domain and disintegrin/cysteine-rich adhesion regions. The principal isoform is a type-I membrane protein; the native UniProt record also records a secreted splice isoform, with a caution that its premature stop may lower expression through nonsense-mediated decay. Specific activity should not be assigned equally to the two isoforms without evidence. Prodomain processing, catalytic activity and recruitment through cytoplasmic interaction motifs are distinct aspects of the protein.

Human-cell experiments support membrane anchorage and the catalytic domain in ADAM9-dependent ACE shedding (PMID:22480688). ADAM9 can also release the extracellular part of ADAM10 (PMID:19213735), changing the amount of ADAM10 retained at the membrane (PMID:21956108). That mechanism does not make ADAM9 the physiological constitutive APP alpha-secretase: full-text PMID:20676056 identifies ADAM10 as necessary in the tested human cell lines and primary mouse neurons, while ADAM9 knockdown did not reproduce the ADAM10 phenotype. Early recombinant or overexpression results are retained in their experimental contexts.

The disintegrin region binds integrins, including alpha-v/beta-5 in adhesion experiments and several beta-1-containing integrins in renal-cell assays (PMIDs:11162558,15361064). The integrin ligand function is distinct from catalytic shedding. In keratinocytes, the adhesive domain engages beta-1 integrin and affects ERK, MMP-9 secretion and motility in a substrate-dependent setting (PMID:17704059). Altering cell attachment to collagen or laminin does not by itself demonstrate physical ADAM9–matrix binding. The relevant experiments and available full text must decide those annotation actions.

## Retinal evidence and limits

PMID:19409519 established recessive human null variants and an early defect at the photoreceptor outer-segment/RPE interface in mice. Its proposed integrin and extracellular-matrix mechanisms were hypotheses. The 2026 primary study PMID:41642651 found that Adam9-null mouse retinas retained early photoreceptor responses and outer-segment renewal despite separation from the RPE; elongated RPE pseudopods bridged the gap. Later degeneration and impaired renewal were age dependent. These results support a role in maintaining the interface but do not identify a cleavage substrate or show that ADAM9 executes phototransduction or phagocytosis.

PMID:35163068 studied high-glucose-treated human ARPE-19 cells. miR-126 perturbation linked ADAM9 abundance, soluble MerTK and outer-segment uptake. The methods do not directly isolate ADAM9 catalytic activity with a purified cleavage assay or ADAM9-specific catalytic rescue. This is a candidate regulatory mechanism in a cultured-cell stress setting, not proof that MerTK cleavage explains the recessive null retinal disorder. No phagocytosis annotation or extra core is proposed on this basis.

## Ontology and evidence handling

The cached `gocams/index.tsv` contained no ADAM9 or Q13443 match at the inspected base. No NEW process annotation is proposed. Native GOA includes obsolete integrin-mediated adhesion terms. Their native ids and labels stay intact; any replacement in the review must use verified current terms and the actual adhesion endpoint. Full-text availability is recorded per cached publication; an abstract can establish its explicit result but cannot justify assertions that unobserved experiments were absent.

The action policy comes from the direct user message headed `# AGENTS.md instructions for /Users/cjm/orca/workspaces/ai-gene-review/aigr-mendelian` in this curation conversation, not from reading a checked-in AGENTS symlink. The message directs use of a holistic synthesized picture of gene function and MODIFY for a more specific supported term. Specific refinements may therefore use independently corroborating primary evidence while retaining original provenance. Supported generic interaction claims without a justified specific function remain non-core under the standing campaign instruction; inaccessible or unresolvable claims remain UNDECIDED. These are the scoped instructions used for this session, not a new repository-wide policy.

## Checkable source excerpts

- [PMID:22480688](https://pubmed.ncbi.nlm.nih.gov/22480688/): "ADAM9 requires both membrane anchorage and its catalytic domain to shed ACE."
- [PMID:19409519](https://pubmed.ncbi.nlm.nih.gov/19409519/): "Our findings could suggest a defect in adhesion at the POS-RPE interface"
- [PMID:41642651](https://pubmed.ncbi.nlm.nih.gov/41642651/): "photoreceptors function normally and maintain a normal rate of outer segment renewal prior to the onset of their degeneration."
- [PMID:35163068](https://pubmed.ncbi.nlm.nih.gov/35163068/): "Our data demonstrate that the rise in sMer detection is correlated with the increase in ADAM9 expression"


### ADAM9 rows40–69 evidence follow-up

QuickGO confirms GO:0033627/0033630/0033631 are obsolete because adhesion is no longer classified by its mediator. No automatic replacement was returned; native IDs remain intact. The review replacements preserve supported adhesion, with actual cell–cell contacts independently corroborated by PMID:21135106. Its human melanoma silencing and murine Adam9-null fibroblast arms are distinguished. Target-self PAINT WITH/FROM is not circular; no unsupported node-placement criticism is made.

Q61072 donor trace: PMID:10825303 for migration and adhesion; PMID:9857183 for stimulus-coupled shedding; PMID:16311053 for glucocorticoid response. The last paper directly studies human LSaOS dexamethasone and TNF-alpha responses separately from mouse differentiation.

PMID:15361064 indexed original publisher Methods/Results/Discussion pp.461,463,466–467 were inspected (https://portlandpress.com/biochemj/article-pdf/385/2/461/717139/bj3850461.pdf#page=6). Murine ADAM9 constructs, human HEK293 adhesion assays and rat renal-lysate integrin recovery establish integrin-mediated modulation of cell adhesion to matrix. This supports the row61 integrin-binding replacement, consistent with independently audited collagen row19. The native cache remains abstract-only; no full PDF was downloaded or overwritten.

PMID:17704059 indexed original Fig.1/Results (https://www.jbc.org/article/S0021925820598566/pdf#page=4) establishes differentiation-associated expression, not a demonstrated differentiation mechanism. Its online-only excerpt uses supporting_text_fulltext. Separate exact cached quotes support adhesion, ERK/MMP9 and presentation-dependent keratinocyte motility.

PMID:23437250 full Figs.7–8 concern melanoma migration and HB-EGF processing, not ADAM10. PMID:19213735 independently distinguishes ADAM9/15 ectodomain cleavage from presenilin/gamma-secretase intracellular-domain release.

Unresolved: physiological interpretation of manganese/calcium-dependent adhesion conditions (44/67), a distinct monocyte-activation assay (59), and the exact ADAM9 protein entry in PMID:23533145 Supplemental Table2 (68). Full-paper availability was not mistaken for access to its gene-specific supplementary row.

## Source-specific online access

The native publication caches remain unchanged, including their abstract-only flags. For PMID:12952982, the original article copy at https://www.academia.edu/106069886/PACSIN3_Binds_ADAM12_Meltrin_%CE%B1_and_Up_regulates_Ectodomain_Shedding_of_Heparin_binding_Epidermal_Growth_Factor_like_Growth_Factor was inspected: Methods and Figure 7 test human ADAM9 cytoplasmic tail with PACSIN3, whereas detailed domain mapping and cellular regulation concern ADAM12. The original PMID:10531379 provenance for the PACSIN3 row remains untraced; its binding claim is retained using independent evidence. PMID:15280379 Figure 9 (https://www.jbc.org/article/S0021925820726657/pdf#page=8) supports the Eve-1c/d interactions. Brief online-only quotes are explicitly separate from cached excerpts.

Indexed original PMID:15361064 Methods and Results (https://pmc.ncbi.nlm.nih.gov/articles/PMC1134717/ and publisher pages 461, 466–467) identify murine ADAM9 constructs expressed in human HEK293 cells and rat kidney cortical lysates for integrin capture. Cell adhesion to matrix substrates is distinct from isolated ADAM9 binding to those substrates. Direct PDF opening failed, but indexed original experimental passages were available to the reviewers. Human keratinocyte experiments independently support the integrin function.

## Completed annotation assessment

All 70 native contexts and two alternative products are preserved. Actions: 23 ACCEPT, 21 KEEP_AS_NON_CORE, 16 MODIFY, 9 UNDECIDED, 1 MARK_AS_OVER_ANNOTATED. Two distinct core functions summarize metalloprotease-dependent ectodomain shedding and integrin-ligand adhesion. No NEW annotation is proposed. UNDECIDED entries retain their specific evidence-access or mechanistic limitations.


## Review follow-up — 2026-12-09 UTC

The current assessment has 23 ACCEPT, 20 KEEP_AS_NON_CORE, 17 MODIFY,
9 UNDECIDED and 1 MARK_AS_OVER_ANNOTATED. All 70 native annotation identities,
two alternative products, two core functions and existing quote strings remain
unchanged; no NEW annotation is added.

The extracellular-region annotation remains ACCEPT. Live official
[QuickGO](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0005615)
and [AmiGO](https://amigo.geneontology.org/amigo/term/GO:0005615) checks confirm
that GO:0005615 is obsolete and replaced by GO:0005576. Its reason now focuses
on direct secretion of the short human ADAM9s isoform from transfected COS
cells (PMID:12054541), without implying secretion of the membrane-anchored
long product.

Native row 35 (zero-based index; PMID:15361064) is refined to
[GO:0001953 negative regulation of cell-matrix adhesion](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0001953).
Murine ADAM9 constructs expressed in human HEK293 cells reduce attachment to
collagen I/IV, laminin and vitronectin; deleting the disintegrin region removes
this effect. The replacement preserves that inhibitory direction and the
construct, substrate and cell-system limits. GO:0001953 is_a GO:0001952
regulation of cell-matrix adhesion and negatively_regulates GO:0007160;
it is not an is_a child of the adhesion process. The separate immobilized-domain
adhesion assays test ADAM9 as an integrin ligand in a different presentation.
The existing integrin-ligand core remains supported, including by independent
human keratinocyte experiments (PMID:17704059).

Quotation coverage is 88 canonical supporting_text occurrences. Four separate
supporting_text_fulltext occurrences comprise three distinct online excerpts
from three original papers: PACSIN3 (row 12; PMID:12952982, Figure 7/Discussion),
the Eve-1 Figure 9 caption reused in rows 14 and 15 (PMID:15280379), and
differentiation-associated expression (row 49; PMID:17704059, Figure 1/Results).
Their original article URLs, figure locations and access limits are recorded
above. The latter two were checked against publisher-indexed original passages,
not newly downloaded complete PDFs. These online-only excerpts are outside the
88 canonical cached-source checks. No native publication text or full-text flag
has been changed.
