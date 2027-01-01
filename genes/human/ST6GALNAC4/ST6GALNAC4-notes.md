# ST6GALNAC4 (Q9H4F1) — research notes

Reviewer notes for the GO annotation review. Written 2026-12-31. GOA snapshot:
`ST6GALNAC4-goa.tsv`; UniProt snapshot: entry version 194, 04-NOV-2026.

## 1. What the entry is

Human ST6GALNAC4 / ST6GalNAc IV (older enzyme names SIAT3-C / SIAT7-D; UniProt
`SIA7D_HUMAN`). A Golgi type II single-pass membrane glycosyltransferase of CAZy
family GT29, 302 residues, 34,201 Da — read off the entry's own SQ line
[source: file:human/ST6GALNAC4/ST6GALNAC4-uniprot.txt "SEQUENCE   302 AA;  34201 MW;"].
The feature table gives a 6-residue cytoplasmic tail, TM 7-27
[source: file:human/ST6GALNAC4/ST6GALNAC4-uniprot.txt "Helical; Signal-anchor for type II membrane protein"],
and a 275-residue lumenal catalytic region (TOPO_DOM 28..302). The cloning paper
states slightly different boundaries from its own prediction
[source: PMID:11062056 "a cDNA clone containing an open reading frame that codes for a type II membrane protein of 302 amino acids with a seven-amino-acid cytoplasmic domain, an 18-amino-acid transmembrane domain and the smallest described catalytic domain of 277 amino acids"];
where the two disagree this review follows UniProt's feature table.
Family membership is curated
[source: file:human/ST6GALNAC4/ST6GALNAC4-uniprot.txt "Belongs to the glycosyltransferase 29 family."].

**Every functional statement in UniProt Q9H4F1 is `ECO:0000250|UniProtKB:Q9R2B6`
(by similarity to mouse St6galnac4)** — the FUNCTION line, all five CATALYTIC
ACTIVITY lines, both PATHWAY lines and EC 2.4.3.7. SUBCELLULAR LOCATION is a bare
`{ECO:0000250}`
[source: file:human/ST6GALNAC4/ST6GALNAC4-uniprot.txt "Golgi apparatus membrane {ECO:0000250}; Single-pass type II membrane protein"].
No PubMed id appears in any evidence tag on the record's functional annotation,
even though four studies have assayed the human protein directly (section 3).
That is a real UniProt curation gap and is filed as a `MISSING_STATEMENT` defect
on the GO:0047290 IEA row.

## 2. The paralogue hazard (read this before attributing any enzymology)

ST6GALNAC1-6 overlap in name and partly in acceptor specificity, and the older
literature uses enzyme names. Attribution traps found while writing this review:

- **PMID:10207017** (Lee et al. 1999, J Biol Chem) is a **mouse** paper, not human
  [source: PMID:10207017 "Two cDNA clones encoding NeuAcalpha2,3Galbeta1,3GalNAc GalNAcalpha2, 6-sialyltransferase have been isolated from mouse brain cDNA libraries."],
  and it names its product mouse ST6GalNAc IV
  [source: PMID:10207017 "therefore, we designated it mouse ST6GalNAc IV"].
  GOA nevertheless carries two PINC `TAS` rows on human Q9H4F1 keyed to it.
- **PMID:11984005** (Mol Med 2002) surfaces in every "ST6GalNAc IV" literature
  search but is about **ST6GalNAc II**: its protein is 374 residues and maps to
  chromosome 17q23
  [source: PMID:11984005 "The encoded protein of 374 amino acid residues contained the L- and S-sialylmotifs"],
  whereas Q9H4F1 is 302 residues on chromosome 9. Not cited in the review.
- **PMID:12668675** is ST6GalNAc **VI**, and **PMID:10521438** is ST6GalNAc **V**;
  both are the PAINT seeds behind this gene's IBA rows (section 5), not evidence
  on ST6GALNAC4 itself.
