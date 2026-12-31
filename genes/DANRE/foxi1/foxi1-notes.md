# foxi1 notes (DANRE, Q804B2)

## Session log (2026-12-13)

- Source files were prepared before this session: `foxi1-uniprot.txt` from the EBI Proteins
  API (rest.uniprot.org is blocked here; entry Q804B2 is TrEMBL, "Unreviewed", PE 2), and
  `foxi1-goa.tsv` from the repo's own fetch_goa_data against QuickGO (48 rows). Every PMID in
  those files was already cached under `publications/`. fetch-gene was not re-run.
- No deep-research file exists and none was generated. Literature work was done by hand from
  the cached GOA papers plus Europe PMC REST searches (`foxi1 AND zebrafish`, 299 hits screened
  by title; `TITLE:"FoxI1" AND TITLE:chromosomes`; `TITLE:foxi1 AND TITLE:ionocyte`;
  `TITLE:foxi3a AND zebrafish`; `Padanad Riley foxi1`; `TITLE:"Foxi1" AND TITLE:pouch`).
- Newly cached with fetch-pmid: PMID:16354687 (Yan 2006, abstract only), PMID:29932895
  (Jin 2018, abstract only), PMID:25662269 (Edlund 2015 review, full text). PMID:21215261
  (Padanad & Riley 2011) was already cached with full text.
- Full text available in cache: PMID:17239227, 18086703, 19268451, 20885782, 21215261, 23078916,
  25662269. All other GOA papers are abstract-only, so their IMP/IGI rows are judged on the
  abstract plus deference to ZFIN curators, who read the full text.
- The PANTHER tree (`just phylo`) cannot be run here; IBA rows were judged on the family biology
  only. No IBA row is overruled.
- zfin.org and alliancegenome.org are blocked; ZFIN genotype/morpholino ids in WITH/FROM could
  not be resolved there. Gene ids were resolved from the repo's own UniProt files:
  ZDB-GENE-980526-280 = dlx3b (dlx3b-uniprot.txt), ZDB-GENE-990415-72 = fgf8a
  (fgf8a-uniprot.txt). ZDB-GENE-990415-50 is not in a local file (probably dlx4b, given the
  Solomon 2004 abstract, but not verified). ZDB-GENO-980202-822 is used for ace (fgf8) in the
  fgf8a review.

## Identity, alleles and naming

- Q804B2 is zebrafish foxi1 (ZFIN ZDB-GENE-030505-1), 377 aa, forkhead DNA-binding domain
  141-235 (UniProt FT DNA_BIND, PROSITE-ProRule PRU00089; InterPro IPR001766). The record's
  only reference is Solomon et al. 2003 (hearsay).
- Several mutant loci from early screens turned out to be foxi1:
  - hearsay [source: PMID:12538519 "We show that hearsay disrupts foxi1, a forkhead domain-containing gene, which is expressed in otic precursor cells before placodes become visible"].
  - foxi one (foo), four insertional alleles [source: PMID:12702667 "We identified four insertional alleles of foxi one (foo), an embryonic lethal mutation in zebrafish that displays defects in both otic placode and the jaw"].
  - no soul [source: PMID:12736211 "the zebrafish mutation no soul, in which epibranchial placodes are defective, disrupts the fork headrelated, winged helix domain-containing protein Foxi1"].
  - quadro (quo) from the Malicki 1996 ear screen; foxi1 mRNA is destabilised by a retrotransposon
    insertion [source: PMID:19268451 "we analyzed the foxi1 gene of the quo mutant and found that expression of foxi1 is strongly suppressed by insertion of an 8-kb retrotransposon in its 3’-untranslated region"].
    This links PMID:9007247 (quadro) to foxi1, and the 1996 phenotype matches
    [source: PMID:9007247 "As revealed by dlx-3 expression, the otic field in the mutant embryos is smaller or split into two fields."].
- Paralogs to keep apart: foxi2, foxi3a, foxi3b. foxi3a/foxi3b are the ionocyte genes; foxi1
  acts upstream of them [source: PMID:19268451 "the depletion of foxi1 resulted in complete suppression of foxi3a"].
  None of the GOA papers here appears to be about a paralog instead of foxi1.

## Molecular function

- Forkhead-domain transcription factor. Direct experiments on the zebrafish protein are thin:
  - Yeast one-hybrid-style screen with zebrafish FoxI1 fused to the Gal4 activation domain
    [source: PMID:18086703 "Zebrafish FoxI1 cDNA coding region was subcloned into pYoh-1 at the multiple cloning site and fused with the Gal4 activation domain and the HA epitope tag"];
    the recovered genomic fragments carry a forkhead-type motif
    [source: PMID:18086703 "The less frequent motif was identical to the published binding site (Figure 2B), however, the more commonly represented binding site, TSATTGGYY, while similar, had some obvious differences"].
  - In embryos, one of two tested fragments responded to foxi1 knockdown, suggesting repression
    [source: PMID:18086703 "In this study, we further found that FoxI1 has an inhibitory role on GFP expression in the context of certain genomic fragments."].
  - Yan et al. 2006 (Burgess lab, abstract only; the abstract does not name the species of the
    construct or the cell line) report FoxI1-GFP staying on mitotic chromosomes and remodelling
    chromatin [source: PMID:16354687 "found that unlike most transcription factors, FoxI1 remains bound to the condensed chromosomes during mitosis"].
    Treated as supportive of nuclear/chromatin localisation, not as a separate GO activity.
