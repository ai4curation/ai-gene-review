# PORCN (Q9H237) — research notes

Human PORCN, the Wnt O-acyltransferase. 461 aa, 52,318 Da (`SQ   SEQUENCE   461 AA;  52318 MW;`
in `PORCN-uniprot.txt`). PANTHER family PTHR13906 (PORCUPINE), subfamily SF12; Pfam PF03062 (MBOAT);
InterPro IPR004299 (MBOAT_fam) and IPR049941 (LPLAT_7/PORCN-like). EC 2.3.1.250, Rhea RHEA:45336.

The point of this review: **no row in GOA carries positive experimental evidence for human PORCN**
(QuickGO `geneProductId=UniProtKB:Q9H237`, 2026-12-24: 17 rows, all IBA / IEA / ISS / TAS; the same
17 rows are in `PORCN-goa.tsv`). The human experimental literature is nevertheless substantial,
including two independent cryo-EM studies of the purified human enzyme with in-vitro activity
assays. So the work here is mostly to attach human experimental grounding to rows that currently
rest on inference, per the batch policy (cite on the existing row, do not add a duplicate NEW row).

## Row inventory (17 rows in PORCN-goa.tsv)

By evidence code: 6 IBA (`grep -c GO_REF:0000033` → 6), 3 IEA, 7 ISS (`grep -c GO_REF:0000024` → 7),
1 TAS. 6 + 3 + 7 + 1 = 17.

Terms: GO:1990698 (4 rows: IBA, IEA/Rhea, ISS ×2), GO:0005789 (3 rows: IEA/SubCell, ISS, TAS),
GO:0005783 (2 rows: IBA, ISS), GO:0016020, GO:0017147, GO:0030258, GO:0061355, GO:0016747,
GO:0006497, GO:0016055, GO:0045234 (1 row each). 4+3+2+8 = 17.

## Key papers

### Structure and direct enzymology on the human protein

- **PMID:35831507** (Liu et al., *Nature* 2022; full text cached). Four cryo-EM structures of
  **human** PORCN: with palmitoleoyl-CoA, with LGK974, with LGK974 + WNT3A hairpin-2 peptide, and
  with a palmitoleoylated WNT3A-peptide analogue (PDB 7URA/7URC/7URD/7URE — each confirmed via the
  PDBe publications API, which gives PMID 35831507 for all four; 7URB is a SARS-CoV-2 main protease
  entry and is not part of this series). Direct activity on the purified enzyme:
  [source: PMID:35831507 "This assay shows that recombinant PORCN exhibits robust acyltransferase activity in vitro"] and
  [source: PMID:35831507 "analysis shows that >40% WNT3Ap was acylated, but less than 0.1% WNT3Ap was modified in the presence of LGK974"]. Architecture: [source: PMID:35831507 "PORCN contains 11 transmembrane helices (TMs) with 6 intervening α-helices (IH) and 2 β-strands."] and [source: PMID:35831507 "create a cytosolic cavity to accommodate palmitoleoyl-CoA, while TMs 1, 2, 5, 6, and 7 generate the lumenal cavity to bind the Wnt ligand"]. Wnt binding: [source: PMID:35831507 "confine the peptide in a hairpin structure, allowing it to insert into the lumenal side of PORCN"], [source: PMID:35831507 "Residue His206 of WNT3A forms a hydrophilic bond with the hydroxyl group of Ser249 of PORCN"]. Mutagenesis: [source: PMID:35831507 "present a considerably decreased enzymatic activity (Fig. 4f), which validates the essential role of these residues in Wnt lipidation"].
  A zinc site is also resolved: [source: PMID:35831507 "a zinc ion is coordinated by residues Cys370, Cys376, Cys380 and His382 in the cytosolic loop between TM9 and TM10"].

  **Residue numbering.** The construct is [source: PMID:35831507 "We purified human FLAG-tagged PORCN (isoform B, which lacks residues 235–239, compared with the canonical sequence)"] — that is **Q9H237-2**
  (UniProt isoform 2, Synonyms=B; VSP_015888 is `235..239 Missing (in isoform 2)`). So every residue
  number in that paper above 239 is five lower than canonical numbering. Checked against the
  canonical sequence in `PORCN-uniprot.txt`: position 341 is His and 336 is Ala, so the paper's
  "catalytic His336" is canonical **His341**, which is exactly UniProt's `ACT_SITE 341`
  (ECO:0000269|PubMed:24292069). Likewise the paper's Trp300 is canonical Trp305 (305 is Trp, 300 is
  Glu), and its Ser249 is canonical Ser254 (254 is Ser, 249 is Val). Residues below 235 — Cys17,
  Gln24, Gln28, Cys209 — are unshifted; canonical 187 is Cys and 209 is Cys, consistent.

