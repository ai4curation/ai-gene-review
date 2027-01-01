# ADAM17 (TACE) — curation notes

> **Provenance note.** Provider deep research was unavailable for this gene: the Falcon
> provider returned `402 Payment Required` and perplexity is not configured in this
> checkout. No `*-deep-research-<provider>.md` file was created. The synthesis below is
> my own, built from the UniProt record (`ADAM17-uniprot.txt`), the cached publications
> in `publications/` (every PMID cited in the GOA-seeded review), and targeted
> literature retrieval (PubMed E-utilities; one additional paper, PMID:20676056, was
> fetched with `just fetch-pmid`). Every assertion below carries an inline citation
> with a verbatim quote from a cached publication.

## 1. What the protein is

ADAM17 (TACE, TNF-alpha converting enzyme; UniProt P78536; EC 3.4.24.86) is a type I
transmembrane zinc metalloprotease of the adamalysin/ADAM family. Domain order from the
UniProt feature table: signal peptide, inhibitory pro-domain, catalytic metalloprotease
domain (HExxHxxGxxH zinc site), disintegrin domain, membrane-proximal (MPD/CANDIS)
region, transmembrane segment, cytoplasmic tail ending in a group-I PDZ-binding motif.
It was cloned twice in 1997 as the protease that converts the 26-kDa membrane TNF
precursor to the soluble cytokine [source: PMID:9034190 "We have now purified and cloned a metalloproteinase that specifically cleaves precursor TNF-alpha."]; [source: PMID:9034191 "TACE is a membrane-bound disintegrin metalloproteinase."].

Zinc dependence and cofactor requirement are recorded in UniProt (`Binds 1 zinc ion per
subunit`), and the pro-domain is removed by a furin-type convertase in the secretory
pathway, which is the prerequisite for activity in this protease subfamily
[source: PMID:9920899 "Our results suggest that the pro-domain of MDC9 is removed by a furin-type pro-protein convertase in the secretory pathway before the protein emerges on the cell surface."] — for ADAM17 itself the same furin-dependent maturation in the
Golgi/raft compartment was shown directly [source: PMID:17010968 "during its transport through the Golgi apparatus, ADAM17 is included in cholesterol-rich membrane microdomains (lipid rafts) where its prodomain is cleaved by furin"].

## 2. Core activity: regulated ectodomain shedding

The single core molecular function is **metalloendopeptidase activity exerted on the
juxtamembrane stalks of transmembrane proteins** — i.e. ectodomain shedding at the
plasma membrane. UniProt summarises the breadth: "Transmembrane metalloprotease which
mediates the ectodomain shedding of a myriad of transmembrane proteins including
adhesion proteins, growth factor precursors and cytokines important for inflammation
and immunity". A 2024 paper puts a number on it [source: PMID:38771644 "ADAM17), a type I transmembrane metallopeptidase, is responsible for shedding the ectodomains of over 90 substrates, including cytokines (such as TNF-α), cytokine receptors (such as IL-6R and TNFR), and adhesion proteins"].

Substrates with direct, cited experimental support in the cached set:

- **TNF (pro-TNF-alpha)** — the founding substrate [source: PMID:9034190 "Inactivation of the gene in mouse cells caused a marked decrease in soluble TNF-alpha production."];
  the cleavage site is recorded in the UniProt catalytic-activity line
  (Pro-Leu-Ala-Gln-Ala-|-Val-Arg-Ser-Ser-Ser).
- **EGFR ligands (amphiregulin, TGF-alpha, HB-EGF, epiregulin, epigen)** —
  [source: PMID:12743035 "The results of this study indicate that treatment of squamous cell carcinoma cells with GPCR ligands such as LPA and carbachol leads to the rapid and specific cleavage of proAR at the cell surface by TACE."]; [source: PMID:29897336 "ADAM17 is the principal sheddase of the epidermal growth factor (EGF) receptor ligands amphiregulin (AREG), transforming growth factor alpha (TGFα), heparin-binding EGF (HB-EGF), epigen, and epiregulin"].
