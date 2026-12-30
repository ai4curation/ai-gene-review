# PTHR22595 chitinases: catalytic residues, domain architecture and gene models

Scope: the four reviews re-reviewed in this batch (maize CHIB P29023; poplar WIN8
P16061, WIN6.2B P29031, WIN6.2C P29032), their poplar relative WIN6 P16579, the maize
paralog ChitA P29022 that carries the family's experimental residue assignments, and
the PTHR22595 members whose UniProt names call them inactive.

The analysis lives in this folder because WIN6.2B's gene model is the largest single
finding; it covers the other genes of the batch as well.

## Reproducing

```bash
uv run python analyze.py            # residues, domains, WIN6.2B gene model
uv run python tree_membership.py    # PANTHER tree placement (needs just fetch-panther-release)
```

`analyze.py` reads only `data/sequences.fasta` (UniProt, release 2026_03) and
`data/X59995.embl` (ENA, the poplar genomic clone carrying *gwin6.2b*, *chiX* and the 5'
end of *gwin6.2c*), both committed here. `tree_membership.py` reads the git-ignored
PANTHER 19.0 release database (`.cache/panther_release/PANTHER19.0.sqlite`,
source last modified Wed, 25 Mar 2026), so it prints a notice and exits where that is absent.
No result below is hardcoded.

## Anchor residues

Positions come from the one member of this family with experimental residue
assignments: maize ChitA (P29022), whose Glu62→Gln abolished activity without
disrupting substrate binding (PMID:24616181). That paper numbers the truncated
construct; UniProt places the proton donor at Glu144 of the precursor, an offset of 82
that `analyze.py` asserts residue by residue. The "second Glu" column is the second
conserved glutamate of the family-19 motif (the position barley mutagenesis identifies
as Glu89, 0.25% of wild-type activity, PMID:9148754); it is located here by the ChitA
motif HETGHFCYISEIN rather than taken from a feature table.

Every position below is in each protein's own numbering, read from its own sequence.

## Residues aligned to maize ChitA P29022

| Protein | proton donor (E144) | Ser103 (S185) | Tyr106 (Y188) | Glu165 (E247) | Arg177 (R259) | second Glu (E153) |
|---|---|---|---|---|---|---|
| CHIB P29023 | E145 | S186 | Y189 | E248 | R260 | E154 |
| WIN8 P16061 | E128 | R181 | Y184 | E265 | R277 | E150 |
| WIN6 P16579 | E154 | S206 | Y209 | E289 | R302 | E176 |
| WIN6.2B P29031 as filed | E150 | H169 | Y172 | E252 | R265 | absent |
| WIN6.2B re-spliced | E150 | S202 | Y205 | E285 | R298 | E172 |
| WIN6.2B locus A0A2K1Z7S7 | E150 | S202 | Y205 | E285 | R298 | E172 |
| WIN6.2C P29032 fragment | absent | absent | absent | absent | absent | absent |
| WIN6.2C locus B9HQY4 | E147 | S199 | Y202 | E282 | R295 | E169 |
| At2g43600 O24654 (UniProt: inactive) | G140 | T180 | E183 | E240 | K252 | E149 |
| Eutrema A0A078I503 (same 3-leaf clade) | G146 | R186 | E189 | absent | L259 | E154 |
| Brassica M4C7Y4 (same 3-leaf clade) | G146 | R186 | E189 | absent | L259 | E154 |
| At2g43620 O22841 (sister clade) | E150 | T189 | Y192 | E250 | R262 | E159 |
| At2g43610 O22842 (sister clade) | E148 | T187 | Y190 | E248 | R260 | E157 |

Readings:

- **CHIB, WIN6 and the full-length poplar locus models carry a residue of the anchor's own
  type at all six positions; WIN8 does at five of the six.** "Retained" here means the
  anchor's residue is present at the aligned position, not that the proteins are identical
  across the site: WIN8 has Arg at the position of ChitA's substrate-binding Ser103 (next
  bullet). Nothing in this set looks like a pseudoenzyme.