- The six paralogues differ exactly where it matters. ST6GalNAc IV alone requires a
  pre-existing alpha-2,3-sialyl group on the core 1 Gal
  [source: PMID:29721527 "Among the reported six ST6GalNAc isoenzymes, ST6GalNAc-IV exhibits a strict acceptor specificity toward sialyl-T, while other ST6GalNAc isoenzymes show broader specificity with other structures such as Tn antigen, T-antigen, and glycolipids."].

## 3. Human experimental evidence (none of which is in GOA)

GOA holds 22 rows on Q9H4F1 and **not one experimental evidence code**: 3 IBA, 6
IEA, 13 TAS (counted from `ST6GALNAC4-goa.tsv` with `cut -f9 | sort | uniq -c`,
2026-12-31). The following human studies exist:

1. **PMID:11062056** (Harduin-Lepers et al. 2000, Biochem J) — cloning and
   heterologous expression of the human enzyme in COS-7
   [source: PMID:11062056 "The transient expression in COS-7 cells of the full-length cDNA led to the production of an active enzyme sharing the acceptor specificity of the ST6GalNAc family towards Neu5Ac alpha 2-3Gal beta 1-3GalNAc alpha-O-R"],
   with the acceptor requirement mapped
   [source: PMID:11062056 "Detailed analysis in vitro of substrate specificity revealed that the enzyme required the trisaccharide Neu5Ac alpha 2-3Gal beta1-3GalNAc found on O-glycans and arylglycosides."].
   Note what this paper did **not** find: no glycolipid acceptor is reported for the
   human enzyme. It also records ubiquitous transcript distribution
   [source: PMID:11062056 "the newly identified gene is expressed constitutively in various adult human tissues as a 2.2kb transcript"].
   Abstract only in the cache (`full_text_available: false`); the abstract carries
   the result itself.
2. **PMID:29721527** (Wen et al. 2018, ACS Cent Sci) — purified recombinant human
   enzyme, 12-structure acceptor panel
   [source: PMID:29721527 "Recombinant human ST6GalNAc-IV was expressed in baculovirus insect cells (Figure S1), and enzymatic activity was tested using Neu5Acα2-3Galβ1-3GalNAcα-O-Bn and CMP-Neu5Ac."]
   [source: PMID:29721527 "Acceptor specificity study using CMP-Neu5Ac analogues 10 showed that ST6GalNAc-IV is highly specific toward sialyl-T."].
   Also the only report on the metal requirement
   [source: PMID:29721527 "A metal ion effect study indicated that the activity of ST6GalNAc-IV does not rely on metal ions such as Mg2+ or Mn2+"].
   This is the strongest single piece of evidence for GO:0047290 on the human protein.
3. **PMID:35711441** (Chang et al. 2022, Front Immunol) — CRISPR knockout of
   *ST6GALNAC4* in the human CLL line JVM-3 followed by quantitative O-glycomics
   [source: PMID:35711441 "control JVM-3 cells predominantly expressed variably sialylated core 1 O-glycan (Galβ1–3GalNAcα1–) structures, with disialyl-T (Neu5Acα2–3Galβ1–3[Neu5Acα2–6]GalNAcα1–) being the most abundant"]
   [source: PMID:35711441 "Disruption of ST6GALNAC4 resulted in a reduction in the disialyl-T (Neu5Acα2–3Galβ1–3[Neu5Acα2–6]GalNAcα1–) structure and a concomitant increase in the monosialyl-T (Neu5Acα2–3Galβ1–3GalNAcα1–) and core 2"].
   This is the loss-of-function proof that the enzyme makes disialyl-T on
   endogenous human O-glycoproteins, i.e. the IMP behind the one NEW row.
   The paper also explains the branching competition
   [source: PMID:35711441 "the addition of GlcNAc at C6 of GalNAc by core 2 GlcNAc transferase (encoded by GCNT1) precludes the sialylation at the same position by ST6GalNAc-IV"].