- **IL6R** — [source: PMID:16034137 "By 4 h of bacterial exposure, TACE colocalized with IL-6Ralpha on the apical surface of airway cells, and by 24 h, soluble IL-6Ralpha accumulated in the cell culture supernatant."]
- **KIT (c-Kit)** — [source: PMID:14625290 "we report that tumor necrosis factor alpha-converting enzyme (TACE; ADAM-17) mediates shedding of c-Kit"].
- **GP5 (platelet glycoprotein V)** — [source: PMID:15691827 "we show that recombinant ADAM17 ectodomain efficiently releases GPV from the platelet surface"].
- **FCGR3A/CD16A on NK cells**, with the cleavage site mapped between Ala195 and Val196
  [source: PMID:24337742 "MALDI-TOF analysis revealed that the peptide was cleaved between Ala(195) and Val(196) (i.e., 1 aa upstream of the expected position)."].
- **MICA** (NKG2D ligand; tumour immune escape) [source: PMID:18676862 "MICA shedding by tumor cells was inhibited by silencing of the related ADAM10 and ADAM17 proteases"].
- **CXCL16** [source: PMID:18373975 "We identified ADAM10 and ADAM17 as being responsible for the cytokine-induced shedding of CXCL16."]
- **VASN (vasorin)** — the mechanism by which ADAM17 loss *raises* TGF-beta signalling
  [source: PMID:21170088 "we show that only the soluble form of VASN inhibits TGFβ and that the secretion of VASN is tightly controlled by ADAM17"].
- **ACE2** — ADAM17 competes with TMPRSS2 for the receptor
  [source: PMID:24227843 "TMPRSS2 was found to compete with the metalloprotease ADAM17 for ACE2 processing, but only cleavage by TMPRSS2 resulted in augmented SARS-S-driven entry"].
- **TREM2** — relevant to the Alzheimer/microglia literature; FTD-associated TREM2
  missense variants "abolish shedding by ADAM proteases" [source: PMID:24990881 "missense mutations associated with FTD and FTD-like syndrome reduce TREM2 maturation, abolish shedding by ADAM proteases, and impair the phagocytic activity of TREM2-expressing cells"].
- **NOTCH1** at the S2 site, in vitro and glycosylation-sensitive [source: PMID:24226769 "GALNT11 O-glycosylation enhanced cleavage of the juxtamembrane peptide by ADAM 17"].
- **DCC/Frazzled** in commissural axon guidance [source: PMID:36476876 "Here we establish a conserved and essential role for Tace and ADAM17 in cleaving Fra and Dcc and demonstrate that this proteolysis bi-directionally regulates axon guidance at the midline."]

## 3. How the activity is controlled (the part that matters for GO review)

ADAM17 is better described as the catalytic subunit of a **sheddase complex** than as a
free-standing protease. Three control layers are well documented:

1. **iRhom (RHBDF1/RHBDF2) dependence.** ER exit, surface delivery and activation all
   require an iRhom [source: PMID:22246777 "In contrast to wild-type cells, no TACE was found on the surface of iRhom2−/− macrophages"], and the iRhom tail is the platform that
   transduces activating stimuli [source: PMID:29897333 "Within the sheddase complex, iRhom proteins serve as a platform that senses and transduces TACE-activating stimuli."].
   FRMD8/iTAP stabilises the complex at the surface [source: PMID:29897336 "FRMD8 binds to the cytoplasmic N-terminus of iRhoms and is necessary to stabilise iRhoms and ADAM17 at the cell surface."].
2. **Membrane microenvironment.** Shedding activity partitions into cholesterol-rich
   rafts [source: PMID:17010968 "Consequently, ADAM17 shedding activity is sequestered in lipid rafts"], and cholesterol efflux to HDL mobilises it [source: PMID:17786981 "HDLs alter the lipid raft structure, which in turn activates the ADAM17-dependent processing of transmembrane substrates."]. Tetraspanins (CD9, CD81, TSPAN8) tune substrate
   selectivity [source: PMID:36078095 "all three investigated Tspans (CD9, CD81 and Tspan8) regulate ADAM17 substrate availability by different mechanisms."]
