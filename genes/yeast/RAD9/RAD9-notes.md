# RAD9 (S. cerevisiae, P14737, YDR217C) — curation notes

Reviewer notes for the GO annotation review. No external deep-research provider was
available in this environment (no Perplexity/OpenAI/Falcon credentials), so these notes
are my own reading of the cached publications, the UniProt record and the PANTHER 19.0
tree extract. The only provider file in this folder is the machine-fetched SGD curated
gene description (`RAD9-deep-research-sgd.md`), which is treated as an uncited external
source and assessed in `references[].reference_review`.

## What the gene product is

Rad9 is a 1309-residue, constitutively nuclear DNA damage checkpoint **adaptor**
(mediator) protein. It carries a C-terminal tandem BRCT module (UniProt FT DOMAIN
994..1122, Pfam PF00533, PROSITE PS50172), a Rad53-binding domain (Pfam PF08605
`Rad9_Rad53_bind`, InterPro IPR013914) and an internal tandem Tudor region, plus a long
disordered, heavily phosphorylated N-terminal half (UniProt lists 13 phospho-sites from
large-scale studies, e.g. Ser26, Ser56, Ser205, Thr218, Ser462, Ser729). PANTHER places
it in PTHR15321 (TP53BP1 family) and InterPro carries `IPR047252 TP53BP1-like`, i.e. it
is the budding-yeast counterpart of metazoan 53BP1 and fission-yeast Crb2 by architecture
rather than by sequence identity (12% identity to human TP53BP1 over 927 aligned columns
in the PANTHER family alignment [file:yeast/RAD9/RAD9-phylo.yaml]).

Abundance is low: "Present with 400 molecules/cell in log phase SD medium"
[file:yeast/RAD9/RAD9-uniprot.txt].

## Core role: checkpoint signal transduction from damaged chromatin to Rad53

The canonical pathway, as laid out in the introduction of the γH2A paper: Mec1/Tel1
phosphorylate histone H2A Ser129 (γH2A) around a lesion; the phosphorylated 9-1-1 clamp
recruits Dpb11; Dpb11 and γH2A together recruit Rad9, which is then phosphorylated by
Mec1 and "binds and activates the checkpoint effector kinase Rad53 that then undergoes
intermolecular autophosphorylation" [source: PMID:38473708 "Upon activation via Mec1-dependent phosphorylation, Rad9 binds and activates the checkpoint effector kinase Rad53 that then undergoes intermolecular autophosphorylation"].

