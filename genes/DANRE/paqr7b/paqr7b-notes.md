# paqr7b notes (DANRE, Q801G2)

## Session log

- Source files were prepared before this session: `paqr7b-uniprot.txt` (EBI dbfetch; rest.uniprot.org is
  blocked here), `paqr7b-goa.tsv` from QuickGO via the repo's fetch code (18 rows), the stub review with
  every GOA row, and a table made from QuickGO in the session and not committed: `paqr7b-PTN000465518-members.tsv`, which lists the four IBA rows
  of PANTHER:PTN000465518 with their seeds and dates and the 48 proteins (22 taxa) that receive them.
- No deep-research file. Literature was found by hand with Europe PMC REST searches
  (`TITLE:"membrane progestin receptors" AND TITLE:"endoplasmic reticulum"`; `TITLE:"PAQR proteins"`;
  `"paqr7b"`; `TITLE:"mPRalpha" AND TITLE:"G protein"`; `TITLE:"adiponectin receptors" AND TITLE:"ceramidase"`;
  `TITLE:"progestin membrane receptor alpha subtypes"`) and cached with the repo's `pubs.py`.
- Newly cached PMIDs: 16959873, 17082257, 16044242, 25855295, 28329765, 32387526, 42555221, 18603275,
  19453184, 32703434, 18343488, 23161870, 26067383, 11916977 (12601167, 15862564, 12802337, 17724343 were
  already cached). 16899559, 16959873, 17082257, 16044242, 42555221 are abstract-only.
- GO ids authored here were checked live on QuickGO (label, obsolete flag, definition, children):
  GO:0004888, GO:0005496, GO:0005886, GO:0007194, GO:0043401, GO:0043410, GO:0001556, GO:0030518,
  GO:0003707, GO:0038054. Annotation sets of human PAQR5-PAQR9, human/mouse PAQR7 and PAQR8 and seatrout
  Q801D8 were read from the QuickGO annotation API.
- `just phylo` / `just phylo-family` could not run (data.pantherdb.org blocked), so there is no
  `paqr7b-phylo.yaml` or `PTHR20855-tree-nodes.yaml`. Everything said below about PTN000465518 comes from
  the QuickGO rows themselves (seeds, date, qualifier, recipients); nothing is said about the node's taxon,
  event or depth. zfin.org is blocked, so ZFIN's own records were not consulted.

## Identity

- 354 aa, seven predicted transmembrane helices with the N-terminus inside and the C-terminus outside
  (`TOPO_DOM 1..76 Cytoplasmic` ... `TOPO_DOM 340..354 Extracellular`, ECO:0000255), PANTHER
  [source: file:DANRE/paqr7b/paqr7b-uniprot.txt "DR PANTHER; PTHR20855:SF41; MEMBRANE PROGESTIN RECEPTOR ALPHA; 1."],
  Pfam PF03006 HlyIII, InterPro IPR004254 AdipoR/HlyIII-related.
- Named mPRalpha in the 2003-2006 papers and mPRalpha2 in the knockout papers, because zebrafish has two
  mPRalpha paralogs [source: PMID:32387526 "Zebrafish has two additional mPR paralogs (mPRα2 (Paqr7b), mPRγ2 (Paqr5b)), likely due to teleost specific genome duplication"].
  Both paralogs and paqr8 (mPRbeta, ZDB-GENE-030728-3, UniProtKB:Q801G3) sit in PTHR20855 and in
  PTN000465518. Papers on "zebrafish mPRalpha" from the Zhu/Thomas groups are on this gene; the seatrout
  protein of PMID:12574519 is UniProtKB:Q801D8.

## Literature

### The annotation paper: PMID:16899559 (abstract only)