3. **Inhibitors and interactors.** TIMP3 is the physiological inhibitor and its complex
   with the catalytic domain has been crystallised [source: PMID:18638486 "TIMP-3 (tissue inhibitor of metalloproteinases 3) is unique among the TIMP inhibitors, in that it effectively inhibits the TNF-alpha converting enzyme"]. Integrin alpha5beta1 binds
   the disintegrin domain and *restrains* catalysis
   [source: PMID:30455686 "the interaction between integrin α5β1 and the disintegrin domain of ADAM17 has been shown to cause the inhibition of both the adhesive capacity of the integrin (i."]. The cytoplasmic PDZ motif recruits PTPH1/PTPN3 and SAP97/DLG1, both
   of which modulate levels or shedding output [source: PMID:12207026 "The interaction is mediated via binding of the PDZ domain of PTPH1 to the COOH terminus of TACE."];
   [source: PMID:12668732 "overexpression of SAP97, unlike that of a mutant form of SAP97 deleted for its PDZ3 domain, altered the ability of TACE to release its substrates."]

This matters for review decisions: most of ADAM17's *signalling* annotations are
consequences of releasing a ligand or receptor ectodomain, not of ADAM17 performing a
step inside the downstream cascade. Where a signalling-pathway term is supported by
ADAM17 cleaving the pathway's own activating ligand (EGFR ligands → EGFR pathway; TNF →
TNF pathway; Notch S2 cleavage → Notch pathway), the participation test is met because
ADAM17 catalyses the activating step. Where the term describes a cascade downstream of
that release (PI3K/AKT signal transduction, G1/S transition, cell proliferation/growth),
ADAM17 is an upstream requirement rather than a participant, and those rows are best
kept as non-core or marked over-annotated.

## 4. ADAM17 vs ADAM10 as the APP alpha-secretase

This is the question the dismech Alzheimer entry depends on, and the evidence is
asymmetric:

- **ADAM17 is the regulated (phorbol-ester-stimulated) alpha-secretase.** The original
  knockout study is explicit [source: PMID:9774383 "we now demonstrate that TACE (tumor necrosis factor alpha converting enzyme), a member of the ADAM family (a disintegrin and metalloprotease-family) of proteases, plays a central role in regulated alpha-cleavage of APP."] An overexpression/RNAi comparison in glioblastoma cells
  placed ADAM9, ADAM10 and ADAM17 all in the alpha-secretase category [source: PMID:12535668 "The results indicate that ADAM9, ADAM10, and ADAM17 catalyze alpha-secretory cleavage and therefore act as alpha-secretases in A172 cells."], but that design
  cannot separate constitutive from stimulated activity.
- **ADAM10, not ADAM17, is the constitutive alpha-secretase in neurons.** The decisive
  knockdown series found [source: PMID:20676056 "Knockdown of ADAM17 mildly reduced total APPs and APPsα in HEK293 cells ( Figure 2A and B ), but had no significant effect in SH-SY5Y cells ( Figure 2C and D )."] while ADAM17 was required specifically for the
  stimulated arm [source: PMID:20676056 "This shows that ADAM10 is not required for PMA induction of APP shedding and suggests that under these conditions ADAM17 can directly cleave APP."]; the same paper notes that ADAM17-deficient fibroblasts show no
  altered constitutive alpha-cleavage [source: PMID:20676056 "Our knockdown data for ADAM9 and 17 complement the previous finding that ADAM9-deficient primary hippocampal neurons and ADAM17-deficient mouse embryonic fibroblasts do not show evidence of an altered α-secretase cleavage compared with their corresponding wild-type control cells ( Buxbaum et al, 1998 ; Weskamp et al, 2002 )."] and leaves the physiological relevance
  of ADAM17-mediated APP cleavage explicitly open [source: PMID:20676056 "Future studies need to address whether ADAM17 cleavage of APP also occurs under physiologically or pathophysiologically relevant conditions other than upon treatment with the synthetic phorbol ester PMA."].

