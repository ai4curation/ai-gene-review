# PLB1 (human, UniProtKB:Q6P1J6) — review notes

## The situation in one paragraph

Human PLB1 is phospholipase B/lipase (PLB/LIP), a type I single-pass membrane ectoenzyme of
the GDSL/SGNH lipolytic family. Its own UniProt record gives 1458 AA and 163081 MW
(`SQ   SEQUENCE   1458 AA;  163081 MW;  0B260E1489D8137B CRC64;`), a signal peptide at
1..21, four approximately 350-residue tandem repeats spanning 39..1402 on the extracellular
side (`TOPO_DOM 22..1417 Extracellular`), one transmembrane helix at 1418..1438 and a
20-residue cytoplasmic tail. **Every one of the 34 GO annotation rows on this entry is
non-experimental**: 5 IBA, 4 InterPro IEA, 3 UniProt GO_REF:0000120 IEA, 1 UniProt
SubCell IEA, 2 RHEA IEA, 9 Ensembl-projection IEA, 6 Reactome TAS and 4 UniProt ISS
(counted in `PLB1-goa.tsv`; `grep -c` per GO_REF). All the enzymology behind them was done
on the rat (O54728), rabbit (Q05017, "AdRab-B") and guinea pig orthologues; the human
protein has never been purified, expressed or assayed. There is no ND row, so the
no-data policy does not apply here.

## Protein architecture and the catalytic triad (checked on the sequence)

The rat triad was established by site-directed mutagenesis of recombinant repeat 2:
Ser404, Asp518, His659 [source: PMID:11401559 "substitution of Ala for Ser404 almost completely inactivated the three lipolytic activities of PLB/LIP"] [source: PMID:11401559 "Asp518 and His659, lying within conserved short stretches in the latter group of lipolytic enzymes, were essential for activity"]. UniProt places the human active sites at 400, 514 and 655
(`ACT_SITE 400/514/655`, each `ECO:0000250|UniProtKB:O54728`). Reading those positions off
the displayed Q6P1J6 sequence confirms them: 400 is Ser in `GALGDSLTAGN` (the GDSL block
runs G398-D399-S400-L401), 514 is Asp in `FIGGNDLCDFC`, 655 is His in `APDCFHFSSKS`. Three
further GDSL blocks start at 745 and 1101 (repeats 3 and 4), which by the rat work are not
catalytic — only repeat 2 carries the whole triad.

So the human protein has the catalytic machinery intact; the ISS/IBA transfers are
structurally sound even though nothing has been measured on the human protein.

## Key papers

### Rat PLB/LIP (O54728) — the donor of almost every row

- **PMID:9442065** (Takemori et al., JBC 1998; abstract only, `full_text_available: false`).
  cDNA cloning. "The results showed that the second repeat, but not the other repeats, had
  all the activities (phospholipase A2, lysophospholipase, and lipase) found in the purified
  natural and expressed full-length enzymes, suggesting repeat 2 is a catalytic domain."
  The C-terminal hydrophobic stretch is a direct membrane anchor, not a GPI signal:
  "Deletion of the COOH-terminal hydrophobic stretch caused the secretion of > 90% of
  synthesized PLB/LIP into culture media." Localisation: "Immunohistochemistry showed that
  PLB/LIP is localized in brush border membranes of the absorptive cells, Paneth cells, and
  acrosomes of spermatid". Rat GOA carries IDA rows to GO:0004622, GO:0004623, GO:0004806,
  GO:0019433, GO:0034638 and EXP rows to GO:0016324 from this paper.
- **PMID:9442064** (Tojo et al., JBC 1998; abstract only). Purified rat catalytic domain:
  "The purified enzyme exhibited broad substrate specificity including esterase,
  phospholipase A2, lysophospholipase, and lipase activities." Positional preference: "It
  preferred hydrolysis at the sn-2 position of diacylphospholipid and diacylglycerol without
  strict stereoselectivity, whereas it apparently exhibited no positional specificity toward
  triacylglycerol." DFP-sensitive. This is the source of the rat IDA rows for the PE
  (GO:0046338), PG (GO:0034478), DAG (GO:0046340) and TAG (GO:0019433) catabolic processes —
  those substrate classes are in the full text, not the abstract, so the abstract quote above
  is the closest available support for them.