Mass-spectrometric dissection of Rad53 activation gives the adaptor mechanism in
molecular terms: "Activation of the yeast checkpoint kinase Rad53 involves Rad9 or Mrc1
adaptor-mediated phospho-priming by Mec1 kinase, followed by auto-activating
phosphorylation within its activation loop" [PMID:24302356], and Rad9 and Mrc1 "have been
shown to promote Rad53 phosphorylation by Mec1 in a dose-dependent manner in vitro (3,
16), underlining their adaptor role to enhance the enzyme–substrate (Mec1–Rad53)
interaction" [PMID:24302356]. This is why the GOA row `GO:0008047 enzyme activator
activity` understates the function: the specific molecular function is **protein kinase
activator activity** (GO:0030295) toward Rad53.

Rad9 is also required for Rad53 modification in vivo and defines a branch parallel to the
RAD24/RAD17/MEC3 (9-1-1) branch: "Deletion of any one of these genes reduces the normal
G1/S and G2/M checkpoint delays after UV irradiation, whereas in rad9Delta-rad24Delta
cells the G1/S checkpoint is undetectable" [PMID:9564050]. Rad9 itself is
hyperphosphorylated by Mec1/Tel1 after damage and "physically associates with Rad53"
[PMID:9755168].

## Cell-cycle coverage of the checkpoint: G1, intra-S and G2 — the G2 row is missing from GOA

RAD9 is the gene that defined the DNA damage checkpoint concept, and the evidence is
specifically about **G2 arrest**: "Wild-type haploid cells irradiated with x-rays either
arrest or delay cell division in the G2 phase of the cell cycle... In contrast,
irradiated rad9 cells in any phase of the cycle do not delay cell division in G2, but
continue to divide for several generations and die" [PMID:3291120]. The follow-up paper
calls Rad9 "a negative regulator that inhibits progression from G2 in order to preserve
cell viability and to maintain the fidelity of chromosome transmission" [PMID:2247073],
and the cloning paper shows RAD9 is "absolutely required for the cell cycle arrest in the
temperature-sensitive cdc9 mutant, which is defective in DNA ligase" [PMID:2664461]. A
modern paper confirms it genetically: "the deletion of the RAD9 gene completely by-passed
the prolonged cell cycle block of slx4Δ, slx4-S486A and rtt107Δ mutants"
[PMID:26490958].

Nevertheless the GOA file carries only `GO:0031571` (mitotic G1) and `GO:0031573` (mitotic
intra-S) DNA damage checkpoint signaling, and no G2 term. The live term is `GO:0007095`
mitotic G2 DNA damage checkpoint signaling (note: `GO:0031572` has been **merged** into it,
which QuickGO resolves silently — the merged id is exactly the trap CLAUDE.md warns about).
Comparator check, run by term id against QuickGO restricted to taxon 559292 so a positive
result is possible: `GO:0007095` returns 6 yeast annotations on DDC1 (IMP), DPB11 (IBA,
IGI), CHK1 (IBA), MRC1 (IBA) and MRE11 (IBA) — same-role checkpoint signalling components
carry the term, and RAD9 does not. The query returns positives, so the absence on RAD9 is
a real gap rather than a malformed query, and Rad9 itself performs the signalling step
(it is the adaptor that activates Rad53), so this is participation and not mere necessity.
Hence a `NEW` row for `GO:0007095`.

## Recruitment to damaged chromatin: what Rad9 actually reads

Two chromatin-binding modules, both experimentally characterised in budding yeast:

- **Tandem BRCT ↔ γH2A (H2A-S129ph).** "the tandem BRCT domain of Rad9 interacts directly
  with phosphorylated H2A in vitro and that a rad9 point mutation that abolishes this
  interaction results in in vivo phenotypes that are similar to those caused by an H2A
  phosphorylation site mutation" [PMID:17721446]. So the IDA row `GO:0042393 histone
  binding` is real but under-specified: the evidence names histone H2A, for which GO has
  `GO:0140054 histone H2A reader activity` (GO has no γH2A/H2A-S129ph reader term; the
  nearest residue-specific H2A terms are `GO:0140172` H2AT120pho reader activity).
- **Tandem Tudor ↔ DNA, not methylated histone.** This is the important negative result.
  Rad9's Tudor region is structurally close to that of 53BP1/Crb2, but "It does not
  mediate direct binding to a histone H3 peptide dimethylated on K79, nor to a histone H4
  peptide dimethylated on lysine 20, as was demonstrated for 53BP1. However, the tandem
  tudor region of Rad9 directly interacts with single-stranded DNA and double-stranded
  DNAs of various lengths and sequences through a positively charged region absent from
  53BP1 and Crb2 but present in several yeast Rad9 homologs" [PMID:17726056]. The same
  paper notes that "the five-residue histone-binding cage found in 53BP1 is only partially
  conserved in Rad9".

The Dot1/H3K79me requirement for the G1 and intra-S checkpoints is genetic and is
mediated by the Tudor region in vivo: "loss of Dot1 prevents activation of the yeast 53BP1
ortholog Rad9 or Chk2 homolog Rad53 and decreases binding of Rad9 to DSBs after DNA
damage. Mutation of Rad9 to alter tudor domain binding to methylated Lys 79 phenocopies
the dot1Delta checkpoint defect" [PMID:16166626]. In vitro, though, the direct partner of
the Tudor module is DNA, not the methyl mark [PMID:17726056]. Either way, **nothing in
budding yeast supports H4K20me2 reading**, and the IBA row `GO:0140005 histone H4K20me2
reader activity` propagated from human/mouse 53BP1 is refuted on this gene's own protein.
The derived IEA row `GO:0006325 chromatin organization` (whose supporting entity in the
GOA file is `GO:0140005`) falls with it.

Rad9 is chromatin-associated even without damage: a "Rad9 Tudor domain mutation that
impairs Rad9 chromatin association already in undamaged cells" causes checkpoint defects
[PMID:17721446], and after a DSB "Rad9 binding increased around the DSB" by ChIP-seq, with
the signal spreading along the flanking regions over time [PMID:26490958]. Rad9 also
occupies undamaged loci via Aft1 [source: PMID:26490958 "Rad9 is recruited to several genome loci through the interaction with the transcription factor Aft1, even in the absence of exogenously induced DNA damage (32)"].

## Second function: limiting resection at DSB ends

Rad9 is the yeast anti-resection barrier, the role for which it is called the 53BP1
ortholog: "we show that the checkpoint protein Rad9 limits the action of Sgs1/Dna2 in DSB
resection by inhibiting Sgs1 binding/persistence at the DSB ends. When inhibition by Rad9
is abolished by the Sgs1-ss mutant variant or by deletion of RAD9, the requirement for
Sae2 and functional MRX in DSB resection is reduced" [PMID:25637499]. Independently:
"Rad9 is recruited to DSBs and to uncapped telomeres, limiting the resection of the 5′
strand" and "increased Rad9 binding close to DSB ends affects the initiation of resection
and the balance between non-homologous end joining and homologous recombination events in
sae2Δ cells" [PMID:26490958]. Excess Rad9 is actively bad for repair: in slx4Δ sae2Δ
cells the phenotypes are "exacerbated, causing a severe Rad9-dependent defect in DSB
repair" [PMID:26490958].

The GOA row for this is `GO:0110027 negative regulation of DNA strand resection involved
in replication fork processing` — but the cited experiments are DSB-end resection, not
replication-fork processing. The right genus is `GO:1903775 regulation of DNA double-strand
break processing`; GO has no negative child of it (searched: only the meiotic
*formation* terms come back), so the sign has to be carried in prose or by a new term.

## Transcriptional arm (DNA damage regulon) — real but indirect

"RAD9 controls the DNA damage-specific induction of a large 'regulon' of repair,
replication and recombination genes. This induction is cell-cycle independent as it was
observed in asynchronous cultures and cells blocked in G1 or G2/M" [PMID:8670896], and
"efficient DDR induction requires all the above-mentioned checkpoint genes"
[PMID:9564050]. Mechanistically this runs through the Mec1→Rad9→Rad53→Dun1 kinase cascade
and Crt1 derepression, so Rad9's contribution to `GO:0045944 positive regulation of
transcription by RNA polymerase II` is upstream signalling rather than transcriptional
work; non-core.

The same indirectness applies to repair itself. rad9Δ cells are "sensitive to X- and UV
irradiation, and defective for cell cycle arrest after DNA damage" [PMID:2247073] and are
one of several epistasis groups needed to repair Top1 damage [PMID:16219777], and
inducible NER requires RAD9: "No inducible repair was observed in rad9, rad24, rad16 and
rad26 cells, indicating two checkpoint genes RAD9 and RAD24, the global repair gene RAD16
and the transcription coupled repair gene RAD26 are essential for inducible NER"
[PMID:11267834]. But Rad9 performs no repair chemistry, and the cloning paper makes the
point explicitly: "The rad9 delta mutation does not affect the frequency of spontaneous or
UV-induced mutation and recombination, suggesting that RAD9 is not directly involved in
mutagenic or recombinational repair processes" [PMID:2664461]. An `involved_in` row is a
participation claim, so all five `GO:0006281 DNA repair` rows are re-pointed to `GO:0006282
regulation of DNA repair`, matching the two specific repair rows that go to `GO:2000819` and
`GO:2000779`. `GO:0006282` stays out of `core_functions` because its child `GO:2000779` is
already there.

## The IBA rows and the PANTHER tree

`just phylo yeast RAD9` puts all six IBA rows on the same PAINT node: PTN001809041, the
root of PTHR15321 at Eukaryota (72 leaves, 65 species), with RAD9 9 steps below it across
0 duplications [file:yeast/RAD9/RAD9-phylo.yaml]. Reading them one by one:

- `GO:0000077` DNA damage checkpoint signaling — RAD9 is **itself a seed** (SGD:S000002625
  together with CGD:CAL0000186283), and it is inside the clade the seeds span. Sound, core.
- `GO:0045944` positive regulation of transcription by RNA Pol II — also self-seeded, with
  human TP53BP1; the yeast evidence is the DDR regulon, which is indirect. Non-core.
- `GO:0005634` nucleus and `GO:0035861` site of double-strand break — seeded from metazoan
  53BP1 orthologs, but both are independently established for Rad9 in yeast (constitutive
  chromatin association, ChIP-seq spreading around an HO break). Keep.
- `GO:0097680` double-strand break repair via classical nonhomologous end joining — seeded
  from human TP53BP1 **alone**, and asserted at the family root, i.e. for all eukaryotes.
  The 53BP1 cNHEJ role runs through RIF1-shieldin and the Ku-DNA-PKcs-LIG4 pathway; budding
  yeast has no DNA-PKcs and no shieldin, its cNHEJ factors are Yku70/80, Dnl4-Lif1, Nej1
  and MRX, and SGD has never annotated RAD9 to an end-joining term. What Rad9 does do is
  bias end processing, which "affects the initiation of resection and the balance between
  non-homologous end joining and homologous recombination events in sae2Δ cells"
  [PMID:26490958] — a regulatory influence on pathway choice, not participation in the
  joining reaction. Marked as over-annotated rather than removed, because that
  pathway-choice effect means the term is not simply unrelated; the honest statement is
  that no yeast evidence places Rad9 in the cNHEJ machinery.
- `GO:0140005` histone H4K20me2 reader activity — the seeds are human and mouse 53BP1, and
  the reading is refuted directly on the yeast protein [PMID:17726056]. Removed.

## Open questions / gaps

- Which modification (if any) the Rad9 Tudor module reads in vivo, given that it binds DNA
  rather than H3K79me2 peptides in vitro while H3K79 methylation is genetically required.
- Whether GO should have a negative child of `GO:1903775`, and a γH2A/H2A-S129ph reader
  term, so the two best-characterised Rad9 activities can be stated at the right grain.
