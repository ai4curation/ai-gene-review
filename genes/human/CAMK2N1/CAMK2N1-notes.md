# CAMK2N1 (Q7Z7J9) research notes

Human CAMK2N1, "CaMKII inhibitory protein alpha" / CaMKIIN-alpha. Reviewed as part of the
human-genes-with-no-experimental-GO campaign: the GOA file holds **13 rows and not one
experimental code** (2 IBA, 6 IEA, 5 ISS; 3 molecular function, 6 cellular component,
4 biological process; 8 distinct terms). Every claim on this entry reaches it from a
rodent orthologue, a UniProt keyword, an InterPro signature or a PANTHER node.

## 1. What the entry's own record says

From `CAMK2N1-uniprot.txt` (release 2026_04, entry version 143):

- `SQ   SEQUENCE   78 AA;  8553 MW;` — a 78-residue, 8.55 kDa protein. Keep this
  number in mind for §4.
- One feature of substance: `REGION 41..68 /note="CAMK2 inhibitory domain"`. No
  transmembrane segment, no signal peptide, no catalytic residues.
- `DR   Pfam; PF15170; CaM-KIIN; 1.` and `DR   InterPro; IPR026779; Camk2n.`;
  `DR   PANTHER; PTHR31007;` whose official name in `interpro/panther/panther.obo`
  is `CALCIUM/CALMODULIN-DEPENDENT PROTEIN KINASE II INHIBITOR 2`.
- `HPA; ENSG00000162545; Tissue enriched (brain).`
- **Every** `CC -!- FUNCTION`, `CC -!- SUBUNIT` and `CC -!- SUBCELLULAR LOCATION`
  statement carries `ECO:0000250` (by similarity) from mouse `Q6QWF9` or rat
  `Q9JI15`. There is no `ECO:0000269` statement anywhere in the entry.
- `CC -!- CAUTION: There was previous evidence showing expression across a broad
  range of tissues. However this paper was retracted as immunoblot data was viewed
  as unreliable.`

## 2. The retraction, which is the central fact about this gene