- **WIN8 carries Arg where ChitA has Ser103**, one of the two substrate-binding (not
  catalytic) residues; its catalytic positions are intact. Barley's 26 kDa endochitinase,
  an active enzyme, likewise differs here, so this is a divergence worth noting rather
  than evidence of activity loss.
- **WIN6.2B as filed (P29031) is missing the second conserved Glu and has His where
  ChitA has Ser103**, but this is an artefact of the entry's gene model, not of the gene
  (next section).
- **WIN6.2C (P29032) is a 121-residue fragment that stops before the catalytic domain**,
  so none of these positions exists in the entry at all. The full-length model of the
  same locus retains all six.
- **The clade of At2g43600 has lost the proton donor.** UniProt's CAUTION on
  At2g43600 ("Lacks the conserved Glu residue that is essential for catalytic activity")
  holds for all three leaves of its PANTHER clade: At2g43600, Eutrema A0A078I503 and
  Brassica M4C7Y4 all carry Gly at the proton-donor position, while the Arabidopsis
  paralogs At2g43610 and At2g43620 in the sister clade retain Glu.

## Hevein-like domain and C-terminal tail

| Protein | hevein-like cysteine core | C-terminal sequence after last Cys |
|---|---|---|
| CHIB P29023 | 38-57 | (ends in Cys) |
| WIN8 P16061 | 35-54 | DNQETFEDNGLLKMVGTM |
| WIN6 P16579 | 34-53 | YQQRPFGYGLSGLKDTM |
| WIN6.2B P29031 as filed | 33-52 | YQQRPFGYGLLGLKDTM |
| WIN6.2B re-spliced | 33-52 | YQQRPFGYGLLGLKDTM |
| WIN6.2B locus A0A2K1Z7S7 | 33-52 | YQQRPFGYGLLGLKDTM |
| WIN6.2C P29032 fragment | 34-53 | HAVGFYTYDAFISAAKEF |
| WIN6.2C locus B9HQY4 | 34-53 | YQQRPFGYGLLGLKDTM |
| At2g43600 O24654 (UniProt: inactive) | 30-50 | (ends in Cys) |
| Eutrema A0A078I503 (same 3-leaf clade) | not found | (ends in Cys) |
| Brassica M4C7Y4 (same 3-leaf clade) | not found | (ends in Cys) |
| At2g43620 O22841 (sister clade) | 36-55 | (ends in Cys) |
| At2g43610 O22842 (sister clade) | 36-55 | (ends in Cys) |
| tobacco chitinase A P08252 (vacuolar) | 35-54 | GNQRSFGNGLLVDTM |
| tobacco acidic endochitinase Q P17514 (secreted) | not found | YNQRNFGQG |
| ChitA P29022 | 30-49 | (ends in Cys) |
| barley 26 kDa P23951 | not found | YSQRPFA |
Readings:

- **Every protein in the batch has an intact hevein-type chitin-binding cysteine core.**
  The WIN6.2C fragment retains it in full; what it lacks is the catalytic domain.
- **The maize and Arabidopsis proteins end at the final cysteine of the catalytic
  domain; the poplar WIN proteins all carry a C-terminal extension past it.** Tobacco
  chitinase A, whose last seven residues are a necessary and sufficient vacuolar sorting
  determinant (PMID:1946457), ends ...GLLVDTM; WIN6 ends ...GLSGLKDTM, WIN6.2B
  ...GLLGLKDTM and WIN8 ...GLLKMVGTM, while tobacco's secreted acidic endochitinase Q
  ends ...YNQRNFGQG with no such extension. This is a resemblance in position and
  character, not a demonstrated sorting signal: no poplar WIN protein has been localised,
  and Davis et al. predict the Win proteins to be strongly acidic (PMID:1912489), which
  in tobacco goes with secretion. The two signals point different ways, and none of the
  four reviews asserts a cellular component for the poplar proteins on this basis.
- **Maize CHIB and ChitA have no C-terminal extension**, consistent with the secreted
  location UniProt records for both.

## WIN6.2B gene model (X59995)

