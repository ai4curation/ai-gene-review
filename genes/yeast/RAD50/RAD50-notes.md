# RAD50 (S. cerevisiae, P12753, YNL250W) — curation notes

Reviewed for the yeast DNA-repair / chromatin cohort (issue 3963). RAD50 is the
ABC-ATPase subunit of the MRX complex; the sibling nuclease subunit MRE11 is already
reviewed in this repository (`genes/yeast/MRE11`), so judgments on complex-level rows
(mitochondrion, base-excision repair, trinucleotide repeats, mitochondrial HR) are
deliberately aligned with that review.

No provider deep research was available in this environment (no Perplexity/OpenAI key),
so this file is my own synthesis. The machine-fetched SGD curated gene description is in
`RAD50-deep-research-sgd.md` and is treated as an external, uncited source.

## What the protein is

1312 aa. UniProt names it "DNA repair protein RAD50", EC 3.6.-.- (by similarity to human
RAD50). Architecture, from the UniProt record
[source: file:yeast/RAD50/RAD50-uniprot.txt "The zinc-hook, which separates the large intramolecular coiled coil regions, contains 2 Cys residues that coordinate one molecule of zinc with the help of the 2 Cys residues of the zinc-hook of another RAD50 molecule, thereby forming a V-shaped homodimer"]:

- split ABC-ATPase nucleotide-binding domain (Walker A near res. 13–42, Walker B/signature
  in the C-terminal half; ATP and Mg2+ binding sites annotated at 13, 36–42, 65, 67, 158);
- two long coiled-coil arms (COILED 185–347, 403–558, 787–1108);
- the zinc hook (DOMAIN 640–741; Zn2+ ligands Cys687 and Cys690, PROSITE `ZN_HOOK`).

It belongs to the SMC family, RAD50 subfamily, and is the only member of PANTHER
PTHR18867 subfamily SF12 in this organism (110 leaves, 89 species, one subfamily;
`RAD50-phylo.yaml`).

The original cloning paper already had the architecture right
"The yeast RAD50 gene encodes a predicted 153-kD protein containing a purine nucleotide-binding domain and two large heptad-repeat regions." (PMID:2659437) and the first
biochemistry showed the defining activity
[source: PMID:8367302 "RAD50 protein purified from yeast exhibits ATP-dependent binding to double stranded DNA"].

## Core activities

**ATP-dependent DNA binding and DNA end bridging.** A Rad50 dimer clamps duplex DNA across
its dimer interface and can hold two ends together
[source: PMID:26896444 "a Rad50 dimer binds approximately 18 base pairs of DNA along the dimer interface"] [source: PMID:26896444 "bridges two DNA ends with a preference for 3' overhangs"]. The structures were from
*Chaetomium thermophilum* Rad50 but were validated in budding yeast
[source: PMID:26896444 "mutational analyses in Saccharomyces cerevisiae in vivo"]; UniProt records
`MUTAGEN` R1201E and S1205R as abolishing DNA repair (and S1205R telomere maintenance).
End bridging itself is ATP-independent, though salt-sensitive in Walker A mutants
[source: PMID:15546877 "reveal a novel ATP-independent function for Rad50 in DNA end-bridging"].
In vivo, a `rad50-V1269M` allele that associates poorly with DNA ends loses tethering and
both repair pathways [source: PMID:26901759 "tel1Δ rad50-V1269M cells are severely defective both in keeping the DSB ends tethered to each other and in repairing a DSB by either homologous recombination (HR) or nonhomologous end joining (NHEJ)"].

**ATP hydrolysis as the switch that gates the Mre11 nuclease.** Walker A substitutions
phenocopy the deletion
[source: PMID:15546877 "results in the same DNA damage sensitivity and homologous recombination defect as the rad50 deletion mutation"] and the purified mutant complexes lose the ATP-dependent activities
[source: PMID:15546877 "complexes containing the rad50 Walker A mutant proteins are defective in ATPase, ATP-dependent DNA unwinding, and ATP-stimulated endonuclease activities"]. Rad50 represses the
Mre11 endonuclease and ATP hydrolysis relieves the repression
[source: PMID:17698079 "Rad50, but not Xrs2, abrogated endonucleolytic but not the exonucleolytic activity"] [source: PMID:17698079 "This repression was alleviated upon ATP hydrolysis by Rad50"]. Rif2 tunes the same
switch [source: PMID:26901759 "Rif2 enhances ATP hydrolysis by MRX and attenuates MRX function in end-tethering"].

