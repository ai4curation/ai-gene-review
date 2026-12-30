# AMACR (human, Q9UHK6) — review notes

Deep research provider note: falcon deep-research is OUT OF CREDITS (HTTP 402) for this run,
so no `AMACR-deep-research-falcon.md` was generated. This review is grounded in the cached
UniProt record (`AMACR-uniprot.txt`), the seeded GOA (`AMACR-goa.tsv`), and the cached
`publications/PMID_*.md` (7 cited PMIDs, all present).

## Function (verified)

AMACR = alpha-methylacyl-CoA racemase (EC 5.1.99.4). Interconverts (R)- and (S)-epimers of
2-methyl-branched acyl-CoA esters.

- Acts only on CoA thioesters, not free fatty acids; wide substrate range including
  pristanoyl-CoA and trihydroxycoprostanoyl-CoA; not 3-methyl-branched or linear-chain acyl-CoAs.
  [source: PMID:7649182 "It acts only on coenzyme A thioesters, not on free fatty acids, and accepts as substrates a wide range of alpha-methylacyl-CoAs, including pristanoyl-CoA and trihydroxycoprostanoyl-CoA (an intermediate in bile acid synthesis), but neither 3-methyl-branched nor linear-chain acyl-CoAs."]
- Biological role: converts (2R)-methyl-branched acyl-CoAs to their (S)-stereoisomers, the only
  ones degradable by peroxisomal beta-oxidation. Required for peroxisomal breakdown of
  (2R)-pristanic acid and the (25R)-isomer of C27 bile-acid intermediates.
  [source: PMID:11060344 "2-Methylacyl-CoA racemase is an auxiliary enzyme required for the peroxisomal beta-oxidative breakdown of (2R)-pristanic acid and the (25R)-isomer of C(27) bile acid intermediates."]
  [source: PMID:10655068 "This enzyme is responsible for the conversion of pristanoyl-CoA and C27-bile acyl-CoAs to their (S)-stereoisomers, which are the only stereoisomers that can be degraded via peroxisomal beta-oxidation."]
- Also has a mitochondrial role: converts (2R,6)-dimethylheptanoyl-CoA to its (S)-isomer in
  mitochondrial beta-oxidation of pristanic acid breakdown products.
  [source: PMID:11060359 "the mitochondrial enzyme plays a crucial role in the mitochondrial beta-oxidation of the breakdown products of pristanic acid byconverting (2R,6)-dimethylheptanoyl-CoA to its (S)-stereoisomer."]

## Localization (verified)

Dual peroxisomal + mitochondrial. Single transcript, two topogenic signals.
- Bulk activity peroxisomal, 10–30% mitochondrial in human cells; peroxisomal form absent in
  Zellweger (peroxisome assembly deficiency) cells. [PMID:7649182]
- C-terminal KASL = novel PTS1 variant (ASL); mitochondrial targeting info between aa 22–85; a
  single transcript gives a protein with two topogenic signals → dual localization.
  [source: PMID:11060344 "our data show that a single transcript gives rise to a racemase protein containing two topogenic signals, explaining the dual cellular localization of the activity."]
- Bimodal peroxisome/mitochondrion from the same gene. [source: PMID:11060359 "alpha-methylacyl-CoA racemase is bimodally distributed to both the peroxisome and the mitochondrion."]
- UniProt SUBCELLULAR LOCATION: Peroxisome; Mitochondrion. C-terminal MOTIF 380..382 "Microbody targeting signal".
- Cytosol/cytoplasm annotations: cytosol TAS is from Reactome peroxisomal-import steps (protein
  transits cytosol en route to peroxisome, not a functional cytosolic pool). Cytoplasm IDA
  (PMID:15941950) is a breast-cancer IHC study reporting "cytoplasmic granules consistent with a
  mitochondrial and peroxisomal localization" — parent term, over-annotation vs the specific
  organelles.

## Disease (verified, UniProt)

- AMACR deficiency (AMACRD, MIM:614307): adult-onset sensorimotor neuropathy / relapsing
  encephalopathy; elevated pristanic acid and C27 bile-acid intermediates. [PMID:10655068]
