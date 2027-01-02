# ADAM11 (human, UniProtKB:O75078) — review notes

## Why this gene is in the batch

GOA carries 22 rows on O75078 and not one of them is a positive experimental
annotation on the human protein: 2 IBA, 7 IEA, 7 ISS and 6 TAS (counted with
`awk -F'\t' '$9=="X"' ADAM11-goa.tsv | wc -l` over the gene's own
`ADAM11-goa.tsv`, 22 data rows in total). QuickGO, queried as
`annotation/search?geneProductId=O75078&limit=200` on 2027-01-01, returns the
same 22 rows, so the local file is complete.

## What the protein is

- 769 aa, 83418 Da, entry version 204, sequence version 3, read off the SQ line of
  the gene's own `ADAM11-uniprot.txt` (not from a paper abstract).
- Signal peptide 1-23, propeptide 24-225, chain 226-769; extracellular 226-734,
  one transmembrane helix 735-755, cytoplasmic tail 756-769, i.e. **14 residues**.
- Peptidase M12B domain 239-438, disintegrin domain 444-531, EGF-like 677-709.
- Two isoforms. Long (O75078-1, MDC-769) is displayed; Short (O75078-2, MDC-524)
  is the 1993 cDNA and UniProt flags it as a probable NMD target. The gene paper
  states the split: [source: PMID:7956356 "The more abundant form encodes a protein of 769 amino acids; the other, a previously described cDNA, encodes 524 amino acids."]
- Brain-restricted: [source: file:human/ADAM11/ADAM11-uniprot.txt "Expressed predominantly in brain. Slightly detected or not at all in other tissues."]
  HPA's cross-reference line on the same record reads `Tissue enriched (brain)`.
- PANTHER places it in PTHR11905:SF114, whose three representative members are the
  human, mouse and Xenopus orthologues:
  [source: file:interpro/panther/PTHR11905/PTHR11905-entries.csv "O75078,Disintegrin and metalloproteinase domain-containing protein 11,protein,9606,Homo sapiens,Homo sapiens (Human),ADAM11,769,PTHR11905:SF114,DISINTEGRIN AND METALLOPROTEINASE DOMAIN-CONTAINING PROTEIN 11,True"]
  (`awk -F, '$9=="PTHR11905:SF114"'` over that file returns 3 of its 357 data rows;
  it is a representative subset of 33,503 family members, so it is a lead, not proof.)
  All three representative members were retrieved and searched for the zinc motif and
  none has it: mouse Q9R1V4 (773 aa, fetched through EBI dbfetch) has no HExxH at any
  spacing and a single HE dipeptide at 541, and Xenopus Q9PSZ3 (452 aa, EBI proteins
  API) has no HE dipeptide at all. Both carry the same substituted window as human,
  mouse reading VTLAQTLGQNLGMMWNKHRSSAG where human reads the identical string and
  Xenopus reading AITLAQTLGQNLGMMWNK.

## It is not a protease — three independent lines

1. **The sequence.** Searching all 769 residues for `HExxH` at any spacing returns
   nothing; the only `HE` dipeptide in the protein is at 537, outside the M12B
   domain. The same search over human ADAM9 (Q13443), one of the seeds of the
   PAINT node that propagates the catalytic terms, returns exactly one hit,
   `HELGHNLGMNHD` at 347, so the negative is not a malformed query.
2. **Residue-by-residue.** A BLOSUM62 global alignment of the two M12B regions is
   gapless across the motif. ADAM9 340-358 reads `TFASIVAHELGHNLGMNHD`; ADAM11
   365-383 reads `AMAVTLAQTLGQNLGMMWN`. So ADAM9 His347/Glu348/His351/His357 and
   the Met-turn Asp358 stand against ADAM11 Gln372/Thr373/Gln376/Trp382/Asn383.
   Cross-checked independently against ADAM22 (Q9P0K1), whose catalytic-position
   Ser373 and retained His376 are stated in the literature: ADAM22 368-390
   (`VTLAQSLAHNIGIISDKRKLASG`) aligns gaplessly to ADAM11 368-390
   (`VTLAQTLGQNLGMMWNKHRSSAG`), which puts ADAM11 Thr373 on ADAM22 Ser373 and
   ADAM11 Gln376 on ADAM22 His376. ADAM11 has therefore lost even the one
   histidine its closest paralogue retains.