4. **PMID:36897988** (Smith et al. 2023, PNAS) — human T-ALL line PEER
   [source: PMID:36897988 "Knocking out ST6GALNAC4 resulted in a sharp reduction in the display of Siglec-7 ligands on the surface of PEER cells, a model human T-ALL cell line"],
   with the mouse counterpart assayed by glycomics
   [source: PMID:36897988 "O-glycomics analysis of these knockout cells compared to wild type (WT) revealed a loss of disialyl-T consistent with a role for ST6GALNAC4 as a disialyl-T synthase"].
5. **PMID:34939113** (Sim et al. 2022, Glycobiology) — the human enzyme reconstituted
   in *E. coli* sialylates mucin-type O-glycoproteins
   [source: PMID:34939113 "We further demonstrate that mammalian sialyltransferases, including porcine ST3Gal1, human ST6GalNAc2 and human ST6GalNAc4, are very effective in vivo and outperform some of the bacterial sialyltransferases tested"]
   [source: PMID:34939113 "Here, we expand the capabilities of our platform to carry out sialylation and demonstrate the high-yielding production of human interferon α2b and human growth hormone bearing mono- and disialylated T-antigen glycans."].
   Abstract only in the cache.
6. **PMID:41889732** (2026, JACS Au) — the human enzyme used as a site-specific
   labelling reagent, which is specificity evidence
   [source: PMID:41889732 "we found that human sialyltransferase ST6GalNAc4 possesses excellent relaxed donor specificity and could label ST antigen specifically with a polymer-modified probe"]
   [source: PMID:41889732 "No fluorescence intensity was detected in the control groups without ST6GalNAc4, confirming the specificity of the chemoenzymatic labeling of ST antigen on the cell surfaces."].

Following batch policy, none of this is added as a duplicate NEW row for a term
GOA already carries under a non-experimental code; it is cited on the existing rows.

## 4. Rodent evidence, stated as rodent

- **PMID:10207017** — recombinant **mouse** enzyme
  [source: PMID:10207017 "The expressed soluble recombinant enzyme exhibited activity toward NeuAcalpha2, 3Galbeta1, 3GalNAc, fetuin, and GM1b, while no significant activity was detected toward Galbeta1,3GalNAc or asialofetuin, or the other glycoprotein substrates tested."].
  GM1b is the only glycolipid acceptor for ST6GalNAc IV found in this review's
  searches, and the same paper ranks it below O-glycans
  [source: PMID:10207017 "Although the substrate specificity of this enzyme is similar to that of ST6GalNAc III, ST6GalNAc IV prefers O-glycans to glycolipids."].
  UniProt restates the ranking
  [source: file:human/ST6GALNAC4/ST6GALNAC4-uniprot.txt "Prefers O-glycans to glycoproteins or glycolipids."].
- **PMID:37386100** (Fuseya et al. 2023, Sci Rep) — **mouse** single and double
  knockouts. Full text is cached, so the Results are quoted rather than the
  abstract. Single knockouts are normal
  [source: PMID:37386100 "The 3KO, 4KO, and DKO mice grew to adulthood with no apparent problems and lived for approximately 2 years, similar to the wild-type (WT) mice"],
  the single St6galnac4 knockout loses only part of the MALII signal
  [source: PMID:37386100 "The results indicated that the reduction in MALII reactivity was more significant in DKO mice than in WT, 3KO, and 4KO mice, especially with regard to a band around 45 kDa (Fig. 1H)."],
  and the authors' conclusion on podoplanin is a redundancy statement
  [source: PMID:37386100 "These results indicate that mouse podoplanin is modified with the disialyl-T structure in the lymph nodes and that both St6galnac3 and St6galnac4 are required for its synthesis."].
  So in mouse the enzyme is one of two redundant disialyl-T synthases in vivo.