Filed CDS join(507..963,1136..1187,1465..1867): 303 aa, identical to P29031.
Filed intron 1 (964..1135) begins GT and ends AG.
Filed intron 2 (1188..1464) begins TA and ends AG.
Exon 2 extended to 1286 (next bases GT): 336 aa; versus POPTR_009G142000 A0A2K1Z7S7: 335/336 aligned residues identical (336 and 336 aa).
Versus WIN6 P16579: 292/336 aligned residues identical (336 and 340 aa).
P29031 and the re-spliced protein agree up to residue 169; the re-spliced protein then has 33 more residues.
Residues 170 onward of the re-spliced protein: IREINCQDYCEPSSKYQCVAGKQYCGRGPIQLSWNYNYGLCGDDL

Readings:

- The CDS filed for *gwin6.2b* in X59995, which is the source of P29031, joins
  507..963, 1136..1187 and 1465..1867 and translates exactly to the 303-residue P29031.
- Its second intron, 1188..1464, **begins TA**. Introns begin GT (or AT for the rare U12
  class); TA is neither.
- Extending exon 2 to the next GT donor at 1286 gives a 336-residue protein that is
  **335/336 identical to A0A2K1Z7S7 (POPTR_009G142000)**, the full-length model at the
  corresponding locus of the *P. trichocarpa* reference genome, and restores the second
  conserved Glu and the Ser/Tyr substrate-binding pair.
- The 33 residues P29031 lacks fall immediately after residue 169; the re-spliced
  protein reads IREINCQDYCEPSSKYQCVAGKQYCGRGPIQLSWNYNYGLCGDDL there, a stretch that WIN6
  and the other chr-9 poplar chitinases also carry.

Taken together this says the entry's sequence is missing an internal segment of the real
gene product because of a splice site that cannot be used as filed. It is not proof: no
cDNA for this gene was examined, and a non-canonical intron cannot be excluded from
sequence alone. The gene review therefore records the issue as SUSPECTED, and no
residue-level claim in any review is read off P29031's sequence.

## WIN6.2C fragment

P29032 residues 1-121 versus POPTR_009G141800 model v4 (B9HQY4): 121/121 identical position for position over the first 121 residues of a 333 aa protein; aligned over the same region, 121/121 identical; exact prefix: yes.
P29032 residues 1-121 versus POPTR_009G141800 model (B9HQZ1): 121/121 identical position for position over the first 121 residues of a 334 aa protein; aligned over the same region, 121/121 identical; exact prefix: yes.
P29032 residues 1-121 versus WIN6 (P16579): 72/121 identical position for position over the first 121 residues of a 340 aa protein; aligned over the same region, 111/121 identical; exact prefix: no.
P29032 residues 1-121 versus re-spliced WIN6.2B (WIN6.2B re-spliced): 23/121 identical position for position over the first 121 residues of a 336 aa protein; aligned over the same region, 104/120 identical; exact prefix: no.

Reading: P29032 is an exact 121-residue prefix of the full-length model at
POPTR_009G141800, which is consistent with its being the 5' part of that locus — the
genomic clone ends mid-gene (`CDS 6943..>7305`), and UniProt already flags the entry
`Fragment`. Two models of that locus exist (B9HQY4 and B9HQZ1) and the chromosome-9
chitinase cluster holds several near-identical paralogs, so an exact short prefix does
not by itself fix the locus. The WIN6.2C review records B9HQY4 as an unresolved
candidate, not an equivalent.

## PANTHER tree placement


## PTN001097717 -- GO:0004568 IBD (Embryophyta)

550 leaves below the PAINT node; 511 below the seeds' common ancestor PTN008580049.
- P29023 CHIB (MAIZE): below the node, and below the seed clade.
- P16061 WIN8: below the node, and below the seed clade.
- P16579 WIN6: not below the node.
- P29031 WIN6.2B: below the node, and below the seed clade.
- P29032 WIN6.2C: not below the node.
- O24654 Inactive endochitinase At2g43600 (ARATH): below the node, and below the seed clade.
- Q8GUD7 Probable inactive chitinase-like protein LaCIC (HEVBR): not below the node.
- Q949H3 Inactive chitinase-like protein 1 (HEVBR): not below the node.
- W0IWL0 Inactive chitinase-like protein 2 (HEVBR): not below the node.
- Q9MA41 Chitinase-like protein 1 / CTL1 (ARATH): not below the node.
- Q9LSP9 Chitinase-like protein 2 / CTL2 (ARATH): not below the node.