3. **The records and the literature.** ADAM9 carries `ACT_SITE 348` and three
   catalytic Zn(2+) BINDING sites plus PROSITE PS00142 ZINC_PROTEASE; ADAM11's
   record has no ACT_SITE, no BINDING feature and no PS00142 line, although it does
   match PS50215 ADAM_MEPRO, the profile that scores the fold. UniProt states it
   outright: [source: file:human/ADAM11/ADAM11-uniprot.txt "This is a non catalytic metalloprotease-like protein."]
   The 1998 paper that the three PINC TAS rows cite says the same thing, about this
   protein by name:
   [source: PMID:9693107 "A zinc-binding motif, which is critical for proteinase activity, is disrupted in the metalloproteinase-like domain of MDC2 and MDC3, as well as MDC/ADAM11."]
   and so do two later papers from the same group and from the Kv1 study:
   [source: PMID:16504143 "These ADAMs lack a catalytic motif critical for the metalloproteinase activity, suggesting that they are not proteases."]
   [source: PMID:26269648 "Members of the nonenzymatic clade (ADAM11, ADAM22, ADAM23) lack the Zn-finger motif responsible for metalloproteinase catalytic activity and are expressed in the nervous system, where genetic mutation leads to ataxia phenotypes"]

Consequence: the 2 IBA rows (GO:0004222, GO:0006508), the 2 InterPro IEA rows for
the same two terms, the ARBA/InterPro IEA row for GO:0008237 and the PINC TAS row
for GO:0008237 are all removed. That is 6 of the 22 rows.

## The propagation that delivers the catalytic terms

`interpro/panther/PTHR11905/PTHR11905-paint.tsv` (35 data lines) holds both IBDs:
[source: file:interpro/panther/PTHR11905/PTHR11905-paint.tsv "PTHR11905	PTN000224844	GO:0004222	F	IBD	false	FB:FBgn0034903|FB:FBgn0265140|MGI:MGI:105376|UniProtKB:Q13443|UniProtKB:Q9H013	taxon:33154	20260528"]
[source: file:interpro/panther/PTHR11905/PTHR11905-paint.tsv "PTHR11905	PTN000224844	GO:0006508	P	IBD	false	FB:FBgn0034903|FB:FBgn0265140|MGI:MGI:105376|MGI:MGI:105377|UniProtKB:Q13443|UniProtKB:Q9H013	taxon:33154	20260828"]

Every seed resolves to a catalytically active enzyme, checked one at a time and
not taken from another review:

| seed | identity | how resolved |
|---|---|---|
| FB:FBgn0034903 | *Drosophila* sona (sol narae), gene 37762 | NCBI eutils esearch + esummary |
| FB:FBgn0265140 | *Drosophila* Meltrin, gene 3772109 | NCBI eutils esearch + esummary |
| MGI:MGI:105376 | mouse Adam9, gene 11502 | eutils efetch, MGI:105376 in its dbXrefs |
| MGI:MGI:105377 | mouse Adam19, gene 11492 | eutils efetch, MGI:105377 in its dbXrefs |
| UniProtKB:Q13443 | human ADAM9 | EBI proteins API |
| UniProtKB:Q9H013 | human ADAM19 | EBI proteins API |
| UniProtKB:O12960 | *Xenopus laevis* adam13.L | EBI proteins API |

ADAM11 does **not** appear in its own WITH/FROM, so the "gene is itself a seed"
objection does not arise here. Two further points cut against a quick verdict and
are answered in the review: the node is placed at taxon:33154 (Opisthokonta), far
above the duplications that made the non-catalytic clade, and PAINT already prunes
both terms elsewhere in this family:
[source: file:interpro/panther/PTHR11905/PTHR11905-paint.tsv "PTHR11905	PTN002275931	GO:0004222	F	IKR	true	PANTHER:PTN000224844	taxon:	20260528"]
Where PTN002275931 sits relative to ADAM11 could not be determined: data.pantherdb.org
is refused in this environment (`just check-panther-release` fails on it), so no
`ADAM11-phylo.yaml` exists or could be generated, and `interpro/panther/panther.obo`
holds no PTN nodes. The expected `missing_tree_evidence` warning therefore stands on
both removed IBA rows. Dates: the GO:0006508 IBD line is dated 20260828 and the GOA
row 20260528, so the extract post-dates the row; comparing the two seed lists item by
item, they agree except that the GOA row additionally names the node itself and
UniProtKB:O12960, which the newer export drops. For
GO:0004222 the extract (20260528) and the row (20260528) carry the same date and the
same five seeds, with the node id again added on the GOA side only.