- **PMID:25421439** (Reticker-Flynn and Bhatia 2015, Cancer Discov) — **mouse** lung
  adenocarcinoma lines and mouse hosts
  [source: PMID:25421439 "we find that the upregulation of the sialyltransferase St6GalNAcIV and downregulation of the core 2 N-acetylglucosaminyltransferase C2GnT2 (Gcnt3) are key mediators of the changes in glycosylation that potentiate metastatic proclivity by preserving presentation of the T-Antigen"]
  [source: PMID:25421439 "identified Gcnt3 and St6galnac4 as being under- and over-expressed in the metastatic lines, respectively (Fig. 5B); these alterations were confirmed by qRT-PCR in the representative cell lines (Fig. 5C, top)"]
  [source: PMID:25421439 "knockdown of St6galnac4 yielded a reduction in galectin-3 binding, while having no effect on non-sialylated T-Antigen presentation"]
  [source: PMID:25421439 "mice injected with the 393M1-shSt6galnac4 cells exhibited greater than 95% fewer liver metastases than control mice two weeks following tumor cell injection"].
  The direction matters: St6galnac4 is **up**-regulated in the metastatic lines and
  its knockdown **reduces** metastasis. The Affinage record states the opposite
  (section 7).

## 5. The three IBA rows: who the seeds actually are

The GOA WITH/FROM columns name two MGI ids. Resolved through NCBI eutils
(`esearch` on `db=gene` for `MGI:MGI:NNNNNNN`, then `esummary`, 2026-12-31):

| WITH/FROM id | NCBI Gene | Gene |
|---|---|---|
| MGI:MGI:1349471 | 26938 | mouse **St6galnac5** (Siat7e) |
| MGI:MGI:1355316 | 50935 | mouse **St6galnac6** (ST6GalNAcVI, Siat7f) |

Neither seed is St6galnac3 or St6galnac4. Their own annotations (QuickGO by
`geneProductId`, 2026-12-31):

- **St6galnac5 = UniProtKB:Q9QYJ1** — GO:0001665 IDA PMID:10521438, assigned by
  **BHF-UCL**; GO:0008373 IDA and GO:0009312 IDA, both PMID:12668675, BHF-UCL.
- **St6galnac6 = UniProtKB:Q9JM95** — GO:0001665 IDA and GO:0001574 IDA, both
  PMID:10702226, assigned by **MGI**; GO:0009312 IDA PMID:12668675, BHF-UCL.
- The mouse orthologue itself, **St6galnac4 = UniProtKB:Q9R2B6**, carries seven
  rows and no experimental one (IBA, IEA only) — the same hole as the human entry.

So:
- GO:0001665 (both seeds) and GO:0001574 (St6galnac6 only) are each carried by
  their seed(s) **by IDA at the exact term**. These IBAs rest on real experiments.
- GO:0009311 is carried by **neither** seed at the exact term — both hold it only
  as IBA from the same node. Checking descendants as well as the exact term, both
  seeds carry **GO:0009312 oligosaccharide biosynthetic process** by IDA
  (PMID:12668675, BHF-UCL), and GO:0009311 is in the is_a/part_of ancestor closure
  of GO:0009312 (QuickGO). The node is therefore experimentally grounded through a
  descendant, and the row is not circular.
- Two different PAINT nodes are involved: `PANTHER:PTN000346036` (GO:0001665,
  GO:0001574) and `PANTHER:PTN000346035` (GO:0009311). Their relative placement
  could not be checked: `data.pantherdb.org` is blocked here, so `just phylo` could
  not run, there is no `ST6GALNAC4-phylo.yaml`, and the tree and alignment were not
  inspected. There is also no `interpro/panther/PTHR45906/` directory in this
  checkout (UniProt places Q9H4F1 in PTHR45906:SF4), so no PAINT export or family
  review exists to cross-check, and `family_gene_crosscheck` has nothing to run
  against. No IBA row is overruled in this review, so no tree citation is required.

## 6. Reactome rows

Eleven of the 13 TAS rows are Reactome (`grep -c Reactome:` on the GOA file after
removing the two PINC rows); the remaining two are PINC on PMID:10207017. Cached
entries were read for every Reactome id on the gene except one.

- **R-HSA-977068** (GO:0016266)
  [source: Reactome:R-HSA-977068 "O-glycan biosynthesis can be terminated (or modified) by the addition of sialic acid residues on Core 1 and 2 glycoproteins by sialyltransferases (Varki et al. 2009)."]
  — correct and at the right grain.
