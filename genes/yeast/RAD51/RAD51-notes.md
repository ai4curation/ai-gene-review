# RAD51 (*Saccharomyces cerevisiae*, P25454, YER095W) — curation notes

Curation session: 2026-12-19. Part of the yeast DNA-repair / chromatin project
(`projects/YEAST_DNA_REPAIR_CHROMATIN.md`, issue #3963), homologous-recombination arm.

No LLM deep-research provider was available in this environment (no Perplexity/OpenAI key),
so no `-deep-research-<provider>.md` file was generated beyond the machine-fetched SGD
curated gene description (`RAD51-deep-research-sgd.md`). These notes are my own synthesis
from the cached publications, the UniProt record and the PANTHER tree extract.

## Protein

400 residues (P25454). RecA family, RAD51 subfamily; PANTHER `PTHR22942` (RECA/RAD51/RADA
DNA STRAND-PAIRING FAMILY MEMBER), subfamily `PTHR22942:SF39`. InterPro signatures include
IPR011941 (DNA recombination/repair protein Rad51), IPR020587/IPR020588 (RecA-like
monomer–monomer interface and ATP-binding domain), IPR013632 (Rad51_C). UniProt gives
EC 3.6.4.- (DNA-stimulated ATPase) with experimental evidence
[file:yeast/RAD51/RAD51-uniprot.txt `DE   EC=3.6.4.- {ECO:0000269|PubMed:14562106, ECO:0000269|PubMed:20371520, ECO:0000269|PubMed:7634335}`].
The first ~69 residues are a polar, MobiDB-lite disordered region; the catalytic core is a
P-loop NTPase fold with ATP contacts at 188, 190–193, 228, 378, 389 and Mg2+ at 192 and 280.

## Core biochemistry

- Pairs homologous ssDNA and dsDNA and catalyses strand exchange, ATP-dependently
  [source: PMID:8066464 "RAD51 protein pairs circular viral single-stranded DNA from phi X 174 or M13 with its respective homologous linear double-stranded form"] [source: PMID:8066464 "The pairing and strand exchange reaction requires adenosine triphosphate, a result consistent with the presence of a DNA-dependent adenosine triphosphatase activity in RAD51 protein"].
- Forms helical filaments on ssDNA and dsDNA, but only the ssDNA filament is the active
  species, and strand exchange has the opposite polarity to RecA
  [source: PMID:7634335 "only the RAD51-ssDNA nucleoprotein filament is functionally relevant"] [source: PMID:7634335 "pairing and strand exchange initiate at the 5' end of the complementary strand in the linear duplex, a reaction polarity opposite to that of the bacterial prototype RecA"].
- Joint-molecule formation requires an overhanging end; polarity of branch migration follows
  the end used [source: PMID:9271413 "The formation of joint molecules between circular ssDNA and linear dsDNA is initiated at either the 5' or the 3' overhanging end of the complementary strand"].
- The filament interface couples subunits to the active site: His352 mutants separate filament
  stability from catalysis, and the 2.5 Å H352Y structure is a right-handed helical filament
  closely resembling DNA-bound RecA
  [source: PMID:20371520 "H352A forms catalytically competent but salt-labile complexes on ssDNA"] [source: PMID:20371520 "The 2.5 A crystal structure of H352Y reveals a right-handed helical filament in a high-pitch (130 A) conformation"].
- Self-association is the basis of the filament
  [file:yeast/RAD51/RAD51-uniprot.txt `CC   -!- SUBUNIT: Forms linear homooligomers, giving rise to a RAD51 nucleoprotein filament, which is essential for strand-pairing reactions during DNA recombination`].

## Loading, partners and regulation

- Rad52 and Rad55–Rad57 are the mediators that load Rad51 onto RPA-coated ssDNA; requirements
  differ between mitosis and meiosis, and loading is S-phase/damage dependent
  [source: PMID:11459983 "In meiosis, both Rad52 and Rad55/57 are required, whereas either Rad52 or Rad55/57 is sufficient to promote assembly of Rad51 in irradiated mitotic cells"] [source: PMID:11459983 "assembly of Rad51 is induced by radiation during S phase but not during G(1)"].
- Rad51/Rad52/Rad55/Rad57 form a "recombinosome"; Rad51–Rad55 interaction is direct
  [source: PMID:7624345 "Direct in vivo interactions between the Rad51 and Rad55 proteins, and between Rad55 and Rad57, have also been identified by using the two-hybrid system"].
- Rad55–Rad57 stabilise the filament against the Srs2 antirecombinase
  [source: PMID:22020281 "The Rad51-Rad55-Rad57 co-filament resists disruption by the Srs2 antirecombinase by blocking Srs2 translocation"].
- Rad54 stimulates Rad51-dependent pairing by ATP-driven duplex unwinding
  [source: PMID:10506208 "a Rad54 dimer/oligomer promotes nascent heteroduplex joint formation via a specific interaction with Rad51 protein and an ability to transiently unwind duplex DNA"].
- SUMO-targeted Cdc48/Ufd1 limits the Rad52–Rad51 interaction and displaces both from DNA
  [source: PMID:23624404 "By acting on the Rad52-Rad51 complex, Cdc48 curbs their physical interaction and displaces the proteins from DNA"].
- Two phosphorylation inputs: Mec1 on Ser192 after damage
  [source: PMID:21738226 "budding yeast Rad51 is phosphorylated on Ser 192 in a manner that is primarily mediated by the DNA-damage-responsive protein kinase Mec1"] [source: PMID:21738226 "Ser 192 is required for Rad51 adenosine triphosphate hydrolysis and DNA-binding activity in vitro"]
  and Cdc28/CDK1 on Ser125 and Ser375 in G2/M
  [source: PMID:32083180 "This phosphorylation occurs in the G2/M phase by Cdc28 in combination with G2/M phase cyclins"] [source: PMID:32083180 "Nonphosphorylatable mutations in Rad51 and Rad52 impair the DNA binding affinity of Rad51"].
  The CDK1 paper is about regulation **of** Rad51 by the cell cycle, not a role **for** Rad51
  in the G2/M transition — see the GO:0000086 row below.

## Processes

- Mitotic HR / DSB repair: the founding genetics plus the in vitro reactions above
  [source: PMID:1581961 "the rad51 null mutant accumulates meiosis-specific double-strand breaks (DSBs) at a recombination hotspot and reduces the formation of physical recombinants"].
- Break-induced replication: RAD51-dependent for single-end invasion
  [source: PMID:14993274 "RAD51 was required for more than 95% of BIR events involving a single-end invasion"],
  with distinct kinetics and checkpoint behaviour from gene conversion
  [source: PMID:15657422 "RAD51-dependent BIR occurs with a further delay of 2 to 4 h and cells arrest in response to the G(2)/M DNA damage checkpoint"].
- Interstrand cross-link repair: the recombination arm, explicitly **not** the excision arm
  [source: PMID:7026973 "the recombination-repair system, represented by the rad51 mutation, is necessary for double-strand break repair following cross-link removal, but it has no role in the repair of monoadducts"].
  This is the paper behind the GO:0006289 *nucleotide-excision repair* IMP row, which the
  paper contradicts; see below.
- Meiosis: Rad51 is required for normal meiotic recombination, but its own joint-molecule
  activity is dispensable — it works as a non-catalytic accessory factor for Dmc1
  [source: PMID:22955832 "the JM activity of Rad51 is fully dispensable for meiotic recombination"] [source: PMID:22955832 "Rad51 acts with Mei5-Sae3 as a Dmc1 accessory factor"].
  rad51 and dmc1 single mutants have distinguishable defects
  [source: PMID:9427283 "a dmc1 mutation confers more severe defects in double strand break (DSB) resolution, crossover recombination and meiotic progression than does a rad51 mutant"],
  and removing Rad51 restores crossovers to mnd1/hop2 mutants
  [source: PMID:16581767 "mnd1 rad51, hop2 rad51, and mnd1 rad17 double mutants are able to carry out crossover recombination"].
- Mitochondria: Rad51 is in the matrix, binds mtDNA directly, and contributes to mtDNA DSB
  repair [source: PMID:26540255 "both Rad51p and Rad59p are localized to the matrix of the mitochondria and that Rad51p binds directly to mitochondrial DNA"] [source: PMID:26540255 "the loss of Rad51p and Rad59p impairs the repair of induced mtDNA DSBs"].
  How Rad51 reaches the matrix is not addressed; the entry has no annotated targeting sequence.

## Annotation problems found

1. **GO:0000086 "G2/M transition of mitotic cell cycle" (IDA, PMID:32083180, SGD).**
   The paper shows Cdc28–Clb2/Clb3 phosphorylates Rad51 in G2/M and that this promotes
   Rad51 DNA binding. Nothing in it shows Rad51 participating in the transition itself; the
   direction of causality is the reverse. Removed, with a `source_defects` entry to SGD.
2. **GO:0006289 "nucleotide-excision repair" (IMP, PMID:7026973, SGD).**
   The cited paper assigns the excision arm of cross-link repair to the RAD3 system and
   states that rad51 "has no role in the repair of monoadducts". What it does establish is
   that RAD51 is required for the DSB-repair arm of interstrand cross-link repair, i.e.
   GO:0036297. Changed by MODIFY, with a `source_defects` entry to SGD.
3. **GO:0000722 "telomere maintenance via recombination" (IMP, PMID:25822194, SGD).**
   The claim is true for Rad51 in the field (Type I survivors), but it is not what this paper
   measured: its only rad51 data are a negative result
   [source: PMID:25822194 "RAD51-null cells have unaffected Y' recombination, and deletion of RAD52 modestly reduces such recombination"],
   and the Type I statement in the paper is a citation to earlier work
   [source: PMID:25822194 "it is generally believed that Rad51 and Rad50 are required for the formation of Type I and Type II survivors respectively"].
   Kept as non-core (the claim stands on other literature) with a `source_defects` CHECK
   asking SGD to re-point the reference.
4. **GO:0140664 "ATP-dependent DNA damage sensor activity" (IEA, InterPro IPR020588).**
   The term means "A molecule that recognises toxic DNA structures, and initiates a signaling
   response, driven by ATP hydrolysis" (GO definition, checked via OLS 2026-12-19). That is
   bacterial RecA's SOS coprotease role, not Rad51's. The interpro2go line
   `InterPro:IPR020588 DNA recombination and repair protein RecA-like, ATP-binding domain > GO:ATP-dependent DNA damage sensor activity ; GO:0140664`
   maps the signature shared by the whole RecA/Rad51/RadA superfamily, so every Rad51
   orthologue inherits a RecA-specific activity. Removed, with a `source_defects` entry to
   InterPro.
5. **GO:0000724 TAS from PMID:10422536.** A QuickGO query by reference (2026-12-19) shows
   BHF-UCL made IGI rows on human XRCC2/XRCC3 from this paper plus TAS rows on chicken, mouse
   and budding-yeast RAD51 — a deliberate batch resting on a background author statement, not
   a slip. The claim is true and independently supported by IDA here, so the row is accepted;
   the reference is recorded as low relevance for this gene.

## Phylogeny (`RAD51-phylo.yaml`, PANTHER 19.0)

RAD51 is leaf PTN000534670 in PTHR22942, subfamily SF39. Eight of the ten IBA rows sit on
PTN001415033, the eukaryotic duplication node that separates the Rad51 and Dmc1 lineages;
RAD51 is itself among the seeds for six of them, which is the expected marker of experimental
grounding on the target. The exception worth noting is GO:0070192 (chromosome organization
involved in meiotic cell cycle): its PAINT node is PTN000534635 (Eukaryota) but all three
seeds are bilaterian (fly, mouse, worm) and their common ancestor PTN000534638 is three steps
below the node, so "RAD51 is outside that clade". The node placement is therefore deeper than
the seeds alone justify. The claim nevertheless holds for budding yeast on its own literature
(rad51 mutants are defective in timely synaptonemal-complex formation,
[source: PMID:9427283 "both proteins are required for normal meiotic recombination, for timely and efficient formation of synaptonemal complex and for normal progression out from meiotic prophase"]),
so the row is kept as non-core rather than challenged.

## Open questions carried into the review

- Which chemical step of the ATPase cycle Rad51 uses in vivo (filament turnover vs heteroduplex
  extension) — the H352Y structure suggests cis/trans isomerisation near Walker B primes the
  catalytic glutamate, but the in vivo requirement is untested.
- How the mitochondrial pool is imported, and whether the matrix protein is the same species as
  the nuclear one.
- What the non-catalytic accessory activity for Dmc1 is, mechanistically; no GO molecular
  function expresses "recombinase accessory/loading support" for Rad51–Mei5–Sae3.
