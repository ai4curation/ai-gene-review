# ygjK (P42592) — Glucosidase YgjK

## Why this gene was picked up

Reviewed alongside the *ebg* locus as part of the Claude Conjectures triage
(`projects/CLAUDE_CONJECTURES.md`). Conjecture 32,
<https://conjectures.claude.com/genome-gazing/32>, casts YgjK as the first step
of a collagen-glycan catabolic route: a periplasmic glucosidase that strips
glucose from hydroxylysine-linked Glc-Gal, leaving galactosyl-hydroxylysine for
Ebg. **The conjecture page is AI-generated and not peer reviewed and supports
nothing in this review.** Everything below rests on primary papers, the UniProt
record, or the PANTHER tree extract.

## What is established

YgjK is a glycoside hydrolase family 63 (GH63) enzyme whose crystal structure was
solved at 1.78 Å [PMID:18586271]. It carries a **signal peptide (FT SIGNAL 1..22,
ECO:0000255)** with the mature chain 23–783, so it is exported — consistent with
the periplasmic placement the conjecture needs, though the signal peptide alone
does not distinguish periplasm from outer membrane or medium. Catalytic residues
are Asp524 (proton donor) and Glu750 (proton acceptor), with a structural Ca²⁺
site (Asn454/456/458/460/462 region).

