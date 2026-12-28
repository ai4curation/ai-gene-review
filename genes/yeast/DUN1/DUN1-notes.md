# DUN1 (YDL101C, P39009) — curation notes

Reviewed for the yeast DNA-repair / chromatin project (issue 3963, checkpoint arm).
No provider deep-research file could be generated in this environment (no
Perplexity/OpenAI/Falcon credentials available), so the literature below was
assembled by hand from the cached publications; the only machine-fetched external
source is `DUN1-deep-research-sgd.md` (SGD's hand-written gene description).

## What the protein is

513 aa. An N-terminal forkhead-associated (FHA) domain (UniProt `FT DOMAIN 56..112`,
NMR structures 2JQJ/2JQL) followed by a CAMK-family protein kinase domain
(`FT DOMAIN 200..480`), catalytic Asp328 as proton acceptor and an ATP site at
206–214/229. UniProt places it in the "CHEK2 subfamily" of CAMK Ser/Thr kinases.
Both catalytic residues were tested: `K229R` and `D328A` each cause
"Loss of kinase activity" [UniProtKB:P39009 `FT MUTAGEN`, from PMID:8261511], so
this is an active kinase, not a pseudokinase.

PANTHER 19.0 places it in PTHR44167 subfamily SF30 (`DUN1-phylo.yaml`); the
UniProt record still cites the older PTHR24347.

## Founding genetics

DUN1 was isolated as one of five *DNA damage UNinducible* complementation groups
in a screen for failure to induce *RNR3* [PMID:8261511]. The abstract states
"dun1 mutants are also defective for RNR1 and RNR2 induction but are proficient
for induction of other genes" and that "DUN1 encodes a nuclear protein kinase
that is also a phosphoprotein", with "Phosphorylation of Dun1 increases in
response to DNA damage in a Dun1-dependent manner". So the two things established
in 1993 are (i) nuclear localisation, (ii) requirement for damage-induced
transcription of the ribonucleotide-reductase genes.

## Position in the cascade: Mec1 → Rad53 → Dun1

Sml1 was found as a suppressor of *mec1* and *rad53* inviability that lowers dNTP
pools: "We propose that Sml1 inhibits dNTP synthesis posttranslationally by
binding directly to Rnr1 and that Mec1 and Rad53 are required to relieve this
inhibition" [PMID:9774971]. Dun1 is the kinase that executes that relief:
"Finally, Dun1 can phosphorylate Sml1 in vitro", and the authors conclude
"Dun1 kinase function is the last step required in the Mec1/Rad53 cascade to
remove Sml1 during S phase and after DNA damage" [PMID:11904430]. UniProt records
the same, tied to that paper: "Transducer of the DNA damage signal. Phosphorylates
SML1 on serine residues." [UniProtKB:P39009 `CC FUNCTION`, ECO:0000269|PubMed:11904430].

The second RNR inhibitor, Dif1, is also a direct Dun1 substrate:
"Dif1 is regulated by proteolysis through direct phosphorylation by the Dun1
kinase on the Sml domain which constitutes a phosphodegron" [PMID:18851834], shown
with purified GST-Dun1 in a kinase assay. Dif1 controls nuclear import of the
Rnr2–Rnr4 small subunit, whose checkpoint-dependent redistribution to the cytoplasm
was described in [PMID:12732713] ("redistributed to the cytoplasm in a
checkpoint-dependent manner"); that paper also names Dun1 as one of the kinases
"involved in these processes".

Why this matters quantitatively: "DNA damage leads to a 6- to 8-fold increase in
dNTP levels", and "The increase in dNTP pools dramatically improves survival
following DNA damage, but at the same time leads to higher mutation rates"
[PMID:12581528].

The transcriptional arm runs through the Crt1 repressor: "In response to DNA damage
and replication blocks, Crt1 becomes hyperphosphorylated and no longer binds DNA,
resulting in transcriptional induction" [PMID:9741624]. A later paper states the
Dun1 link directly: "Whereas Dun1 is known to inhibit Crt1 repressor activity, we
found that Ccr4 regulates CRT1 mRNA poly(A) tail length" [PMID:17158920].

## Other substrates and outputs

- **Sod1.** "Dun1 phosphorylates bacterially produced GST-Sod1 in vitro, which is
  enhanced by ROS", and "these results show that Dun1 phosphorylates Sod1 at S60
  and S99, which regulates Sod1 nuclear localization and is important for genomic
  stability under normal and oxidative conditions" [PMID:24647101]. This is the
  paper behind SGD's IDA + IMP rows for `GO:0004674`.
- **Nej1 (NHEJ).** "In response to DNA damage, Nej1 is phosphorylated on S297/298
  by the Dun1 checkpoint kinase", and in the Tpk1 study "Tpk1, Nej1 and Dun1
  co-function in the same pathway" [PMID:34244791]. This is the basis of the
  `GO:0006303` IMP/IGI rows.
- **Rad55 (HR / fork recovery).** SGD's description says Dun1 "phosphorylates
  repair protein Rad55p". The primary paper shows the requirement for the sites
  but its cached record is abstract-only: "the phosphorylation on serines 2, 8, and
  14 (S2,8,14) of the Rad55 protein is specifically required for survival as well
  as for normal growth under genome-wide genotoxic stress" [PMID:16966380]. The
  kinase attribution to Dun1 is therefore taken from the SGD description here and
  flagged as uncited in `reference_review`.
- **Pan2–Pan3 / RAD5 mRNA.** "the Dun1 forkhead-associated domain interacts with
  the Pan3 subunit of the poly(A)-nuclease complex and that dun1pan2 and dun1pan3
  double mutants are dramatically hypersensitive to replicational stress"
  [PMID:11953437]. UniProt's `CC SUBUNIT` records the FHA–Pan3 interaction. This is
  a post-transcriptional output and is not currently in GOA.
- **Replication-stress tolerance.** "We found that Ccr4 cooperated with the Dun1
  branch of the replication checkpoint, such that ccr4Delta dun1Delta strains
  exhibited irreversible hypersensitivity to HU and persistent activation of Rad53"
  [PMID:17158920] — the IGI behind `GO:0031297`.

## Localisation

Direct evidence is nuclear only: nuclear protein kinase [PMID:8261511], the GFP
collection's HDA call [PMID:14562095], and UniProt `CC SUBCELLULAR LOCATION: Nucleus.`
There is **no** direct evidence for a cytoplasmic Dun1 pool. The `GO:0005737`
row is an IBA from a pan-eukaryotic duplication node (see below), so it is kept as
non-core rather than removed: two of its best-characterised substrates (Sml1, which
binds the cytoplasmic Rnr1, and Sod1, which is cytosolic before Dun1-dependent
import) are cytoplasmic, so a cytoplasmic pool is biologically plausible even though
nobody has shown it. Per `projects/CYTOPLASM.md`, cytoplasm is never a core location
in a eukaryote.

## Reading the IBA rows (`DUN1-phylo.yaml`)

- `GO:0000077` sits at **PTN008688084**, a speciation node at
  Pezizomycotina-Saccharomycotina, 3 steps above DUN1 with no duplications, and
  **DUN1 is itself a seed** — its own IMP is part of the descendant evidence. This
  is the expected, non-circular pattern described in `CLAUDE.md`.
- `GO:0004674` sits at **PTN005196447** (pan-eukaryotic duplication node, 480
  leaves / 13 subfamilies). DUN1 is again a seed, and 3 other seeds share its own
  branch below the node. Fine for a kinase activity, which is what the whole clade
  shares.
- `GO:0005634` and `GO:0005737` also hang off PTN005196447, with 9 and 6 seeds
  respectively, **none** of them DUN1 and none a one-to-one ortholog (all paralogs
  or orthologs across later duplications). The node spans CHK2, phosphorylase-kinase,
  CDC7 and RCK1 subfamilies, so its compartment claims are the weakest part of the
  propagation. Nucleus is independently established on the gene itself; cytoplasm is
  not.
- No PAINT losses lie on the path to DUN1 for any of the four rows.

## Curation decisions worth flagging

- Three rows carry `GO:0004672` (protein kinase activity). The InterPro row's
  signature is `IPR008271` = *Serine/threonine-protein kinase, active site*, and the
  IDA row's paper shows serine phosphorylation of Sml1, so both are `MODIFY` to
  `GO:0004674`, which GOA already carries. The HDA row (proteome chip,
  [PMID:16319894]) phosphorylated protein substrates without resolving the acceptor
  residue, so its own evidence stops at the general term: `TOO_GENERAL`.
- Nine bare `GO:0005515` rows → `REMOVE` under the protein-binding policy. Eight are
  the Ho et al. mass-spectrometry complex survey [PMID:11805837]; one is the
  Bmh1/Bmh2–Rad53 study [PMID:17299042]. Removal says the rows are uninformative,
  not that the interactions are false.
- One `NEW` row is proposed: `GO:0042772` (DNA damage response, signal transduction
  resulting in transcription). GOA has nothing covering the gene's defining
  phenotype — failure of damage-induced *RNR1/2/3* transcription — and Dun1 performs
  the transducing step (inactivating Crt1), so it is a participant and not merely
  necessary. Comparator check: the term has 91 annotations overall but none in
  *S. cerevisiae*, so this is a first use in the species rather than filling a
  gap other same-role genes already occupy; the positive control for the query is
  that the term returns non-zero hits (91) when queried by id.
- A dNTP-pool term was deliberately **not** proposed. RAD53 carries
  `GO:0009202` (deoxyribonucleoside triphosphate biosynthetic process,
  `involved_in`, IMP PMID:17188244), so there is a same-role precedent, but Dun1
  does none of the work of dNTP synthesis — it phosphorylates the inhibitors of the
  enzyme that does. GO has no "regulation of deoxyribonucleotide biosynthetic
  process"; the closest existing term is `GO:0030810` (positive regulation of
  nucleotide biosynthetic process), which has a single *S. cerevisiae* annotation
  (PPR1) and is pitched above the deoxyribonucleotide level. Recorded as a question
  rather than asserted.