- [source: PMID:16899559 "The zebrafish mPRalpha and a previously uncharacterized mPRbeta isoform were stably expressed in nuclear progesterone receptor-deficient mammalian breast cancer cells, MDA-MB-231."]
- Surface expression: [source: PMID:16899559 "Expression and surface localization of the receptors were verified by flow cytometry, biotin surface labeling, and Western blotting."]
- Binding: [source: PMID:16899559 "Plasma membrane proteins from mPRalpha- or mPRbeta-transfected cells showed high affinity (mPRalpha, K(d) 7 nM; mPRbeta, K(d) 12 nM), saturable, displaceable, single-binding sites specific for 17,20beta-DHP, whereas negligible specific 17,20beta-DHP binding was observed in nontransfected cells."]
- MAPK: [source: PMID:16899559 "Progestin treatment caused significant activation of mitogen-activated protein kinase (MAPK) within 5 min in cells transfected with either of the receptors"]
- cAMP and Gi: [source: PMID:16899559 "This progestin significantly decreased cAMP levels in both mPRalpha- and mPRbeta-transfected cells in a dose-responsive and time-dependent manner."];
  [source: PMID:16899559 "signaling of the zebrafish mPRalpha was blocked by pertussis toxin, implying activation of a G(i) protein"]
- Every experimental row on this gene (ZFIN and UniProt alike) comes from this one paper. The abstract
  states each of the assayed endpoints, so the rows can be checked without the full text, which is not cached.

### Oocyte maturation: PMID:12574519 (full text cached) and the knockouts

- The paper characterises the seatrout receptor, but the zebrafish experiment is explicit:
  [source: PMID:12574519 "Antisense studies could not be performed with seatrout oocytes because of their fragility."];
  [source: PMID:12574519 "the homologous mPR gene in zebrafish (mPRα; ref. 21 ) was cloned for antisense microinjection studies because their oocytes tolerate these procedures"];
  [source: PMID:12574519 "The percentage of oocytes that matured was significantly lower in the mPRα antisense groups"];
  [source: PMID:12574519 "These results from the antisense experiments provide more direct evidence of an involvement of the putative mPR in progestin induction of oocyte maturation in teleosts."]
  So the ZFIN IMP (GO:0001556) and the two ISS rows from Q801D8 are on the right gene; 80% protein identity
  between the two orthologs [source: PMID:12574519 "The nucleotide sequence of the zebrafish cDNA was 73% identical with that of seatrout, whereas the deduced amino acid sequence displayed 80% identity."].
- Genetic confirmation, not yet in GOA (a curation gap, not a knowledge gap):
  [source: PMID:32387526 "Fully-grown immature stage IVa oocytes from mprα1−/− (paqr7a−/−), mprα2−/− (paqr7b−/−), mprβ−/− (paqr8−/−), and mprγ2−/− (paqr5b−/−) showed impaired oocyte maturation in response to DHP stimulation"];
  [source: PMID:32387526 "Among single mutants, mprα2−/− (paqr7b−/−) oocytes exhibited the most significant reduced oocyte maturation"]
- A second laboratory disagrees about the single mutants:
  [source: PMID:42555221 "The null-mutant strains of paqr7a, paqr7b, and paqr8 presented no significant abnormalities in reproductive functions."];
  [source: PMID:42555221 "These results indicate that Paqr7a, Paqr7b, and Paqr8 are required for the preparation of the nucleolus during oogenesis."]
  Both groups agree the paralogs are required together; the size of the single-gene requirement is open.
  This is why GO:0001556 is KEEP_AS_NON_CORE with the disagreement stated, not ACCEPT as a core function.

### Is it a G protein-coupled receptor? The field does not agree

- For: [source: PMID:17082257 "Coimmunoprecipitation experiments demonstrate the receptors are directly coupled to the G(i) protein."]
  and the pertussis-toxin data above. The same paper nonetheless places the mPRs outside the GPCR
  superfamily: [source: PMID:17082257 "mPRs arose from Eubacteria independently from members of the GPCR superfamily, which arose from Archeabacteria, suggesting convergent evolution of seven-transmembrane hormone receptors coupled to G proteins"]
- Against: [source: PMID:18603275 "their progesterone-dependent signaling in yeast does not require heterotrimeric G-proteins, thus calling into question the characterization of the mPRs as a novel class of G-protein coupled receptor"].
  That same study is independent support for the receptor claim itself:
  [source: PMID:18603275 "we demonstrate unequivocally that mPRalpha, mPRbeta and mPRgamma can sense and respond to progesterone with EC(50) values that are physiologically relevant"]