## PTN000502826 -- GO:0050832 IBD (Magnoliophyta)

216 leaves below the PAINT node; 210 below the seeds' common ancestor PTN007703756.
- P29023 CHIB (MAIZE): not below the node.
- P16061 WIN8: below the node, and below the seed clade.
- P16579 WIN6: not below the node.
- P29031 WIN6.2B: below the node, and below the seed clade.
- P29032 WIN6.2C: not below the node.
- O24654 Inactive endochitinase At2g43600 (ARATH): not below the node.
- Q8GUD7 Probable inactive chitinase-like protein LaCIC (HEVBR): not below the node.
- Q949H3 Inactive chitinase-like protein 1 (HEVBR): not below the node.
- W0IWL0 Inactive chitinase-like protein 2 (HEVBR): not below the node.
- Q9MA41 Chitinase-like protein 1 / CTL1 (ARATH): not below the node.
- Q9LSP9 Chitinase-like protein 2 / CTL2 (ARATH): not below the node.

## Lineage of O24654 (Inactive endochitinase At2g43600)

| node | PTN | event | taxon/after | leaves below | UniProt accessions below |
|---|---|---|---|---|---|
| AN430 | PTN009050498 | SPECIATION | Brassicales-Malvales-Sapindales | 24 | A0A061EK18 A0A067DBS8 A0A067DW38 A0A067E3G6 A0A078GDB3 A0A078GE71 A0A078GYW7 A0A078I2G3 A0A078I3W0 A0A078I503 A0A078J0B7 A0A1P8AME8 A0A1U8IHA4 A0A1U8IHK7 A0A1U8KEE7 A0A397ZX86 M4C7Y4 M4C7Y6 M4CKN7 M4CKN8 M4F9D5 O22841 O22842 O24654 |
| AN431 | PTN008372288 | SPECIATION | Brassicales-Malvales | 21 | A0A061EK18 A0A078GDB3 A0A078GE71 A0A078GYW7 A0A078I2G3 A0A078I3W0 A0A078I503 A0A078J0B7 A0A1P8AME8 A0A1U8IHA4 A0A1U8IHK7 A0A1U8KEE7 A0A397ZX86 M4C7Y4 M4C7Y6 M4CKN7 M4CKN8 M4F9D5 O22841 O22842 O24654 |
| AN432 | PTN008372289 | DUPLICATION | - | 17 | A0A078GDB3 A0A078GE71 A0A078GYW7 A0A078I2G3 A0A078I3W0 A0A078I503 A0A078J0B7 A0A1P8AME8 A0A397ZX86 M4C7Y4 M4C7Y6 M4CKN7 M4CKN8 M4F9D5 O22841 O22842 O24654 |
| AN433 | PTN004559562 | SPECIATION | Brassicaceae | 3 | A0A078I503 M4C7Y4 O24654 |
| AN437 | PTN000502855 | LEAF | - | 1 | O24654 |
Readings:

- **WIN6 and WIN6.2C descend from neither PAINT node**, which matches their GOA files:
  neither has an IBA row, while CHIB, WIN8 and WIN6.2B do.
- **CHIB is below the GO:0004568 node but not below the GO:0050832 node**, again
  matching its GOA file, which carries the chitinase-activity IBA and no defence IBA.
- **WIN8 and WIN6.2B sit inside the clade the seeds of both nodes span**, so their IBA
  rows are inherited from within the seeded clade rather than reaching them from outside it.
- **The GO:0004568 node reaches At2g43600**, whose own UniProt entry says it lacks the
  catalytic Glu — the basis of the pruning request in the family review.