- **PMID:41225132** (Black et al., *Commun Chem* 2025; full text cached). Independent cryo-EM of
  human PORCN with C59 (2.4 Å), ETC159 (2.6 Å) and ligand-free (3.3 Å) — PDB 9OO6/9OO7/9OO8, whose
  PDBe citation is this PMID. Protein made in Expi293 and assayed: [source: PMID:41225132 "The LMNG-solubilised PORCN was functional in vitro."], [source: PMID:41225132 "We used liquid chromatography with tandem mass spectrometry (LC-MS) analysis to demonstrate the production of the palmitoleoylated peptide product"]. This is the
  peer-reviewed version of the bioRxiv preprint the Affinage record cites as
  `PMID:bio_10.1101_2025.05.19.654776` (resolutions, ligands and PDB codes all match).
  Note the review's framing that PORCN [source: PMID:41225132 "has no other established biological roles"] — which the
  AMPAR literature below contradicts.

### Function in cells, human

- **PMID:22412863** (Liu et al., *PLoS One* 2012; full text cached). Mostly a mouse conditional
  knockout study (rodent in vivo), but Figure 7 is a **human** cell assay: [source: PMID:22412863 "Co-expression of wt PORCN and WNT3A in human embryonic kidney (HEK293T) cells showed that, as expected, transiently overexpressed wt PORCN reduced WNT3A in the cell to virtually undetectable levels, indicating increased secretion of WNT3A."] FDH alleles p.M1I and p.R124X [source: PMID:22412863 "resulted in WNT3A retention in cells compared to wt PORCN"], while p.S136F, p.G168R and p.Y359X did not. This is the cleanest
  human evidence for GO:0061355 Wnt protein secretion.

- **PMID:20826466** (Coombs et al., *J Cell Sci* 2010; full text cached; cited by UniProt with
  ECO:0000269 for FUNCTION). In human cells: [source: PMID:20826466 "Specific palmitoylation of WNT3A at serine residue 209 (Ser209) was required for WLS binding."] and [source: PMID:20826466 "WNT3A binding to WLS requires its lipid modification because it is inhibited by the WNT3A mutant S209A, siRNA knockdown of the acyltransferase PORCN, and the small molecule PORCN inhibitors IWP-1 and IWP-2"].

- **PMID:24292069** (Gao & Hannoush, *Nat Chem Biol* 2014; abstract only in cache — checked
  `full_text_available:` → false). Imaging of Wnt acylation; [source: PMID:24292069 "Wnt3a is palmitoylated by fatty acids 13-16 carbons in length at Ser209 but not at Cys77"] and [source: PMID:24292069 "We find that porcupine (PORCN) itself is palmitoylated, demonstrating what is to our knowledge the first example of palmitoylation of an MBOAT protein"]. UniProt takes `ACT_SITE 341`, `LIPID 187` and part of FUNCTION from this paper.