The same node reaches other non-catalytic ADAMs held here: `grep -l PTN000224844
genes/human/*/[A-Z]*-goa.tsv` returns ADAM11, ADAM2, ADAM22 and ADAM9 (ADAM9 is both
a seed and a recipient, which is expected and is not circularity).

The InterPro side is in the committed mapping snapshot (`!version date: 2025/09/01`):
[source: file:rules/arba/_interpro2go.txt "InterPro:IPR001590 Peptidase M12B, ADAM/reprolysin > GO:metalloendopeptidase activity ; GO:0004222"]
[source: file:rules/arba/_interpro2go.txt "InterPro:IPR024079 Metallopeptidase, catalytic domain superfamily > GO:metallopeptidase activity ; GO:0008237"]
`grep -c IPR001590 ADAM11-goa.tsv` = 2 and IPR024079 appears in 1 row, so 3 of the 22
rows come from an InterPro signature. The GO:0008237 row is assigned by UniProt under
GO_REF:0000120 and names `ARBA:ARBA00027402` beside IPR024079; the committed rules
export records that rule's consequent and reach:
[source: file:rules/rules-export-go-summary.csv "ARBA00027402,arba,GO:0008237,metallopeptidase activity,38"]

## What the protein actually does

### Kv1 channel clustering at the basket cell pinceau — the load-bearing result

Kole et al. 2015 (mouse, full text cached) is the strongest work on this protein.
[source: PMID:26269648 "Here, we show that ADAM11, a transmembrane noncatalytic disintegrin, is the first reported Kv1-interacting protein essential for localizing Kv1.1 and Kv1.2 subunit complexes to the distal terminal."]
[source: PMID:26269648 "In contrast, Adam11 Δ12–18 mutants ( n = 5) retained perisomatic axon Kv1 staining, but all lacked immunofluorescence for both Kv1 subunits in the pinceaux"]
[source: PMID:26269648 "ADAM11 is expressed at low levels in PCs, but highly expressed in the BCT and pinceaux of WT mice"]
[source: PMID:26269648 "A specific antibody was used to immunoprecipitate ADAM11 from WT whole-brain protein lysates, followed by Western immunoblotting with subunit-specific antibodies to Kv1.1 and Kv1.2, revealing a native association of ADAM11 with both subunits"]
[source: PMID:26269648 "These data identify ADAM11 as an essential targeting factor for multiple interacting proteins at the pinceau, consisting of Kv1.1, Kv1.2, Kvβ2, PSD-95, and ADAM22."]

Controls that matter for the participation test: HCN1, a channel that does not
associate with ADAM11, keeps its normal pinceau distribution, transcription of all
Kv1 complex genes is unchanged, and peripheral nodes of Ranvier keep Kv1.1 and
Kv1.2, so the defect is a targeting defect at one compartment and not a terminal
that failed to form. The mutant is a genomic truncation removing exons 12-18, so
the protein it makes lacks the disintegrin and transmembrane domains.

The same study supplies the stress phenotype behind GO:0033555:
[source: PMID:26269648 "Upon exit, Adam11 Δ12–18 mutants remain stationary and within 1–2 min develop an abnormal, high amplitude coarse truncal tremor with a markedly ataxic gait lasting 15–30 min."]
[source: PMID:26269648 "Conversely, WT mice subjected to the same cold-water swim show no tremor and promptly resume normal exploratory behavior."]

### Integrin alpha-4 ligand — the one human experiment on the protein

