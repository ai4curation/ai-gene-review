# PGGT1B (P53609) review notes

## Identity and gene product

- Human gene **PGGT1B** (HGNC:8895), UniProt **P53609** (PGTB1_HUMAN), 377 aa, chromosome 5.
- Product: **Geranylgeranyl transferase type-1 subunit beta** (GGTase-I-beta), EC 2.5.1.59
  [source: file:human/PGGT1B/PGGT1B-uniprot.txt "RecName: Full=Geranylgeranyl transferase type-1 subunit beta"].
- This is the **catalytic beta subunit** of protein geranylgeranyltransferase type I (GGTase-I).
  The functional enzyme is a **heterodimer of FNTA (alpha, shared with farnesyltransferase) and
  PGGT1B (beta)** [source: file:human/PGGT1B/PGGT1B-uniprot.txt "SUBUNIT: Heterodimer of FNTA and PGGT1B. PGGT1B mediates interaction"].

## Core molecular function

- GGTase-I transfers a **geranylgeranyl (C20 isoprenoid) group from geranylgeranyl diphosphate (GGPP)**
  to the cysteine of a C-terminal **CAAX motif** (X typically Leu/Phe), targeting substrates for membrane
  association [source: file:human/PGGT1B/PGGT1B-uniprot.txt "Catalyzes the transfer of a geranyl-geranyl moiety from"].
- The modified cysteine is at the fourth position from the C-terminus; consensus is Cys-aliphatic-aliphatic-X
  [source: file:human/PGGT1B/PGGT1B-uniprot.txt "aliphatic-aliphatic-X. Known substrates include RAC1, RAC2, RAP1A and"].
- Catalytic reaction: geranylgeranyl diphosphate + L-cysteinyl-[protein] = S-geranylgeranyl-L-cysteinyl-[protein]
  + diphosphate; EC 2.5.1.59; RHEA:21240
  [source: file:human/PGGT1B/PGGT1B-uniprot.txt "geranylgeranyl-L-cysteinyl-[protein] + diphosphate;"].
- **Zinc metalloenzyme**: binds one catalytic Zn2+ per subunit; the Zn2+ coordinating residues (Asp269, Cys271,
  His321) reside on the beta (PGGT1B) subunit
  [source: file:human/PGGT1B/PGGT1B-uniprot.txt "Binds 1 zinc ion per subunit. {ECO:0000250|UniProtKB:P53610};"].
  Mg2+ is a second cofactor. FT BINDING residues 269/271/321 coordinate Zn(2+) (catalytic); residues 219-221,
  263-266, 272-275 bind GGPP.
- Best original characterization: Zhang et al. 1994 (PMID:8106351) cloned rat and human GGTase-I beta,
  showed it is composed of a 48-kDa alpha subunit and 43-kDa beta subunit, and that the alpha subunit is
  shared with farnesyltransferase [source: PMID:8106351 "The enzyme is composed of a 48-kilodalton alpha subunit and a 43-kilodalton beta subunit."].
  Yeast counterpart is CDC43 [source: PMID:8106351 "gene CDC43 is the yeast counterpart of the mammalian GGTase-I beta subunit."].

## Substrates and biological role

- Known direct substrates include the Rho-family / Ras-superfamily small GTPases **RAC1, RAC2, RAP1A, RAP1B**
  (also Rho, Cdc42) — CAAX proteins with X = Leu/Phe
  [source: file:human/PGGT1B/PGGT1B-uniprot.txt "aliphatic-aliphatic-X. Known substrates include RAC1, RAC2, RAP1A and"].
- Biological process: **protein geranylgeranylation** (GO:0018344), a step in CAAX-box protein maturation
  that governs membrane targeting and signaling of small GTPases.
- Reactome documents GGTase-I (FNTA:PGGT1B) geranylgeranylating the guanylate-binding proteins **GBP2**
  (C588, CNIL box) and **GBP5** (C583, CVLL box) in host defense, enabling their membrane association
  [Reactome:R-HSA-9947999; Reactome:R-HSA-9954195].

## Structure / catalytic mechanism (PMID:16893176)

- Terry, Casey & Beese 2006 (crystallographic + kinetic) analyzed the isoprenoid specificity of GGTase-I
  vs farnesyltransferase (FTase), showing specificity is determined by two beta-subunit residues
  [source: PMID:16893176 "this specificity is dependent upon two enzyme residues in the beta subunits of"].
  This is the IDA source for GGTase-I activity / complex / geranylgeranylation on P53609. Note the abstract
  foregrounds FTase-to-GGTase conversion, but the full text characterizes GGTase-I beta (T49beta and F324beta)
  and the recombinant enzyme; the curator (UniProt) read the full text.

## Protein interactions (GO:0005515 IPI annotations)

- All five bare "protein binding" IPI annotations (PMID:24981860, 31209342, 32296183, 33961781, 40205054)
  in GOA are IntAct records whose WITH/FROM is **UniProtKB:P49354 = FNTA**, i.e. they all capture the
  PGGT1B–FNTA heterodimer interaction (the biologically meaningful partner). UniProt records this same
  interaction with NbExp=12 [source: file:human/PGGT1B/PGGT1B-uniprot.txt "P53609; P49354: FNTA; NbExp=12; IntAct=EBI-8456634, EBI-602336;"].
  Several of these papers are large-scale interactome/proteomics screens (Cell Rep 2014 chromatin AP-MS;
  Nat Struct Mol Biol 2019 GGTase3; Nature 2020 HuRI binary interactome; Cell 2021 BioPlex; Nature 2025
  multimodal cell maps) — the FNTA edge is the retained annotation. These are non-core "protein binding":
  the partner is informative (structural heterodimer), but GO:0005515 itself is uninformative.