**Reading for the muscarinic M1 node.** The pharmacology that connects M1 signalling to
non-amyloidogenic APP processing runs through PKC-stimulated, i.e. *regulated*,
alpha-secretase — which is the arm ADAM17 demonstrably serves, and the arm ADAM10 is
dispensable for. So naming ADAM17 as the alpha-secretase effector of M1/PKC-stimulated
shedding is defensible; naming it as "the alpha-secretase" without that qualifier is
not, because the constitutive neuronal activity is ADAM10's. The strength of evidence is
**moderate for the regulated arm in cell lines and weak-to-absent for a physiological
GPCR-driven APP cleavage in neurons** (PMID:20676056's own caveat above). Note also that
the same asymmetry recurs for Notch: ADAM10 serves ligand-induced physiological
cleavage, and a 2024 paper is blunt that [source: PMID:38771644 "Conversely, ADAM17 can only activate Notch signaling under nonphysiological conditions in vitro (62–66)."]

## 5. Loss of function phenotypes

- Mouse `TaceΔZn/ΔZn` animals are hypermetabolic and lean [source: PMID:18687778 "Because this effect is not matched by increased food intake, mice lacking TACE exhibit a lean phenotype."], which is the (mouse) basis of the negative-regulation-of-thermogenesis
  annotation.
- A human CANDIS-domain variant causes autosomal-dominant hypotrichosis with woolly
  hair through enhanced ubiquitin-mediated degradation of the mutant protein
  [source: PMID:38771644 "the variant in CANDIS enhanced ADAM17 susceptibility to ubiquitin-mediated degradation by enhancing its association with E3 ubiquitin ligase TRIM47."] — note this is a property of the **mutant** protein, which is why the
  derived `ubiquitin binding` molecular-function annotation from this paper is
  questionable (see the review row).
- Conditional deletion in mouse spinal cord reduces commissural midline crossing
  [source: PMID:36476876 "the thickness of Robo3-positive commissures at the ventral midline is significantly reduced in Adam17 cKO embryos, demonstrating that ADAM17 is required in vivo for the midline crossing of commissural axons (Figure 6J)."]

## 6. Review decisions taken (summary of reasoning patterns)

- `GO:0004222 metalloendopeptidase activity` and `GO:0006509 membrane protein ectodomain
  proteolysis` — accepted throughout; these are the core function and are supported by
  many independent IDA/IMP rows.
- `GO:0005515 protein binding` — removed per the curation guideline (uninformative),
  except where the cited paper supports a more informative function, in which case the
  row is MODIFYed (e.g. the TIMP3 structure paper → peptidase inhibitor binding;
  the integrin papers already carry `integrin binding`).
- Downstream signalling/proliferation terms (`GO:0043491`, `GO:1900087`,
  `GO:0008284`, `GO:0030307`) — kept as non-core or marked over-annotated: the ADAM17
  step is the ligand release, not a step inside the cascade.
- ISS rows transferred from the mouse gene paper PMID:10433800 (germinal centre
  formation, B/T cell differentiation, spleen development, mast cell apoptosis,
  xenobiotic response, cell motility) — these are mouse knockout phenotypes propagated
  by sequence similarity; the cited reference is a cDNA/gene-structure paper that
  contains none of those data, so each is kept as non-core (the underlying mouse
  biology is real) rather than accepted as a core function.
- No `NEW` annotations were proposed. The candidates considered and rejected:
  `GO:0050870 positive regulation of T cell activation`, `GO:0002687 positive regulation
  of leukocyte migration` and amyloid-pathway terms beyond the existing
  `GO:0042987`. In each case ADAM17's contribution is the release of a ligand already
  annotated for the downstream process, which fails the participation test, and the
  comparator check (other sheddases such as ADAM10, BACE1 and MMP14 are likewise not
  annotated to the downstream immune-activation terms their products drive) indicates a
  convention rather than a gap.

## 2026-12-08 — regulation, binding and core-function follow-up

This entry supersedes the earlier exclusion arguments that treated an upstream regulatory contribution as incompatible with a regulation term. All 172 native annotation contexts and both alternative products are preserved. The requested Falcon research attempt failed authentication and the Perplexity-lite fallback reported insufficient quota; no provider report was produced. The evidence below comes from manual primary-source checks and retained native caches.

ADAM17-dependent shedding can regulate proliferation, migration and cell-cycle signaling without ADAM17 being part of the terminal cell-cycle or motility machinery. In [PMID:18483258](https://pubmed.ncbi.nlm.nih.gov/18483258/), original Figure6 links ADAM17 knockdown to reduced EGFR phosphorylation and S-phase progression in UVA-treated human HaCaT cells. The ADAM17-specific panel did not directly measure AKT phosphorylation, and the inhibition was incomplete. The PI3K/AKT assertion is refined to positive regulation of the signaling cassette; the contextual G1/S effect is retained as non-core. The retained cache contains partial full text but omits the original Results and figure legends; those sections were checked separately in indexed primary text.

The primary abstract of [PMID:18373975](https://pubmed.ncbi.nlm.nih.gov/18373975/) supports mesangial-cell proliferation and migration after ADAM17 inhibition. It does not resolve increased individual-cell size or mass, so the distinct cell-growth annotation remains undecided. [PMID:24813629](https://www.sciencedirect.com/science/article/pii/S0014579314003238), Results3.3/Figure3, includes ADAM17 siRNA and partial expression rescue in HUVECs, beyond microRNA perturbation alone. MTS remains a metabolic proxy for cell accumulation. Both native caches remain abstract-only; the latter experimental sections were checked in indexed publisher text.

The mouse donor for germinal-center and spleen annotations was traced to [PMID:17371977](https://pubmed.ncbi.nlm.nih.gov/17371977/), whose abstract reports deficient lymphoid structure and development. The source remains abstract-only, and no precise substrate mechanism is assigned. The mouse motility donor points to [PMID:18625725](https://pmc.ncbi.nlm.nih.gov/articles/PMC2546920/), where original Figure5A/B includes human TACE knockdown and full-length mouse TACE rescue. These observations support positive regulation of migration. They do not justify claims that the unseen full text of the original orthology reference PMID:10433800 contains no phenotype data.

Full Methods/Results of [PMID:18687778](https://pmc.ncbi.nlm.nih.gov/articles/PMC2734496/) establish hypermetabolism and increased brown-adipose UCP1, including elevated expenditure near thermoneutrality. They do not isolate the genotype effect on cold-induced heat production. The two cold-specific assertions remain undecided; the broader murine energy-homeostasis phenotype is retained. The neutrophil-effector extension in PMID:16034137 remains over-specific after inspecting its actual epithelial receptor-shedding and chemokine assays, rather than because the mechanism is upstream.

The 13 generic-binding removals are re-adjudicated under the campaign instruction: nine supported associations are retained as non-core, three have supported specific binding replacements, and the exact MAD2L2 pair remains undecided. TGFBR1/ALK5 (P36897) and RHBDF2/iRhom2 (Q9BZ67) replace incorrect partner names in the narrative; the native partner identifiers were already correct and are unchanged. FRMD8 association is mediated through the iRhom complex, not established as a direct binary contact. SH3D19 isoforms identify tested partners without implying ADAM17 isoform exclusivity.

[PMID:16923819](https://doi.org/10.1074/jbc.M601316200), Figures4–5, independently verifies NRDC–TACE association in cells and with recombinant proteins; its native cache is abstract-only. The primary article was inspected in an indexed government-hosted author report. ALK5 Figure5E in PMID:18625725 and GPR50 Figure6C in PMID:32405532 support the other specific binding classes. Association with a protease, kinase receptor or GPCR does not assign that partner's catalytic or signaling activity to ADAM17.

Five overlapping protease summaries are consolidated into a sheddase core, with a distinct integrin alpha5beta1-binding core supported by PMID:14970227 and PMID:30455686. The two direct processing terms avoid redundant cytokine-precursor/ligand-precursor ancestry. NOTCH1 synthetic-peptide processing and mouse/Drosophila commissural development are retained as non-core on their actual assay and developmental scope; stimulated APP cleavage and vasorin processing remain accepted. No new annotation rows are introduced. All inherited unique quotations remain in evidence or, for the superseded secondary TREM2 summary below, in this explicitly qualified journal entry.

The comparative MMP-8 paper PMID:25049354 does include separate recombinant human TACE assays in its original Methods/Figure3F. Its MMP-8-focused abstract excerpt therefore does not establish a wrong-gene citation. Founding ADAM17 studies supply independent evidence for TNF processing.

## TREM2 attribution correction

The prior WRONG_GENE_PRODUCT assertions for PMID:24990881 are withdrawn after checking the original experiments. Figure4C and its legend (journal page5; linked primary copy, PDF page6) include GL506-3 treatment in BV2 cells. This supersedes the absence-of-ADAM17 and curator-intent claims. Native identities and existing activity/process decisions are retained.

PMID:28855300 stated: “So far ADAM10 has been described as the sole sheddase of TREM2 (Kleinberger et al, 2014)”. Preserve this as a historical summary of the literature, not an exclusion of the original BV2 result. The 2014 study distinguishes HEK293 and BV2 findings. The present correction does not upgrade inhibitor sensitivity to gene-specific proof.

Original primary evidence: [publisher](https://www.science.org/doi/10.1126/scitranslmed.3009093); [indexed original Figure4C, PDF page6](https://behavioralhealth2000.com/wp-content/uploads/2017/02/TREM2-mutations-implicated-in-neurodegeneration-impair-cell-surface-transport-and-phagocytosis.pdf#page=6). BV2 is a murine microglial model expressing human TREM2 here, whereas HEK293 is human. The authors describe GL506-3 as ADAM17-specific; this review verifies its use rather than independently establishing selectivity. Pharmacological sensitivity is not an ADAM17-specific knockout or purified-human-enzyme experiment. The native PMID:24990881 cache remains abstract-only.

Action policy: refinements use the current user instruction to replace overly general terms with more specific, independently supported terms. Original source identities are preserved; independent corroboration is named rather than attributed to the original mapping. The native caches are unchanged.

Independent final QA aligned both Notch-binding rows with the non-core NOTCH1 peptide-processing decision. Recombinant peptide cleavage supports limited enzyme-substrate recognition, not a separately measured affinity, stable receptor complex or full-length physiological ligand function. The signaling endpoints in PMID:38771644 remain distinct from the independent peptide assay in PMID:24226769; the source-specific limitation does not negate the independently supported gene-level capacity.

## 2026-12-08 — exact evidence excerpts and core specificity

### ADAM17 PR7970 feedback evidence follow-up

Supersedes prior notes that online-only evidence could only be represented by a bare reference: the schema permits `supporting_text_fulltext` for exact full-text excerpts absent from immutable native caches. It is not validated against the cache, so the original figure/section and access route are recorded explicitly. `record_section` is reserved for UniProt section codes and is not used for article locators.

The core retains two mechanistic units: ectodomain proteolysis and the distinct integrin-binding activity. Cytokine precursor processing (GO:0140447) is the specific child of GO:0140448 and makes the defining TNF-processing role explicit without adding an overlapping core unit. VASN-dependent TGF-beta inhibition and stimulated APP alpha-cleavage remain supported but are designated context-dependent non-core outputs. Substrate count alone does not justify additional core units.

Rows164/165 retain UNDECIDED because the specific cold-induced thermogenesis interpretation remains unresolved after reading the full mouse paper. Standing instructions permit scientific uncertainty as well as inaccessible evidence; availability alone is not a reason to force MARK_AS_OVER_ANNOTATED.

TREM2 source locator: Kleinberger et al., DOI10.1126/scitranslmed.3009093, Fig.4C, journal p.5, original figure uploaded by coauthor Christine Van Broeckhoven at https://www.researchgate.net/figure/Altered-localization-and-reduced-shedding-of-mutant-TREM2-in-BV2-microglial-cells-A_fig4_263601674. Publisher URL: https://www.science.org/doi/10.1126/scitranslmed.3009093 (direct full text currently cookie-blocked). The BV2 experiment is in mouse cells expressing human TREM2, with pharmacological GL506-3 attribution; the HEK293 Fig.1B context differs. The inherited sole-sheddase wording in PMID:28855300 remains a historical summary, not evidence excluding all ADAM17 involvement.

The specificity instruction used here was supplied directly by the user in this session as AGENTS.md instructions. Its authority is that direct message, not discovery of a checkout file or symlink. It supports an evidence-backed more-specific replacement for an overly general term, with independent corroboration named separately from the native source. This is a scoped application to the documented refinements, not a repository-wide policy amendment.

Inherited excerpts relocated from revised evidence nodes are retained below as source context. The mesangial-cell result concerns proliferation and migration, the mouse phenotype concerns broad energy balance, and the TREM2 mutation result concerns ADAM-family shedding without identifying ADAM17 by itself. None substitutes for the more specific assay evidence above.

[PMID:18373975] "Finally, we could show that the inhibition of CXCL16, ADAM10, and ADAM17 led to a strong reduction of cell proliferation and migration of hMCs."

[PMID:18687778] "Because this effect is not matched by increased food intake, mice lacking TACE exhibit a lean phenotype."

[PMID:18687778] "Elevated levels of uncoupling protein-1 in brown adipose tissue from Tace Δ Zn /Δ Zn mice when compared with weight-matched controls suggest that deficient TACE activity is linked to increased sympathetic outflow."

[PMID:24990881] "missense mutations associated with FTD and FTD-like syndrome reduce TREM2 maturation, abolish shedding by ADAM proteases, and impair the phagocytic activity of TREM2-expressing cells"