- **PMID:11401559** (Lu et al., Biochemistry 2001; abstract only). Triad mutagenesis, as above,
  plus "PLB/LIP is the first mammalian member of that family." Rat GOA cites it as EXP for
  GO:0004622, GO:0004623 and GO:0004806.
- **PMID:1716922** (Pind & Kuksis 1991; abstract only). "The intestinal brush-border membranes
  of rats and guinea pigs possess a high molecular weight, calcium-independent phospholipase B
  (phospholipase A2 - lysophospholipase activities) with the characteristics of a digestive
  ectoenzyme." Rat IDA source for GO:0004622, GO:0004623, GO:0006644 and GO:0031526.
- **PMID:11018477** (Tchoua et al. 2000; abstract only; rat). "Ca(2+)-independent PLA(2)
  activity of brush border membrane-associated phospholipase B/lipase (PLB/LIP) in ileal mucosa
  increased significantly in 4-month-old WBN/Kob rats while its content and transcript levels
  remained constant" and "PLA(2) activity catalyzed by PLB/LIP in the proximal ileal mucosa was
  four times the total PLA(2) activity in the intestinal lumen". Rodent, in vivo; shows the
  enzyme's digestive role is physiologically load-bearing.

### Guinea pig and rabbit orthologues

- **PMID:1618844** (Gassama-Diagne et al. 1992; guinea pig; abstract only). "The enzyme also
  acted on various neutral lipids including triacylglycerol, diacylglycerol, and
  monoacylglycerol, whereas cholesteryl oleate remained refractory to enzymatic hydrolysis."
  "The lipase hydrolyzed sequentially the sn-2 and sn-1 acyl ester bonds of diacylglycerol".
  The three main activities are named as "phospholipase A2, lysophospholipase, and
  diacylglycerol lipase". This is the primary support for the MAG and DAG lipase rows.
- **PMID:9593672** (Delagebeaudeuf et al. 1998; guinea pig; abstract only). "Guinea pig
  intestinal phospholipase B is a calcium-independent phospholipase hydrolyzing sequentially
  the acyl ester bonds at sn-2 and sn-1 positions of glycerophospholipids, promoting the
  formation of sn-glycero-3-phosphocholine from phosphatidylcholine." "This 140-kDa
  glycoprotein from the brush border membrane of differentiated enterocytes contributes to
  lipid digestion as an ectoenzyme." Also the epididymal form (170 kDa, inactive until
  trypsin cleavage).
- **PMID:12194976** (Nauze et al. 2002; guinea pig; abstract only). "We used site-directed
  mutagenesis to demonstrate that only the serine 399 present in repeat II is responsible for
  the various enzymatic activities of GPPLB. Furthermore, we characterized for the first time
  the retinyl esterase activity of the enzyme." Repeat I is a lid removed by trypsin.
- **PMID:8509424** (Boll et al. 1993; rabbit AdRab-B = Q05017; abstract only). "One clone,
  AdRab-B, codes for a protein of 1458 amino acids" with signal sequence, four internal
  repeats and a C-terminal hydrophobic stretch; "the protein was shown to be proteolytically
  processed in the intestine ... and to be targeted to the brush border membrane of the
  enterocytes. Finally, the protein was found to have esterase and phospholipase
  A/lysophospholipase activity." Note the rabbit protein is the same length as the human one.

### Retinyl ester hydrolysis