**Adenylate kinase activity (ATP + AMP = 2 ADP).** Measured for purified Mre11/Rad50
[source: PMID:17349953 "Mre11/Rad50 complexes from three organisms catalyze the reversible adenylate kinase reaction in vitro"], separable from ATP hydrolysis
[source: PMID:17349953 "Mutation of the conserved signature motif reduces the adenylate kinase activity of Rad50 but does not reduce ATP hydrolysis"], tied to tethering
[source: PMID:17349953 "adenylate kinase activity by Mre11/Rad50 promotes DNA-DNA associations"] and to in
vivo function [source: PMID:17349953 "This mutant resembles a rad50 null strain with respect to meiosis and telomere maintenance in S. cerevisiae, correlating adenylate kinase activity with in vivo functions"].
This is a second EC class (2.7.4.3) on a protein whose UniProt EC is 3.6.-.-; the separation-of-
function allele is why I treat it as a real activity rather than an assay artefact. It rests on a
single laboratory's 2007 study, which is recorded as a suggested question rather than as a caveat on
the annotation.

**Zinc-hook homodimerisation and the coiled-coil interface.** The hook plus a coiled-coil
interface define the functional (intracomplex) assembly
[source: PMID:28134932 "the two parallel coiled coils proximal to the hook form a rod shape"]; in yeast the
two interfaces are partly redundant
[source: PMID:28134932 "In yeast, removal of the coiled-coil interface compromised Tel1 activation without affecting DNA repair, while simultaneous disruption of that interface and the hook phenocopied a null mutation"]. Coiled-coil truncations are the cleanest demonstration that long-range action is needed
[source: PMID:21892167 "These mutations abolished telomere maintenance and meiotic double-strand break (DSB) formation, and severely impaired homologous recombination, indicating a requirement for long-range action"]. Rad50 also drives higher-order MR oligomerisation
[source: PMID:35501303 "Rad50 mediates such oligomerization, and mutations in a conserved Rad50 beta-sheet enhance or disrupt oligomerization"].

## Complex and location

MRX is two Rad50-Mre11 heterodimers plus one Xrs2
[source: file:yeast/RAD50/RAD50-uniprot.txt "Component of the MRN complex composed of two heterodimers RAD50 and MRE11 associated with a single XRS2"], with Mre11 as the binding core
[source: PMID:9845372 "Mre11 forms a complex with Rad50 and Xrs2, acting as the binding core, and participates in DSB processing"]. The complex is nuclear (IDA, HDA) and chromosomal; MR without Xrs2 retains the
end-processing activity [source: PMID:27746018 "the MR complex has equivalent activity to MRX in cleavage of protein-blocked DNA ends"]. Two independent mitochondrial proteome surveys detect Rad50
(PMID:14576278, PMID:16823961), which fits the small mitochondrial-DSB contribution below; it is a
minor pool, not a core location.

## Processes

- **DSB repair** (HR and NHEJ). rad50 is one of the canonical NHEJ components
  [source: PMID:12399380 "all known structural/catalytic NHEJ components (yku70, yku80, dnl4, lif1, rad50, mre11, and xrs2)"]; the Walker A alleles also lose NHEJ
  [source: PMID:15546877 "The Walker A mutations also cause a deficiency in non-homologous end-joining."].