- **PMID:23188502** (Proffitt et al., *Cancer Res* 2013; abstract only). Wnt-C59: [source: PMID:23188502 "C59 inhibits PORCN activity in vitro at nanomolar concentrations, as assessed by inhibition of Wnt palmitoylation, Wnt interaction with the carrier protein Wntless/WLS, Wnt secretion, and Wnt activation of β-catenin reporter activity"].

- **PMID:12034504** (Caricasole et al., *Gene* 2002; abstract only). Cloning of human MG61/PORC;
  [source: PMID:12034504 "Like its mouse and Xenopus homologues, MG61/PORC encodes four protein isoforms (A-D) generated through alternative splicing and expressed in a tissue-specific fashion."] and [source: PMID:12034504 "we present evidence indicating that MG61/PORC can influence the activity of a human Wnt7A expression construct in a T-cell factor-responsive reporter assay"]. Its ER statement — [source: PMID:12034504 "Insect and vertebrate Porcupine genes encode multi-pass endoplasmic reticulum proteins involved in the processing of Wnt"] — is background about the gene family in the abstract's first sentence, **not**
  a localisation experiment on the human protein. The Affinage record presents it as a finding about
  human MG61/PORC; see the reference review.

### Specificity and mechanism (species care needed)

- **PMID:24798332** (Rios-Esteves, Haugen & Resh, *JBC* 2014; abstract only). Structure–function:
  [source: PMID:24798332 "We identified key residues within Porcn required for enzymatic activity, stability, and Wnt3a binding and mapped these active site residues to predicted transmembrane domain 9."] and [source: PMID:24798332 "We also showed that Ser or Thr, but not Cys, can serve as a fatty acylation site in Wnt, establishing Porcn as an O-acyltransferase."] **The abstract does not state the species of the Porcn
  construct.** UniProt and GO curate this paper onto mouse Porcn (Q9JJJ7 carries GO:1990698 IDA,
  GO:0006497 IDA, GO:0016055 IDA, GO:0045234 IDA and GO:0017147 IPI from it), so it is treated here
  as the mouse protein, not the human one.
- **PMID:30737280** (Tuladhar et al., *JBC* 2019; abstract only): [source: PMID:30737280 "we demonstrate here that PORCN active-site features, which are conserved across the animal kingdom, enforce cis"]-Δ9 fatty
  acylation, and [source: PMID:30737280 "Aberrant acylation of a WNT with an exogenously supplied trans-Δ9 fatty acid induced the accumulation of WNT-PORCN complexes, suggesting that the fatty acyl species is critical for the extrication of lipidated WNTs from PORCN."] Done in **mouse embryonic
  fibroblasts** expressing PORCN proteins from several metazoan phyla, per the abstract.
- **PMID:34186010** (Galli et al., *Open Biol* 2021; full text cached). Experimental membrane
  topology: [source: PMID:34186010 "Our studies reveal that PORCN has 11 membrane domains, comprising nine transmembrane spanning domains and two reentrant domains."] and [source: PMID:34186010 "The N-terminus is oriented towards the lumen while the C-terminus is oriented towards the cytosol."] The homology model and the topology
  mapping are on the **mouse** protein ([source: PMID:34186010 "using the sequence of mouse PORCN isoform D"]); human
  PORCN variant D appears only as an antibody-specificity control. Not human evidence.
- **PMID:34817055** (Yu et al., *J Cell Sci* 2021; abstract only). A validated *homology model* of
  human PORCN, not an experimental structure. Superseded for structural purposes by PMID:35831507.

### Wnt-independent / second function: AMPA receptors