- Congenital bile acid synthesis defect 4 (CBAS4, MIM:214950). [PMID:10655068, PMID:12512044]
- Inactivating variants S52P (AMACRD+CBAS4) and L107P (CBAS4) — enzyme inactive. (UniProt FT VARIANT)

## Family / structure

CoA-transferase III family (Pfam PF02515; InterPro IPR003673). ACT_SITE His122 (proton acceptor),
Asp152 (proton donor) by similarity to UniProtKB:O06543. Monomer [source: PMID:7649182 "It is a monomer of 47 kDa"].

## Annotation review decisions (summary)

- MF GO:0008111 racemase activity: multiple EXP/IDA/IMP/IBA/TAS/IEA — ACCEPT (core). EXP/IDA/IMP
  from human liver purification (7649182), subcellular study (11060359), disease IMP (10655068).
- CC peroxisome GO:0005777 (IDA/EXP/IBA/IEA) and peroxisomal matrix GO:0005782 (Reactome TAS):
  ACCEPT peroxisome (core location); matrix is the more precise soluble-matrix location — ACCEPT.
- CC mitochondrion GO:0005739 (IDA/EXP/IBA/IEA): ACCEPT — genuine second localization with a
  demonstrated mitochondrial catalytic role (11060359). HTP (34800366) mito hit: HTP large-scale,
  AMACR not named in cached text → UNDECIDED (evidence in supp tables, unverifiable here).
- CC cytosol GO:0005829 (Reactome TAS): part of peroxisomal-import machinery steps — transient,
  MARK_AS_OVER_ANNOTATED (not a functional cytosolic localization).
- CC cytoplasm GO:0005737 (IDA PMID:15941950): parent-of-organelle IHC over-annotation →
  MARK_AS_OVER_ANNOTATED (the specific peroxisome/mitochondrion terms are what should be used).
- BP bile acid biosynthetic GO:0006699 / bile acid metabolic GO:0008206: ACCEPT (core; racemase
  step in C27 bile-acid side-chain shortening).
- BP fatty acid beta-oxidation using acyl-CoA oxidase GO:0033540 (Reactome pristanoyl-CoA): ACCEPT
  (core; branched-chain FA degradation).
- BP fatty acid metabolic process GO:0006631 (IEA UniPathway): broad but correct — ACCEPT.
- MF catalytic activity GO:0003824 (IEA InterPro): correct but uninformative root-ish MF; the
  specific GO:0008111 supersedes it → MARK_AS_OVER_ANNOTATED.
</content>
</invoke>

## 2026-10-20 ORGANELLES batch 1 (mitochondrion rows)

- GO:0005739 rows: IBA, IEA, EXP and 3x IDA were already ACCEPT and stay ACCEPT. The HTP row stays UNDECIDED, which was the earlier action, so the validator's inconsistent-actions warning was already there before this batch. The IBA now has a propagation_review: PTN007717897 (PTHR48228, Bilateria) is seeded by rat Amacr RGD:3048 and AMACR itself, so the result is NO_FAILURE_CORE.
- NEW GO:0005759 mitochondrial matrix (IC):
  - function: [source: PMID:11060359 "the mitochondrial enzyme plays a crucial role in the mitochondrial beta-oxidation of the breakdown products of pristanic acid"]. That substrate is made in the matrix.
  - soluble monomer with no TM segment [source: PMID:7649182 "It is a monomer of 47 kDa"].
  - N-terminal import signal [source: PMID:11060344 "mitochondrial targeting information is localized between amino acids 22 and 85"].
  - mouse immuno-EM [source: PMID:10770938 "Immunoelectron microscopy and subcellular fractionation located racemase to mitochondria and peroxisomes."].
- Caveat: the signal is not cleaved in mouse [source: PMID:10770938 "the noncleavable N-terminal sequence of the polypeptide acts as a weak mitochondrial"]. No sub-mitochondrial assay exists, so the row is IC.
- New cached paper: PMID:10770938.
- core_functions locations left as peroxisomal matrix + mitochondrion. The matrix site of the mitochondrial activity is inferred, not shown (MMADHC lesson).

## 2026-10-24 correction (after PR #5223 review)

- The HTP GO:0005739 row (MitoCoP proteome) changed UNDECIDED -> ACCEPT in PR #5223, in deference to the curator and for consistency with the EXP, IDA, IBA and IEA rows on the same term; the per-protein call is in uncached supplementary tables. The entry above did not record this. The action-consistency warning it caused is gone.