- PMID:31209342 (Kuchay et al., GGTase3) is background on the prenylation code; it does NOT report a
  functional PGGT1B assay (it describes a distinct enzyme, GGTase3 = PTAR1:RabGGTB). The FNTA edge is
  IntAct-curated from it.

## Complex / location

- Complex: **CAAX-protein geranylgeranyltransferase complex** (GO:0005953) = the FNTA:PGGT1B GGTase-I
  heterodimer (ComplexPortal CPX-2157) [source: file:human/PGGT1B/PGGT1B-uniprot.txt "ComplexPortal; CPX-2157; Protein geranylgeranyl transferase type I complex."].
- Location: cytosol (GO:0005829), consistent with soluble GGTase-I acting on cytosolic substrate GTPases
  prior to their membrane targeting (Reactome TAS).

## Curation decisions summary

- Core MF: **GO:0004662 CAAX-protein geranylgeranyltransferase activity** (has-activity as the catalytic
  subunit of the heterodimer). GO:0004661 (parent) and GO:0008318 (protein prenyltransferase activity) and
  GO:0003824 (catalytic activity) are correct-but-general parents.
- Core cofactor MF: **GO:0008270 zinc ion binding** (catalytic Zn2+ on the beta subunit).
- Core BP: **GO:0018344 protein geranylgeranylation**.
- Core complex: **GO:0005953 CAAX-protein geranylgeranyltransferase complex** (in_complex).
## Curation update 2026-12-12 (compliance pass)

Reasons were added to every annotation row, findings were extracted for the four references
with quotable cached text, and four action changes were made:

- The five bare **GO:0005515** IPI rows are now **REMOVE**, not `MARK_AS_OVER_ANNOTATED`. The
  earlier note here ("MARK_AS_OVER_ANNOTATED per policy, never REMOVE an IPI") was wrong:
  `src/ai_gene_review/validation/protein_binding_policy.py` excludes
  `MARK_AS_OVER_ANNOTATED` for `GO:0005515` by name, because the defect is absence of
  functional information rather than a claim exceeding the evidence, and `just validate`
  warned on all five rows. MODIFY is unavailable — none of the five papers (a chromatin
  AP-MS screen, the GGTase3 paper, HuRI, BioPlex, a multimodal cell map) assays a PGGT1B
  molecular function — and the informative content of the edge, FNTA/PGGT1B heterodimer
  membership, is a CC claim already carried by the four `GO:0005953` rows. Removal does not
  dispute the interaction (UniProt NbExp=12).
- **GO:0003824** catalytic activity and **GO:0008318** protein prenyltransferase activity are
  now **TOO_GENERAL** rather than `MARK_AS_OVER_ANNOTATED`. Both claims are true and the
  InterPro signature behind them genuinely supports them, so nothing exceeds the evidence;
  they are simply entailed by `GO:0004662`, which this review accepts on TAS, ISS, IBA and IEA
  rows, with direct IDA support (PMID:16893176) on the parent `GO:0004661` — the GOA file has no
  IDA row for `GO:0004662` itself.
  Neither is `MODIFY`, because an InterPro2GO mapping from a family signature shared
  with FNTB and RABGGTB supplies no evidence of its own for the isoprenoid preference.
- The two Reactome **GO:0005829** cytosol TAS rows moved from `KEEP_AS_NON_CORE` to **ACCEPT**,
  so that they agree with each other and with `core_functions.locations`. GGTase-I has no TM
  segment, signal peptide or targeting sequence; it is a soluble heterodimer acting on CAAX
  GTPases before they acquire membrane affinity, so the cytosol is where the core activity is
  exercised. `projects/CYTOPLASM.md` governs `GO:0005737`, not the specific child `GO:0005829`.

PMID:31209342 was raised from LOW to MEDIUM relevance: it reports no PGGT1B assay, but it shows
that FBXL2, which carries a GGTase-I-consensus CaaX motif, is prenylated by GGTase3 instead
[source: PMID:31209342 "In cells, FBXL2 is specifically recognized by GGTase3 despite having a typical carboxy-terminal CaaX prenylation motif that is predicted to be recognized by GGTase1."].
That bounds how much of the motif-predicted substrate repertoire is actually PGGT1B's, and it is
now one of the suggested experiments.

Remaining known compliance gaps, all judged unfixable without inventing text: the five GO_REF
pipeline references and the four large-scale interactome papers carry no PGGT1B-specific
statement to quote (none of the three cached full texts mentions PGGT1B, FNTA or
geranylgeranyl at all), so their `findings` stay empty; and the five protein-binding REMOVE
rows plus the two Reactome cytosol rows have no literature quote to offer, since their sources
are an IntAct edge and a Reactome reaction rather than a paper making the claim.

- `contributes_to` qualifier on the IBA MF is appropriate — the activity is a property of the heterodimer,
  but PGGT1B carries the catalytic Zn2+ and the isoprenoid/peptide binding sites, so it is more than a
  purely structural contributor; still, the complex-level activity is shared with FNTA, so
  contributes_to_molecular_function is used in core_functions.
</content>
