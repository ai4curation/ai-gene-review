# nudt16 (X29) — *Xenopus laevis* — review notes

## Identifiers and homeolog status

- UniProt Q6TEC1, `NUD16_XENLA`, 212 aa, Swiss-Prot, protein existence level 1.
- Xenbase gene XB-GENE-6252278, symbol **nudt16.L** (from the entry's
  `DR Xenbase` line), so this review covers the **L** homeolog. UniProt's name
  for the entry is plain `nudt16`, with no `-a`/`-b` suffix.
- **No .S homeolog is in UniProt.** A search of UniProtKB for gene `nudt16` in
  taxon 8355 returns only Q6TEC1 and the unreviewed 171-aa A0A8J0TEK2, and both
  carry the same Xenbase id XB-GENE-6252278 (nudt16.L). Following
  `projects/XENBASE.md`, the other copy is recorded as not found rather than
  assumed lost; sox2.S and sox3.L are in the same position there. *X. tropicalis*
  has one gene, XB-GENE-972483 (F7C388, A0A8J0SU97), neither entry reviewed.
- Legacy name **X29**, used throughout the primary literature, including the
  crystal structures. The mammalian ortholog is NUDT16 / H29K.
- The family's tetrapod paralog is **Syndesmos / TIRR / NUDT16L1** (human
  Q9BRJ7), which arose by duplication near the amniote divergence and is
  decapping-inactive [source: PMID:18820299 "Syndesmos is inactive for RNA decapping but retains RNA-binding activity"].
  Q9BRJ7 is one of the PAINT seeds for this gene's nucleus and snoRNA-binding
  IBA rows.

## What is established in *Xenopus* itself

The frog protein is one of the better-characterised members of this family, and
almost all of the direct evidence is frog evidence.

- Found by U8-specific RNA binding. A 29 kDa protein from ovary extracts bound
  U8 and nothing else among the snoRNAs tested
  [source: PMID:10585477 "This protein interacted specifically and with high affinity with U8 snoRNA; it did not bind other snoRNAs and is probably not a common component of all snoRNPs"].
  This specificity matters for the review: it is why `GO:0030515 snoRNA binding`
  was **not** refined to `GO:0034512 box C/D sno(s)RNA binding`, even though U8
  is a box C/D snoRNA. The protein binds one box C/D snoRNA and not the class.
- Decapping activity, measured on the frog protein
  [source: PMID:15053875 "Recombinant X29 protein has diphosphatase activity that removes m(7)G and m(227)G caps from U8 and other RNAs in vitro"].
- The chemistry is diphosphate-bridge cleavage releasing m7GDP, i.e. the
  `GO:0140933` reaction
  [source: PMID:18820299 "The Xenopus (X29/X-Nudt16) protein, present as a positive control, released m7GDP from the cap-labeled RNA"].
- Metal identity selects the substrate range, which is the functionally
  interesting part of this enzyme
  [source: PMID:17567574 "In Mg(+2) the proteins hydrolyze the 5' cap from only one RNA substrate: U8 small nucleolar RNA"].
  With Mn2+ or Co2+ the specificity is lost and all RNAs become substrates.
- Nucleolar, by immunofluorescence in frog cells
  [source: PMID:15053875 "X29 is primarily nucleolar in Xenopus tissue culture cells"],
  with a minor nucleoplasmic pool in foci, per the UniProt record.
- Homodimer, in solution and in the crystal; the dimer builds the RNA channel
  [source: PMID:16472752 "The X29 dimer has no known RNA binding motif, but its striking surface dipolarity and unique structural features create a plausible RNA binding channel on the positive face of the protein"].
- Catalytic residues were mapped by mutagenesis: R88, E89, E92, E93 in the
  Nudix box, and E150.

## The rRNA-processing claim is a proposal, not a result