- **PMID:26776514** (Erlenhardt et al., *Cell Rep* 2016; full text cached). [source: PMID:26776514 "Knockdown of PORCN in rat hippocampal neurons, which express it in high amounts, selectively reduces levels of all tested AMPAR complex components."] and [source: PMID:26776514 "Conditional PORCN knockout mice also exhibit specific changes in AMPAR expression and gating that reduce basal synaptic transmission but leave long-term potentiation intact."] Crucially, [source: PMID:26776514 "Regulation of AMPARs is independent of PORCN's membrane-associated O-acyl transferase activity."] **Rodent** (rat neurons, mouse knockout).
  SynGO curated this paper onto mouse Porcn: QuickGO shows Q9JJJ7 with GO:0099072 (5 × IDA, 2 × IMP,
  1 × IEP) and GO:0098978 glutamatergic synapse (5 × IDA, 2 × IMP, 1 × IEP), **assignedBy SynGO**
  (checked directly, not assumed from MGI). Q9JJJ7 also carries GO:0032281 AMPA glutamate receptor
  complex `part_of` by IDA from PMID:22632720, assigned by MGI.
- **PMID:32984326** (Wei et al., *Front Cell Dev Biol* 2020; full text cached). [source: PMID:32984326 "PORCN inhibited glutamate-induced currents and the surface expression of investigated GluA AMPAR subunits in a subunit-independent manner."] and [source: PMID:32984326 "In addition, PORCN interacted with AMPARs independently of their ATD or CTD."] All in HEK293T cells. **The paper never states the species of the PORCN
  cDNA** (Materials and Methods only say "myc-PORCN"/"PORCN cDNA"), so it cannot be read as human
  evidence, even though the host cells are human.
- The two papers point in opposite directions on *sign*: Erlenhardt finds PORCN knockdown reduces
  AMPAR levels and currents in neurons, Wei finds PORCN overexpression reduces AMPAR surface
  expression and currents in heterologous cells. SynGO's sign-neutral GO:0099072 is the right term
  and the only one proposed here. The 2025 structural review's claim that PORCN [source: PMID:41225132 "has no other established biological roles"] does not survive this literature.
- **PMID:22509316** (*PLoS One* 2012; full text cached): PORCN is needed for proliferation of some
  transformed epithelial cells in a Wnt-independent way, rescued by a (catalytically inactive)
  PORCN. A third, mechanistically undefined role; too vague for a GO term — recorded as a knowledge
  gap.
- **PMID:35101074** (*Orphanet J Rare Dis* 2022; full text cached): patient fibroblasts with a PORCN
  missense allele show altered protein distribution, ER-stress vulnerability and impaired secretion.
  Single-patient, descriptive; no term proposed.

## PAINT / IBA reading

`data.pantherdb.org` is blocked here, so `just phylo` could not run and `PORCN-phylo.yaml` does not
exist: no IBA row's tree placement was inspected directly. The repository's own PAINT export,
`interpro/panther/PTHR13906/PTHR13906-paint.tsv`, was used instead, together with the family review
`interpro/panther/PTHR13906/PTHR13906-review.yaml`.

Seed lists were compared **item by item** with the GOA `WITH/FROM` columns, and the dates compared:

| Node | Term | PAINT seeds | GOA WITH/FROM (minus the node) | PAINT date | GOA DATE |
|---|---|---|---|---|---|
| PTN000357522 | GO:0016020 | 12 ids | same 12 ids | 20260529 | 20260529 |
| PTN000357522 | GO:0030258 | 3 FB ids | same 3 FB ids | 20200305 | 20200305 |
| PTN001016659 | GO:0005783 | FBgn0004957, MGI:1890212 | same | 20230110 | 20230110 |
| PTN001016659 | GO:0017147 | FBgn0004957, MGI:1890212 | same | 20200305 | 20200305 |
| PTN001016659 | GO:1990698 | MGI:1890212 | same | 20200305 | 20200305 |
| PTN001016659 | GO:0061355 | FBgn0004957, ZDB-GENE-081105-87 | same | 20250903 | 20250903 |

All six match exactly, with identical dates — unusual, and worth stating rather than assuming.
The extract carries one IBD the GOA snapshot does not: `PTN000357522 GO:0016746 F IBD` dated
20260828, which post-dates every row in this GOA file (latest 20260727). When that row reaches GOA
it should be handled exactly as GO:0016747 is here (true, but entailed by GO:1990698).