- **Telomeres.** Length maintenance [source: PMID:9501103 "RAD50, MRE11 and XRS2 function both in Ku-dependent DNA DSB repair and in telomeric length maintenance"]; late-S recruitment of MRX
  starts the hierarchy that loads telomerase regulators
  [source: PMID:15721260 "MRX is required for the late S phase-specific recruitment of ATR-like kinase Mec1 to the telomeres"] [source: PMID:15721260 "Mec1, in turn, contributes to the assembly of the telomerase regulators Cdc13 and Est1 at the telomere ends"]; and recombination-based survival without
  telomerase [source: PMID:11238918 "rad50 mutations decreased the growth viability of type II survivors but did not completely eliminate their appearance"]. So both the telomerase-dependent and the
  recombination-dependent telomere terms are supported, which makes the bare parent
  `GO:0000723 telomere maintenance` uninformative here.
- **Meiosis.** Required for Spo11-dependent DSB formation and for normal pairing
  [source: PMID:8367302 "during meiosis for initiation of meiotic recombination and formation of synaptonemal complex"] [source: PMID:8207053 "chromosome condensation and pairing are reduced in these mutants"]. Pairing
  is reduced but not abolished [source: PMID:8207053 "Association of homologues was observed in the rad50, rad50S, and spo11 mutants"], so the pairing row is a downstream, non-core consequence of the DSB
  role.
- **R-loops.** In yeast the evidence is deletion-based
  [source: PMID:31537797 "This analysis confirmed that loss of RAD50 increased S9.6 staining in an RNaseH1-sensitive manner"] [source: PMID:31537797 "Overall our screen identifies RAD50 as a novel regulator of DNA:RNA hybrid levels and occupancy in the yeast genome"]. The `IDA` code on this row is therefore
  wrong (it should be IMP) — recorded as a source defect. Note the mirror-image situation in the
  MRE11 review, where the same paper's yeast work used `rad50Δ` *because* MRE11 and RNH1 are linked.
- **Minor/peripheral.** Base-excision repair (PMID:20040573), mitochondrial DSB repair
  (PMID:22214610), and trinucleotide-repeat expansion (PMID:27173583) — the last of which runs
  *against* the term it is annotated to.

## Judgments that needed an argument

**Telomeric DNA-binding terms are over-annotations.** `GO:0003691`, `GO:0043047` and `GO:0042162`
rest on substrate choice, not on specificity. The same study that supplies the IDAs reports the
preference ordering [source: PMID:17698079 "display an overwhelming preference for G-quadruplex DNA than for telomeric single-stranded or double-stranded DNA"], i.e. telomeric ss/dsDNA are the *dispreferred*
substrates, and `GO:0042162` is defined as binding "selectively" to telomeric repeats, which Rad50's
sequence-nonspecific ATP-dependent DNA binding is not. The G-quadruplex row is different: the
preference is the paper's actual finding, so it is kept, as non-core because the in vivo relevance is
explicitly left open ("implicating the possible existence of this DNA structure in vivo").

**`GO:0000794` condensed nuclear chromosome.** The IBA sits at the family root on a single rat seed
14 steps below the node, with RAD50 outside the clade the seed spans (`RAD50-phylo.yaml`). The
orthology is real, but a cytologically-condensed-chromosome compartment is a mammalian
spermatocyte observation, not a property that travels with the ortholog into budding yeast, whose
chromatin association was shown at DSBs and telomeres. Marked over-annotated; the plain
`GO:0005694 chromosome` rows carry the sound part of the claim.

**No `NEW` rows proposed.** Two candidates were checked and dropped:

- `GO:0045027 DNA end binding` would fit Rad50's bridging activity, but the comparator check kills it:
  of 2904 annotations to that term (QuickGO, 2026-12-06), none is to a RAD50 from any species, while
  `mre11` carries 41; in budding yeast the term sits on SPO11, NEJ1 and NHP10 and *not* on Ku
  (YKU70/YKU80 carry `GO:0003690` and `GO:0042162` instead). A systematic absence across species and
  across the canonical end-binding proteins is a convention, not a gap. (Positive control: the same
  query shape returns 7 yeast hits, so the absence is not a malformed query.)
- `GO:0140664 ATP-dependent DNA damage sensor activity` is dominated by bulk IEA (~147k annotations)
  and is not a curated choice for this family.

Both are recorded as a suggested question about whether GO should have a molecular-function term for
ATP-dependent DNA end tethering/bridging at all.
