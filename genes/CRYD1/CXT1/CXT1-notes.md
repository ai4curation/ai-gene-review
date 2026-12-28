# CXT1 manual notes

## Scope and scaffold

- Target: *Cryptococcus deneoformans* JEC21 `CXT1` / `CNL04750`, UniProtKB:Q5K8R6.
- `just fetch-gene CRYD1 CXT1` created six GOA rows: direct and mutant `GO:0035252` UDP-xylosyltransferase activity, `GO:0045227` capsule polysaccharide biosynthetic process, `GO:0006688` glycosphingolipid biosynthetic process, and UniProtKB-SubCell `GO:0016020` membrane.
- CRYD1 CXT1 has no PAINT IBA row, so this review rests on direct C. deneoformans biochemical, capsule and lipid evidence plus the reviewed UniProt topology record.

## Literature read

PMID:17430900 is the primary CXT1/Cxt1p activity study. The cached abstract reports purification of a beta-1,2-xylosyltransferase, identification and cloning of the corresponding gene, gain of xylosyltransferase activity after heterologous expression in *S. cerevisiae*, and loss of activity after a DXD-motif mutation.

PMID:18347023 studies the `cxt1` deletion effect on cryptococcal capsule polysaccharides. The abstract reports that the mutant GXM and GalXM polymers were both missing beta-1,2-xylose residues and that mutant GalXM was almost completely devoid of beta-1,2-linked xylose.

PMID:18676952 studies CXT1 in glycosphingolipid biosynthesis. The abstract reports that structural profiling of wild-type and mutant glycosphingolipids showed that Cxt1p is the sole transferase that adds xylose to cryptococcal glycosphingolipids.

## Curation decisions

- ACCEPT all three `GO:0035252` UDP-xylosyltransferase rows. Klutts et al. directly identified Cxt1p as the enzyme that confers xylosyltransferase activity, and the two mutant papers confirm the same activity in vivo by loss of xylose from the capsule and glycosphingolipid acceptors.
- ACCEPT `GO:0045227` capsule polysaccharide biosynthetic process because deleting `cxt1` changed the beta-1,2 xylose content of the two main capsule polysaccharides, GXM and GalXM.
- ACCEPT `GO:0006688` glycosphingolipid biosynthetic process because deleting `cxt1` removed xylose addition to cryptococcal glycosphingolipids.
- ACCEPT the SubCell `GO:0016020` membrane row because UniProt predicts a single N-terminal signal-anchor transmembrane helix, but the available evidence does not resolve the specific membrane compartment.