The only paper that ever characterised the **human** protein —
"A novel endogenous human CaMKII inhibitory protein suppresses tumor growth by inducing cell cycle arrest via p27 stabilization" (PMID:18305109) [source: PMID:18305109 "we report the characterization of a novel human endogenous CaMKII inhibitor, human CaMKII inhibitory protein alpha (hCaMKIINalpha), which directly interacts with activated CaMKII and effectively inhibits CaMKII activity"] — was **retracted** in 2021
("Withdrawal: A novel endogenous human CaMKII inhibitory protein suppresses tumor growth by inducing cell cycle arrest via p27 stabilization" (PMID:34237910)).
NCBI esummary lists PMID:18305109 with pubtypes Journal Article, Research
Support (Non-U.S. Gov't) and Retracted Publication, and PMID:34237910 as a
`Retraction Notice`; an expression of concern preceded it (J Biol Chem 2020;295:8878).

So the direct demonstration that the human protein binds and inhibits human CaMKII is
withdrawn. What survives is: rodent biochemistry on the orthologue, peptide work on the
conserved inhibitory region, and near-identity of sequence.

## 3. Sequence: why the rodent evidence transfers

Sequences fetched from EBI dbfetch (not from memory):

```
human Q7Z7J9  MSEVLPYGDEKLSPYGDGGDVGQIFSCRLQDTNNFFGAGQNKRPPKLGQIGRSKRVVIEDDRIDDVLKNMTDKAPPGV
mouse Q6QWF9  MSEVLPYGDEKLSPYGDGGDVGQIFSCRLQDTNNFFGAGQSKRPPKLGQIGRSKRVVIEDDRIDDVLKTMTDKAPPGV
rat   Q9JI15  MSEVLPYGDEKLSPYGDGGDVGQIFSCRLQDTNNFFGAGQSKRPPKLGQIGRSKRVVIEDDRIDDVLKTMTDKAPPGV
```

Mouse Q6QWF9 and rat Q9JI15 are **identical to each other** over all 78 residues.
Human differs from both at exactly **two** positions — Asn41 (Ser in rodents) and
Asn69 (Thr in rodents) — i.e. 76/78 = 97.4% identity. Within the annotated
CAMK2 inhibitory domain (41–68) there is a single difference, at residue 41;
residues 42–68 are identical in all three.

**PDB 3KL8** (PDBe API: title "CaMKIINtide Inhibitor Complex", publication
"Intersubunit capture of regulatory segments is a component of cooperative CaMKII activation" (PMID:20139983) (Chao et al., Nat Struct Mol Biol 2010)) contains two
chains: a *Caenorhabditis elegans* CaMKII kinase domain and a *Rattus norvegicus*
"Calcium/calmodulin-dependent protein kinase II inhibitor 1" peptide with sequence
`KRPPKLGQIGRSKRVVIA`. That peptide matches **rat CAMK2N1 residues 42–58 exactly**
and carries an alanine where the rat protein has Glu59. Human residues 42–58 are the
same 17 residues. In other words, the only structurally characterised part of this
protein is byte-identical between human and rat. This is the strongest single
argument for the ISS/IBA/IEA transfers on this entry, and it is checkable.

Paralogue, for the conflation warning: human CAMK2N2 is **Q96S95**, 79 aa,
`MSEILPYSEDKMGRFGADPEGSDLSFSCRLQDTNSFFAGNQAKRPPKLGQIGRAKRVVIEDDRIDDVLKGMGEKPPSGV`.
Its inhibitory stretch (42–69, `AKRPPKLGQIGRAKRVVIEDDRIDDVLK`) differs from CAMK2N1's
41–68 at two of 28 positions. CAMK2N1 and CAMK2N2 are separate genes with separate
GOA entries, and much of the "CaMKIIN" literature does not say which one it used.

## 4. The primary literature, paper by paper

### PMID:11182241 — Chang, Mukherji, Soderling 2001, Neuroscience (rat). Abstract only in cache.
The paper that *defines* CaMKIINalpha, and the source of four experimental rows on rat
Q9JI15 (GO:0008427 and GO:0019901 by IDA, GO:0030425 and GO:0043025 by IDA).
- [source: PMID:11182241 "The 1.8kb message encodes a 78 residue CaM-KIINalpha that is 65% identical in its putative open-reading frame and 95% identical in its inhibitory domain to the previously characterized CaM-KIINbeta."]
- [source: PMID:11182241 "CaM-KIINalpha exhibits inhibitory properties towards recombinant mouse CaM-kinase IIalpha indistinguishable from CaM-KIINbeta."]
- [source: PMID:11182241 "The 27 amino acid inhibitory peptide (CaM-KIINtide) derived from CaM-KIIN has the ability to inhibit brain CaM-kinase II activity from multiple organisms including rat, Drosophila and goldfish."] — the inhibitory epitope works across phyla, which is
  why a human/rat two-residue difference outside it is not a worry.
- [source: PMID:11182241 "Northern analysis of various rat tissues indicates that CaM-KIINalpha is specific to brain whereas CaM-KIINbeta message is also present in testis."]
- **The localisation sentence, which decides half this review:** [source: PMID:11182241 "In cultured mature hippocampal neurons, CaM-KIIN is present in cell bodies and dendrites but, unlike CaM-kinase II, does not display punctate staining at synapses."] followed by
  [source: PMID:11182241 "These results suggest a localized function for CaM-KIIN in inhibiting specialized pools of CaM-kinase II."]

### PMID:17350603 — Saha, Datta, Rangarajan 2007, Brain Res (mouse). Abstract only in cache.
The source of mouse Q6QWF9's three MGI IDA rows (GO:0004860, GO:0014069, GO:0045202).
- [source: PMID:17350603 "We have overexpressed an 8.5-kDa mouse Ca(2+)/calmodulin kinase II inhibitor alpha protein (mCaMKIINalpha) in Escherichia coli and demonstrate that the recombinant protein is a potent inhibitor of Ca(2+)/calmodulin kinase II (CaMKII) in vitro."]
  — this half is solid and is what GO:0004860 rests on.
- [source: PMID:17350603 "However, antibodies raised against recombinant mCaMKIINalpha react with an approximately 37-kDa protein present in mouse brain."]
- [source: PMID:17350603 "Subcellular localization studies indicate that the approximately 37-kDa protein is present in the post-synaptic density (PSD) where mCaMKIIalpha is known to perform key regulatory functions."]
- [source: PMID:17350603 "We conclude that the approximately 37-kDa protein identified in this study is mCaMKIINalpha"]
**Problem:** the protein the antibody detects runs at ~37 kDa; the protein the authors
made and the UniProt `SQ` line both give ~8.5 kDa. The identification of the PSD
species as CaMKIINalpha is therefore an inference from a shared expression pattern
(present in normal, absent in JEV-infected brain), not a demonstration. This single
abstract is the whole protein-level basis of the postsynaptic-density and synapse
rows on this entry.

### PMID:17942605 — Vest, Davies, O'Leary, Port, Bayer 2007, Mol Biol Cell. Full text cached.
The mechanism paper, and the origin of the CN21/tatCN21 reagent.
- [source: PMID:17942605 "The natural CaMKII inhibitor protein CaM-KIIN provides a promising alternative, because it potently inhibits CaMKII but not CaMKI, CaMKIV, PKA, or PKC"] — specificity.
- [source: PMID:17942605 "Here, we identify the minimal region of CaM-KIINα that retains full potency and specificity of CaMKII inhibition (CN21)"]; [source: PMID:17942605 "Thus, the full inhibitory activity is contained in CN21a (CaM-KIIN 43–63)."]
- [source: PMID:17942605 "CN21a retained this specificity, because it had no inhibitory effect on CaMKIV, PKA, PKC, MAPK1, JNK1α1, or Raf even at 5 μM"]
- [source: PMID:17942605 "Indeed, both CN21a and CaM-KIIN inhibited the T-site mutants much less than CaMKII wild type"]; [not found word for word in our copies: These results indicate that inhibition by CNs requires interaction w…]
- [source: PMID:17942605 "Both CN21a and CaM-KIIN dramatically reduced the CaM off-rate from CaMKII."] and
  [source: PMID:17942605 "The direct action of CN21a was on CaMKII and not on CaM, because CN21a did not slow down dissociation of TA-CaM from a CBD peptide"] — **the protein acts on the kinase,
  not on calmodulin.** This is why GO:0005516 calmodulin binding is *not* proposed here.
- [source: PMID:17942605 "CN21 interacted with the T-site of CaMKII to achieve inhibition, block CaMKII binding to NR2B, and significantly enhance binding of CaM."]
- **Second independent statement against a synaptic location**, in the Discussion:
  [source: PMID:17942605 "However, its specific dendritic shaft localization ( Chang et al. , 1998 ) suggests inhibition of CaMKII only in dendrites but not in synapses or filopodia."]
- Also: [source: PMID:17942605 "Two CaM-KIIN isoforms are highly homologous to each other and colocalize with microtubules in neurons; both bind selectively to CaMKII only in its activated states"] — activation-dependent binding, consistent with T-site occupancy.
Species caveat: the paper works with "CaM-KIIN" protein and synthetic CN peptides and
does not state the species of the full-length protein; the peptides are synthetic and
their sequence is shared with human.

### PMID:35830796 — Özden et al. 2022, Cell Rep. Full text cached.
Structural/biophysical context; the CaMKII side is the subject, CaMKIIN one of five
ligands.
- [source: PMID:35830796 "We also include CaMKIIN in these studies, a known endogenous inhibitor of CaMKII"]
- [source: PMID:35830796 "The Kd values for single-site binding ranged from 39 nM to more than 55 μM (GluN2B Kd = 107 ± 47 nM, CaMKIIN Kd = 39 ± 24 nM, densin-180 Kd = 585 ± 114 nM, Tiam1 Kd = 1.1 ± 0.1 μM, GluA1 Kd >55 μM)"] — CaMKIIN is the **tightest** binder of the set.
- [source: PMID:35830796 "mutating the hydrophobic pocket at the −5 position (I205K) showed significant loss of CaMKII binding to Tiam1, GluN2B, and CaMKIIN"]
- Revises the two-site model: [source: PMID:35830796 "we find that all interactors, including activators, bind to the CaMKII kinase domain using a continuous single site across the surface of the kinase domain"]. So "T-site" in Vest 2007 is better read as one end of a single
  continuous groove. The *fact* that CaMKIIN occupies the substrate groove is unchanged.
- Methods state the structure used: [not found word for word in our copies: N in complex with the kinase domain from C. elegans CaMKII (PDB:3KL8)].
- Note: it cites "Wang et al., 2008" (the retracted PMID:18305109) among the papers
  establishing CaMKIIN as an endogenous inhibitor. Not consequential — the claim is
  independently established — but worth knowing.

### PMID:21984908 — Coultrap & Bayer 2011, PLoS One. Full text cached. Engineering of CN21 into tatCN19o etc.; cited by Özden for the −2 serine.

### PMID:28642476 — Vigil, Mizuno, Lucchesi, Valls-Comamala, Giese 2017, Sci Rep (mouse). **Full text cached.**
The source of mouse Q6QWF9's `GO:0007616` IMP row (assigned by UniProt) and of a second
`GO:0045202` IDA row (also UniProt).
- [source: PMID:28642476 "CaMK2N1 shRNA expression significantly impaired contextual fear LTM only in the second LTM test in comparison with the control group"]
- [source: PMID:28642476 "Thus, LTM retrieval reduced T286 autophosphorylation levels in control mice, but not in CaMK2N1 knockdown mice."]
- [source: PMID:28642476 "Post-hoc comparisons showed a significant increase in GluA1 levels of shCaMK2N1 animals compared with shControl only when animals underwent memory retrieval"]
- [source: PMID:28642476 "Hence, the reduced CaMK2N1 expression directly caused the contextual LTM impairment after retrieval, not the compensatory increase in CaMK2N2 expression"] — rules out the
  paralogue as the cause, which matters given §3.
- [source: PMID:28642476 "we found that CaMK2N1 is essential for LTM maintenance after retrieval"]
**Important negative:** CaMK2N1 itself is measured only by RT-qPCR in this paper. The
synaptosomes are used to blot αCaMKII-pT286, total αCaMKII and GluA1. Nothing in the
Results, Discussion or figure legends localises the CaMK2N1 **protein**. So the
`GO:0045202 located_in` IDA row that UniProt made on Q6QWF9 from this paper is not
supported by what the paper reports; the LTM `involved_in` IMP row is well supported.
(Supplementary figures S1–S7 are not in the cache, so this is filed as PROBABLE/CHECK,
not CONFIRMED.)

### PMID:33746041 — Wei et al. 2021, Free Radic Biol Med (mouse). Abstract only in cache.
The source of mouse Q6QWF9's `GO:0050729` IDA row (assigned by UniProt), and hence of
the two human rows for that term. **The sign is inverted.**
- [source: PMID:33746041 "Camk2n1 was mainly expressed in cardiomyocytes and inhibited the phosphorylation of CaMKIIδ in the infarcted border zone."]
- [source: PMID:33746041 "Camk2n1 knockout mice (Camk2n1-/-) manifested exacerbated cardiac dysfunction, larger fibrosis area, higher incidence of premature ventricular contractions (PVCs) and higher vulnerability to ventricular tachycardia (VT) or ventricular fibrillation (VF) after MI."]
- [source: PMID:33746041 "our results highlight the importance of Camk2n1 in alleviating ventricular remodeling and malignant ventricular arrhythmia post-MI by reducing cardiomyocytes inflammation activation via CaMKIIδ-p38/JNK-NLRP3 inflammasome pathway"]
Losing the gene *increases* inflammation; the gene therefore **negatively** regulates
the inflammatory response. GOA carries `GO:0050729 positive regulation of inflammatory
response`. This is exactly pattern 1 of `projects/REGULATION_SIGN.md` ("Perturbation
read the wrong way round (IMP)") carried into human by pattern 3 (orthology transfer),
The NLRP3 case cited in an earlier draft of these notes **runs the other way**: its
correction in that census was `GO:0050728 negative` → `GO:0050729 positive regulation of
inflammatory response` (×3), the opposite direction from this gene's. It is a precedent
for the *pattern* of error, not for the direction of the fix. The cases in the same table
that run positive → negative, and so are the right comparators here, are **CD47**
(`GO:0050766 positive` → `GO:0050765 negative regulation of phagocytosis`, IBA and IEA)
and **CLYBL** (`GO:0106121 positive` → `GO:0106122 negative regulation of cobalamin
catabolism`, IDA and IEA). QuickGO confirms `GO:0050728 negative regulation of inflammatory response` is
live; it and GO:0050729 are siblings under `GO:0050727 regulation of inflammatory
response`, so neither is an is_a/part_of ancestor or descendant of the other — a lateral
sign correction, which CLAUDE.md names as the long-standing MODIFY case.

UniProt's own FUNCTION line repeats the confusion in different words: `Mediates the
NLRP3 inflammasome in cardiomyocytes via acting as an inhibitor of the MAPK14/p38 and
MAPK8/JNK pathways` reads as if the protein drives the inflammasome, while the clause
after it says it inhibits the kinases that drive it.

### PMID:31327268 — Alfazema et al. 2019, Hypertension (rat). Full text cached.
Camk2n1 knockout in the spontaneously hypertensive rat; source of rat Q9JI15's
`GO:0003084` and `GO:0035774` IMP rows (RGD).
- [source: PMID:31327268 "Compared with spontaneously hypertensive rat, Camk2n1-/- rats had reduced cardiorenal CaMKII (Ca2+/calmodulin-dependent kinase II) activity, lower blood pressure, enhanced nitric oxide bioavailability, and reduced left ventricle mass associated with altered hypertrophic networks."]
- [source: PMID:31327268 "Camk2n1 deficiency reduced insulin resistance, visceral fat, and adipogenic capacity through the altered cell cycle and complement pathways, independent of CaMKII."]
- [source: PMID:31327268 "In human visceral fat, CAMK2N1 expression correlated with adiposity and genomic variants that increase CAMK2N1 expression associated with increased risk of coronary artery disease and type 2 diabetes mellitus."] — the only human data here are
  expression correlation and genetic association, not protein function.
**Oddity worth recording:** the title calls Camk2n1 "A Negative Regulator of Blood
Pressure", while the abstract reports that knockouts have *lower* blood pressure, i.e.
the gene raises it. RGD annotated the data, not the title: `GO:0003084 positive
regulation of systemic arterial blood pressure`, IMP. The 2025 kidney paper
(PMID:39798916, in the Affinage record) points the same way — deficiency lowers NCC
activity and blood pressure. No blood-pressure term is proposed for human here: the
evidence is rodent-only and the published framing is self-contradictory, so it goes in
suggested_questions as an ortholog curation gap instead.

### PMID:33068700 — Chen et al. 2020, Cancer Lett (human HCC). Abstract only in cache.
The only human-cell localisation observation: [source: PMID:33068700 "CAMK2N1 was translocated from the nuclei to the cytoplasm when cell proliferation reached the stationary phase, where its functions as an endogenous inhibitor of CAMK2."] Made in HCC lines under silencing and
ectopic expression. Not annotated here: one abstract, cancer lines, and CLAUDE.md's
cytoplasm policy forbids a NEW cytoplasm row in a eukaryote in any case.

### PMID:32320502 — Vigil, Giese and colleagues 2020, Synapse (rat slices). Full text cached.
- [source: PMID:32320502 "Quantitative PCR revealed that Camk2n1, but not Camk2n2, is upregulated 60 min after LTP induction by Schaffer collaterals high-frequency stimulation."]
- The authors' own statement of the gap this review leans on: [source: PMID:32320502 "If mRNA increment actually resulted in the protein upregulation in plasticity-relevant subcellular locations, CaMK2N1 may be involved in CaMKII fine-tuning during LTP maintenance or in the regulation of subsequent plasticity events (metaplasticity)."]

### PMID:40858553 — Perez et al. 2025, Nat Commun (mouse hippocampus). Full text cached.
Found by full-text search, not in the Affinage record. [source: PMID:40858553 "We found that Camk2n1, Mapk8ip1, and Prkacb mRNA all preferentially localize to SLM synapses, whereas Camk2a and Prkcb mRNA are enriched at SR synapses."] This is the best evidence that *something*
of CAMK2N1 reaches synapses — but it is the **transcript**, in a synaptosome
transcriptomic map, and the same study's proteomic arm does not report the protein.
This is the strongest datum standing against this review's over-annotation verdict on
the synapse rows, and it is answered in those rows rather than passed over: a GO
cellular-component row is about the gene product.

## 5. Donor-annotation audit (QuickGO, queried directly, assigners read off `assignedBy`)

Mouse **Q6QWF9** (18 rows, complete set returned):

| term | code | reference | assignedBy |
|---|---|---|---|
| GO:0004860 | IDA | PMID:17350603 | MGI |
| GO:0004860 | IEA | GO_REF:0000002 (IPR026779) | InterPro |
| GO:0008427 | IBA / ISO | GO_REF:0000033 / GO_REF:0000096 | GO_Central |
| GO:0019901 | IBA / ISO | GO_REF:0000033 / GO_REF:0000096 | GO_Central |
| GO:0007616 | **IMP** | PMID:28642476 | UniProt |
| GO:0050729 | **IDA** | PMID:33746041 | UniProt |
| GO:0014069 | **IDA** | PMID:17350603 | MGI |
| GO:0014069 | IEA | GO_REF:0000044 (SL-0297) | UniProt |
| GO:0045202 | **IDA** ×2 | PMID:17350603 and PMID:28642476 | MGI, UniProt |
| GO:0045202 | IEA | GO_REF:0000044 (SL-0258) | UniProt |
| GO:0030425 | IEA / ISO | GO_REF:0000044 (SL-0283) / GO_REF:0000096 | UniProt, GO_Central |
| GO:0043025, GO:0003084, GO:0035774 | ISO | GO_REF:0000096 | GO_Central |

Rat **Q9JI15** (26 rows, complete set returned): `GO:0008427` IDA and `GO:0019901`
IDA + IPI (with RGD:2261, which NCBI Gene 25400 carries as an RGD cross-reference of
rat *Camk2a*), `GO:0030425` IDA ×2 and `GO:0043025` IDA ×2 — all from PMID:11182241,
assigned by **HGNC-UCL** and **RGD**, not by MGI — plus `GO:0003084` and `GO:0035774`
IMP from PMID:31327268 (RGD) and `GO:0007268` IC from PMID:11182241 (HGNC-UCL).

Consequences for this review:
- The donors **do** carry every term the human ISS rows transfer. So ISO would also fit
  those rows; they are left as ISS per the settled repo convention, with the donor
  named, and the reason says so.
- The human `GO:0030425 dendrite` row is **not** an ISS row — it is `GO_REF:0000044`
  off the UniProt keyword SL-0283 — but the keyword restates a `CC SUBCELLULAR LOCATION`
  line whose own evidence is `ECO:0000250|UniProtKB:Q9JI15`, and rat Q9JI15 carries
  GO:0030425 by IDA from PMID:11182241. The dendrite claim is the best-supported
  location on the entry.
- `GO:0043025 neuronal cell body` is carried by rat Q9JI15 by IDA (twice, HGNC-UCL and
  RGD) and by mouse Q6QWF9 by ISO, and is **absent from human GOA**. It is added here as
  a NEW ISS row. Checked in QuickGO: GO:0043025's is_a/part_of ancestors are GO:0005575,
  GO:0036477, GO:0044297, GO:0110165 — it is neither an ancestor nor a descendant of
  GO:0030425, GO:0045202 or GO:0014069, so the flat redundancy bar does not apply.

The other experimental rows on GO:0008427 are **not** a uniform CaMKII-inhibitor
cohort, and an earlier draft of these notes said they were. There are four experimental
rows in total on the exact term, out of 1158 annotations to it (exact term, not
descendant-inclusive; QuickGO, 2026-12-25). **Three** are CAMK2N orthologues and are
CaMKII inhibitors: rat Camk2n1 Q9JI15 IDA (PMID:11182241, HGNC-UCL), mouse Camk2n2
Q78WH7 IDA (PMID:23051746, MGI) and rat Camk2n2 Q9Z2N6 IMP (PMID:9724800, RGD). The
**fourth**, human **CIB1** Q99828 IMP (PMID:20473878, CACAO), is an inhibitor of
**polo-like kinase 3**: NCBI eutils gives that paper's title as "Calcium-dependent
inhibition of polo-like kinase 3 activity by CIB1 in breast cancer cells" (Int J Cancer,
2011). PLK3 is not a calcium/calmodulin-dependent protein kinase, so that row reads the
term's label the other way round — as *calcium-dependent inhibition of a kinase* rather
than *inhibition of a calcium-dependent kinase*.

Consequences, applied throughout the review:

- The whole-cohort premise is gone. The ontology request still stands — the genus
  GO:0010857 really is a retired class — but it now rests on three orthologues, not on
  "every experimental annotation is on a CaMKII inhibitor".
- The CIB1 row is recorded as a **hedged candidate `WRONG_TERM` against CACAO**
  (`SUSPECTED`, `requested_change: CHECK`) on the GO:0008427 row's `source_defects`.
  Hedged because only the title was read here (the full text is not cached, the abstract
  was not fetched) and because CIB1 is a calcium-binding protein with several reported
  kinase partners, so a second target is not excluded.
- Both the `NODE_RENAME` and the `NODE_TEXT_DEFINITION_CHANGE` justifications now say
  what the change would do to that row: the rename closes the second reading of the
  label and would leave the CIB1 row asserting a kinase class its paper does not report,
  so it should be re-pointed or re-evidenced in the same pass. The definition is already
  unambiguous on that point, so the definition change does not alter how the row reads.

## 6. The IBA seed ids, resolved

GOA gives bare ids; these were resolved through NCBI eutils (MGI and ZFIN) and the
gene records' own cross-references, never from memory:

- `MGI:MGI:1920297` → NCBI Gene 73047, **mouse Camk2n2** — the *paralogue*, not Camk2n1
  (mouse Camk2n1 is MGI:MGI:1913509, Gene 66259).
- `RGD:708430` → NCBI Gene 287005, **rat Camk2n1**.
- `RGD:708411` → NCBI Gene 59314, **rat Camk2n2** (its record carries `RGD:708411`).
- `ZFIN:ZDB-GENE-040718-389` → NCBI Gene 436915, **zebrafish camk2n2b**.
- `ZFIN:ZDB-GENE-050522-319` → NCBI Gene 553607, **zebrafish camk2n2a** (NCBI lists
  `camk2n1`/`camk2n1a` among its aliases, which is itself a sign of how easily the two
  paralogues are conflated).

So the `GO:0008427` node PTN001256416 is seeded by three genes — mouse Camk2n2, rat
Camk2n2 and rat Camk2n1 — that bracket the CAMK2N1/CAMK2N2 duplication, and the
`GO:0019901` row by four, adding the two zebrafish paralogues. A node above the
duplication is the right placement: both paralogues are CaMKII inhibitors, so the
function predates the duplication. `data.pantherdb.org` is blocked in this
environment, no `CAMK2N1-phylo.yaml` exists, `interpro/panther/PTHR31007/` is not in
the checkout and no file under `interpro/` or `projects/` mentions PTN001256416, so no
IBA row is overruled on tree grounds.

## 7. An ontology problem behind GO:0008427

`GO:0008427 calcium-dependent protein kinase inhibitor activity` is the only term in GO
for what this protein does, and this review accepts it. But its genus is broken:

- QuickGO definition, verbatim: "Binds to and stops, prevents or reduces the activity of
  a calcium-dependent protein kinase."
- `GO:0010857 calcium-dependent protein kinase activity` — the class that genus names —
  **is obsolete**. Its obsoletion comment (2024-07-09): "This term was obsoleted because
  it is an unnecessary grouping class. All calcium-dependent protein kinases are
  serine/threonine protein kinases." Its `consider` terms are `GO:0004683` and
  `GO:0004699`.
- `GO:0004683 calcium/calmodulin-dependent protein kinase activity` — what CaMKII
  actually enables — is **not** under the obsoleted class (its is_a/part_of ancestors
  are GO:0003674, GO:0003824, GO:0004672, GO:0004674, GO:0016301, GO:0016740,
  GO:0016772, GO:0016773, GO:0140096).
- `GO:0010858 calcium-dependent protein kinase regulator activity` and its single child
  `GO:0008427` were left behind by that obsoletion, and a QuickGO search for
  "calmodulin-dependent protein kinase inhibitor" returns no such term.

Recorded as a `proposed_ontology_changes` rename plus definition change on GO:0008427
and a `proposed_new_terms` entry for the specific child. The row itself stays ACCEPT:
the term is the right one to use today.

## 8. Assessment of the Affinage record

Honest where it overlaps what was read here, and its 13 PMIDs all resolve (PMID:41176218,
the one that looked implausibly high, is real: Life Sci, 2025 Dec 15). Three problems,
filed as structured defects on its reference entry:

1. `molecular_activity: ... GO:0140110 transcription regulator activity`. CAMK2N1 is a
   78-residue protein whose only annotated feature is a 28-residue kinase-inhibitory
   region; it has no DNA-binding or coregulator module. GO:0140110's definition is "A
   molecular function that controls the rate, timing and/or magnitude of gene
   transcription." The E2F1 promoter effect (PMID:33068700) is downstream of CaMKII
   inhibition, not an activity of this protein. Should be GO:0008427.
2. `localization: GO:0005634 nucleus, GO:0005829 cytosol`. These rest honestly on
   PMID:33068700, but that is one abstract on HCC lines; the record omits the dendrite
   and neuronal-cell-body localisations that are the only ones shown by
   immunocytochemistry, in the tissue (brain) where HPA calls the gene enriched. Also,
   PMID:33068700 says "cytoplasm", not cytosol.
3. It does not cite PMID:17942605, PMID:35830796 or PMID:20139983 — the mechanism, the
   affinity measurement and the structure — nor PMID:11182241 or PMID:17350603, which
   between them are the evidential basis of most GOA rows on this entry. Its narrative
   is almost entirely the cancer/cardiorenal expression literature.
4. Not a defect but worth noting: it does not mention that PMID:18305109 was retracted,
   and it does not cite it either, so nothing in the record depends on it.

Its `partners: CAMK2, CAMK2D` is loose — "CAMK2" is not a gene symbol — but UniProt's
SUBUNIT names CAMK2A and CAMK2B, PMID:33746041 names CaMKIIδ, so the substance is right.

## 9. Row-by-row verdicts

| # | term | code | ref | action |
|---|---|---|---|---|
| 1 | GO:0008427 calcium-dependent protein kinase inhibitor activity | IBA | GO_REF:0000033 | ACCEPT (core) |
| 2 | GO:0019901 protein kinase binding | IBA | GO_REF:0000033 | KEEP_AS_NON_CORE |
| 3 | GO:0004860 protein kinase inhibitor activity | IEA | GO_REF:0000120 | TOO_GENERAL |
| 4 | GO:0014069 postsynaptic density | IEA | GO_REF:0000120 | MARK_AS_OVER_ANNOTATED |
| 5 | GO:0030425 dendrite | IEA | GO_REF:0000044 | ACCEPT |
| 6 | GO:0045202 synapse | IEA | GO_REF:0000120 | MARK_AS_OVER_ANNOTATED |
| 7 | GO:0007616 long-term memory | IEA | GO_REF:0000107 | ACCEPT |
| 8 | GO:0050729 positive regulation of inflammatory response | IEA | GO_REF:0000107 | MODIFY → GO:0050728 |
| 9 | GO:0014069 postsynaptic density | ISS | GO_REF:0000024 | MARK_AS_OVER_ANNOTATED |
| 10 | GO:0045202 synapse | ISS | GO_REF:0000024 | MARK_AS_OVER_ANNOTATED |
| 11 | GO:0050729 positive regulation of inflammatory response | ISS | GO_REF:0000024 | MODIFY → GO:0050728 |
| 12 | GO:0007616 long-term memory | ISS | GO_REF:0000024 | ACCEPT |
| 13 | GO:0045202 synapse | ISS | GO_REF:0000024 | MARK_AS_OVER_ANNOTATED |

4 ACCEPT, 1 KEEP_AS_NON_CORE, 1 TOO_GENERAL, 5 MARK_AS_OVER_ANNOTATED, 2 MODIFY = 13.
Plus 1 NEW row (GO:0043025 neuronal cell body, ISS, donor UniProtKB:Q9JI15). The NEW row
stands, but `GO:0043025` is **not** listed in `core_functions.locations`: the schema
defines `locations` as where the gene product *functions*, and this row's own reason says
the location is proposed "not as a place it acts in any demonstrated way". The core entry
therefore names `GO:0030425 dendrite` alone.

Note on `GO:0004860` (row 3): `GO:0008427` is an is_a descendant of it — QuickGO gives
GO:0008427's is_a/part_of ancestors as GO:0003674, GO:0004857, GO:0004860, GO:0010858,
GO:0019207, GO:0019210, GO:0019887, GO:0030234, GO:0030291, GO:0098772, GO:0140678 — and
GO:0008427 is asserted on this gene by row 1, which this review accepts. That is the
TOO_GENERAL condition exactly. MODIFY is not available: the row is an
InterPro2GO/orthology IEA, whose own evidence (a family signature, IPR026779) reaches
only the generic term.

Note on `GO:0019901` (row 2): it is **not** redundant with GO:0008427. The two sit on
different branches. QuickGO gives GO:0019901's is_a/part_of ancestors as GO:0003674,
GO:0005488 binding, GO:0005515 protein binding, GO:0019899 enzyme binding and GO:0019900
kinase binding; GO:0008427's are the enzyme-regulator chain listed above. GO:0019901 is
not among GO:0008427's ancestors and GO:0008427 is not among GO:0019901's. So TOO_GENERAL does not apply. MODIFY to
`GO:0120283 protein serine/threonine kinase binding`, a real is_a child, is not
available either: the row's own evidence is a propagation from a PANTHER node, which
stops at the granularity the node carries, and GO has no
"calcium/calmodulin-dependent protein kinase binding" term. A NEW row for GO:0120283 is not proposed either, but
the ground given is the evidence, not the flat redundancy bar: CLAUDE.md scopes that bar
to NEW **process** terms (it is the last bullet under "before proposing a NEW process
term"), and for cellular-component terms the same document says to add a sub-compartment
beside the root rather than substitute it — see the CNTN6 `GO:0009897` ruling in the same
batch. What decides it here is that nothing on this gene resolves the claim below
GO:0019901: GO:0120283 would add only the serine/threonine qualifier, and no experiment
on this gene was run to establish it. It goes in suggested_questions.

The three `GO:0045202` ISS/IEA rows are not a curation error. Mouse Q6QWF9 carries
`GO:0045202 located_in` three times (IDA from PMID:17350603, IDA from PMID:28642476 and
an IEA from the SL-0258 keyword), so the human entry receives one transfer per donor
annotation; the two ISS rows' dates (20220523 and 20210824) are consistent with that.
No DUPLICATE_ASSERTION defect is filed, per the settled convention; the review collapses
them in one argument and gives each its own propagation_review.

## 10. Open questions / curation gaps (not annotated here)

- **Is the endogenous protein at synapses at all?** The only protein-level claim is a
  ~37 kDa band; the only immunocytochemistry says dendrites and somata without synaptic
  puncta; the transcript is synaptically localised. A clean answer needs an antibody
  validated against a Camk2n1-null brain, or a tagged knock-in.
- **Has full-length human CAMK2N1 protein ever been assayed against human CaMKII?** Not
  since PMID:18305109 was retracted. Every mechanistic measurement is on the rodent
  protein or on synthetic CN peptides.
- **Blood pressure and insulin sensitivity.** Rat Q9JI15 and mouse Q6QWF9 carry
  `GO:0003084` and `GO:0035774`; human carries neither. A clear ortholog curation gap,
  but the direction is muddled by PMID:31327268's own title, and the insulin/adiposity
  arm is explicitly CaMKII-independent, so no human row is proposed.
- **Which CaMKII subunits?** UniProt names CAMK2A and CAMK2B by similarity;
  PMID:33746041 names CaMKIIδ; the structural work used *C. elegans* and rat/α proteins.
  No subunit-specific term is proposed.
- **Does CAMK2N1 have a CaMKII-independent arm?** PMID:31327268 says the metabolic
  phenotype is "independent of CaMKII" and PMID:39798916 reports a neddylation/WNK4
  route. Nothing here is annotatable yet.