- **PMID:8117729** (Rigtrup, Kakkad & Ong 1994; rat; abstract only; already cached before this
  review). The purified brush-border retinyl ester hydrolase "also had a potent phospholipase
  activity, while having little measurable ability to hydrolyze triacylglyceride and
  cholesteryl ester substrates", and "A polyclonal antiserum against rat brush border
  phospholipase B reacted with the purified retinyl ester hydrolase, strongly suggesting that
  this enzyme was the same as that previously purified and characterized as a
  calcium-independent brush border phospholipase B". Kinetics favour the retinoid substrate:
  "Detailed kinetic studies revealed lower Km values for retinyl palmitate substrate compared
  to phosphatidylcholine substrate, with all tested bile salts." This is the sole source of
  the rat IDA rows for GO:0050253 and GO:0042572 — and the identification rests on antiserum
  cross-reactivity plus co-purification, not on recombinant protein. Note the TAG result
  conflicts with PMID:9442064 and PMID:1618844, both of which report lipase activity.
- **PMID:8017323** (Rigtrup et al. 1994; **human** brush border membranes; abstract only).
  "Previously, rat brush border membranes (BBMs) were found to contain a pancreatic-derived
  esterase preferring retinyl esters with short fatty acyl chains and an intrinsic esterase
  preferring esters with long fatty acyl chains. Here, similar activities were found for
  preparations of human BBMs." The activity was not assigned to a protein, so this is
  consistent with human PLB1 carrying it, not proof.

### Human-specific data (all of it)

- **PMID:12150957** (Maury et al. 2002; abstract only) — the UniProt `CC TISSUE SPECIFICITY`
  reference, and the only human protein-level work. "Analysis of human epidermis homogenates
  indicated the presence of a 97 kDa PLB protein, as well as a phospholipase A(2) activity,
  both being enriched in the soluble fraction." Immunolabelling, in situ hybridization and
  RT-PCR in natural and reconstructed epidermis; a 3600 bp human PLB cDNA was cloned; "These
  data led us to conclude that the soluble PLB corresponds to a proteolytic cleavage of the
  membrane anchored protein." The PLA2 activity is co-enriched with the protein in a
  homogenate fraction; no knockdown, immunodepletion or recombinant assay ties the activity
  to this protein, so it corroborates the transferred A2-type row without converting it into
  an experimental one.