- Flat contradiction of the whole model, for human and fish mPRs:
  [source: PMID:16959873 "we found no evidence that human or fish mPRs regulate cAMP production or MAPK (ERK1/2 or p38) activation upon progesterone stimulation"];
  [source: PMID:16959873 "we demonstrate that transfected mPRs, as well as endogenous human mPRalpha, localize to the endoplasmic reticulum"];
  [source: PMID:16959873 "Our results therefore do not support the concept that mPRs are plasma membrane receptors involved in transducing nongenomic progesterone actions."]
  Weighed against: the zebrafish surface labelling is direct, human PAQR8 has an independent
  plasma-membrane IDA from HPA (GO_REF:0000052, QuickGO), and the yeast reconstitution reproduces the
  progestin response. So the plasma-membrane and binding rows stand and the dispute is recorded.
- Structure of the family contradicts the GPCR fold:
  [source: PMID:25855295 "AdipoR1 and AdipoR2 were predicted to contain seven transmembrane helices with the opposite topology to G-protein-coupled receptors"];
  [source: PMID:25855295 "The seven-transmembrane helices, conformationally distinct from those of G-protein-coupled receptors, enclose a large cavity where three conserved histidine residues coordinate a zinc ion"].
  Note that PMID:17082257 infers an extracellular N-terminus for mPRalpha from antibody staining
  [source: PMID:17082257 "Flow cytometry and immunocytochemical staining of whole MDA-MB-231 cells stably transfected with the mPRalphas using antibodies directed against their N-terminal regions show the receptors are localized on the plasma membrane and suggest the N-terminal domain is extracellular."],
  which disagrees with the computed topology on the UniProt record and with the AdipoR structures. This was
  not resolvable here and is left as a question.
- Consequence for curation: GO:0007193 (an adenylate cyclase-inhibiting *G protein-coupled receptor*
  signaling pathway) asserts the receptor class, which is what is contested, while the observation behind
  the row is a pertussis-toxin-sensitive fall in cAMP. The row is MODIFYed laterally to GO:0007194 negative
  regulation of adenylate cyclase activity, keeping the observation and dropping the class claim.

### Family context

- [source: PMID:16044242 "published data indicate that the prokaryotic members of this family appear to encode hemolysin-type proteins, while in eukaryotes, PAQR proteins encode functional receptors with a broad range of apparent ligand specificities"]
- [source: PMID:28329765 "ADIPOR2 possesses intrinsic basal ceramidase activity that is enhanced by adiponectin"]
- [source: PMID:19453184 "we demonstrate that human PAQRs from all three classes are antagonized by both 1(S),2(R)-d-erythro-2-(N-myristoylamino)-1-phenyl-1-propanol, a ceramidase inhibitor, and TNFalpha"]

## Seed and node

PANTHER:PTN000465518 carries four IBD-derived rows that reach this gene (QuickGO WITH/FROM, dates and
recipient counts from `paqr7b-PTN000465518-members.tsv`). Each row goes to 48 proteins in 22 taxa, all of
them PAQR7/PAQR8 (mPRalpha/mPRbeta) proteins: human PAQR7 and PAQR8 and their mouse, rat, dog, pig, cow,
horse, macaque, gorilla, chimpanzee, opossum, platypus, chicken and green anole counterparts, Xenopus
laevis mpr-a and paqr8, medaka, spotted gar and the three zebrafish paralogs, six Branchiostoma floridae
sequences, one Ciona intestinalis and one Strongylocentrotus purpuratus sequence (every species name read
from the UniProt record of a member accession, not from the taxon id).

**GO:0003707 nuclear steroid receptor activity, sole seed ZFIN:ZDB-GENE-030728-2 (paqr7b), 2017-02-28 — the
seed is the right gene and the paper supports what the curator meant, but the term no longer means that, so
neither the seed row nor the spread holds today.**

- The gene is right: PMID:16899559 is about zebrafish mPRalpha and mPRbeta, and paqr7b is mPRalpha.
- The data are right: cell-surface expression, nanomolar plasma-membrane progestin binding, rapid MAPK and
  cAMP responses.
- The term is wrong *now*. GO:0003707 currently reads "A nuclear receptor activity regulated by steroid
  binding and modulating the transcription of specific gene sets transcribed by RNA polymerase II", is_a
  GO:0004879 nuclear receptor activity, part_of GO:0030518. paqr7b has no DNA-binding or nuclear-receptor
  ligand-binding domain and was assayed in nuclear-progesterone-receptor-deficient cells.