- **R-HSA-981809** (GO:0047290, GO:0000139) explicitly rests on the human paper
  [source: Reactome:R-HSA-981809 "ST6GALNAC4 is characterised  (Harduin-Lepers et al. 2000) while ST6GALNAC3 is thought to perform a similar function based on sequence similarity."]
  — i.e. Reactome's own curator cites PMID:11062056 for this gene, which GOA's row
  does not expose.
- **R-HSA-4084980** (GO:0001665, GO:0000139) — **no cached file**
  (`reactome/R-HSA-4084980.md` does not exist; neighbouring ids such as
  R-HSA-4084978 and R-HSA-4084982 are cached). Nothing is quoted from it. What can
  be said without it: all six human ST6GALNAC paralogues (Q9NSC7, Q9UJ37, Q8NDV1,
  Q9H4F1, Q9BVH7, Q969X2) carry GO:0001665 as TAS from this same id (QuickGO,
  2026-12-31), so it is a family-level reaction, not an ST6GALNAC4-specific one.
- **The four SARS-CoV-2 rows.** R-HSA-9683673 / R-HSA-9683769 (ORF3a) and
  R-HSA-9694548 / R-HSA-9697018 (spike) produce three GO:0019082 rows and two
  GO:0008373 rows. Two things are wrong and they are separable:
  1. **GO:0019082 is a proteolysis term.** QuickGO (checked 2026-12-31) defines it
     as *Any protein maturation process achieved by the cleavage of a peptide bond
     or bonds within a viral protein*, and its is_a/part_of ancestors are
     GO:0019080 and GO:0016032. A sialyltransferase cleaves no peptide bond. The
     term is mapped at the *pathway* level and inherited by every participant,
     including those that do none of the cleaving. All three GO:0019082 rows are
     removed here.
  2. **The spike event names N-glycan sites.**
     [source: Reactome:R-HSA-9697018 "Glycosyl sidechains at Asn-1158 and Asn-1194 are sialylated, presumably by the cell's sialyltransferases (Watanabe et al. 2020)."]
     Asn-linked sidechains are not acceptors for an enzyme that requires
     Neu5Acα2-3Galβ1-3GalNAcα-O-Ser/Thr, and the event hedges with *presumably*.
     The parent pathway says as much itself
     [source: Reactome:R-HSA-9694548 "Although there is no reason for the host's glycosylation enzymes behaving differently than with other host or non-host proteins, direct involvement of host enzymes and chaperones with SARS-CoV-2 Spike glycosylation has not been shown."].
     The ORF3a event is at least chemically possible, since 3a does carry an O-glycan
     [source: Reactome:R-HSA-9683769 "A sialyltransferase adds a terminal sialic acid moiety to protein 3a with an O-linked glycosyl side chain."],
     but it names no particular enzyme.
     This does not make the *molecular function* claim false: ST6GALNAC4 is a
     sialyltransferase whoever its acceptor is, so the GO:0008373 rows keep the
     same term-level verdict as the other two GO:0008373 rows.

**Corpus precedent for GO:0019082, checked before deciding.** Parsing every
`genes/*/*/*-ai-review.yaml` with PyYAML (2026-12-31) finds 25 reviewed GO:0019082
rows on other genes, across 19 genes: 17 KEEP_AS_NON_CORE, 6 MARK_AS_OVER_ANNOTATED,
2 REMOVE. (Including this gene's own three rows the corpus totals 28 rows over 20 genes,
5 of them REMOVE.)
There is no settled convention. The closest paralogue, ST6GAL1, used
MARK_AS_OVER_ANNOTATED on these same two Reactome pathway ids, and GALNT1 did the
same for R-HSA-9683673, which is its only row on the term. This review follows the
MOGS and FUT8 precedents (REMOVE) instead, because those two are the reviews that
argued from the term definition rather than
from guilt-by-substrate, and the definitional argument is decisive: glycosyl
transfer is not peptide-bond cleavage, so the term is false of this gene rather
than merely over-reaching. The disagreement with the ST6GAL1 and GALNT1 verdicts
is deliberate and is stated in each row's reason.

