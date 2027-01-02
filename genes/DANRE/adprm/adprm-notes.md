# adprm notes (DANRE, Q7T291, ZFIN:ZDB-GENE-040426-1406)

## How the source files were made

- `adprm-uniprot.txt` (EBI dbfetch), `adprm-goa.tsv` (QuickGO through the repo's own fetch code, 13 rows) and
  the stub `adprm-ai-review.yaml` were prepared before this session. The accession in all three is Q7T291; QuickGO
  also carries the four ZFIN IDA rows and the ND row on the TrEMBL accession F1R6I0 for the same gene (repo
  issue 4462), with identical terms, codes, references and dates, so nothing turns on which accession is used.
- `publications/PMID_22848751.md` (full text) and `publications/PMID_25692488.md` (full text) were already
  cached. This session cached PMID:18352857 and PMID:19379742 (abstract only; no PMC record) and PMID:29348648
  (full text) with `pubs.py`.
- `just phylo DANRE adprm` could not be run: data.pantherdb.org is unreachable from here, so there is no
  `adprm-phylo.yaml`. Where an IBA row needed tree evidence I quoted the family file
  `interpro/panther/PTHR16509/PTHR16509-tree-nodes.yaml`, which was generated earlier with `just phylo-family`
  and covers the same node. zfin.org is also blocked, so ZFIN's own annotation and publication records could not
  be read; everything said about the ZFIN rows comes from the GOA file and QuickGO.
- Every GO id authored in this review (`core_functions`) was checked live on QuickGO: GO:0047631
  "ADP-D-ribose diphosphatase activity" and GO:0047734 "CDP-glycerol diphosphatase activity", both current. The
  terms discussed but not authored were checked too: GO:0008663 "2',3'-cyclic-nucleotide 2'-phosphodiesterase
  activity" (definition: "nucleoside 2',3'-cyclic phosphate + H2O = nucleoside 3'-phosphate"), GO:0030145
  "manganese ion binding", GO:0043262 "ADP phosphatase activity", GO:0016787 "hydrolase activity", GO:0005575
  "cellular_component". None is obsolete.

## Literature searches

Europe PMC REST, this session: `"ADPRibase-Mn" OR ADPRM OR "Mn2+-dependent ADP-ribose/CDP-alcohol
diphosphatase"`; `"zgc:64213"`; `(adprm OR "zgc:64213") AND zebrafish`; `adprm AND "Danio rerio"`;
`"2NXF" OR "LOC 393393"`; `TITLE_ABS:("ADP-ribose/CDP-alcohol")`; `"CDP-alcohol diphosphatase"`;
`"CDP-alcohol pyrophosphatase"`; `"ADPRibase-Mn" AND (plant OR Arabidopsis OR rice)`;
`"ADP-ribose/CDP-alcohol diphosphatase" AND zebrafish`; `(CITES:22848751_MED)`; `At4g24730`;
`CDP-glycerol AND zebrafish`; `TITLE_ABS:("CDP-glycerol") AND (vertebrate OR fish OR zebrafish)`.

What this returns for the zebrafish gene is one paper, PMID:22848751, plus the three papers on the rat and human
orthologues (PMID:18352857, PMID:19379742, PMID:25692488) and the engineering paper PMID:29348648. The six papers
citing PMID:22848751 are about other phosphoesterases (CpdB, SMPDL3A), catalytic scaffolds, the human and
engineered ADPRibase-Mn, and a zebrafish mineral-metabolism review. The hits for `adprm AND zebrafish` are
toxicology and oxidative-stress papers that match on unrelated abbreviations, not on this gene. In particular:
**no publication localises zebrafish Adprm protein or reports its expression pattern**, and no mutant,
morphant or knockdown of this gene has been reported. That is the search behind accepting the ND row.

## Biochemistry of the zebrafish protein (all from PMID:22848751, full text)

Purified recombinant protein (8-His-MBP fusion cut with TEV, identity confirmed by MALDI-TOF peptide mass
fingerprint over 69% of the sequence), assayed at 5 mM Mn2+ and 500 µM substrate with products checked by HPLC.

- Substrate panel: [source: PMID:22848751 "The enzyme hydrolyzed the phosphoanhydride linkages of ADP-ribose, CDP-glycerol, CDP-choline, CDP-ethanolamine and ADP at significant rates, one of the products of hydrolysis being AMP or CMP in every case"].
  Not attacked: ADP-glucose, UDP-glucose, CDP-glucose, CDP, CMP, AMP, 3',5'-cAMP.
- Preference: [source: PMID:22848751 "ADP-ribose was the best substrate, as judged from the higher catalytic efficiency"],
  with Table 1 kcat/KM (M⁻¹s⁻¹) ADP-ribose 3.4×10⁵ > CDP-glycerol 4.8×10⁴ > CDP-ethanolamine 3.2×10⁴ >
  2',3'-cAMP 2.2×10⁴ > CDP-choline 5.6×10³ > ADP 6.6×10² > cADPR 2.8×10¹
  [source: PMID:22848751 "ADP-ribose53±11(3.4±0.01)×105"], [source: PMID:22848751 "CDP-glycerol2000±1400(4.8±0.07)×104"],
  [source: PMID:22848751 "ADP2650±1300(6.6±0.7)×102"]. kcat is highest on the CDP-alcohols
  [source: PMID:22848751 "For the wild-type zebrafish enzyme, the highest k cat values were for the hydrolysis of CDP-alcohols."];
  the ADP-ribose preference comes from its 53 µM KM.
- 2',3'-cAMP: [source: PMID:22848751 "The phosphodiester 2′,3′-cAMP was also attacked at a rate similar to other substrates, and the formation of 3′-AMP as the major product (95%; formed by hydrolysis of the P-O2′ linkage)"];
  one active site, shown by competition [source: PMID:22848751 "The results agreed with this prediction: 72 µM and 144 µM ADP-ribose inhibited the rate of hydrolysis of 1680 µM 2′,3′-cAMP by 30% and 47%, respectively"];
  authors' reading [source: PMID:22848751 "Therefore, the hydrolysis of 2′,3′-cAMP by ADPRibase-Mn seems another manifestation of this ‘non-specific’ activity of phosphodiesterases having either a broad or a strict substrate specificity."];
  and H97A separates it from the rest [source: PMID:22848751 "Characterization of zebrafish H97A-ADPRibase-Mn indicates that the mutated residue is important for catalysis with all the substrates except 2′,3′-cAMP, as in this case the catalytic efficiency was not affected by the mutation."].
- Metal: [source: PMID:22848751 "In our hands, the recombinant enzyme was dependent on Mn2+ for full activity (Figs. 3 and 4), like rat ADPRibase-Mn purified from liver or expressed in bacteria"];
  two sites [source: PMID:22848751 "A high-affinity Mn2+-binding event would be required for activity on all the substrates, and it would correspond to the occupation of the Mn2+ site of the dinuclear center."];
  the centre is read as Fe/Mn [source: PMID:22848751 "Altogether, these results support the view that active ADPRibase-Mn contains a Fe-Mn heteronuclear center as suggested by Bitto et al."];
  H97A raises the high-affinity constant [source: PMID:22848751 "Adjustment of the data to equation I gave values of KA≈130 µM (i.e. 8-fold higher than for the wild-type enzyme)"].
  Unlike the rat enzyme, Mg2+ gives about 25% activity, and the H97A mutation lowers the Mg2+- and Mn2+-dependent
  activities equally, which the authors use to show the Mg2+ activity is not a bacterial contaminant.
- cADPR: almost inactive (2.8×10¹ M⁻¹s⁻¹, 150-fold below rat), and
  [source: PMID:22848751 "These Blast searches gave negative results indicating that the known pathways of cADPR synthesis may be absent in zebrafish."].
  GOA carries no cADPR hydrolase row on this gene, which is right.
- Family conclusion of the paper: [source: PMID:22848751 "This work demonstrates that the pyrophosphatase activity on both ADP-ribose and CDP-alcohols is indeed a general feature of ADPRibase-Mn-like family members"].
- No cellular work at all; the biological role is open [source: PMID:22848751 "The possible immune role of ADPRibase-Mn is unknown."].

Orthologues, for comparison: human ADP-ribose fastest, CDP-alcohols 70–90%, 2',3'-cAMP 40%
[source: PMID:25692488 "The CDP-alcohols (CDP-choline, CDP-ethanolamine and CDP-glycerol) followed near at 70%–90% of the ADP-ribose rate."],
[source: PMID:25692488 "Somewhat slower (40%) was the hydrolysis of 2´,3´-cAMP, and even slower the reactions of ADP and cADPR."];
rat enzyme purified from liver supernatant and family enriched in rodent immune cells
[source: PMID:18352857 "ADPRibase-Mn (Mn2+-dependent ADP-ribose/CDP-alcohol pyrophosphatase) was earlier isolated from rat liver supernatants"];
and the minor activities are of uncertain significance
[source: PMID:29348648 "The possible physiological role of the enzymatic phosphohydrolysis of cADPR by ADPRibase-Mn is uncertain because the magnitude of the activity is small compared to its major activities."].

## Seed and node

Both sole-seeded IBD gains sit on PANTHER:PTN000421113 with ZFIN:ZDB-GENE-040426-1406 as the only seed, dated
2020-04-08, and each reaches 100 proteins in 59 species (re-counted this session from QuickGO by
`withFrom=PTN000421113` for each term: 100 rows, 100 distinct proteins, 59 taxa, every row carrying exactly
`PANTHER:PTN000421113|ZFIN:ZDB-GENE-040426-1406` and the qualifier `enables`; the receiving proteins include
human Q3LIE5, rice Q8H5F8 and Arabidopsis Q9SB68). The "only seed" claim therefore checks out, and one seed is
not by itself weak support.

**GO:0008663, 2',3'-cyclic-nucleotide 2'-phosphodiesterase activity — the seed holds, the term does not say
what the gain claims.** The experiment is real and well controlled: product identified as 95% 3'-AMP, which is
precisely the 2'-phosphodiesterase reaction the term defines, and competitive inhibition by ADP-ribose places it
in the same active site. The catalytic efficiency, 2.2×10⁴ M⁻¹s⁻¹, is only 15-fold below the best substrate and
four-fold above CDP-choline, so this is not noise, and I could find no dedicated 2'-specific cyclic-nucleotide
phosphodiesterase in zebrafish for the same chemistry (CNPase cleaves the 3'-O side, giving 2'-AMP). But nothing
shows the activity is used: the authors read it as the general low-activation-energy P-O2' hydrolysis seen in
phosphodiesterases of unrelated specificities, and the H97A mutant loses 60–500-fold efficiency on every other
substrate while 2',3'-cAMP turnover is untouched, so this reaction does not use the residue the enzyme relies on
to orient its real substrates. Verdict: the IDA is sound as a measurement but the term is an over-annotation for
the fish, so spreading it to 99 other proteins as an inherited function over-states what was shown. This agrees
with `genes/human/ADPRM`, which marks the same term over-annotated on the human IBA row.

**GO:0030145, manganese ion binding — the seed holds; the spread holds for animals and is unverified in the
larger branch.** The metal dependence was measured directly, assigned to a site on the enzyme (H97A shifts its
affinity eight-fold), and manganese binding is also curated as the cofactor of the rat and human proteins. The
reservation is about depth, not about the seed. The tree-nodes file records that the PAINT node is at Eukaryota
with 104 leaves in 62 species, that the single seed leaf PTN000421136 is six steps below it, and that the node's
two daughter branches are a 26-leaf Bilateria branch (which holds the seed) and PTN008358921, 78 leaves in 40
species, which holds no seed. The unseeded branch is where the plant and algal members sit, and
**UniProt curates Mg(2+) and not Mn(2+) as the cofactor of the plant members** (Q9SB68 At4g24730 and Q8H5F8,
`COFACTOR Name=Mg(2+); Xref=ChEBI:CHEBI:18420` with evidence ECO:0000250, i.e. by curator similarity rather than
measurement). Aligning the family members by hand against Q7T291 (Needleman-Wunsch with free end gaps, BLOSUM62)
shows the dinuclear-centre ligands themselves are conserved throughout — D13/Q15/D60/N96/H228/H265/H267 in
zebrafish have exact counterparts in human, rat, Xenopus, the leech Helobdella T1EGZ8, Arabidopsis, rice,
sunflower and the alga Klebsormidium — so the metal site exists family-wide; what differs is the residue
immediately after the GNH[D/E] motif, Glu98 in animals against Cys in every plant and algal sequence checked.
That is a hypothesis about metal preference, not evidence, and it is not strong enough to assert a loss.

So for the gene rows nothing fails: the zebrafish protein is the seed, is inside the clade, and has the
experiment, so both IBA rows transfer correctly to it and are judged on the term alone. At family level I would
go a little further than `interpro/panther/PTHR16509/PTHR16509-review.yaml`, which records both gains as
UNRESOLVED and requests no PAINT change. I agree on GO:0008663: the measurement is genuine, so neither retiring
nor moving the gain is justified by evidence, and UNRESOLVED is the honest verdict. On GO:0030145 I think
TOO_DEEP is the better-supported reading — a eukaryote-level Mn-binding gain from one teleost seed, with no seed
and a conflicting curated cofactor in the 78-leaf sister branch, asserts more than was measured — but I have not
written that into the family file, because the family review was made with the tree in hand and mine was not
(PANTHER is unreachable here, so I can see only what the tree-nodes summary reports), and because the plant
metal has never actually been measured either way. The disagreement is recorded here rather than acted on.

The two three-seed gains at the same node (GO:0047631, GO:0047734, rat + human + zebrafish, dated 2026-05-29)
are not sole-seeded and are accepted: the fish measurements, the human panel and the rat panel agree, and the
paper's own conclusion is that ADP-ribose and CDP-alcohol hydrolysis are general to the family.

## The ND row

ZFIN's `is_active_in GO:0005575` ND (GO_REF:0000015) is dated 2005-01-03, seven years before the only paper on
this gene — the kind of date that can mean a bulk stamp rather than a search. Re-checked rather than assumed: the
2012 paper works entirely on purified recombinant protein and reports no localisation, no antibody, no fusion and
no fractionation, and the searches above find nothing else on the zebrafish protein, so the ND still holds on its
own terms. It is the INFERABLE case, not a true gap: the protein has no signal peptide, transmembrane segment or
targeting sequence, the rat orthologue was purified from liver supernatant, and Reactome places human ADPRM in
the cytosol, so the location is inferable from the orthologues even though it has not been shown in fish. That
inference is not zebrafish literature and so does not make the ND stale. I did not propose a `NEW` cytosol row:
it would rest entirely on orthologue evidence, in the one aspect where a curator has recorded that a search
found nothing, and GO:0005829 in `core_functions.locations` would assert for the fish what was shown for human
and rat. Note that mouse Adprm carries the same ND in all three aspects (MGI, 2010) and TAIR carries a CC ND on
Arabidopsis Q9SB68, so this is a family-wide absence of cell-biological work, not a zebrafish-specific gap.

## What could not be checked

- The PANTHER tree itself (node position, events, losses on the path, alignment coverage): data.pantherdb.org is
  blocked, so everything said about the node comes from the committed tree-nodes summary, and no per-gene
  `adprm-phylo.yaml` exists. `missing_tree_evidence` warnings on the two over-annotated/non-core IBA rows are
  expected for that reason.
- ZFIN's own records (zfin.org blocked): which figure or panel of PMID:22848751 the curator used for each IDA
  row, and whether ZFIN holds unpublished expression data.
- The supplementary tables of both papers (S3 Table of PMID:25692488, S3 Fig alignment of 108 family members)
  are not in the cached text, so residue conservation was re-derived here from UniProt sequences rather than
  read off the published alignment.
- Whether 2',3'-cAMP or CDP-glycerol occur in zebrafish tissue at all: no measurement exists for either in fish
  (`TITLE_ABS:("CDP-glycerol") AND (vertebrate OR fish OR zebrafish)` returns nothing).