- The term history (QuickGO) explains the whole case and exonerates both curators: on 2022-03-06 the term
  was renamed from "steroid hormone receptor activity" to "nuclear steroid receptor activity"; on
  2024-06-16 it lost `is_a GO:0038023 signaling receptor activity` and gained `is_a GO:0004879`; on
  2024-11-12 its definition was replaced ("Combining with a steroid hormone and transmitting the signal
  within the cell to initiate a change in cell activity or function" → the nuclear-receptor definition) and
  its `part_of` moved from GO:0043401 to GO:0030518. The UniProt IDA (2009-06-05) and the PAINT IBD
  (2017-02-28) both predate all of that, and under the old wording the annotation was exactly right.
- Verdict: the seed row and the IBA are MODIFY, not REMOVE — the claim survives, the term does not. The
  replacement used here is GO:0004888 transmembrane signaling receptor activity (checked live). GO:0004930
  G protein-coupled receptor activity is deliberately not proposed, for the reasons above; GO has no
  progestin-specific membrane receptor term, although it has GO:0038054 for the G protein-coupled estrogen
  receptor, so one is proposed in `proposed_new_terms`.
- Reach of the error. Human PAQR7 (Q86WK9), human PAQR8 (Q8TEZ7), mouse Paqr7 (Q80ZE4) and mouse Paqr8
  (Q80ZE5) have **no informative experimental molecular-function annotation**: besides bare GO:0005515
  protein-binding IPI rows from interactome screens, their only MF rows are this IBA and GO:0005496 from the
  same node (QuickGO, read this session). Each of them, and this gene, then carries
  `involved_in GO:0030518 nuclear receptor-mediated steroid hormone signaling pathway` by GO_REF:0000108
  with WITH/FROM GO:0003707 — a logically correct inference over a stale premise, and the exact opposite of
  the non-genomic action these proteins are known for. The seatrout protein that was actually characterised
  in PMID:12574519, Q801D8, picks up the same two terms by TreeGrafter (GO_REF:0000118, node
  PTN007680872), so the correction is needed there too.
- Comparator check (QuickGO, GO:0003707 in human, 121 rows): the term's human holders are nuclear
  receptors — NR3C1, NR3C2, PGR, PPARA/D, RXRA/B/G, VDR, NR4A3 — plus PAQR7 and PAQR8 by this IBA alone.
  No membrane receptor carries it experimentally. Conversely human PAQR5, PAQR6 and PAQR9 (mPRgamma, delta,
  epsilon) carry `GO:0038023 signaling receptor activity` by IBA from the family-wide node PTN000465443 and
  nothing from PTN000465518, so GO's own practice for the other mPRs is a receptor-activity term, which is
  what this review proposes for paqr7b.

**The other three rows at the same node hold.**

- GO:0005496 steroid binding (seeds paqr7b and paqr8, 2017-02-28): both seeds were measured in the same
  paper (Kd 7 nM and 12 nM); ACCEPT, and sound at the node.
- GO:0005886 plasma membrane, is_active_in (seeds human PAQR8, paqr7b, paqr8, 2017-02-28): surface
  labelling on the zebrafish proteins, an independent HPA IDA on human PAQR8; ACCEPT.
- GO:0048545 response to steroid hormone (seeds paqr7b and paqr8, 2021-05-30): true, broad, safe for the
  clade; KEEP_AS_NON_CORE at gene level and sound at the node.
- One seed is not weak support, and the gene appearing in its own WITH/FROM is expected rather than
  circular: it marks that the target itself carries the experimental evidence behind the node.

## What could not be checked

- The PANTHER tree (node taxon, event, depth, how the seeds sit below the node, PAINT losses) — the host is
  blocked and `just phylo` cannot run. The GO:0003707 verdict does not depend on tree position: no protein
  in PTHR20855 is a nuclear receptor, so the term belongs at no node in this family. The proposed
  PAINT action is REMOVE_IBD with no target node (a PTHR20855 family review is drafted but not in the repository
  yet).
- PMID:16899559 full text (abstract-only cache); all rows from it were checkable from the abstract.
- ZFIN's own annotation records and the dates on which ZFIN made its rows.
- Whether the three Branchiostoma, Ciona and sea urchin sequences below the node bind progestins at all —
  no literature was found for them.