The one IBA row this review does not keep as stated is **GO:0030258 lipid modification**. The GO
definition is "The covalent alteration of one or more fatty acids in a lipid, resulting in a change
in the properties of the lipid" (QuickGO, 2026-12-24) and its ancestors run through GO:0006629 lipid
metabolic process; GO:0006497 protein lipidation is **not** under it (QuickGO ancestors of
GO:0006497: GO:0019538, GO:0036211, GO:0042157, GO:0042158, GO:0043412, GO:0009059, GO:0009058,
GO:0044238, GO:0043170, GO:0008152, GO:0009987, GO:0008150 — no GO:0030258). The two are disjoint
branches, so GO:0030258 is not a vague parent of what PORCN does; it is a claim about modifying
lipids. PORCN's acyl *acceptor* is a protein. The node's three seeds are Drosophila family members
other than porcupine — the fly porcupine id `FB:FBgn0004957`, which seeds three of the four
PTN001016659 rows, is absent from this seed list — and the family review records SF12 Porcupine as
`diverged_from_family: true`, [source: file:interpro/panther/PTHR13906/PTHR13906-review.yaml "Protein-serine O-palmitoleoyltransferase acting on Wnt."], with
[source: file:interpro/panther/PTHR13906/PTHR13906-review.yaml "Lysophospholipid acyltransferases (SF4, SF14, SF6, SF7, SF16, SF18) and protein O-acyltransferases (Porcupine SF12, GOAT SF3) act on different acceptors."] So the lipid-modification IBD is sound for
the LPLAT members that seed it and over-propagated onto the diverged Porcupine branch. Marked as an
over-annotation (not removed: a lipid *is* consumed, and the family review judged the node itself
sound) with a CHECK request to GO_CENTRAL.

## ISS rows: the donor carries every term

All seven ISS rows come from `UniProtKB:Q9JJJ7` (mouse Porcn) under GO_REF:0000024. Checked in
QuickGO (`geneProductId=UniProtKB:Q9JJJ7`, 50 annotations in total, descendant-inclusive queries run
separately for GO:0005789 and GO:0005783), the donor carries **all six distinct terms
experimentally**:

| Term | Donor evidence |
|---|---|
| GO:1990698 | IDA (PMID:24798332, UniProt), TAS (PMID:17141155) |
| GO:0005789 | IDA (PMID:10866835, MGI), EXP (PMID:24798332, UniProt) |
| GO:0005783 | IDA (PMID:24798332, UniProt) |
| GO:0006497 | IDA (PMID:17141155 and PMID:24798332) |
| GO:0016055 | IMP (PMID:17141155), IDA (PMID:24798332) |
| GO:0045234 | IMP (PMID:17141155), IDA (PMID:24798332) |

So ISO (ECO:0000266) would fit each of these rows as well as ISS. They are kept as ISS: ISS records
a curator's inference from the similar protein's experimental data, the transfer is correct either
way, and recoding is a matter for the resource, not for this review. Descendants were checked, not
just the exact terms, so no "the donor does not carry this" claim is made anywhere here.

**Duplicate.** GO:1990698 appears twice as ISS from the same donor under the same reference and
qualifier, differing only in DATE (20240916 and 20150324). The duplication is in the live source as
well as in the snapshot (QuickGO returns both). It may be one transfer per donor annotation — the
donor has an IDA and a TAS row for this term — so the defect is filed as SUSPECTED with a CHECK, not
as a confirmed curation error, and this review collapses the pair into one assessment.

## Defects recorded

