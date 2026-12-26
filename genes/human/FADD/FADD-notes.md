# FADD notes

## 2026-09-30

- The core human FADD/MORT1 activity is a death-fold adaptor function, not a catalytic one. The
  two original discovery papers identify FADD as a Fas/APO1 death-domain interactor and already
  separate its C-terminal death-domain receptor contact from an N-terminal self-association
  region [PMID:7538907 FADD, a novel death domain-containing protein, interacts with the death
  domain of Fas and initiates apoptosis, "identified a novel interacting protein, FADD";
  PMID:7536190 A novel protein that interacts with the death domain of Fas/APO1 contains a
  sequence motif related to the death domain, "the region upstream to the death domain prompts
  self-association of the protein"].
- In FAS/CD95 signaling, FADD is the DISC adaptor between the receptor death domain and
  initiator-caspase DEDs. Medema et al. found that CD95 recruits FADD/MORT1 into the DISC and
  that FLICE/CASP8 contacts FADD through its N-terminal DED [PMID:9184224 FLICE is activated by
  association with the CD95 death-inducing signaling complex (DISC), "Here we show that FLICE
  binds to FADD through"]. Later NMR/mutational data refine this to a death-domain contact with
  CD95 and a DED contact with procaspase-8 [PMID:16762833 The structure of FADD and its mode of
  interaction with procaspase-8, "self-association surface necessary to form a productive
  complex"].
- CASP10 and CFLAR/cFLIP bind the same FADD DED assembly logic: caspase-8 and caspase-10 DEDs
  both interact with FADD [PMID:11717445 Caspase-10 is an initiator caspase in death receptor
  signaling, "both interact with the death-effector domain of FADD"], and 2024 structures of
  FADD-procaspase-8-cFLIP complexes describe the ternary DED assemblies that route death-receptor
  inputs to apoptosis or survival/necroptosis decisions [PMID:38710704 Deciphering DED assembly
  mechanisms in FADD-procaspase-8-cFLIP complexes regulating apoptosis, "Fas-associated protein
  with death domain (FADD), procaspase-8, and cellular"].
- The TRAIL and TNFR1 rows should be curated as the same class of FADD adaptor biology rather
  than as many standalone generic `protein binding` assertions. In death-receptor pathways,
  ligand-bound FAS and TRAIL receptors recruit FADD, while TNFR1 can form a secondary TRADD/RIPK1
  complex that recruits FADD and caspase-8; enteropathogenic E. coli NleB1 blocks this by
  GlcNAcylating FADD Arg117 [PMID:24025841 Bacterial blockade of death receptor signaling by
  glycosylation of death domains, "FADD then recruits pro-caspase-8 forming the death-inducing
  signalling complex (DISC)"]. The NleB1 physical interaction itself belongs on the pathogen
  effector, not as a FADD molecular function.
- FADD also has noncanonical cytosolic branches that should remain non-core: it is part of
  RIPK1/CASP8/CFLAR ripoptosome complexes [PMID:21737330 cIAPs block Ripoptosome formation, a
  RIP1/caspase-8 containing intracellular cell death complex differentially regulated by cFLIP
  isoforms, "It contains RIP1, FADD, caspase-8, caspase-10"], and human FADD deficiency impairs
  both Fas-dependent apoptosis and interferon-mediated antiviral immunity [PMID:21109225
  Whole-exome-sequencing-based discovery of human FADD deficiency, "viral infections result from
  impaired interferon immunity"].
- I kept the broad mouse-derived lymphoid-organ, T-cell homeostasis, kidney, cocaine, mechanical
  stimulus, NF-kappaB, cytokine, and pathogen-response rows out of the core review. They read as
  downstream loss-of-function phenotypes or ARBA/Compara transfers, while the direct molecular
  work of FADD is assembling death receptor, ripoptosome, and antiviral adaptor complexes.

## 2026-12-26 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

FADD carries 35 substantive negative verdicts once bare `GO:0005515` is set aside, and **34 of the
35 shared one reason**: "FADD is an adaptor for death-receptor, RIPK1, and antiviral signaling
complexes; this term is too broad or phenotype-level for the direct work of the human FADD protein."
No row carried `supported_by`. Of the 35, **26 changed action**; the 35th row, the only one with a
reason of its own, was right and is kept.

### Two GOA fields decide most of these rows, and neither had been read

Every one of the 34 is either an electronic or ortholog-based row whose `WITH/FROM` names a specific
donor, or an ARBA machine-learning prediction. Reading those fields splits them cleanly:

**Eleven terms, sixteen rows, one paper.** The immune and lymphoid terms — T cell homeostasis,
positive regulation of activated T cell proliferation, CD8 T cell proliferation, T cell
differentiation in thymus, T cell mediated cytotoxicity, type II interferon production, adaptive
immune response, negative regulation of activation-induced cell death — all come in IEA + ISS pairs
projected from mouse Fadd (`UniProtKB:Q61160`), and every one of those donor rows is an experimental
annotation (IMP, or IGI with Ripk3) from a single paper [PMID:21876153]: "Here we demonstrate that
RIPK3 and FADD have opposing and complementary roles in promoting T-cell clonal expansion and
homeostasis", with the mechanism being FADD's own adaptor work — "T cells lacking casp8 or its
adaptor protein FADD ... die a programmed necrosis-like death process termed necroptosis", and "the
defective proliferation of T cells bearing an interfering form of FADD (FADDdd) is rescued by
crossing with RIPK3(-/-) mice". That is not a phenotype projected onto the gene; it is the adaptor
restraining the RIPK route so that T cells can expand. All sixteen are now `KEEP_AS_NON_CORE`.

The three organ-development terms from the same paper (lymph node, spleen, thymus development, six
rows, IGI with Ripk3) stay over-annotated, now for a stated reason: what the paper reports about
lymphoid organs is that the rescue "ultimately leads to lymphadenopathy", and lymphadenopathy is an
accumulation of lymphocytes, not participation in building the organ.

**Four rows are ARBA predictions, and all four are generic parents of terms this review keeps.**
Checked against the current ontology: `GO:0001819` positive regulation of cytokine production is an
ancestor of the IL-8 and TNF production rows; `GO:0050778` positive regulation of immune response of
the innate-immunity and type I interferon rows; `GO:0006952` defense response and `GO:0051707`
response to other organism of defense response to virus. So they are `TOO_GENERAL`, not
over-annotations — and being ARBA, they carry no evidence of their own to refine.

**The rat rows divide by what was measured.** `GO:0042220` response to cocaine is now
`KEEP_AS_NON_CORE`: a response-to-X term is what GO records from a measured change in the gene
product after the stimulus, and the donor paper measured it in human prefrontal cortex as well as in
rat — FADD was down 66% in cocaine abusers [PMID:21925237] — so the projected human claim has its own
grounding. `GO:0048148` behavioral response to cocaine stays over-annotated: protein-level changes
[PMID:18580876] do not show participation in a behaviour. `GO:0044297` cell body becomes
`KEEP_AS_NON_CORE` (a rat IDA whose own words are that FADD "was localized in cytoplasm", with "cell
body" being RGD's reading of neuronal staining), and `GO:0001822` kidney development stays
over-annotated (a developmental expression time-course, [PMID:27561622]).

### Two rows with human evidence were wrongly marked down

`GO:0045651` positive regulation of macrophage differentiation is an IMP whose own paper shows FADD
doing adaptor work in the process: on M-CSF exposure caspase-8 associates with FADD, RIP1 and
FLIP-long, and "Overexpression of FADD accelerates the differentiation process that does not involve
any death receptor" [PMID:17047155]. `GO:0043123` positive regulation of canonical NF-κB signalling
is sound too — this review keeps its NF-κB-dependent outputs — though its evidence code is wrong: the
cited work is a 150,000-cDNA overexpression screen read out by an NF-κB luciferase reporter, which is
a direct assay and not an expression pattern, so `IEP` is recorded as a source defect to check.
`GO:0045944` is one of three IDA rows BHF-UCL made from the IPS-1/MAVS paper [PMID:16127453], the
other two of which this review keeps; only the abstract is cached, so the FADD experiment was not
read and the row is not overruled from an abstract.

### One row has no evidence behind it at all

`GO:0071260` cellular response to mechanical stimulus (IEP, UniProt) cites [PMID:19593445]. That
paper's **full text is cached here**, it is "Expression of the Bcl-2 protein BAD promotes prostate
cancer growth", and it contains no occurrence of "FADD" and none of "mechanical". This is not an
unread full text hiding the result — the full text is present and the subject is unrelated — so the
row is now `REMOVE` with a `CONFIRMED` `WRONG_REFERENCE` defect. The claim itself may be true;
[PMID:15862601], "Involvement of death receptor signaling in mechanical stretch-induced cardiomyocyte
apoptosis", is named in the defect as a candidate for the intended reference, identified by subject
and not read.

### The one row that was already right

`GO:0033612` receptor serine/threonine kinase binding was the only negative verdict with its own
reason, and it is correct: the rat donor IPI pairs Fadd with a RIPK, and GO:0033612 is defined as
"Binding to a receptor that possesses protein serine/threonine kinase activity", which a
receptor-*interacting* kinase is not. `REMOVE` stands, now with the definition and the donor row on
the record and a `WRONG_TERM` query to RGD naming `GO:0019901` protein kinase binding as a candidate.

### Also fixed while revisiting, and what is left

The three `GO:0005737` cytoplasm rows were `ACCEPT`, which the cytoplasm policy excludes for a
eukaryote; this entry carries 33 accepted cytosol rows with the same qualifier, so they are now
`TOO_GENERAL`. Still open: `GO:0043065` positive regulation of apoptotic process carries `UNDECIDED`
(IDA) and `MODIFY` (IMP) on the same term, which validation reports as inconsistent; resolving it
needs both papers read, so it is left as it stands.
