# AFUA_2G11010 / Q4X169 notes

## 2026-11-29 review

Q4X169 / AFUA_2G11010 is the A. fumigatus Af293 class 2 DHODH in PANTHER
`PTHR48109:SF4`. UniProt does not give this locus a conventional gene symbol,
but the A. fumigatus olorofim-resistance literature calls the gene `pyrE`.

The existing GOA rows are all computational. PAINT has three rows on
`PTN000234184`: generic dihydroorotate dehydrogenase activity, `'de novo'
pyrimidine nucleobase biosynthetic process`, and pyrimidine ribonucleotide
biosynthetic process. It has a fourth, eukaryote-constrained,
mitochondrial-inner-membrane row on `PTN000234186`. The cached PTHR48109 family
review already separates Q4X169's class 2, quinone-dependent, membrane-associated
subfamily from the soluble class 1A and 1B DHODHs, so there is no PAINT loss to
argue for this target.

The exact class 2 activity is the quinone-dependent reaction `GO:0106430`;
UniProt already projects this from Rhea/EC, and the broader GO:0004152 and
GO:0016627 rows can be narrowed to it. Pinder et al. summarize the mechanistic
distinction: class 2 fungal DHODH is targeted by olorofim in the quinone channel,
blocking ubiquinone-mediated FMN reoxidation and DHO oxidation to orotate
[PMID:37531380 "Olorofim selectively targets the fungal class 2 DHODH and is
predicted to bind in the quinone channel, preventing ubiquinone-mediated
reoxidation of FMN and thus inhibiting the oxidation of DHO to orotate"]. Oliver
et al. is the primary F901318/olorofim mechanism paper; the PMC cache is
abstract-only, but the abstract records fungal DHODH as the target and says the
authors homology-modeled A. fumigatus DHODH for inhibitor binding [PMID:27791100
"Homology modeling of Aspergillus fumigatus DHODH has identified a predicted
binding mode of the inhibitor and important interacting amino acid residues"].
Buil et al. then selected A. fumigatus olorofim-resistant isolates, found a
PyrE G119 hotspot, assayed mutant recombinant DHODH, and directly introduced
G119C into A. fumigatus [PMID:35109772 "The effect on olorofim susceptibility of
mutations in PyrE at locus G119 was proven by both olorofim inhibition assay of
mutant recombinant DHODH and by introducing the PyrE G119C mutation directly in
A. fumigatus."].

I searched the local repository for `DHODH`, `dihydroorotate`, `PyrE`, `pyrE`,
`AFUA_2G11010`, `Afu2g11010`, `Q4X169`, `olorofim`, and `F901318` before
starting and found no existing fungal DHODH gene review. PubMed queries for
`Aspergillus fumigatus DHODH`, `olorofim dihydroorotate dehydrogenase`, and
`F901318 dihydroorotate dehydrogenase` found the primary mechanism and
resistance papers cited above plus broader susceptibility papers. I did not find
a direct endogenous subcellular-localization paper for A. fumigatus PyrE, so the
mitochondrial-inner-membrane placement rests on PAINT's eukaryotic class 2 DHODH
node and class 2 DHODH biology.