1. **GO_CENTRAL** — GO:0030258 IBD at PTN000357522 over-propagated onto the Porcupine branch (above).
2. **UNIPROT** — the duplicate GO:1990698 ISS pair (above).
3. **UNIPROT** — `RecName`, `EC=2.3.1.250` and `CATALYTIC ACTIVITY` on Q9H237 are all evidenced
   `ECO:0000250|UniProtKB:Q9JJJ7` (by similarity to mouse). Two independent studies have since
   measured the reaction on the purified **human** protein (PMID:35831507, PMID:41225132), so the
   entry should cite them with experimental evidence. Requested as an ADD.
4. **UNIPROT** — the predicted topology on Q9H237 (eight `TRANSMEM` helices, `TOPO_DOM 1..17
   Cytoplasmic`, all `ECO:0000255`) is contradicted by experiment. Both the cryo-EM structures of
   the human protein and the mouse topology mapping give eleven membrane domains and a **luminal**
   N-terminus; in the structure, Gln24 and Gln28 contact the Wnt hairpin inside the luminal cavity,
   which residues 1–17 cannot do from the cytosol. Requested as a CHECK.
5. **AFFINAGE** — the record cites the 2025 structures as `PMID:bio_10.1101_2025.05.19.654776`, a
   malformed identifier built from a bioRxiv DOI; the peer-reviewed version is PMID:41225132.
   Requested as a REPOINT.
6. **AFFINAGE** — the record has no entry for PMID:35831507, the primary cryo-EM structures of human
   PORCN with substrate, inhibitor and product, and instead represents PORCN's structure through a
   homology model (PMID:34817055) and a mouse topology study (PMID:34186010). Requested as an ADD.

The Affinage record is otherwise accurate and unusually useful: its mechanistic narrative,
its reading of the trans-Δ9 release checkpoint, and its flagging of Wnt-independent roles all check
out. Two smaller points, recorded in the reference review rather than as defects: its GO grounding
stops at GO:0016740 transferase activity and GO:0140096, missing the exact term GO:1990698 that GOA
already uses; and its 2002 row reads the *Gene* abstract's opening sentence about Porcupine genes
generally as a finding about the human protein.

## Reactome

The one TAS row cites `Reactome:R-HSA-5340560`, which has **no cached entry** under `reactome/`
(checked; `reactome.org` is blocked here), so the event was not read and nothing is quoted from it.
Neighbouring cached ids R-HSA-5340587 and R-HSA-5340588 are RNF43 entries, not PORCN ones, and are
not cited. The UniProt entry's own Reactome cross-references (R-HSA-3238698 "WNT ligand biogenesis
and trafficking", R-HSA-5340573 "LGK974 inhibits PORCN") are likewise uncached.

## Open questions / gaps

- **No direct localisation experiment on the human protein** was found. Every ER and ER-membrane row
  rests on the mouse orthologue's IDA/EXP rows (sound), on the enzyme's topology, or on the family.
  A simple endogenous-PORCN immunofluorescence or fractionation in a human line would close this.
- **The AMPAR role is absent from human GOA entirely**, and its direction is unsettled. One NEW row
  (GO:0099072, ISS from Q9JJJ7) is proposed; GO:0098978 glutamatergic synapse and GO:0032281 AMPA
  glutamate receptor complex are deliberately left out and raised as questions instead, because
  transferring a synaptic location and a complex membership from rodent brain proteomics to the
  human protein is a bigger step than transferring the regulatory process.
- **The Wnt-independent proliferation role** (PMID:22509316), rescued by a catalytically inactive
  protein, has no mechanism and no term.
- **Isoform-specific function is untested.** UniProt lists five isoforms differing around residues
  229–240 (and isoform 5 also missing 1–71). The two cryo-EM studies and most cell work use
  isoform 2 (B); PMID:12034504 reports tissue-specific expression of isoforms 1, 2, 3 and 4 but
  compares no activities.
- **Curation gap on the orthologue:** mouse Porcn's SynGO rows exist while the human entry has
  nothing synaptic; and Q9JJJ7's GO:0032281 IDA has no human counterpart.
