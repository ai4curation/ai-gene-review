# TURAN / TUN (Q8L7M0) — curation notes

## What the protein is

The only glycosyltransferase family 33 protein in Arabidopsis
[source: PMID:25919390 "TUN encodes a putative UDP-glycosyltransferase superfamily protein belonging to GT family 33, whereof TUN is the only member in Arabidopsis."],
which makes it the sole candidate for the ALG1 step of lipid-linked oligosaccharide
assembly. The same paper states what that step is
[source: PMID:25919390 "The yeast ortholog ALG1 encodes a beta-1,4-mannosyltransferase, which transfers the first Man from the GDP-D-Man substrate to the Dol-PP-GlcNAC2 acceptor on the cytosolic side of the ER"],
and shows the expected glycoprotein phenotype, distinguishable from a later block in
the pathway
[source: PMID:25919390 "Both, TUN(RNAi) and EVN(RNAi) seedlings showed altered glycoprotein abundance and mobility compared to both the wild type and ost3/6-2, a mutant disrupted in a subunit of an oligosaccharyltransferase that acts later in the glycosylation pathway"].
PANTHER assigns it to PTHR13036:SF0, named chitobiosyldiphosphodolichol
beta-mannosyltransferase, and the tree makes human ALG1 (Q9BT22) a one-to-one ortholog
at 41% identity over 429 aligned columns covering 92% of each protein.

## Decisions

- Both `GO:0000030` rows (IBA, IEA) are MODIFYed to `GO:0004578`. The IBA seeds are
  yeast and human ALG1, which carry `GO:0004578` by direct assay, and the InterPro
  signature behind the IEA row, IPR026051, is itself named for that activity.
- `GO:0009101` glycoprotein biosynthetic process (IBA) is MODIFYed to `GO:0006488`
  dolichol-linked oligosaccharide biosynthetic process, the sub-process the family
  performs, which both seeds carry by direct assay. The broad term also covers
  O-linked routes this enzyme has nothing to do with.
- The ER rows are ACCEPTed under the organelle policy: the IDA fusion protein also
  complements, so it is a functional protein's location, and the ER membrane row is
  kept beside the organelle row rather than replacing it.
- The pollen-tube rows (`GO:0010483` IGI and IMP, `GO:0048868` IMP) are marked as
  over-annotations. The authors' own reading of their localization data is the reason
  [source: PMID:25919390 "Due to their protein localization to the ER, it is likely that EVN and TUN do not directly mediate male-female gametophyte interactions during PT reception, but that an impaired glycosylation pathway affects the function of female players involved in this process."],
  and the mechanism is loss of the ANXUR receptors, which are degraded through ERAD
  when they cannot be glycosylated. A housekeeping enzyme whose loss breaks every
  N-glycosylated client is necessary for pollen tube growth, not a participant in it.

## The topology question

UniProt places residues 1-75 in the cytoplasm and 97-465 in the ER lumen, both by
curator inference (ECO:0000305), which puts the glycosyltransferase domain in the
lumen. The orthologous ALG1 entries are annotated the other way round: P16661 (yeast)
and Q9BT22 (human) both have a short lumenal N-terminus, the helix at residues 3-28 or
8-28, and the long catalytic region cytoplasmic, and yeast ALG1 carries
`GO:0098554` cytoplasmic side of endoplasmic reticulum membrane by IDA. The reaction
consumes cytosolic GDP-mannose and acts on an acceptor assembled on the cytosolic
leaflet before flipping. So the review adds `GO:0098554` as a NEW IC row and files a
SUSPECTED WRONG_STATEMENT defect against the TOPO_DOM assignment, with
`requested_change: CHECK`. No topology experiment on TUN itself was found, which is
why the defect is a query rather than a confirmed error, and why the suggested
experiments include protease protection with a check on the predicted N-glycosylation
site at Asn238 (it should stay unmodified if that region is cytoplasmic).

## Process notes

- `just deep-research ARATH TUN --provider falcon` failed with a 403 from the
  Edison/FutureHouse endpoint ("the API key is missing, invalid, or lacks access to
  this endpoint"); no report file was written, so there is no provider deep-research
  file for this gene.
- PMID:25919390 is cached with full text, which is where the GT33, topology and ANXUR
  statements come from; the abstract alone would not have settled the
  pollen-tube-phenotype question.
- A knowledge gap records that the reaction has never been measured for the plant
  enzyme: the activity assignment rests on orthology plus the knockdown glycoprotein
  profile.