- Its genetic targets in placodes: pax8 is the best-supported downstream gene
  [source: PMID:12538519 "We provide evidence that foxi1 regulates expression of pax8, indicating a very early role for this gene in placode formation."]
  [source: PMID:17239227 "In foxi1 mutants preotic pax8 expression is completely abolished"].
  No direct binding of Foxi1 to a pax8 regulatory element has been shown (open question).

## Biological roles

### Preplacodal and otic competence (core)
- Bmp induces foxi1 in the non-neural ectoderm, where it is one of four competence factors
  [source: PMID:20885782 "Initially, Bmp is required before gastrulation to co-induce four transcription factors, Tfap2a, Tfap2c, Foxi1, and Gata3, which establish preplacodal competence throughout the nonneural ectoderm."]
  [source: PMID:20885782 "These data show that foxi1, gata3, tfap2a and tfap2c are specifically required for formation of preplacodal ectoderm and all placodal derivatives, and are partially redundant in this function."].
- foxi1 and gata3 are needed specifically for posterior placodes
  [source: PMID:23078916 "Thus, whereas tfap2a/c are required for proper development of all cranial placodes, foxi1 and gata3 are required only for posterior placodes and their functions cannot be compensated for by elevating tfap2a."].
- Otic competence with dlx3b; Fgf3/Fgf8 induce, foxi1 makes cells able to respond
  [source: PMID:17239227 "Our results support the hypothesis that Foxi1 and Dlx3b provide competence for cells to respond to Fgf signaling and form an otic placode."]
  [source: PMID:15188428 "Depletion of both foxi1 and dlx3b results in a complete ablation of otic placode formation."]
  [source: PMID:15459102 "We suggest that the Foxi1-Pax8 pathway provides an early 'jumpstart' of otic specification that is maintained by the Dlx3b-Pax2a pathway."].
- foxi1 is activated by Bmp, not by Fgf [source: PMID:17239227 "Bmp signaling activates foxi1, directly and dlx3b, indirectly"].
- Later, Pax2/8 must switch foxi1 off for otic development to continue
  [source: PMID:21215261 "This is necessary to maintain otic fate, as artificially maintaining foxi1 expression blocks further otic development."].
  So the vesicle-stage terms (otic vesicle formation/development/morphogenesis) are downstream
  consequences of the placode-induction role.

### Placodal neurons (core)
- Epibranchial neurons: foxi1 is needed for neurogenin and phox2a and is sufficient to induce
  them [source: PMID:12736211 "Furthermore, ectopic expression of foxi1 is sufficient to induce phox2a-positive and neurogenin-positive cells."].
- Otic neurons and anterior lateral line ganglia
  [source: PMID:23571216 "Loss of Foxi1 prevents neuronal precursor formation without affecting hair cell specification"]
  [source: PMID:23571216 "the progenitors of the anterior lateral line ganglia also arise from the OEPD in a Foxi1-dependent manner"].
- The no soul allele also lacks arch-associated noradrenergic cells
  [source: PMID:10191060 "no soul lacks arch-associated NA cells and has defects in pharyngeal arches"].

### Pharyngeal pouches and jaw (core developmental role, non-autonomous on cartilage)
- foo mutants: pouch fgf3 not maintained, neural crest dies, cartilage reduced
  [source: PMID:12702667 "In foo/foo embryos, we observed a failure to maintain fgf3 expression in the pouches, followed by apoptosis of neural crest cells in adjacent arches."].
- Later mechanism: ectodermal Foxi1 drives wnt4a for pouch morphogenesis
  [source: PMID:29932895 "Here we show that ectodermal Foxi1 acts downstream of Fgf8a during the late stage of pouch development to promote rearrangement of pouch-forming cells into bilayers."].
- Neural crest terms (migration, development) are secondary: foxi1 is not required for neural
  crest specification [source: PMID:20885782 "Foxi1 and Gata3 are required for preplacodal ectoderm but not neural crest."].

### Epidermal ionocytes (non-core)
- foxi1 is required upstream of deltaC/foxi3a for vH-ATPase-rich ionocytes
  [source: PMID:19268451 "But actual results were that depletion of foxi1 and its downstream foxi3a by foxi1 MO resulted in elimination of only vH-MRC and, in contrast, suppression of foxi3a by foxi3a MO resulted in elimination of both vH-MRC and NaK-MRC."]
  but not for keratinocytes [source: PMID:19268451 "no apparent inhibition of keratinocyte development was seen in foxi1 morphants, indicating that foxi1, unlike bmp7, is not required for keratinocyte specification."].
- GO:0062236 ionocyte differentiation (created 2020, after ZFIN's 2009 annotation of this
  paper with epidermal cell fate specification) is carried by zebrafish foxi3a and foxi3b
  (QuickGO, IMP, PMID:17555741), so a NEW row for foxi1 was added.

## Comparator / term checks

- QuickGO term look-ups (live, 2026-12-13): GO:0000981, GO:0003700, GO:0005634, GO:0043049,
  GO:0060788, GO:0061550, GO:0048703, GO:0062236 are all current, not obsolete.
- QuickGO annotations to GO:0062236: 4 rows, all ZFIN IMP (mafba, mafb, foxi3a, foxi3b).

## Things I could not check

- Full text of the abstract-only GOA papers (12538519, 12702667, 12736211, 15188428, 15459102,
  15604103, 23571216, 25044691, 9007247, 10191060), so figure-level details behind ZFIN's
  neural crest, neuron development and lateral line ganglion rows were not read.
- The species of the FoxI1 construct in PMID:16354687 (full text not available from Europe PMC).
- The PANTHER tree for the six IBA rows.
- Identity of ZDB-GENO-980202-981, ZDB-GENE-990415-50 and the morpholino ids.