[source: PMID:28913673 "Here we report that human ADAM11, ADAM23, and ADAM29 selectively support integrin α4-dependent cell adhesion."]
[source: PMID:28913673 "This is the first demonstration that the disintegrin-like domains of multiple catalytically inactive ADAMs are ligands for a select subset of integrin receptors that also recognize catalytically active ADAMs."]
Abstract only in our cache (`full_text_available: false`), so the assay format is
not readable here beyond what the abstract states. It is the only integrin
experiment ever done on the human protein, and it is cited on the existing
GO:0005178 TAS row rather than added as a duplicate NEW row, per the batch policy.
The other two studies that assayed the human protein, PMID:19796686 and
PMID:18974846, measured LGI binding rather than integrin binding.

The disintegrin loop is not an RGD loop:
[source: PMID:9693107 "These three MDCs do not contain the RDG sequences, but the corresponding loops in these proteins are similar to each other."]
(the source's own typo `RDG` for RGD is preserved). UniProt records the loop motif:
[source: file:human/ADAM11/ADAM11-uniprot.txt "A conserved motif [AVN[ED]CD] within the disintegrin-like domain could be involved in the binding to the integrin receptor."]

### LGI1 and LGI4 binding — also shown with human constructs

[source: PMID:18974846 "The cDNAs encoding human ADAM11, ADAM22-alpha, ADAM23 tagged with the FLAG epitope (DYKDDDDK) at the C-terminus were subcloned into the pcDNA3.1-vector."]
[source: PMID:18974846 "These results suggest that LGI4 interacts with not only ADAM22 but also ADAM11 and ADAM23."]
[source: PMID:19796686 "Human cDNA expression vectors for ADAM23, ADAM22, ADAM11, and ADAM12 (Origene) were used in AP binding experiments."]
[source: PMID:19796686 "LGI1-AP binds with a Kd of 15 nM to cells expressing ADAM23, ADAM22 or ADAM11 (Fig. 2B, C)."]
[source: PMID:19796686 "However, neither ADAM23 nor ADAM11, nor certain splice forms of ADAM22, contain PDZ-binding C-termini."]

So human ADAM11 binds LGI1 with a measured affinity, yet GO has no LGI-family
binding term (searching QuickGO for `leucine-rich glioma inactivated` returns
nothing relevant) and the gene has no MF row for it. This is a curation and
ontology gap, recorded in `suggested_questions`, not a knowledge gap.

### Synaptic complex membership

[source: PMID:25707359 "Interaction proteomics revealed the interactors of Caspr2, including CNTN2, KCNAs, members of the ADAM family (ADAM22, ADAM23 and ADAM11), members of LGI family and MAGUKs (DLGs and MPPs)."]
Mouse hippocampus. QuickGO shows mouse Adam11 (Q9R1V4) carrying GO:0005515 IPI rows
with Q9CPW0 (Cntnap2) from this paper and with P16388 (Kcna1), P63141 (Kcna2),
Q62108 (Dlg4) and Q9R1V6 (Adam22) from PMID:26269648.

### Behaviour

[source: PMID:16504143 "Our results showed that their visual water maze task results are normal, but the hidden water maze and rotating rod task skills are impaired in ADAM11-deficient mice."]
[source: PMID:16504143 "ADAM11-deficient mice were apparently normal, and survived more than one year with no major histological abnormalities in the brain or spinal cord."]
[source: PMID:16729981 "Mice that lack A Disintegrin And Metalloprotease 11 (ADAM11) protein showed normal responses to stimuli in the von Frey test and the hot plate test, but showed reduced responses in the formalin paw test and acetic acid writhing test."]
All rodent in vivo, all from the same Eisai group's Adam11-null line (a stop codon
in exon 5 of the propeptide domain), which is a different allele from the
Adam11(Delta)12-18 truncation used by Kole et al.

## The ISS rows and their donor

Six of the seven ISS rows name `UniProtKB:Q9R1V4`, mouse Adam11. QuickGO
(`geneProductId=Q9R1V4`, 21 annotations, exact rows, queried 2027-01-01) shows the
donor carrying **every one** of the six transferred terms experimentally:

| term | donor row |
|---|---|
| GO:0042734 presynaptic membrane | EXP, PMID:26269648, UniProt |
| GO:0043204 perikaryon | EXP, PMID:26269648, UniProt |
| GO:0033555 multicellular organismal response to stress | IMP, PMID:26269648, UniProt |
| GO:0045184 establishment of protein localization | IMP, PMID:26269648, UniProt |
| GO:0061367 behavioral response to acetic acid induced pain | IMP, PMID:16729981, UniProt |
| GO:0061368 behavioral response to formalin induced pain | IMP, PMID:16729981, UniProt |

The assigner of all six donor rows is UniProt, checked in the `assignedBy` field
rather than assumed. Because the donor does carry each term, ISO would fit these
rows as well as ISS; they are left as ISS, which is what UniProt's own
GO_REF:0000024 programme emits and which asserts no less.

The seventh ISS row is different in kind: GO:0031012 extracellular matrix,
`colocalizes_with`, donor `UniProtKB:F1RQZ7`, reference PMID:22261194, assigned by
BHF-UCL. F1RQZ7 is pig ADAM11 (EBI proteins API: *Sus scrofa*, 775 aa, unreviewed,
submitted name `ADAM metallopeptidase domain 11`, VGNC:85062), and the paper is a
porcine cardiac ischaemia/reperfusion ECM proteomics study whose abstract never
names ADAM11. See the review row for the verdict.

## Comparator check for the two NEW rows

Run by term id, not by filtering a name field, and confirmed to return positives.

- **GO:0045163 clustering of voltage-gated potassium channels.** 254 annotations at
  the exact term; restricted to taxonId=9606,10090,10116 there are 30 exact-term
  rows, and the experimental ones are on exactly the class of protein ADAM11
  belongs to: mouse Cntnap2 IMP (PMID:12963709 and PMID:29300891), mouse Dlg2
  IDA+IMP (PMID:18509034), mouse Cntn2 IMP (PMID:12963709), mouse Akap5 IDA
  (PMID:27693258), rat Kcnb1 IDA (PMID:24355600), rat Kcnip2 IMP/IDA, human KCNIP2
  IDA. Human CNTNAP2 and human CNTN2 hold it by **ISS under GO_REF:0000024** from
  BHF-UCL, the same code and reference class as the row proposed here. The
  convention is therefore to give the term to the scaffold that clusters the
  channel, not only to the channel:
  [source: PMID:12963709 "Altogether, these results demonstrate that Caspr2 is required for the localization of K+ channels at the juxtaparanodal region in both CNS and PNS myelinated axons."]
  Caveat worth recording: the term's definition names juxtaparanodes as the
  canonical site, and the pinceau is not a juxtaparanode; the genus clause is
  general, so the term fits, but the second clause is an example and not a
  restriction. Also recorded: mouse Adam11 itself does not carry GO:0045163 in
  QuickGO, so the ISS row proposed here is a curator's inference from the donor's
  experimental data, and the orthologue's missing annotation is a curation gap.
- **GO:0044325 transmembrane transporter binding** (synonym `ion channel binding`).
  Carried by human CNTNAP2 (IEA, GO_REF:0000107), mouse Cntnap2 (ISO) and KCNAB2
  (IBA), queried per accession with `goUsage=descendants&goUsageRelationships=is_a,part_of`.
  Mouse Dlg2 does not carry it, so the convention is not universal among Kv1
  scaffolds; it is established enough to place the row.

Neither human ADAM22 (Q9UKQ2, 15 annotations) nor human ADAM23 (O75077, 24) carries
any channel-binding or channel-clustering term; mouse Adam22 (Q9R1V6, 74) carries
GO:0099645 for AMPA receptors but nothing for Kv1. That is a curation gap in those
entries rather than a convention against the term, since the clustering evidence for
ADAM22 at the pinceau is negative in Kole et al. and its Kv1 role is at the AIS and
juxtaparanodes.

## Redundancy checks (QuickGO, relations=is_a,part_of)

Fetched per term, not inferred from the biology.

- GO:0004222 has GO:0008237 among its ancestors, so the two catalytic MF terms
  stand or fall together; both fall.
- GO:0042734 has GO:0005886 among its ancestors, so presynaptic membrane is an
  is_a/part_of descendant of plasma membrane and both are asserted here. Plasma
  membrane is nonetheless kept rather than marked too general: it names one
  membrane and is informative on its own, unlike GO:0016020, which is the case the
  2026-11-14 ruling reserves TOO_GENERAL for.