## 7. Assessment of the Affinage record

The record's mechanistic narrative is broadly right — ST6GALNAC4 as the disialyl-T
synthase, the Siglec-7 glycotope, the MYC link, the ST6GALNAC3 redundancy — and it
pointed to five papers worth fetching. Three problems were found:

1. **A sign inversion, filed as a source defect.** The 2014 row reads
   [source: file:human/ST6GALNAC4/ST6GALNAC4-deep-research-affinage.md "Reduced St6GalNAc4 glycosyltransferase activity in metastatic cancer cells inhibits further glycosylation of the Thomsen-Friedenreich antigen, elevating surface TF-antigen presentation and promoting adhesion to galectin-3 in the metastatic niche."]
   PMID:25421439 reports the opposite for this gene: St6galnac4 is up-regulated in
   the metastatic lines, and its knockdown reduces galectin-3 binding and liver
   metastasis (quotes in section 4). The down-regulated transferase in that paper
   is *Gcnt3*, not *St6galnac4*; the record appears to have merged the two.
2. **Species not stated.** The 2014 and 2023-PNAS rows describe mouse experiments
   without saying so; the 2023 Sci Rep row does say mice.
3. **Minor year slippage**, not worth a structured defect: PMID:35711441 is 2022,
   not 2023; PMID:25421439 is Cancer Discov 2015 (epub Nov 2014); PMID:26715099 is
   IUBMB Life 2016.

Nothing in the record carries a claim this review relies on that its primary source
does not, so it is cited in no `supported_by` entry. That is the correct outcome
for a record whose content is entirely a restatement of papers that are themselves
cached here.

The record's own GO grounding (`GO:0016740`, `GO:0140096`) is coarser than the
terms GOA already carries and was not imported. Its `localization` field is empty,
which under-reports a well-supported Golgi membrane location.

## 8. Verdict summary (22 rows + 1 NEW)

| Term | Rows | Action |
|---|---|---|
| GO:0047290 alpha-N-acetylneuraminyl-2,3-beta-galactosyl-1,3-N-acetyl-galactosaminide 6-alpha-sialyltransferase activity | 2 (IEA, TAS) | ACCEPT — core |
| GO:0001665 alpha-N-acetylgalactosaminide alpha-2,6-sialyltransferase activity | 2 (IBA, TAS) | ACCEPT |
| GO:0016266 protein O-linked glycosylation via N-acetylgalactosamine | 1 (TAS) | ACCEPT — core |
| GO:0000139 Golgi membrane | 5 (IEA, 4 TAS) | ACCEPT |
| GO:0001574 ganglioside biosynthetic process | 1 (IBA) | KEEP_AS_NON_CORE |
| GO:0009311 oligosaccharide metabolic process | 1 (IBA) | KEEP_AS_NON_CORE |
| GO:0008373 sialyltransferase activity | 4 (IEA, 3 TAS) | TOO_GENERAL |
| GO:0006664 glycolipid metabolic process | 2 (IEA, TAS) | TOO_GENERAL |
| GO:0009101 glycoprotein biosynthetic process | 1 (IEA) | TOO_GENERAL |
| GO:0019082 viral protein processing | 3 (IEA, 2 TAS) | REMOVE |
| GO:1990743 protein sialylation | — | NEW (IMP, PMID:35711441) |

Row counts per term were taken with `cut -f5 | sort | uniq -c` on the gene's own
GOA file and sum to 22; there are no byte-identical duplicate rows
(`sort | uniq -d` returns nothing).

### Why GO:0008373, GO:0006664 and GO:0009101 are TOO_GENERAL and GO:0009311 is not

All four are true. The first three each have a more specific is_a/part_of
descendant asserted on this same gene (QuickGO ancestor closures,
`relations=is_a,part_of`, 2026-12-31):