`GO:2000233 negative regulation of rRNA processing` is an IDA from
PMID:15053875. What the paper reports is in vitro decapping of U8; the cellular
consequence is offered as a hypothesis
[source: PMID:15053875 "We propose that X29 is a member of a conserved family of nuclear decapping proteins that function in regulating the level of U8 snoRNA and other nuclear RNAs with methylated caps"].
The structure paper hedges the same way ("X29 could profoundly influence this
fundamental cellular pathway"). Six years later the gap was still open
[source: PMID:21070968 "Although X29 has been implicated in nucleolar decapping, a direct role for this protein in cellular U8 snoRNA stability has yet to be addressed"].
No later paper found in this review closes it. Hence
`MARK_AS_OVER_ANNOTATED` plus a knowledge gap and an experiment, rather than
`REMOVE`: the mechanism is plausible and partly demonstrated in vitro, and the
in vivo step is simply untested.

## Three upstream defects found

### 1. `GO:0008235` metalloexopeptidase activity (the clearest)

This row reaches the frog by ISS from human Q96DE0, whose own row is IDA from
PMID:21337011, a paper on decapping. The protein is a 195–212 residue Nudix
hydrolase with no peptidase domain in any of the three records.

Checked rather than assumed: a Europe PMC full-text search of PMID:21337011 for
`peptidase`, `exopeptidase`, `metalloexopeptidase` and `peptide` returns 0 hits,
while `sonication` and `imidazole` each return 1 and `chloroplast` returns 0 —
so the query can return positives on this article and the absence is real, not a
malformed query. The error has propagated from the human entry to mouse
(ISO and ISS) and to this frog entry (ISS): four rows, three species, one
mistake. Filed as a `WRONG_GENE_PRODUCT`-free `WRONG_TERM` defect against
UniProt with `DELETE_ROW`.

### 2. `GO:0110152` is the wrong half of the NAD-cap reaction pair

GO has two NAD-decapping activities that differ only in where the bond breaks:

- `GO:0110152` RNA NAD+-cap (**NAD+-forming**) hydrolase activity, RHEA:60880 —
  the whole NAD moiety comes off, as DXO does it.
- `GO:0110153` RNA NAD-cap (**NMN-forming**) hydrolase activity, RHEA:60876 —
  the diphosphate linkage is cut, leaving phospho-adenosine on the RNA.

Nudix enzymes do the second
[source: PMID:32432673 "Nudix proteins cleave within the diphosphate of the NAD while DXO cleaves the phosphodiester linkage after the first adenosine"],
and the paper states it for every activity it reports
[source: PMID:32432673 "All decapping activities identified hydrolyze the metabolite cap substrate within the diphosphate linkage"].

Human Q96DE0 is annotated accordingly: `GO:0110153` with EXP from
PMID:32432673, and its UniProt catalytic-activity block carries RHEA:60876. It
carries **no** `GO:0110152` row at all (checked in QuickGO). Yet this frog entry
has `GO:0110152` twice — once as ISS with Q96DE0 as the named donor, and once as
a Rhea IEA from RHEA:60880, which the frog record holds `By similarity` to
Q96DE0. So the frog was given a term its stated donor does not have, and the
wrong member of the pair. Mouse Q6P3D0 has both `GO:0110152` (ISS) and
`GO:0110153` (ISO) from the same donor, contradicting itself. `MODIFY` to
`GO:0110153` on both rows, with the defect filed against UniProt.

### 3. `GO:1990174` names DXO chemistry, not Nudix chemistry

Definition: release of "the entire cap structure (GpppN)". Its only two Reactome
xrefs, checked in the Reactome content service, are `R-HSA-9935300` and
`R-HSA-9935319`, both DXO reactions, both catalysed by "phosphodiesterase
decapping endonuclease activity of DXO:Mg2+". NUDT16 is not a phosphodiesterase
and does not release an intact cap: on unmethylated GpppG it yields GDP-type
products by cutting the bridge
[source: PMID:29483298 "approximately 75% of m7GpppG and m7Gpppm2-OG were converted to m7GDP and GMP"].
The human IDA behind this IBA (PMID:29483298) does show activity on
*unmethylated* capped RNA, which is the part of the definition that fits, but the
bond it cuts is the wrong one. `MODIFY` to `GO:0140933`, which this gene already
holds by IDA, as a lateral chemistry correction.

## Propagated rows that do not hold in frog

- **Cytoplasm** (`GO:0005737`, IEA from the UniProt subcellular-location
  mapping and ISS from Q96DE0). The cytoplasmic localisation is a genuine
  mammalian finding, and the paper that established it says in the same breath
  that the frog protein is different
  [source: PMID:21070968 "indicating that Nudt16, unlike its Xenopus counterpart, is predominantly a cytoplasmic protein"].
  The frog evidence is nucleolar. `REMOVE` both rows: this is not the usual
  cytoplasm-is-too-general case of `projects/CYTOPLASM.md`, since the review
  asserts no location under cytoplasm at all.
- **mRNA catabolic process** (`GO:0006402`, IBA + TreeGrafter IEA + 2 ISS). The
  frog enzyme does hydrolyse m7G caps on mRNA in vitro, so the activity is not
  in question; the in vivo process is a mammalian result, tied to the
  cytoplasmic pool the frog protein does not have. The tree agrees: for this row
  alone among the five IBAs, the seeds are both mammals and the gene sits
  outside the clade they span (`nudt16 is outside that clade`, seed MRCA at
  Euarchontoglires, 11 steps below the PAINT node). `MARK_AS_OVER_ANNOTATED`,
  not `REMOVE` — the IBD node itself is sound for the family, and the protein
  can do the chemistry.
- **Positive regulation of cell cycle process** (`GO:0090068`, ISS from
  Q96DE0). The human row is IMP from a knockdown that *arrested* HeLa cells in
  S phase. Necessity for proliferation, in one human cell line, transferred to
  frog with no frog experiment. `MARK_AS_OVER_ANNOTATED`, matching how
  `projects/XENBASE.md` has handled mammalian ISS transfers on other frog genes.

## Inosine nucleotide activities: kept, but non-core

`GO:1990003`, `GO:0097383`, `GO:0035870` and `GO:0035863` all arrive by
ISS/IEA. The mammalian evidence is strong
[source: PMID:20385596 "Among 29 nucleotides examined, the highest k(cat)/K(m) values were for inosine diphosphate (IDP) and deoxyinosine diphosphate (dIDP)"]
and the dITP/ITP arm is biologically real rather than a tube artefact
[source: PMID:20081199 "We thus conclude that NUDT16 and ITPA play a dual protective role for eliminating dIDP/IDP and dITP/ITP from nucleotide pools in mammals"],
which is why the weaker (d)ITP rows are `KEEP_AS_NON_CORE` rather than removed
under the promiscuous-activity tiers of `projects/ENZYME_SPECIFICITY.md`
(kcat/Km for dITP is ~80-fold below dIDP, and ITPA is the dedicated enzyme).

No frog experiment has tested a nucleotide substrate. The sequence argument was
checked directly (`nudt16-bioinformatics/RESULTS.md`) and came out weaker than
expected: the inosine-recognition residues of the human NUDT16–IMP structure are
retained in the frog protein (7/8), but they are equally retained in
decapping-inactive TIRR (7/8), so that panel does not discriminate. The
mutagenesis-validated catalytic residues do discriminate — frog, human and mouse
keep all five, TIRR keeps two — which supports an intact active site but says
nothing about inosine selectivity. Non-core, with an experiment proposed.

## Not pursued

- UniProt gives the frog entry FAD-cap and dpCoA-cap reactions `By similarity`.
  GO has no deFADding or deCoAping activity term that fits, and there is no frog
  evidence, so no row and no term proposal; raised as a question instead.
- No `NEW` rows. Everything the frog evidence supports is already annotated, at
  about the right granularity.
