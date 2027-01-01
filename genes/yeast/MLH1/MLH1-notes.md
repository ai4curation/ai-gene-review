# MLH1 (P38920, YMR167W) — curation notes

Budding-yeast MutL homolog 1; historically also called *PMS2* (UniProt
`GN Name=MLH1; Synonyms=PMS2`). Reviewed for
[issue 3963](https://github.com/ai4curation/ai-gene-review/issues/3963), the yeast
DNA-repair queue (mismatch-repair arm).

## What the protein is

769 aa, two-module architecture shared by the whole MutL/HexB family (PANTHER
PTHR10073, subfamily PTHR10073:SF12,
[source: file:interpro/panther/panther.obo "DNA MISMATCH REPAIR PROTEIN MLH1"]):

- an N-terminal GHKL ATPase module that also binds DNA — UniProt annotates
  `REGION 1..335 /note="DNA- and ATP-binding"`;
- a long disordered linker (`REGION 422..480 /note="Disordered"`,
  ECO:0000256|SAM:MobiDB-lite);
- a C-terminal dimerisation module, `REGION 501..756 /note="Interaction with PMS1"`,
  crystallised as the MutLα CTD (PDB 4E4W, 4FMN, 4FMO, 6RMN, 6SHX, 6SNS, 6SNV).

## The one fact that organises the whole review: Mlh1 is the shared, non-catalytic subunit

Yeast has four MutL homologs — Mlh1, Pms1, Mlh2, Mlh3 — and Mlh1 is in all of the
complexes they form [source: PMID:10570173 "Mlh1 is the common component of all three complexes, interacting with Pms1, Mlh2, and Mlh3, presumptively as heterodimers"]. The three are
MutLα (Mlh1–Pms1), MutLβ (Mlh1–Mlh2) and MutLγ (Mlh1–Mlh3), and they have separable
jobs in meiosis [source: PMID:10570173 "in a pms1 mutant, frequent postmeiotic segregation indicates a defect in the correction of heteroduplex DNA, whereas the frequency of crossing-over is normal. Conversely, crossing-over in the mlh3 mutant is reduced to approximately 70% of wild-type levels but correction of heteroduplex is normal"].

The strand-incision endonuclease of these complexes is **not** in Mlh1. It is the
metal-binding DQHA(X)2E(X)4E motif carried by the *partner* subunit (yeast Pms1,
human PMS2, Mlh3). The PTHR10073 family review states this explicitly
[source: file:interpro/panther/PTHR10073/PTHR10073-review.yaml "A latent, metal-dependent strand-incision endonuclease with a DQHA(X)2E(X)4E motif in the C-terminal domain is present in eukaryotic PMS2 (and yeast Pms1), eukaryotic MLH3, and in the MutL proteins of bacteria that do not use Dam methylation and MutH ... It is absent from MLH1"], and
`just phylo yeast MLH1` reads the same conclusion off the PANTHER 19.0 alignment: at the
four anchor positions of the motif Mlh1 has I573, a gap, D577 and G582
[file:yeast/MLH1/MLH1-phylo.yaml]. What Mlh1 *does* supply is part of the partner's
active site: the crystal structures of the S. cerevisiae MutLα CTD show [source: PMID:23435383 "that the strictly conserved C terminus of Mlh1 forms part of the Pms1 endonuclease site"].

So every catalytic claim on this gene has to be `contributes_to`, and GOA's IBA row for
`GO:0004520` DNA endonuclease activity already is.

## Measured activities of Mlh1 itself

**ATP binding and a weak intrinsic ATPase.** The Mlh1 N-terminal domain binds and
hydrolyses ATP on its own, and binds ATP more than ten-fold better than the Pms1 NTD
[source: PMID:11717305 "the amino-terminal domain of Mlh1 binds ATP with >10-fold higher affinity than does the amino-terminal domain of Pms1. This is consistent with a model wherein ATP may first bind to Mlh1"]. UniProt records KM = 69 µM for ATP. The ATPase is
slow, and the authors read binding, not turnover, as the functional event
[source: PMID:11717305 "The ATPase activities are weak, consistent with the hypothesis that ATP binding is primarily responsible for modulating interactions with other MMR components"]. In vivo the ATP-site mutants are severe mutators: `MUTAGEN 31 E->A`
[source: file:yeast/MLH1/MLH1-uniprot.txt "Reduces ATPase activity by 98%. Displays 3300-fold increase in spontaneous mutation accumulation"] and `MUTAGEN 35 N->A`
[source: file:yeast/MLH1/MLH1-uniprot.txt "Abolishes ATP binding, reducing ATPase activity by 95%. Displays 9800-fold increase in spontaneous mutation accumulation"]. Independently, mutating the conserved ATP motifs of
either subunit [source: PMID:10938116 "disrupted DNA mismatch repair in vivo"], and ATP binding drives a
conformational change that promotes the Mlh1–Pms1 N-terminal interaction
[PMID:10938116].

This is why this review accepts the `GO:0005524` ATP binding rows rather than demoting
them, where the bacterial MutL reviews in the same family (BACSU, PSEAE, PSEPK) made ATP
binding non-core in favour of hydrolysis: for Mlh1 specifically, the measurement says
binding is the functional step, and the Mlh1-versus-Pms1 affinity comparison has no
counterpart in a MutL homodimer. Binding and hydrolysis are nevertheless two steps of one
switch cycle, not two functions, so they are written as a single core function whose
single molecular-function term is `GO:0016887` ATP hydrolysis activity — the activity
measured directly on the isolated Mlh1 NTD — with the binding evidence cited on the same
core function. (Added 2026-12-29 after PR review flagged that the row's accepted-as-core
framing was not carried through into `core_functions`.)

**DNA binding, but not mismatch binding.** Mlh1 binds DNA directly and does so
independently of a mismatch. The NTDs of Mlh1 and Pms1 [source: PMID:12682353 "independently bind to double-stranded and single-stranded DNA, in the absence of dimerization and with different affinities. Full-length Mlh1p alone, which can homodimerize, also binds to DNA"], and charge-reversal substitutions in the Mlh1 DNA-binding surface give mutator
phenotypes (UniProt `MUTAGEN 273 R->E`)
[source: file:yeast/MLH1/MLH1-uniprot.txt "12000-fold increase in spontaneous mutation accumulation; when associated with E-274"]. The heterodimer
prefers longer duplexes and binds them cooperatively [source: PMID:12222686 "Mlh1-Pms1 also binds to DNA, but independently of a mismatch ... It also binds longer duplex DNA molecules, but with a higher affinity indicative of cooperative binding"], which UniProt
also records [source: file:yeast/MLH1/MLH1-uniprot.txt "The heterodimer binds double strand DNA independently of a mismatch with positive cooperativity and has more than one DNA binding site"].

Mismatch *recognition* is the MutS homologs' job. The InterPro2GO rows for
`GO:0030983` mismatched DNA binding and `GO:0140664` ATP-dependent DNA damage sensor
activity therefore misassign the recognition step to MutL, exactly as the sibling
bacterial MutL reviews concluded, and this review removes them and adds
`GO:0003690` double-stranded DNA binding on the evidence above instead.

**Binding the MutS homolog complex.** MutLα is recruited by, and physically joins,
mismatch-bound MutSα [source: PMID:8066446 "MLH1 and PMS1 act in concert to bind a MSH2-heteroduplex complex containing a G-T mismatch"]; the ternary complex was reconstituted from
purified proteins and needs ATP [source: PMID:9545323 "MSH2-MSH6 forms a ternary complex with MLH1-PMS1 on a mismatch containing DNA substrate. The formation of this ternary complex requires ATP"]; and the Msh2 surface that makes the contact was mapped
[source: PMID:20080788 "A structurally conserved region in Msh2, the eukaryotic homolog, was required for formation of a mispair-dependent Msh2-Msh6-Mlh1-Pms1 ternary complex"].
Human MLH1 carries `contributes_to GO:0032407` MutSalpha complex binding by IDA
(QuickGO, 2026-12-26), so this review proposes the same row for the yeast protein, where
it is as well evidenced.

**Partner recruitment through the MutLα CTD.** The same CTD structures define how Mlh1
recruits downstream factors through a shared motif
[source: PMID:23435383 "The structures of the ternary complexes between MutLα(CTD) and Exo1 or Ntg2 fragments reveal the binding mode of the MIP-box motif shared by several Mlh1 partners"]. Note that no MutL homolog
in any species carries `GO:0030674` protein-macromolecule adaptor activity (QuickGO,
2026-12-26; the query returns 7 annotations for the GRB2 control, so the empty result is
real), so this review does not propose an adaptor term — the recruitment is instead
recorded as part of the core-function description and of the MutSα-binding row.

## Processes

**Vegetative (replication-error) mismatch repair.** The founding genetics: repair of
defined mismatches in transformed heteroduplex plasmids
[source: PMID:2685551 "was severely impaired in the putative S. cerevisiae DNA mismatch repair mutants pms1 and pms2"] —
*pms2* is this gene. Confirmed many times since, including the 60-allele mutagenesis of
Argueso et al. [source: PMID:12529393 "Mlh1 is unique among Mlh proteins because it is required in mismatch repair and for wild-type levels of crossing over during meiosis"].

**Meiotic mismatch repair.** Tetrad analysis puts Mlh1 in the repair of both base–base
mismatches and four-base loops formed during meiotic recombination
[source: PMID:16702432 "Efficient repair of the base-base mismatch required Msh2p, Msh6p, Mlh1p, and Pms1p"].

**Meiotic crossing over.** mlh1Δ reduces crossovers, and the activity resides in MutLγ
[source: PMID:10570173 "suggest specifically that Mlh1 combines with Mlh3 to promote meiotic crossing-over"]
[source: PMID:23316435 "two heterodimeric complexes, Msh4-Msh5 and Mlh1-Mlh3, act in meiosis to promote interference-dependent crossing over"]. Argueso et al. found the
crossover role unusually robust to mutation
[source: PMID:12529393 "perhaps indicating a structural role for Mlh1p during crossing over"].

**Heteroduplex symmetry (the `GO:0000713` row).** Hoffmann et al. found fewer two-sided
events in mlh1Δ, but state the result is equally consistent with repair-mediated
restoration rather than with Mlh1 helping to *make* heteroduplex
[source: PMID:15654114 "Either Msh2p/Mlh1p-independent mispair removal leads to restoration of one of the markers flanking the DSB site or Msh2p/Mlh1p actively promote two-sided events"]. Heteroduplex
is made by the strand-exchange machinery; Mlh1 acts on it afterwards. Marked
over-annotated rather than removed — the curator read the full text and the authors'
second alternative would support the term.

## Localisation

Nucleus, as expected for the function and as the GFP survey and UniProt record
[source: file:yeast/MLH1/MLH1-uniprot.txt "SUBCELLULAR LOCATION: Nucleus {ECO:0000269|PubMed:14562095}"]. The same GFP survey [PMID:14562095] also produced a
cytoplasm call, and Mlh1 peptides appear in two yeast mitochondrial proteome surveys
[PMID:14576278, PMID:16823961]. Yeast mitochondrial mismatch repair runs through Msh1,
which has no known MutL partner, and nothing in the literature read here assigns Mlh1 a
mitochondrial job; the mitochondrion rows are kept as non-core per
`projects/ORGANELLES.md` rather than overruling the direct detections, with no
sub-compartment row invented. The cytoplasm row is `TOO_GENERAL` (corrected 2026-12-29
after PR review): rule 2 of `projects/CYTOPLASM.md` applies because those
`located_in GO:0005739` rows are retained as non-core, which is an asserting action, and
GO places the mitochondrion and its parts under cytoplasm. That judges the term, not the
GFP detection, which stands. The nucleus is not under cytoplasm and plays no part in the
call — the original reason said so and then wrongly concluded that nothing else did
either.

## A wrong reference in GOA

The ComplexPortal `GO:0000710` meiotic mismatch repair **IDA** row cites
"[Occurrence and intake of cobalt in Baltic Sea fishes in Poland]" (PMID:2617054; Rocz
Panstw Zakl Hig 1989, in Polish). It cannot support any yeast annotation; it also
predates the 1994 cloning of MLH1 [PMID:8264608]. Recorded as a
`WRONG_REFERENCE` source defect against COMPLEX_PORTAL with `requested_change: CHECK` —
the claim is right and is carried by the IMP rows, but I could not identify which paper
was intended, so no corrected value is asserted. The typographic neighbours were checked
against PubMed on 2026-12-29 and none is a mismatch-repair paper: digit insertions
(PMID:12617054, PMID:26170540–26170549), digit deletions (PMID:2617504, PMID:2617540,
PMID:261705, PMID:26170) and single transpositions (PMID:6217054, PMID:2167054,
PMID:2610754, PMID:2671054, PMID:2617045). Note that the *other* 1989 reference on
this gene, PMID:2685551, is legitimate: it studies *pms2*, which is MLH1 under its
original name.

## SGD's curated description

> [source: file:yeast/MLH1/MLH1-deep-research-sgd.md "Protein required for mismatch repair in mitosis and meiosis; also required for crossing over during meiosis; forms a complex with Pms1p and Msh2p-Msh3p during mismatch repair; required for silencing at the silent mating-type loci and telomeres; human homolog is associated with hereditary non-polyposis colon cancer"]

Everything here checks out against the primary literature above. The silencing claim is
the one I had to look up: it is supported by "Yeast mismatch repair components are
required for stable inheritance of gene silencing" (PMID:32469861; PLoS Genet 2020). No
silencing annotation is proposed from it — being *required for* stable inheritance of
silencing is necessity, and the paper does not show that Mlh1 performs a step of
silencing itself (see the `NEW`-term bar in `CLAUDE.md`). Raised as a suggested question
instead. The Msh2p-Msh3p pairing in the description is the MutSβ partner of MutLβ/MutLγ
for loop repair rather than the only MutS partner; MutSα (Msh2-Msh6) is the base–base
partner [PMID:16702432, PMID:9770499].