- GO:0061367 and GO:0061368 both have GO:0033555 among their ancestors. The
  GO:0033555 row is still kept, because its own evidence is the cold-water-swim
  tremor, a different stressor that neither pain descendant entails.
- GO:0043204 perikaryon and GO:0030424 axon share no is_a/part_of ancestor below
  GO:0110165; neither is an ancestor or descendant of the other, nor of GO:0042734.
- GO:0045163 and GO:0045184: neither term is an is_a/part_of ancestor or descendant
  of the other. GO:0045163's closure is GO:0008104, GO:0008150, GO:0009987,
  GO:0016043, GO:0033036, GO:0045161, GO:0051179, GO:0051641, GO:0051668,
  GO:0061024, GO:0071840, GO:0072657 — GO:0045184 is not in it, and GO:0045184's own
  closure is GO:0008150, GO:0051179 and GO:0051234, which does not contain
  GO:0045163. They
  share GO:0051179 localization, as almost any two localization terms do.
- GO:0044325 and GO:0005178: neither is an is_a/part_of ancestor or descendant of
  the other; both descend from GO:0005515 protein binding, which the gene does not
  carry as a row.
- GO:0098631 cell adhesion mediator activity, which Affinage grounds the protein
  in, has GO:0007155 cell adhesion in its is_a/part_of closure. Unlike the ADAM2
  case, ADAM11 does **not** carry GO:0007155, so the repository's redundancy bar
  would not block it; it is left to `suggested_questions` on evidential grounds
  instead, because the single adhesion experiment used immobilised recombinant
  protein rather than ADAM11-expressing cells.

## The Xenopus BMP4/Wnt work, and why it is not annotated here

Pandey et al. report that Adam11 binds Wnt and BMP4 pathway components by mass
spectrometry and sets the timing of neural tube closure and cranial neural crest
behaviour in *Xenopus laevis*, with a correlation in mouse B16 melanoma.
[source: PMID:37766964 "We show that Adam11 positively regulates BMP4 signaling while negatively regulating β-catenin activity."]
The paper itself says the human protein was not tested:
[source: PMID:37766964 "It will be of interest to test if human ADAM11 can also regulate β-catenin and rescue neural tube closure timing and CNC migration in Xenopus embryos."]
That sentence, not the species of the experiment alone, is why no BMP4 or
beta-catenin process term is proposed. PMID:37398217 is the bioRxiv preprint of the
same work, which the Affinage record lists as a second citation.

## Curation gaps (not knowledge gaps)

1. Three binding and adhesion results obtained on the **human** protein are
   unannotated in GOA: integrin alpha-4-dependent adhesion (PMID:28913673), LGI1
   binding at Kd 15 nM (PMID:19796686) and LGI1/LGI4 cell-ELISA binding with human
   ADAM11 constructs (PMID:18974846). A fourth human result, detection of the
   protein by Western blot in normal human brain and in low- and high-grade glioma
   (PMID:16385342), is an expression result rather than a function. The entry would
   have its first experimental rows if a curator read the first three.
2. UniProt's FUNCTION block for O75078 is entirely `(By similarity)` from Q9R1V4 and
   records none of the three; its SUBUNIT note on LGI1 and LGI4 is likewise tagged
   `ECO:0000250|UniProtKB:Q9R1V4` although the binding was shown with human ADAM11.
   Filed as a MISSING_STATEMENT defect against UNIPROT.
3. GO has no LGI-family binding term.
4. Reactome `R-HSA-5682826` carries one of the four plasma membrane rows and has no
   cached file under `reactome/`, so nothing is quoted from it. `R-HSA-5682709` is
   cached and was read.

## Open questions for experts

Recorded in the review's `suggested_questions`; in short: whether PAINT should prune
the two catalytic terms onto the ADAM11 branch as it already does at PTN002275931;
whether InterPro should scope IPR001590 and IPR024079 away from the non-catalytic
ADAMs; whether GO:0098631 or GO:0038023 should be the molecular function; and how a
14-residue cytoplasmic tail with no PDZ ligand retains a Kv1 cluster.
