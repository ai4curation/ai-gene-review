# PMS1 (yeast) curation notes

UniProt P14242 (PMS1_YEAST), 873 aa, YNL082W. Reviewed for issue #3963, the yeast
DNA-repair queue. The sister subunit MLH1 is reviewed in a separate branch (PR #9921);
this review was written against it for consistency, and against the already-merged
human PMS2 review (`genes/human/PMS2`) and the family review
`interpro/panther/PTHR10073/PTHR10073-review.yaml`.

Despite the name, yeast *PMS1* is the ortholog of human **PMS2**, not of human *PMS1*.
PANTHER places it in `PTHR10073:SF52` (MISMATCH REPAIR ENDONUCLEASE PMS2) and the
family review describes SF52 as "Eukaryotic PMS2 (yeast Pms1), the endonuclease subunit
of MutLalpha". Human *PMS1* (P54277) is a different subfamily (SF54) and pairs with MLH1
in MutLbeta. This matters for two rows below.

## What the protein does

Pms1 is the second subunit of **MutLalpha**, the Mlh1-Pms1 heterodimer
[source: PMID:8066446 "the yeast MLH1 and PMS1 proteins physically associate, possibly forming a heterodimer"]. Yeast has four MutL homologs and Mlh1 pairs with each of Pms1, Mlh2 and
Mlh3; only the Mlh1-Pms1 pair carries the bulk of mismatch correction
[source: PMID:10570173 "in a pms1 mutant, frequent postmeiotic segregation indicates a defect in the correction of heteroduplex DNA, whereas the frequency of crossing-over is normal"].
That sentence also fixes the division of labour: *pms1* loses heteroduplex correction but
not crossing over, so the meiotic crossover function of Mlh1 belongs to MutLgamma
(Mlh1-Mlh3) and not to Pms1. No crossover annotation is appropriate for this gene.

Three activities, in mechanistic order.

1. **GHKL ATPase switch (N-terminal domain, residues 1-357).** The isolated Pms1 NTD
   binds and hydrolyses ATP on its own
   [source: PMID:11717305 "amino-terminal domains of the yeast MutL homologs Mlh1 and Pms1 required for DNA mismatch repair both possess independent, intrinsic ATPase activities"], weakly and with ~10-fold lower ATP affinity than Mlh1
   [source: PMID:11717305 "the amino-terminal domain of Mlh1 binds ATP with >10-fold higher affinity than does the amino-terminal domain of Pms1"]; UniProt records KM = 1.5 mM
   for ATP for this subunit, against 69 uM for Mlh1. Mutating the ATP-binding or
   ATP-hydrolysis motifs of either subunit breaks repair in vivo
   [source: PMID:10938116 "we mutated conserved motifs for ATP hydrolysis and ATP binding in both Mlh1p and Pms1p and found that these changes disrupted DNA mismatch repair in vivo"],
   and the UniProt mutagenesis lines quantify it: E30A reduces ATPase by 62% and raises
   the spontaneous mutation rate 60-fold, N34A reduces ATPase by 84% and raises it
   11000-fold. The weak turnover is the expected signature of a GHKL conformational
   switch rather than a motor.

2. **Non-specific, cooperative DNA binding.** The heterodimer binds DNA, but
   **without mismatch specificity** - the single most load-bearing fact in this review
   [source: PMID:9368761 "By itself, the MLH1-PMS1 complex shows no affinity for mismatched DNA, but it greatly enhances the mismatch binding ability of MSH2-MSH3"];
   [source: PMID:12222686 "Mlh1-Pms1 also binds to DNA, but independently of a mismatch"]. It
   prefers long duplexes and binds them cooperatively
   [source: PMID:11575920 "High affinity binding required a duplex DNA length greater than 241 base-pairs"], with a slight preference for single-stranded over double-stranded DNA on
   short substrates [source: PMID:11575920 "Mlh1-Pms1 bound short substrates with low affinity and showed a slight preference for single-stranded DNA"]. The Pms1 NTD binds DNA
   independently of dimerisation [source: PMID:12682353 "We demonstrate that Mlh1 and Pms1 N-terminal domains (NTDs) independently bind to double-stranded and single-stranded DNA, in the absence of dimerization and with different affinities"], but charge-reversal
   of the equivalent surface residue matters much less in Pms1 than in Mlh1
   [source: PMID:12682353 "Replacement of a homologous Pms1 residue has a much smaller effect on mutation rate and does not reduce DNA binding"] - which is why the GOA DNA-binding rows
   carry `contributes_to` and should keep it.

3. **Strand-incision endonuclease (C-terminal domain).** This is what makes Pms1 the
   catalytic half of MutLalpha. The active site is the metal-binding DQHA(X)2E(X)4E motif,
   which sits in Pms1, is activated only in the presence of its cofactors, and is required
   for genome stability [source: PMID:17951253 "We show that yeast MutLalpha is a strand-directed endonuclease that incises DNA in a reaction that depends on a mismatch, yMutSalpha, yRFC, yPCNA, ATP, and a pre-existing strand break"]; [source: PMID:17951253 "Amino acid substitution within the PMS1 DQHA(X)2E(X)4E motif abolishes yMutLalpha endonuclease activity in vitro and confers strong genetic instability in vivo"]. Mlh1 supplies the
   other half of that site [source: PMID:23435383 "the strictly conserved C terminus of Mlh1 forms part of the Pms1 endonuclease site"], so the activity belongs to the heterodimer and the
   `contributes_to` qualifier on the endonuclease row is correct rather than a hedge.

   The motif is intact in this protein. `PMS1-phylo.yaml`, read off the PANTHER 19.0
   family alignment, gives D701, H703, E707 and E712 as RETAINED against the
   *P. aeruginosa* MutL anchor, and the sequence at 701-712 is literally `DQHASDEKYNFE`.
   PDB 4E4W, the yeast MutLalpha CTD structure from PMID:23435383, has a bound zinc ion
   (checked against the RCSB entry API, 2026-12-29), which is the independent support for
   the otherwise computational zinc-ion-binding row.

## Ternary complex with MutS homologs

Mismatch recognition is done by Msh2-Msh6 (MutSalpha) and Msh2-Msh3 (MutSbeta); MutLalpha
is recruited to the recognised lesion
[source: PMID:9545323 "MSH2-MSH6 forms a ternary complex with MLH1-PMS1 on a mismatch containing DNA substrate"], and the recruitment needs ATP [source: PMID:9545323 "The formation of this ternary complex requires ATP"]. The Msh2 surface involved was mapped later
[source: PMID:20080788 "A structurally conserved region in Msh2, the eukaryotic homolog, was required for formation of a mispair-dependent Msh2-Msh6-Mlh1-Pms1 ternary complex"].
This is the informative molecular function behind the five generic protein-binding rows,
and it is missing from GOA for this gene, so it is proposed as a NEW
`GO:0032407 MutSalpha complex binding` row with `contributes_to`.

Comparator check for that proposal (QuickGO by term id, 2026-12-29): `GO:0032407` has 562
annotations; human PMS2 (P54278) carries it as `contributes_to` by IDA (PMID:16403449) and
MLH1 orthologs carry it across many species with the same qualifier. The query returns
positives, so the absence on yeast Pms1 is a gap and not a convention. The MLH1 review in
PR #9921 proposes the same term for the other subunit.

## Residue numbering: the paper numbers are 31 higher than UniProt's

PMID:16227575 names its alleles `pms1-G882E` and `pms1-H888R`; UniProt records the same two
substitutions as MUTAGEN 851 G->E and 857 H->R. The offset is +31 for both, and the current
sequence does have G at 851 and H at 857 (checked directly). UniProt's SEQUENCE CAUTION
block flags erroneous initiation in eleven deposited sequences including the original
AAA34885, and the entry's sequence version 3 (2006) starts 31 residues later than the
numbering used in the older literature. So the older *PMS1* allele names are on the long
form; any residue claim taken from a pre-2006 paper needs the offset applied. No source
defect is filed: UniProt is right, the literature is self-consistent, and the entry already
records the initiation problem.

## Claims checked and not annotated

- **Silencing.** SGD's curated description says Pms1 is "required for silencing at the
  silent mating-type loci and telomeres". This is real and the gene is named first in the
  paper that shows it [source: PMID:32469861 "the screen identified the mismatch repair (MMR) components Pms1, Mlh1, and Msh2 as being required for silencing at this locus"]. No
  process annotation is proposed from it: being required for silencing is necessity, not
  participation, and the mechanism the authors propose - redistribution of Sir2 away from
  the silenced loci - is a consequence of losing repair elsewhere rather than a step Pms1
  performs on silent chromatin. Recorded as a knowledge gap and a suggested experiment.
- **Meiotic crossing over.** Excluded on the evidence above (PMID:10570173): *pms1* has
  normal crossover frequency. This is the one place where Pms1 and Mlh1 must be annotated
  differently.
- **Mitochondrion.** Unlike Mlh1, this gene has no mitochondrial rows in GOA and was not
  found in the yeast mitochondrial proteome surveys, so the question raised in the MLH1
  review does not arise here.

## Rows that needed a decision beyond ACCEPT

| Row | Action | Why |
|---|---|---|
| `GO:0000710` IDA PMID:2617054 | ACCEPT + WRONG_REFERENCE defect | PMID:2617054 is a Polish survey of cobalt in Baltic Sea fish. The claim is right and is carried by the SGD IMP row, so only the citation is reported. The identical defect sits on MLH1 from the same ComplexPortal record. |
| `GO:0005515` x5 | REMOVE | Policy: bare protein binding is uninformative. All five are the Mlh1 interaction, which the MutLalpha complex rows and the proposed MutSalpha-binding row carry properly. |
| `GO:0005737` cytoplasm HDA | KEEP_AS_NON_CORE | `projects/CYTOPLASM.md`: never core in a eukaryote. Not TOO_GENERAL, because this review asserts no location GO places under cytoplasm (nucleus is not). Not MODIFY, because a GFP survey that also scores nuclear signal does not resolve the rest to cytosol. |
| `GO:0030983` mismatched DNA binding IEA | MARK_AS_OVER_ANNOTATED | The `enables` claim says Pms1 recognises a mismatch; the biochemistry says the heterodimer binds DNA without mismatch preference. Not REMOVE: the gene keeps three `contributes_to` descendants of this term, so removing the ancestor would contradict them. The MLH1 review removes the same InterPro row, which is consistent - Mlh1 has no such descendants. |
| `GO:0000404`, `GO:0032135`, `GO:0032139` IDA | KEEP_AS_NON_CORE | Real, but they are MutSbeta's specificity. Pms1's contribution is to stabilise MutSbeta on the loop within the ternary complex, which is what `contributes_to` records; it is not the core function. |
| `GO:0032300` mismatch repair complex IEA | TOO_GENERAL | Entailed by the accepted `GO:0032389 MutLalpha complex` rows. Unlike Mlh1, Pms1 is in only one MutL complex, so nothing is lost. Matches the human PMS2 review. |
| `GO:0140664` ATP-dependent DNA damage sensor activity IEA | MARK_AS_OVER_ANNOTATED | The term's definition requires recognising the structure and initiating signalling. Comparator check (QuickGO by term id, 2026-12-29): the four experimental annotations are MSH2 and MSH6 (IDA, PMID:33510387), RAD51D and ERCC6 - the MutS sensors carry it and no MutL homolog does. Matches the human PMS2 review, which marks the same InterPro-derived row. |

## IBA rows

All three are accepted, so no tree-evidence quote is required, but the extract was read.

- `GO:0006298` (node PTN000008161, family root at LUCA): 14 of 14 seeds resolve, they
  bracket the node, and PMS1 is itself a seed - its own IMP is part of the evidence for the
  node, which is correct and not circular.
- `GO:0032389` (node PTN000008284, Eukaryota): PMS1 is again a seed and sits inside the
  clade the seeds span. The family review assesses this IBD as SOUND.
- `GO:0004520` (node PTN000008284): the one row where the tree gives pause. The only seed
  is human PMS1 (P54277), which is **not** a MutLalpha subunit, and PMS1 is not inside the
  seed's clade. The family review already calls this node NEEDS_PRUNING for exactly that
  reason and asks for an IRD on the deuterostome PMS1 branch - but it also states that
  "PMS2 carries the MutLalpha endonuclease motif", and yeast Pms1 is in that branch with
  the motif intact. The row is therefore kept on the yeast evidence (PMID:17951253)
  and on the retained motif, not on the strength of its seed. It is also `MODIFY`ed one
  level deeper, to `GO:1990238` double-stranded DNA endonuclease activity: that term's
  definition names the duplex as the *substrate* ("within a double-stranded DNA molecule")
  rather than requiring a double-strand break, so nicking a heteroduplex satisfies it, and
  the same chemistry is already modelled as `GO:1990238` in
  `modules/muth_independent_mismatch_repair.yaml` (substrate "intact duplex DNA near a
  mismatch", product "nicked duplex DNA") and tied to the endonuclease motif as REQUIRED /
  RESIDUE_DETERMINED in `interpro/panther/PTHR10073/PTHR10073-review.yaml`. The deeper term
  is supported by the same residues as the general one, so it is asserted rather than left
  as an open question.

## Curation gaps noted (not knowledge gaps)

- SGD has not annotated PMID:17951253, which is the direct demonstration that this gene
  product is the mismatch-repair endonuclease. The claim reaches GOA only as an IBA from
  a questionably seeded node. An IDA row for `GO:1990238` from that paper would be the
  single most useful addition to this gene's annotation set.
- ComplexPortal CPX-1666 carries the wrong reference on two subunits (see above).