Substrate specificity, from the structure paper's own assay:
[PMID:18586271, "YgjK showed the highest activity for the *-1,3-glucosidic
linkage of nigerose, but also hydrolyzed trehalose, kojibiose, and
maltooligosaccharides from maltose to maltoheptaose, although the activities were
low. These findings suggest that YgjK is a glucosidase with relaxed specificity
for sugars."] (The cached abstract renders alpha as `*`.)

UniProt's curated FUNCTION line says the same, tied to the same paper:
"Glucoside hydrolase that cleaves the alpha-1,3-glucosidic linkage in nigerose.
Has very low activity towards maltooligosaccharides, soluble starch,
nigerotriose, kojibiose and trehalose. {ECO:0000269|PubMed:18586271}."

The paper also frames the family question that matters here:
[PMID:18586271, "Eukaryotic GH63 proteins are processing *-glucosidase I enzymes
that hydrolyze an oligosaccharide precursor of eukaryotic N-linked glycoproteins.
In contrast, the functions of the bacterial and archaeal GH63 proteins are
unclear."]

## The trehalase annotations are an over-propagation

GOA carries `GO:0004555 alpha,alpha-trehalase activity` (IBA + IEA),
`GO:0005993 trehalose catabolic process` (IBA) and `GO:0005991 trehalose
metabolic process` (IEA). Three things make this wrong for YgjK:

1. **The measured trehalase activity is explicitly low.** Trehalose is named in
   the same breath as the substrates whose "activities were low"
   [PMID:18586271], and UniProt calls it "very low activity".
2. **E. coli has two dedicated trehalases, and they are the seeds of the node
   that propagates the term.** The WITH/FROM set for both trehalose rows includes
   UniProtKB:P13482 (TreA, periplasmic trehalase, EC 3.2.1.28) and
   UniProtKB:P62601 (TreF, cytoplasmic trehalase), alongside eukaryotic
   trehalases from human (O43280/TREH), *Arabidopsis*, *Drosophila*, *S.
   pombe*, *S. cerevisiae* and *Candida*. The organism's trehalose catabolism is
   accounted for without YgjK.
3. **The tree puts YgjK far from every seed.** `just phylo ECOLI ygjK`
   (PANTHER 19.0): PAINT node **PTN004635776 is the family root of PTHR23403, a
   horizontal-transfer node before Eukaryota/Gammaproteobacteria**, 150 leaves in
   92 species, 8 subfamilies. YgjK sits **5 steps below it across 2
   duplications**. Of the resolved seeds, **none is an ortholog**: 2 are
   paralogs (TreA, TreF) and 7–8 are xenologs. The nearest seed, TreA, is at
   **19% identity over 366 aligned columns spanning only 47% of YgjK**.

This is the promiscuous-activity question in `projects/ENZYME_SPECIFICITY.md`.
The activity is real in vitro but weak, its physiological relevance is unknown,
and a dedicated enzyme for the reaction exists in the same organism — so the
molecular-function rows are `MARK_AS_OVER_ANNOTATED` rather than kept. The
*process* claim is weaker still: nothing shows YgjK contributing to trehalose
catabolism in vivo, and TreA/TreF do that job, so the trehalose process rows are
removed.

**Evidence against this reading, which the review must answer:** the extract
reports `target_in_seed_clade: true` and `seeds_on_target_branch: 2` — the seeds
bracket the PAINT node and two of them share YgjK's own branch below it. By the
bracketing test the node placement is defensible, and this is not an argument
that PAINT put the node in the wrong place. The objection is narrower and
survives it: the node is the family root across a horizontal-transfer event, the
path to YgjK crosses two duplications with no ortholog among the seeds, and the
enzyme was then assayed and found to prefer a different linkage. PANTHER's
family name ("TREHALASE") and YgjK's subfamily name (`PTHR23403:SF1 TREHALASE`)
are dominated by the trehalase members and are not independent evidence —
CLAUDE.md warns about exactly this.

Note also that GH37 trehalases and GH63 proteins share clan GH-G, so the
structural kinship behind the family is real; it is the activity transfer that
does not follow. The structure paper places YgjK's fold with glucoamylase (GH15)
and chitobiose phosphorylase (GH94) rather than with trehalase.

`GO:0004555` is not an EC-class conflict: YgjK's UniProt EC is the unspecified
`3.2.1.-`, so the `ec_class_conflict` check has nothing to compare.

## The DNA-damage row

`GO:0006974 DNA damage response` is an IEP from [PMID:11967071], a mitomycin C
microarray study. The paper's own first result disqualifies the inference for any
single gene: [PMID:11967071, "Unexpectedly, a large number of genes (nearly 30%
of all genes) displayed significant changes in their expression level."] Sharing
a transcriptional response with a third of the genome is not participation in
the DNA damage response. Marked over-annotated rather than removed: the
expression change itself is a real observation, and the curator recorded it
faithfully.

## What YgjK actually does, and what is unknown

The defensible reading: an exported, Ca²⁺-binding GH63 alpha-glucosidase with
relaxed specificity, best characterised on the alpha-1,3 linkage of nigerose,
whose physiological substrate is unidentified. The IDA rows `GO:0015926
glucosidase activity` and `GO:0009313 oligosaccharide catabolic process` are
accepted and are the core.

The real gap is the natural substrate. The glycosynthase experiment is the best
lead: [PMID:23826932, "the largest amount of glycosynthase product accumulated
when galactose was employed as an acceptor molecule"]; the glycosynthase mutant
E727A built
2-O-alpha-D-glucopyranosyl-alpha-D-galactopyranose, and the authors concluded
that "sugars containing the Glc12Gal structure are the most likely candidates
for" its natural substrates. Collagen's hydroxylysine-linked Glc-Gal is such a
sugar. Whether YgjK acts on it is untested; that is a `knowledge_gaps` entry and
a `suggested_experiments` entry, not an annotation.

## The glucosidase-complex row, and what the structures say

`GO:1902687 glucosidase complex` (IPI, PMID:18586271) is assigned by
**ComplexPortal** and traces to **CPX-2947, "YgjK glucosidase complex"**, a
single-protein complex with stoichiometry 2 — a homodimer — citing the same
structure paper. The cached publication record is abstract-only and the abstract
says nothing about an oligomeric state, so I surveyed the structural record
instead: `ygjK-bioinformatics/pdb_assembly_survey.py` queries the RCSB data API
for every PDB entry the UniProt record cross-references and reports the deposited
chain count and each listed biological assembly, keeping author-defined and
PISA-derived assemblies apart (`results.yaml`, `RESULTS.md`).

Two things came out of it.

**The dimer rests on one author-defined assembly that nothing else repeats.**
Eight of the nineteen cross-references are X-ray structures of the mature
full-length protein (3D3I, 3W7S, 3W7T, 3W7U, 3W7W, 3W7X, 5CA3, 5GW7), and every
one deposits exactly two polymer chains. But the biological assembly is declared
**monomeric in seven of the eight**, and in six of those the depositors *and* the
interface software agree. The single exception is **3D3I** — the structure this
paper reports and the one CPX-2947 cites — whose author-defined assembly is
dimeric and for which PISA returns two separate monomers.

That is a strong lead, not a verdict. A weak or transient dimer can be real, PISA
is not infallible, and the full text may report a gel-filtration or
ultracentrifugation measurement that settles it in Complex Portal's favour. So
the row is `UNDECIDED` with a `FIND_SUPPORT` full-text request, and the finding
is recorded as a `source_defects` entry at `PROBABLE` confidence with
`requested_change: CHECK` — a query to Complex Portal, not a correction. This is
exactly the "it could be overturned by the unread part of the paper" case in
CLAUDE.md.

**Most of this entry's PDB cross-references are not about YgjK at all.** Eleven
of the nineteen are engineered **"megabody"** constructs in which the YgjK
N-domain (residues ~22–487) is fused to a nanobody as a rigid scaffold to enlarge
a small target for cryo-EM: human NTCP (7PQQ), Hedgehog acyltransferase (7Q1U,
7Q6Z), and crescentin filaments (8AFE, 8AFH, 8AFL, 8AFM, 8AHL, 8AIA, 8AIX), plus
the scaffold alone (6XUX). The decameric, dodecameric and 24-meric assemblies
RCSB reports for those are **crescentin's**, not YgjK's. Recorded here because the
UniProt entry lists all nineteen without distinguishing them, and an assembly
count read off that list would look like evidence that YgjK sits in large
complexes.

One procedural note on the empty WITH/FROM: I initially read the blank WITH/FROM
on this ComplexPortal row as a possible record defect, since an IPI normally
names its partner. Counting across the corpus settles it the other way — 9478 of
9547 ComplexPortal-assigned rows in this repository's GOA files have an empty
WITH/FROM. That is the resource's standing practice, not a slip, and no defect is
filed for it.