- GO:0008373 → GO:0047290 and GO:0001665, both in GOA (and both children of
  GO:0008373; the two are **siblings** of one another, neither being in the other's
  closure, which is why both are accepted rather than one being folded into the other).
- GO:0006664 → GO:0001574, in GOA.
- GO:0009101 → GO:0016266, in GOA.

GO:0009311 has **no** asserted descendant on this gene: GO:0009311 is absent from
the is_a/part_of ancestor closure of GO:0001574, GO:0016266, GO:0009101 and
GO:0006664, and GO:0009312 (which would be the sharper term) is not in GOA for this
gene. By the project rule a true but unspecific term with no asserted descendant is
KEEP_AS_NON_CORE, not TOO_GENERAL. It is also not MODIFY: an IBA stops at the node's
term by construction, and the tree that would show whether PAINT chose the parent
deliberately is unreachable here.

### Why the one NEW row is GO:1990743 and not something larger

GO:1990743 protein sialylation is defined by QuickGO as *A protein modification
process that results in the addition of a sialic acid unit to the end of an
oligosaccharide chain in a glycoprotein* — exactly the reaction. Checks run before
proposing it:

- **Redundancy.** GO:1990743 is not in the is_a/part_of ancestor closure of any term
  on this gene, and no term on this gene is in its closure (QuickGO, both directions,
  2026-12-31). In particular it is neither parent nor child of GO:0016266.
- **Comparator check, positive.** QuickGO returns 12 exact-term annotations of
  GO:1990743 across all taxa (one page of 200, so no pagination was needed), on 6
  distinct symbols: ST3GAL1/St3gal1, ST6GALNAC2/St6galnac2, St6gal1 and Caln1.
  Human **ST6GALNAC2** (Q9UJ37) carries it by IDA (PMID:10742600, UniProt) and
  human ST3GAL1 (Q11201) by IDA (PMID:8027041, UniProt). ST6GALNAC2 is the
  same-role comparator: it sialylates the GalNAc of the core 1 O-glycan, and its
  GOA set is otherwise almost row-for-row the same shape as ST6GALNAC4's — including
  GO:0016266 TAS R-HSA-977068, GO:0000139, GO:0008373 TAS from R-HSA-9683769 and
  R-HSA-9697018, and GO:0019082 TAS from both SARS-CoV-2 pathways — with GO:1990743
  present **alongside** GO:0016266. So the term is a convention this gene is missing
  from, not a term the curators declined.
- **Participation.** The enzyme performs the step itself; the knockout removes the
  product (PMID:35711441). Not a necessity-only argument.

Terms deliberately **not** proposed: nothing in the phagocytosis / NK-cytotoxicity /
immune-evasion area. The enzyme builds the ligand that Siglec-7 reads; the receptor,
not the glycosyltransferase, performs the inhibitory signalling. Annotating the
enzyme to the downstream immune process would be the guilt-by-substrate pattern the
project's glycobiology work already identified. Raised in `suggested_questions`
instead.

## 9. Open questions and curation gaps

- No study has imaged the human protein in the Golgi. The GO:0000139 rows are
  accepted on three converging lines (predicted type II signal-anchor topology with
  a 275-residue lumenal catalytic region; GT29/PANTHER family placement, every
  characterised member of which is Golgi; and a substrate — sialyl-T on core 1
  O-glycoproteins — that is both made and consumed in the Golgi), not on direct
  evidence. A GFP or endogenous-antibody co-stain would close it.
- The mouse orthologue Q9R2B6 has no experimental GO row either, despite
  PMID:10207017 having assayed it; that is a curation gap at MGI/UniProt, not a
  knowledge gap.
- Whether the human enzyme has any glycolipid acceptor is genuinely unknown. The
  only glycolipid datum for ST6GalNAc IV found in this review's searches is mouse GM1b.
- PMID:37381011 (HCC) reports that ST6GALNAC4 raises T-antigen levels, which is the
  opposite direction from the capping role the Siglec-7 papers establish, and the
  paper itself hedges its mechanism. Treated as disputed and used for no annotation.