## ClinGen review update — 2026-12-29

The native refresh preserves 39 GOA contexts and 4 alternative products. All 39 contexts were independently assessed in two annotation batches and integrated by the sole writer. The previous authored NEW mitochondrial-matrix proposal is withdrawn, without changing any native assertion or claiming that matrix residence is false. The direct human evidence and retained MitoCoP Table S1 resolve mitochondrial localization but do not settle sub-mitochondrial topology. The workbook source URL, exact SHA256, target cells and limitations are recorded in AMACR-deep-research-manual.md; no source workbook was copied into this review.

Earlier broad statements excluding all linear-chain acyl-CoA chemistry and implying only one transcript are superseded. [PMID:20442897](https://pubmed.ncbi.nlm.nih.gov/20442897/) demonstrates human AMACR1A alpha-proton exchange on straight-chain acyl-CoAs in vitro, and [PMID:15880524](https://pubmed.ncbi.nlm.nih.gov/15880524/) describes an alternative product lacking the main PTS1. No new physiological linear-fatty-acid pathway or activity of untested products is asserted. [PMID:19156321](https://pubmed.ncbi.nlm.nih.gov/19156321/) supports reversible chemistry but has a correction, so unverified kinetic constants are omitted. [PMID:12512044](https://pubmed.ncbi.nlm.nih.gov/12512044/) adds neonatal liver disease to the biological summary.

Core function remains one racemase activity with peroxisomal and mitochondrial pools. Peroxisomal oxidase-dependent beta-oxidation is not assigned to the mitochondrial dehydrogenase route. The generic catalytic-activity and cytoplasm rows become TOO_GENERAL; the two cytosol import contexts remain non-core. Cargo binding to PEX5 is not an import-receptor function or signaling-receptor mechanism, and no missing GO:0005102 row is manufactured. Retained PAINT IBD/source records are inspected, but full topology/MSA inspection is not claimed.

Reactome R-HSA-193763 currently returns HTTP 404 for both stable and numeric queries while a neighboring positive control succeeds. The original identifier and unresolved machine-fetched title placeholder are preserved; this is an access/version limitation, not a deletion or miscitation verdict. [PMID:20102405](https://pubmed.ncbi.nlm.nih.gov/20102405/) lacks accessible assay text. Their established activity/location claims are retained on independent evidence with explicit provenance limits. Canonical quotations come from the retained source bytes, and three new native Reactome entity/set records distinguish curated location/import assignments from experimental corroboration.

The current Falcon request failed authentication and its Perplexity fallback exhausted quota; the manual research file is explicitly authored. Native history, schema, references, GOA coverage, term branches and quotations are validated separately before publication.

A direct topology assay is not required in principle; matrix is withheld here because two independent matrix-resolving lines have not been established, and MitoCarta's integrative label is not demonstrated to be independent of the same functional/localization inference.

## PR review corrections — 2026-12-29

Correction to the matrix assessment: reinstate GO:0005759 mitochondrial matrix as NEW/IC. The earlier withdrawal gave insufficient weight to the original combination of matrix-side substrate chemistry and independent targeting/solubility evidence. Rat LCAD in the coupled assay limits the assay claim, not the compartmental logic. A noncleaved targeting region and possible matrix-facing peripheral association do not contradict matrix residence. Retain all existing mitochondrion annotations and keep the current core-function location scope. The remaining processing and physical-partition questions are suitable for targeted validation; this review does not establish a field-wide BIOLOGY gap in matrix localization.

Straight-chain alpha-proton exchange is distinct from racemization of chiral alpha-methyl-branched substrates; the two observations are compatible. Add patient stereochemistry from [PMID:11893780](https://pubmed.ncbi.nlm.nih.gov/11893780/) and a narrowly supported IBLi/Q9UHK6-2 functional knowledge gap from [PMID:21195844](https://pubmed.ncbi.nlm.nih.gov/21195844/), with matched experiments. The IBLi question does not generalize to every alternative product. Positive HPA findings are in the annotation reason; open requests now ask for specific image or source inspection. Readability corrections preserve existing identifiers, source titles and quotations. The previously published history record remains immutable; the new native history record records this correction.
