# Draft reply for go-ontology issue 33117 (not posted)

For Chris to edit and post. Background and evidence: [GRANULARITY_ANALYSIS.md](GRANULARITY_ANALYSIS.md).

---

Thanks Val. We looked at this across the whole folate system, and our answer is
that GO should keep folate terms but define them on the **class**, not on folic
acid the molecule.

**Why the molecule is the wrong level.** Folic acid (CHEBI:27470) is the
synthetic, fully oxidised monoglutamate used in supplements and fortification.
Cells do not make it (de novo synthesis goes dihydropteroate → dihydrofolate →
THF), do not degrade it as such (folate breakdown is C9-N10 scission of reduced
folates into a pterin and p-aminobenzoyl-glutamate), and most folate proteins
do not prefer it. The reduced folate carrier SLC19A1 is the clearest example:
Km 3-7 µM for 5-methyl-THF but Ki about 150-200 µM for folic acid (Zhao,
Matherly and Goldman 2009, PMID:19173758). DHFR reduces folic acid only slowly
(human liver under 2% of the rat rate, PMID:19706381; *E. coli* DHFR far less,
PMID:8634297). Annotating to the compound supplied in an experiment is not in
vivo biology.

**Do we lose real specificity by rolling up?** We don't think so. Proteins do
discriminate between folates, but on other axes:

- one-carbon and oxidation state (each folate-cycle enzyme), which the MF terms
  already capture;
- monoglutamate vs polyglutamate (transporters such as plant BT1 carry
  monoglutamates only, PMID:16162503; FPGS adds the tail to THF/DHF and barely
  to 5-substituted folates, PMID:8662720), which GO:0046900/GO:0046901 and
  `has_input` extensions can express;
- stereochemistry and affinity between FRα and FRβ (PMID:9166787,
  PMID:10196192), a ligand preference rather than a different activity.

None of these is "folic acid vs other folates".

**What we propose**

1. Merge GO:0046655 folic acid metabolic process into GO:0006760 and GO:0046656
   folic acid biosynthetic process into GO:0009396; relabel the class terms
   "folate metabolic/biosynthetic process" and keep the folic acid labels as
   synonyms.
2. Obsolete GO:0046657 folic acid catabolic process (consider GO:0009397). Its
   9,748 rows come almost entirely from one PANTHER PTHR30575 PAINT node via
   TreeGrafter; the seeds, *E. coli* AbgA/AbgB, hydrolyse
   p-aminobenzoyl-glutamate, and [source: PMID:20190044 "Folic acid and a variety of dipeptides served as poor substrates"] of the enzyme (PMID:20190044). A new term
   "p-aminobenzoyl-glutamate catabolic process" would give AbgAB a correct
   process.
3. Rename GO:0005542 folic acid binding, GO:0008517/GO:0015884 folic acid
   transport, GO:0061714 folic acid receptor activity and GO:0140211 folic
   acid:proton symporter activity to "folate ...", using their existing exact
   synonyms, and redefine them on the class.
4. Move class-term logical definitions to CHEBI:67011 folates (conjugate base),
   and fix GO:0098838 folate transmembrane transport, whose text definition is
   already class-level but whose logical definition is CHEBI:62501.
5. Keep molecule-level terms only where the reaction is really on the molecule:
   GO:0033560 folate reductase activity, GO:0051871 dihydrofolic acid binding.
6. Add a usage comment to GO:0051593/GO:0071231 response to folic acid:
   supplementation experiments are not grounds for these terms.

**Impact.** About 38,000 process rows move, but almost all from three sources
we can name: the DHFR PAINT node PTHR48069 PTN000167322 (which already carries
GO:0046654 tetrahydrofolate biosynthetic process, so the GO:0046655 IBD can just
be retired), the PTHR30575 node above, and two InterPro2GO mappings
(IPR017824 ADC lyase class IV, IPR003564 dihydroneopterin triphosphate
diphosphatase) that should point at GO:0046654. The renames need no
re-annotation. Nine GO-CAMs (PomBase, mouse and SGD YeastPathways imports) use
GO:0046655/6 or the folic acid transport terms; the merges repair them
automatically.

Details, per-protein evidence and counts are in the ai-gene-review FOLATE
project.