- **PMID:24520335** (Okada et al. 2014, PLoS One; full text cached). A consanguineous pedigree
  in which a PLB1 p.G755R missense allele "co-segregated with RA in the pedigree without
  Mendelian error", with intronic PLB1 SNPs rs116018341 and rs116541814 associated with RA in
  an outbred European cohort. Genetics only; no functional experiment. Residue 755 is Gly on
  the displayed sequence (context 750..760 = `AGNGIGSKPDD`) and sits in repeat 3 (708..1054),
  which the rat mutagenesis showed is not the catalytic repeat. The paper is internally
  inconsistent about the locus, writing both "PLB1 gene on 2q23" and "(PLB1) gene at
  chromosome 2p23"; UniProt places the gene on chromosome 2 (`DR Proteomes; UP000005640;
  Chromosome 2`). Not used for any annotation.
- **PMID:43085641** (Liu et al., Exp Cell Res 2027; abstract only). "We identified
  phospholipase B1 (PLB1) as a potential receptor-like mediator for secreted CRISP3, with a
  binding energy of -10.3 kcal/mol." Candidate found via STRING plus docking, with co-IP and
  THP-1 polarisation experiments. A receptor activity for a GDSL hydrolase with no signalling
  module is a strong claim resting on one recent paper; not used for any annotation, recorded
  as an open question.
- Human Protein Atlas, via the UniProt cross-reference line, calls the gene tissue enriched in
  intestine; UniProt's own curated tissue statement is the epidermis one above.
- PLB1-ALK fusions are reported in lung cancer; they are rearrangements driven by the PLB1
  promoter and say nothing about PLB1 protein function. Not cited.

### Rodent sites beyond the gut

- **PMID:33023980** (Schittmayer et al. 2020, Mol Cell Proteomics; **full text cached**;
  mouse). Activity-based serine-hydrolase probe profiling along 11 small-intestinal fractions:
  "Some hydrolases were identified exclusively in the ileum but only two of them have reported
  lipase activity, namely PL-RP2 and membrane associated Phospholipase B1 (PLB/LIP, Q3TTY0,
  Plb1)", and "PLB/LIP activity sharply peaked at the beginning of the ileum to decline again
  as rapidly as it had risen (Fig. 4)." The probe labels the active-site serine, so this is
  direct evidence that the mouse orthologue is a catalytically competent serine hydrolase in
  vivo, restricted to the ileum.
- **PMID:23943622** (Asano et al. 2013; mouse; abstract only). Sperm-surface PLB on the plasma
  membrane overlying the acrosome, activated by sterol removal through proteolytic cleavage;
  PLB inhibitors reduced acrosome exocytosis and IVF, and recombinant catalytic-domain peptide
  induced acrosome exocytosis. Mouse Plb1 (Q3TTY0) carries one experimental row from this
  paper, GO:2000344 positive regulation of acrosome reaction (IMP, MGI, verified in QuickGO).
  The evidence is pharmacological plus gain-of-function peptide, with no knockout, and the
  human protein has never been examined in sperm, so no NEW process row was proposed from it.
- **PMID:30576217** (Nilsson & Duan 2019, review; abstract only). "part of the PC digestion is
  extended and must be mediated by other enzymes as the jejunoileal brush-border phospholipase
  B/lipase and mucosal secreted phospholipase A2 X."

## The existing annotation set, by source

| Source | GO_REF | Rows | What they assert |
|---|---|---|---|
| GO_Central PAINT | GO_REF:0000033 | 5 | GO:0004623, GO:0004622, GO:0050253, GO:0031526, GO:0006644 |
| InterPro2GO | GO_REF:0000002 | 4 | GO:0004620 (IPR038885), GO:0016298 + GO:0006629 (IPR008265), GO:0016788 (IPR001087) |
| UniProt combined IEA | GO_REF:0000120 | 3 | GO:0004622, GO:0004623, GO:0004806 |
| UniProt SubCell | GO_REF:0000044 | 1 | GO:0016324 (SL-0015) |
| RHEA2GO | GO_REF:0000116 | 2 | GO:0047372, GO:0120516 |
| Ensembl Compara | GO_REF:0000107 | 9 | GO:0006644, GO:0019433, GO:0031526, GO:0034478, GO:0034638, GO:0042572, GO:0046338, GO:0046340, GO:0050253 |
| Reactome | TAS | 6 | GO:0001523, GO:0036151, GO:0004623, GO:0050253, GO:0005886 x2 |
| UniProt ISS | GO_REF:0000024 | 4 | GO:0004622, GO:0004623, GO:0004806, GO:0016324 |

Totals: 5+4+3+1+2+9+6+4 = 34 rows, which is the row count of `PLB1-goa.tsv` less its header.

Two rows carry GO:0005886 plasma membrane with the same evidence code and qualifier, but they
cite different Reactome events (R-HSA-1602399 and R-HSA-975594), so they are not a
byte-identical duplicate pair and no DUPLICATE_ASSERTION defect is filed.

## The donor: rat Plb1 O54728 (QuickGO, 41 annotations on the exact accession)

Queried `annotation/search?geneProductId=O54728`. The donor genuinely carries, with
experimental codes, every term the four ISS rows transfer and every term the nine Ensembl
projections transfer:

- GO:0004622 — EXP PMID:11401559, IDA PMID:1716922, PMID:9442064, PMID:9442065
- GO:0004623 — EXP PMID:11401559, IDA PMID:1716922, PMID:9442064, PMID:9442065
- GO:0004806 — EXP PMID:11401559, IDA PMID:9442064, PMID:9442065
- GO:0016324 — EXP PMID:9442064, PMID:9442065
- GO:0031526 — IDA PMID:1716922, PMID:8117729
- GO:0050253 — IDA PMID:8117729
- GO:0006644 — IDA PMID:1716922; GO:0019433, GO:0034478, GO:0034638, GO:0046338, GO:0046340 — IDA PMID:9442064 (and PMID:9442065 for GO:0019433, GO:0034638); GO:0042572 — IDA PMID:8117729

Assigners checked in the `assignedBy` field rather than assumed: the GO:0004622/GO:0004623/
GO:0004806/GO:0016324 experimental rows are **UniProt**, the GO:0031526, GO:0050253,
GO:0042572 and GO:0006644 IDA rows are **RGD**. RGD:621565 in the IBA WITH/FROM column
resolves to rat *Plb1* through EBI dbfetch's UniProt cross-references on O54728
(`<dbReference type="RGD" id="621565">` with `gene designation value="Plb1"`);
rest.rgd.mcw.edu is blocked here. Rat O54728 is 1450 AA / 161089 Da (dbfetch), against
1458 AA / 163081 Da for the human protein.

The donor does **not** carry GO:0047372 or GO:0120516 with any experimental code (only the
same RHEA mapping the human entry has), and carries no digestion term — see below.

Mouse Plb1 (Q3TTY0, 42 annotations) adds nothing experimental except GO:2000344 (IMP,
PMID:23943622, MGI).

## Ancestry checks (QuickGO, relations=is_a,part_of)

Every ancestry statement in the review was fetched from
`ontology/go/terms/GO%3Annnnnnn/ancestors?relations=is_a,part_of`; OLS was not used, per the
project's standing instruction.

- GO:0004623 and GO:0004622 are both descendants of GO:0004620 and of GO:0016298, GO:0016788.
- GO:0004806, GO:0047372, GO:0120516 descend from GO:0016298 and GO:0016788, not from
  GO:0004620.
- GO:0050253 descends from GO:0016788 and GO:0052689 but **not** from GO:0016298; its
  is_a/part_of closure also contains the process terms GO:0042572 and GO:0001523 (GO links the
  esterase activity into retinol metabolism by part_of), so the MF row and the two retinoid BP
  rows are not independent branches.
- CC chain: GO:0005886 > GO:0016324 > GO:0031526 (brush border membrane is a descendant of
  apical plasma membrane, which is a descendant of plasma membrane).
- GO:0034638, GO:0034478, GO:0046338 and GO:0036151 are descendants of GO:0006644;
  GO:0019433 and GO:0046340 are not (they sit under GO:0006639 acylglycerol metabolic
  process).
- GO:0042572 is a descendant of GO:0001523.
- GO:0044241 lipid digestion has ancestors GO:0007586, GO:0032501, GO:0008150 only, and one
  descendant, GO:0030299 intestinal cholesterol absorption. Neither it nor its descendant is
  in an is_a/part_of relation with any term on this gene, so the NEW row below is not
  redundant with an existing row.

No term touched here is obsolete (checked term by term in QuickGO, not in
`cache/go/terms.csv`, which is stale in this checkout).

## A better term exists for the B-type activity, and the redundancy rule blocks it

GO:0102545 **B-type glycerophospholipase activity** is live, and its definition is exactly
this enzyme: "A glycerophospholipase activity that cleaves both fatty acisd attached to the
sn-1 and the sn-2 position of the glycerol group of a glycerophospholipid" (the typo is
GO's). GO:0008970 glycerophospholipid phospholipase A1 activity, the diacyl-substrate sn-1
activity that phospholipase B also has, is live too. Both are descendants of GO:0004620,
which this gene already carries (InterPro IEA row), so CLAUDE.md's flat bar on proposing a
term that is an ancestor or descendant of one the gene already carries rules both out as NEW
rows, however well they fit. Raised in `suggested_questions` instead.

## Comparator check for the one NEW row (GO:0044241 lipid digestion)

Run by term id, as CLAUDE.md requires, so that a negative could not be a malformed query:
`annotation/search?goId=GO%3A0044241&taxonId=9606,10090,10116,9823,9986,10141&taxonUsage=exact`
returns **19** annotations with `goUsage=exact` (the exact term only) and **134** with
descendants included, which is what the same query returns when `goUsage` is left off,
because QuickGO's default GO usage is descendant-inclusive and its default relationship
set adds `regulates` (restricted to `is_a` and `part_of` the count is 84). `taxonUsage=exact`
scopes the taxa, not the GO usage. Either way the query returns positives freely. The taxon
list covers every seed organism on this gene's rows (human, rat) plus mouse, pig, rabbit and
guinea pig.

Comparators standing in the same role — luminal and brush-border hydrolases that act on
dietary lipid — carry **GO:0044241 itself**:

- ENPP7 (brush-border alkaline sphingomyelinase, the closest comparator): mouse Q3TIW9 IMP
  PMID:21177474 (one GO:0044241 row; that entry's PMID:24650549 IMP row is on GO:0045797
  positive regulation of intestinal cholesterol absorption, not on GO:0044241); rat Q5EZ72
  ISS GO_REF:0000024 and ISO GO_REF:0000121
- PNLIP: human P16233 TAS Reactome:R-HSA-192456
- PNLIPRP2: human P54317 TAS Reactome:R-HSA-192456

Two further comparators carry **only the descendant GO:0030299 intestinal cholesterol
absorption**, not GO:0044241 itself (checked row by row in QuickGO):

- CEL (bile-salt-stimulated lipase): human P19835 IDA PMID:12031288 is a GO:0030299 row;
  rat P07882 ISO; mouse Q64285 ISO/IEA; pig and rabbit orthologues by projection
- PNLIP outside human: mouse Q6P8U6 IMP PMID:12915407 and rat P27657 ISO GO_REF:0000121 are
  both GO:0030299 rows

PLB1 carries neither GO:0044241 nor its descendant GO:0030299 in human, rat or mouse
(checked against the full annotation lists for Q6P1J6, O54728 and Q3TTY0). So the comparator
result is positive and the absence on PLB1 reads as a gap rather than as a convention.

Participation test: PLB1 is not merely required for digestion, it catalyses one of its
steps — the hydrolysis of luminal phospholipid at the brush border (PMID:9593672 "contributes
to lipid digestion as an ectoenzyme"; PMID:1716922 "with the characteristics of a digestive
ectoenzyme"; PMID:30576217 on extended PC digestion; PMID:11018477 on PLB/LIP carrying four
times the luminal PLA2 activity in pancreatic insufficiency). UniProt states the same with a
hedge, "May contribute to digestion of dietary phospholipids, glycerolipids and retinoids,
facilitating lipid absorption at the brush border", which on its own would be
speculation-as-assertion; the primary papers are what the row rests on.

The donor O54728 does not itself carry GO:0044241, so, by the settled repo convention, the
row stays **ISS** (ECO:0000250, a curator's inference from the donor's experimental data)
rather than ISO (which would require the donor to carry the term) or IC. The missing
digestion annotation on rat and mouse Plb1 is a curation gap, noted here and in
`suggested_questions`, not a knowledge gap.

## Reactome

- R-HSA-975634 *Retinoid metabolism and transport* and R-HSA-1482788 *Acyl chain remodelling of
  PC* are in the local cache (`reactome/`) and are quoted in the review.
- R-HSA-1602399 and R-HSA-975594 have **no cached file** and reactome.org is unreachable from
  here, so what they assert could not be read and nothing is quoted from them. Their rows carry
  GO:0004623 + GO:0005886 and GO:0050253 + GO:0005886 respectively; the event names are not
  recoverable offline, so the references list carries the bare stable ids as titles.
- The one genuinely wrong Reactome placement is **GO:0036151 phosphatidylcholine acyl-chain
  remodeling** (R-HSA-1482788). The cached summary defines the pathway as the Lands cycle:
  "In the acyl chain remodelling pathway (Lands cycle), phosphatidylcholine (PC) is hydrolysed
  by phopholipases and subsequently reacylated by acyltransferases." That is an intracellular
  deacylation–reacylation cycle that regenerates PC with a different acyl chain. PLB1 faces the
  gut lumen from the apical surface and runs the deacylation to completion, to
  glycerophosphocholine (PMID:9593672), with no reacylation partner on that side of the
  membrane. Marked MARK_AS_OVER_ANNOTATED, not REMOVE: the deacylation half of the cycle is a
  real PLB1 activity, and the pathway's participant list could not be read to see what
  Reactome intends. Filed as a SUSPECTED source defect with requested_change CHECK.

## The Affinage record is about fungal genes

`PLB1-deep-research-affinage.md` (provider file, not edited) is wholly about fungal *PLB1*
homonyms: *S. cerevisiae*, *T. delbrueckii*, *C. albicans*, *C. neoformans*, *S. pombe* and
*T. asahii*. Its narrative opens "PLB1 encodes a fungal phospholipase B that accounts for the
major detectable lysophospholipase and phospholipase B activity in cell extracts and
supernatants". All ten citations (PMID:8051052, PMID:8978095, PMID:9809417, PMID:11535799,
PMID:12595473, PMID:12715160, PMID:15826239, PMID:36112198, PMID:38424265, PMID:41572281) are
fungal; none concerns the human or any mammalian protein. The proteins are not even in the same
family: the record's founding example, *S. cerevisiae* Plb1 (UniProtKB:P39105, checked through EBI
dbfetch), is 664 residues of Pfam PF01735 and PANTHER PTHR10728 and its entry says "Belongs to the
lysophospholipase family", against 1458 residues of PF00657 and PTHR21325 for human PLB1. Its GO
grounding is wrong for this
entry in three separate ways: GO:0005618 cell wall and GO:0005576 extracellular region as
localisations (the human protein is a type I plasma-membrane protein with a cytoplasmic tail),
GO:0140096 catalytic activity acting on a protein and GO:0016740 transferase activity as
activities (it is a lipid ester hydrolase; the transacylase activity in the record is the
fungal enzyme's), and R-HSA-1643685 Disease as a pathway. Three WRONG_STATEMENT source
defects are filed against AFFINAGE with cause SYMBOL_COLLISION, following the corpus
convention for this record type. The single claim the review takes from the file is the one it
honestly carries: that the *PLB1* symbol is shared with fungal phospholipase B genes, which is
why a literature search on the symbol returns fungal virulence papers and why the human
protein's own literature is so thin. Its fungal content supports no annotation here.

## A UniProt wording error

`CC FUNCTION` on Q6P1J6 begins "Calcium-independent membrane-associated phospholipase that
catalyzes complete diacylation of phospholipids by hydrolyzing both sn-1 and sn-2 fatty acyl
chains attached to the glycerol backbone (phospholipase B activity)". The sentence
contradicts itself: hydrolysing both acyl chains is **de**acylation. The same sentence is in
the rat entry O54728 (checked by fetching its XML through dbfetch), so the error originates
there and was copied; filed as one WRONG_STATEMENT defect naming both records.

## Verdicts and the rule used for broad terms

A broad term is marked TOO_GENERAL when the review asserts a descendant that carries all of
its informative content for this gene, and kept (ACCEPT or KEEP_AS_NON_CORE) when it names
something the asserted descendants do not.

- **TOO_GENERAL (8 rows):** GO:0016298 lipase activity and GO:0016788 hydrolase acting on ester
  bonds (six and eight asserted descendants respectively: GO:0004620, GO:0004622, GO:0004623,
  GO:0004806, GO:0047372 and GO:0120516 under both, plus GO:0016298 and GO:0050253 under
  GO:0016788 only); GO:0006629 lipid metabolic process;
  GO:0006644 phospholipid metabolic process x2 (PC, PE and PG catabolic process are asserted,
  and they also fix the direction the parent leaves open); GO:0005886 plasma membrane x2
  (apical plasma membrane and brush border membrane are asserted); GO:0001523 retinoid
  metabolic process (GO:0042572 retinol metabolic process is asserted).
- **ACCEPT (13 rows):** GO:0004623 x4 and GO:0004622 x3, the two halves of phospholipase B
  activity, both core; GO:0004620 glycerophospholipase activity, which is kept rather than
  called too general because it is the only asserted term whose definition covers hydrolysis of
  a glycerophospholipid without a position restriction, i.e. the B-type behaviour that neither
  descendant states, and because its InterPro signature IPR038885 is the PLB1 family signature
  itself; GO:0031526 brush border membrane x2 and GO:0016324 apical plasma membrane x2, both
  definite regions rather than vague ones; GO:0034638 phosphatidylcholine catabolic process,
  core.
- **KEEP_AS_NON_CORE (12 rows):** the glycerolipid-side activities and their processes
  (GO:0004806 x2, GO:0120516, GO:0047372, GO:0019433, GO:0046340), the non-PC phospholipid
  catabolic processes (GO:0046338, GO:0034478), and the retinoid activities (GO:0050253 x3,
  GO:0042572).
- **MARK_AS_OVER_ANNOTATED (1 row):** GO:0036151, as above.
- **NEW (1 row):** GO:0044241 lipid digestion, ISS from UniProtKB:O54728.

Why retinyl-palmitate esterase is non-core rather than core, given that PMID:8117729 reports a
*lower* Km for retinyl palmitate than for phosphatidylcholine: the protein identification in
that paper is by antiserum cross-reactivity and co-purification ("strongly suggesting"), not by
recombinant enzyme; UniProt hedges it as "May also hydrolyze long chain retinyl esters"; the
one human observation (PMID:8017323) assigns the activity to no protein; and the activity that
has been demonstrated on recombinant protein in two species is the phospholipase B activity
(rat repeat 2, PMID:9442065; guinea pig Ser399, PMID:12194976). It is a genuine secondary
activity, which is what KEEP_AS_NON_CORE is for.

Why GO:0042572 retinol metabolic process is kept rather than called too general, when
GO:0050253 sits below it in QuickGO's closure: the part_of link from the esterase activity to
retinol metabolism is GO's own structural link, and the BP row states an organism-level
involvement (hydrolysis of dietary retinyl esters feeding retinol absorption) that the MF row
does not state by itself.

## Isoforms

UniProt lists five. VSP coordinates were read off the entry rather than assumed:

- Isoform 2 (VSP_032226, VSP_032231, VSP_032232) loses 1..312 and 801..1458, so it has neither
  the signal peptide nor the transmembrane helix at 1418..1438, but keeps repeat 2 (362..707)
  and all three active-site residues. Every IntAct interaction on this entry (14 partners,
  `NbExp=3` each) is on Q6P1J6-2 — a fragment that cannot reach the cell surface. No GO:0005515
  row exists in GOA, so there is nothing to review, but those interactions should not be read
  as evidence about the mature ectoenzyme.
- Isoform 3 deletes 523..544 (22 residues) inside repeat 2 and inserts 11 residues at 184; all
  three active-site residues are retained, renumbered.
- Isoform 4 ends at 760 and so keeps repeat 2 and the triad but loses the anchor.
- Isoform 5 lacks 1..1035, so it has no repeat 2 at all and cannot be catalytic.

## Open questions

- Does the human protein have the rat activity profile? Nothing has ever been assayed on it.
- Is human PLB1 the intrinsic long-chain retinyl ester hydrolase of human brush border
  membranes (PMID:8017323)?
- What does PLB1 do in human epidermis, where the only human protein data put it
  (PMID:12150957)?
- Is the CRISP3-PLB1 receptor claim (PMID:43085641) reproducible, and does it require catalysis?
- Does p.G755R, in non-catalytic repeat 3, affect folding, processing or trafficking?
- Should GO:0102545 B-type glycerophospholipase activity (and GO:0008970) be annotated here in
  place of, or beside, GO:0004620, and should rat and mouse Plb1 carry GO:0044241?
