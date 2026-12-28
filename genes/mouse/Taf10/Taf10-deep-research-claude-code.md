---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-27T17:10:21.455543'
end_time: '2026-12-27T17:13:29.913466'
duration_seconds: 188.46
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: mouse
  gene_id: Taf10
  gene_symbol: Taf10
  uniprot_accession: Q8K0H5
  protein_description: 'RecName: Full=Transcription initiation factor TFIID subunit
    10; AltName: Full=Transcription initiation factor TFIID 30 kDa subunit; Short=TAF(II)30;
    Short=TAFII-30; Short=TAFII30; Short=mTAFII30;'
  gene_info: Name=Taf10; Synonyms=Taf2h, Tafii30;
  organism_full: Mus musculus (Mouse).
  protein_family: Belongs to the TAF10 family. .
  protein_domains: TAF10. (IPR003923); TAF10 (PF03540)
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-haiku-5-5
  - claude-opus-5-6
  web_search_requests: 11
  num_turns: 42
  total_cost_usd: 1.9619623050000001
  session_id: 4b87d977-605b-4447-9de1-26b4ee805e80
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - mcp__plugin_bio-research_pubmed__get_article_metadata
  - mcp__plugin_bio-research_pubmed__search_articles
  assistant_text_blocks: 2
citation_count: 27
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q8K0H5
- **Protein Description:** RecName: Full=Transcription initiation factor TFIID subunit 10; AltName: Full=Transcription initiation factor TFIID 30 kDa subunit; Short=TAF(II)30; Short=TAFII-30; Short=TAFII30; Short=mTAFII30;
- **Gene Information:** Name=Taf10; Synonyms=Taf2h, Tafii30;
- **Organism (full):** Mus musculus (Mouse).
- **Protein Family:** Belongs to the TAF10 family. .
- **Key Domains:** TAF10. (IPR003923); TAF10 (PF03540)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "Taf10" matches the protein description above**
2. **Verify the organism is correct:** Mus musculus (Mouse).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'Taf10' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **Taf10** (gene ID: Taf10, UniProt: Q8K0H5) in mouse.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

PubMed tools were declined, so I'll use the repo's cached publications plus web sources.

I've finished gathering sources, so here is the report.

# Mouse Taf10 (UniProt Q8K0H5): functional research report

## 1. Identity check and evidence base

**The target is correct.** *Taf10* (synonyms *Taf2h*, *Tafii30*; MGI:1346320) encodes the 218-residue mouse TFIID subunit 10. It belongs to the TAF10 family (IPR003923, PF03540) [1]. The literature under "TAF10", "TAFII30" and "TAF(II)30" describes this same protein, and I found no competing gene with the symbol in mouse.

**Human data transfer well.** In the PANTHER family alignment, mouse and human TAF10 are 98% identical over the 117 aligned residues, and both are 218 residues long [2]. Human-cell or recombinant-human evidence is flagged below.

**What I read:**
- Full text or long extracts: refs 3, 4, 5, 10, 11, 12, 15.
- Abstract, or abstract plus secondary description: most others. These are marked † in the reference list.
- PubMed tools were unavailable, so this is not an exhaustive search.

## 2. Summary

- **Primary function:** TAF10 is a non-catalytic histone-fold protein that acts as a structural and assembly subunit. It is neither an enzyme nor a transporter.
- **Complexes:** It is shared by two RNA polymerase II (Pol II) machineries, the general transcription factor TFIID and the co-activator SAGA.
- **Mechanism:** It pairs with TAF8 or TAF3 in TFIID, and with SUPT7L in SAGA. It stabilises TAF8 and SUPT7L, and both complexes fail to assemble properly without it.
- **Location:** It acts in the nucleus, at promoters. Early assembly steps occur in the cytoplasm.
- **Requirement:** It is essential for early embryogenesis. However, many genes continue to be transcribed after acute loss, so the requirement depends on cell type and developmental stage.

## 3. Molecular function

### 3.1 A histone-fold interface, not an enzyme

TAF10 "does not exhibit any enzymatic activity but serves as an interface allowing interaction with other TAFs" [3]. The histone-fold domain lies at the C-terminus [5], and the N-terminal region is described as unstructured [3].

| Partner | Complex | Evidence |
|---|---|---|
| TAF8 | TFIID, lobe B | Recombinant human complexes; crystallography of the pair; cryo-EM modelling [6, 7, 8] |
| TAF3 | TFIID, lobe A | Mouse TAF3 cloned and shown to be a TFIID component; its histone fold selectively pairs with human TAF10 [9]; lobe A architecture [6, 8] |
| SUPT7L (SPT7L/ST65G) | SAGA | Partner in mammalian cells [3, 13]; the equivalent yeast Taf10–Spt7 pair is seen by cryo-EM [14] |

- **TFIID:** TAF10 is present in both lobes A and B, pairing with TAF3 in one and TAF8 in the other [6, 8].
- **TAF8–TAF10 crystal structure:** The two histone folds adopt a non-canonical arrangement [7].
- **SAGA:** In yeast, Taf10–Spt7 is one of the pairs forming a histone-octamer-like core, alongside Taf6–Taf9, Taf12–Ada1 and Spt3 [14]. Applying this to mouse is an inference from conservation.

### 3.2 A role in building the complexes

**Co-translational pairing.** Fully synthesised TAF10 binds nascent TAF8 as it emerges from the ribosome. This was shown mainly in HeLa cells, and endogenous TAF10 gave nearly identical results in mouse embryonic stem cells (ESCs) [5]. Disrupting the TAF8 histone fold almost abolished the effect [5].

**Joining the larger complex.**
- TAF8 is required for TAF10 to enter a seven-TAF core complex [13].
- A region of human TAF8 (residues 117–140) anchors the TAF8–TAF10 pair to the five-TAF core [6].
- A TAF2–TAF8–TAF10 module forms in the cytoplasm, and TAF8 nucleates it [7].
- A 2023 study found that TAF10 immunoprecipitation enriches *TAF1* mRNA in a puromycin-sensitive way. It proposed that nascent TAF1 is a cytoplasmic landing platform for preassembled submodules [16].

**Partner stability.**
- Deleting *Taf10* in mouse ESCs sharply reduced TAF8 protein, whereas deleting *Taf8* did not reduce TAF10 [5]. *Taf8* mRNA also fell, so the loss is not purely post-translational.
- TAF10 depletion also eliminated SUPT7L [4].

### 3.3 Consequences for TFIID and SAGA

- **Mouse embryo:** Immunoprecipitation–mass spectrometry showed that TBP is mostly disengaged from TFIID in *Taf10* mutants. SAGA assembly also fails, with no residual canonical SAGA detected in the SUPT3 immunoprecipitate [3].
- **Mouse ESCs:** TAF10 depletion leaves a minimal core-TFIID. SAGA is not assembled [4].
- **Hepatocytes:** TFIID dissociates into individual components [17].
- **F9 cells:** Only partially formed TFIID remains, while TBP and other TAFs stay at normal levels [10].

**Which complex explains the phenotype?** In ESCs, removing SUPT7L (and therefore SAGA) did not worsen the phenotype of TAF7 loss. The authors conclude that the severity of TAF10 loss relative to TAF7 loss reflects TFIID disruption, not SAGA disruption [4].

## 4. Pathway: Pol II transcription initiation

TFIID is the first general factor to bind the promoter and nucleates the pre-initiation complex (PIC) [4]. SAGA is a co-activator that acetylates histones at promoters and deubiquitylates H2B in gene bodies [3]. TAF10 supports both complexes structurally. The acetyltransferase activity belongs to GCN5/PCAF, not TAF10.

**Acute depletion in mouse ESCs** (Hisler et al., 2024) [4]:
- TBP remained at most promoters, with only 16 differential TBP peaks.
- Nascent transcription was maintained at most genes at day 3.
- Pol II at transcription start sites fell strongly, and pausing was reduced.
- Some genes, such as *Hes1*, lost both TBP and Pol II and were downregulated.
- By day 6, viability had fallen about 2-fold and apoptosis had risen about 2-fold.

The authors conclude that partial TFIID can sustain initiation, but cannot replace holo-TFIID over several divisions or through development [4].

**Conflicting evidence.** Mohan et al. reported undetectable transcription in *Taf10*-null blastocyst-stage cells [10]. Later work found largely preserved transcription in the presomitic mesoderm, adult liver and ESCs [3, 4, 17]. Differences in cell type and in time since deletion are plausible explanations, and the second is raised by the authors themselves [3].

### Contacts with activators

- **GATA1:** TAF10 interacts directly with GATA1. TAF10 is enriched at the *GATA1* locus in human fetal erythroid cells [11].
- **Estrogen receptor:** Human TAF10 interacts with the receptor's AF-2-containing region. An anti-TAF10 antibody blocked AF-2 stimulation without affecting basal transcription [18]. This is human in vitro evidence, and I found no mouse confirmation.
- **ERCC1–XPF:** Tagged mouse ERCC1 pulled down TAF10 with other TFIID subunits. ERCC1–XPF promoter signals were lost in *Taf10*-null liver [12]. This supports an association with TFIID, not necessarily direct TAF10 binding.

## 5. Regulation by lysine modification

- **Methylation:** SETD7 (SET9) monomethylates TAF10 at one lysine in loop 2 of the histone fold. This increases its affinity for Pol II and potentiates some, but not all, TAF10-dependent genes. The functional tests used *Taf10*-null F9 cells [19].
- **Recognition motif:** SETD7 recognises a K/R–S/T/A motif before the target lysine, as shown by a structure with a TAF10 peptide [20]. In mouse this corresponds to residues 187–189 (K-S-K), with Lys189 modified [1].
- **Oxidation:** LOXL2 oxidises methylated TAF10 and releases it from promoters. In ESCs this inactivates pluripotency genes [21].

*Curation note:* UniProt's feature table lists experimental **tri**methylation at Lys189, citing the LOXL2 paper, while its text describes SETD7 **mono**methylation by similarity [1]. These are separate claims and should not be merged.

## 6. Localization

- **Nucleus:** Endogenous TAF10 is ubiquitous in cell nuclei of the embryo in the stages examined around E8–E9.5. The signal is lost in the knockout, which confirms specificity [3].
- **Promoter chromatin:** TAF10 is detected at TBP-bound promoters in ESCs, and this signal decreases on depletion [4]. It is also found on liver promoters [12].
- **Cytoplasm (transient):** TAF10 lacks its own nuclear localization signal. It needs TAF8, TAF3 or SUPT7L for import. Exogenous TAF10 alone stays largely cytoplasmic in human cells [22].
- **Import route:** Importin-β binding in vitro depended on co-expressed TAF8 or TAF3, but not SUPT7L [22]. A TAF2–TAF8–TAF10–importin α1 particle has also been described [7].
- **Male germ cells:** A cytoplasm-to-nucleus shift occurs naturally during differentiation [22]. TAF10 is strongly expressed in early spermatocytes and downregulated in haploid cells [23].

The cytoplasmic pool is best read as an assembly and import intermediate, not a second site of action.

## 7. Genetic evidence in mouse

| System | Result | Ref |
|---|---|---|
| Germline null | Lethal around implantation. Inner cell mass fails to survive; trophoblast is viable | [10] |
| F9 cells, null | G1/G0 arrest, reduced cyclin E, apoptosis; rescued by human TAF10. Retinoic acid prevented death | [24] |
| Mesoderm (T-Cre) | Limb buds absent and lateral plate altered. Cyclic transcription and early somitogenesis persist, followed by growth arrest | [3] |
| Fetal liver | Most hepatocyte-specific genes reduced; liver organogenesis defective | [17] |
| Adult liver | Fewer than 5% of active genes affected | [17] |
| Liver-specific null, postnatal | Growth failure from the second week; over 50% lower body weight at P30; death at about P35 | [12] |
| Erythroid (EpoR-Cre) | Differentiation block, severe anaemia, death by E13.5; GATA1 targets including *Gata1* deregulated | [11] |
| Fetal epidermis | Impaired terminal differentiation and skin barrier | [25] |
| Adult epidermis | No detectable effect on homeostasis, UV response or wound repair | [25] |

**Interpretation.** TAF10 is needed most when new gene programmes are being switched on. Tatarakis et al. concluded that TFIID is required for initial activation or postnatal repression of genes, but is dispensable for maintaining ongoing transcription [17]. The developmental phenotypes are therefore best treated as downstream effects of a general transcription defect, not as dedicated developmental functions.

## 8. Evolutionary evidence

TAF10 is conserved across eukaryotes. The PANTHER family has 115 members in 90 species, and its functional annotations are placed at the eukaryotic root [2]. Identity to the mouse aligned region is about 52–59% for the two *Drosophila* proteins, 45% for fission yeast and 36% for budding yeast [2]. Yeast TFIID and SAGA also share Taf10 [14], which supports the dual-complex role being ancestral.

## 9. Disease relevance

I found no established TAF10-specific Mendelian disease, though my search was limited. Variants in its partners are informative:
- **TAF8:** A homozygous splice variant was reported in a patient with intellectual disability, and further patients have since been described [26].
- **SUPT7L:** Compound heterozygous variants were linked in 2024 to a disorder with generalised lipodystrophy and progeroid features [27].

## 10. Implications for GO annotation

**Well supported as core:**
- RNA polymerase II general transcription initiation factor activity, as a contribution to TFIID.
- An adaptor or structural role within the complexes.
- TFIID complex, SAGA complex and nucleus.
- Pol II PIC assembly and transcription initiation.

**Treat with caution:**
- **Histone acetyltransferase activity:** This belongs to the complex's catalytic subunit. TAF10 has no enzymatic activity [3].
- **DNA binding:** I found no evidence of intrinsic sequence-specific binding. Promoter occupancy by chromatin assays is equally consistent with recruitment as part of TFIID. The paper behind the existing annotation [17] was available to me only as an abstract.
- **Somitogenesis:** The source paper concludes that the TAF10-containing complexes are dispensable for early somitogenesis [3].
- **Apoptosis, G1/S transition, liver and limb development:** These are probably consequences of losing a general factor.
- **Cytoplasm:** This reflects assembly and import.

## 11. Open questions

1. Does TAF10 pair with SUPT7L co-translationally, as it does with TAF8? The current evidence is loss of SUPT7L protein, not direct observation.
2. Do TAF10-lacking TFIID complexes have physiological roles? About half of HeLa TFIID was reported to lack TAF10 [3, 18], but such complexes are much rarer in mouse F9 cells [3].
3. How does TAF10 support Pol II pausing, directly or through holo-TFIID integrity?
4. Why are the lateral plate, inner cell mass and erythroid lineages more sensitive than paraxial mesoderm, trophoblast or adult tissues?
5. How much do the GATA1 and lysine-modification mechanisms contribute in vivo? A point mutant that preserves assembly would test this.

## References

† = abstract, search extract or secondary description only.

1. UniProtKB Q8K0H5, TAF10_MOUSE, entry version 170 (4 Nov 2026). https://www.uniprot.org/uniprotkb/Q8K0H5
2. PANTHER 19.0, family PTHR21242; repository-derived file `genes/mouse/Taf10/Taf10-phylo.yaml`.
3. Bardot P, et al. The TAF10-containing TFIID and SAGA transcriptional complexes are dispensable for early somitogenesis in the mouse embryo. *Development* (Oct 2017). PMID:28893950. https://doi.org/10.1242/dev.146902
4. Hisler V, et al. RNA polymerase II transcription initiation in holo-TFIID-depleted mouse embryonic stem cells. *Cell Rep* (Oct 2024). PMID:39352809. https://doi.org/10.1016/j.celrep.2024.114791
5. Co-translational assembly of mammalian nuclear multisubunit complexes. *Nat Commun* (2019). PMID:30988355. https://pmc.ncbi.nlm.nih.gov/articles/PMC6465333
6. TAF8 regions important for TFIID lobe B assembly or for TAF2 interactions. PMID:34634302. https://pubmed.ncbi.nlm.nih.gov/34634302/ (sentence extracts read)
7. † Trowitzsch S, et al. Cytoplasmic TAF2–TAF8–TAF10 complex provides evidence for nuclear holo-TFIID assembly from preformed submodules. *Nat Commun* (Jan 2015). PMID:25586196. https://pmc.ncbi.nlm.nih.gov/articles/PMC4309443
8. Structure of human TFIID and mechanism of TBP loading onto promoter DNA. PMID:30442764. https://pmc.ncbi.nlm.nih.gov/articles/PMC6446905 (sentence extracts read)
9. † Gangloff YG, et al. *Mol Cell Biol* (Aug 2001). PMID:11438666. https://doi.org/10.1128/MCB.21.15.5109-5121.2001
10. Mohan WS, et al. TAF10 (TAF(II)30) is necessary for TFIID stability and early embryogenesis in mice. *Mol Cell Biol* (2003). PMID:12773572. https://pmc.ncbi.nlm.nih.gov/articles/PMC156135
11. Papadopoulos P, et al. TAF10 interacts with the GATA1 transcription factor and controls mouse erythropoiesis. *Mol Cell Biol* (Jun 2015). PMID:25870109. https://doi.org/10.1128/MCB.01370-14
12. Kamileri I, et al. Defective transcription initiation causes postnatal growth failure in a mouse model of NER progeria. *PNAS* (Feb 2012). PMID:22323595. https://doi.org/10.1073/pnas.1114941109
13. † Demény MA, et al. Identification of a small TAF complex and its role in the assembly of TAF-containing complexes. *PLoS One* (Mar 2007). PMID:17375202. https://doi.org/10.1371/journal.pone.0000316
14. Wang H, et al. Structure of the transcription coactivator SAGA. *Nature* (Jan 2020). PMID:31969703. https://doi.org/10.1038/s41586-020-1933-5 (sentence extracts read)
15. Hisler V, et al. RNA polymerase II transcription with partially assembled TFIID complexes. *bioRxiv* preprint of ref 4 (Nov 2023). PMID:38076793. https://doi.org/10.1101/2023.11.27.567046 (listed for provenance; claims cite ref 4)
16. † Bernardini A, et al. Hierarchical TAF1-dependent co-translational assembly of the basal transcription factor TFIID. *Nat Struct Mol Biol* (Jun 2023). PMID:37386215. https://doi.org/10.1038/s41594-023-01026-3
17. † Tatarakis A, et al. Dominant and redundant functions of TFIID involved in the regulation of hepatic genes. *Mol Cell* (Aug 2008). PMID:18722179. https://doi.org/10.1016/j.molcel.2008.07.013
18. † Jacq X, et al. Human TAFII30 is present in a distinct TFIID complex and is required for transcriptional activation by the estrogen receptor. *Cell* (Oct 1994). PMID:7923369. https://doi.org/10.1016/0092-8674(94)90404-9
19. † Kouskouti A, et al. Gene-specific modulation of TAF10 function by SET9-mediated methylation. *Mol Cell* (Apr 2004). PMID:15099517. https://doi.org/10.1016/S1097-2765(04)00182-0
20. † Couture JF, et al. Structural basis for the methylation site specificity of SET7/9. PMID:16415881. https://doi.org/10.1038/nsmb1045
21. † Iturbide A, et al. LOXL2 oxidizes methylated TAF10 and controls TFIID-dependent genes during neural progenitor differentiation. *Mol Cell* (Jun 2015). PMID:25959397. https://doi.org/10.1016/j.molcel.2015.04.012
22. † Soutoglou E, et al. The nuclear import of TAF10 is regulated by one of its three histone fold domain-containing interaction partners. *Mol Cell Biol* (May 2005). PMID:15870280. https://doi.org/10.1128/MCB.25.10.4092-4104.2005
23. † Pointud JC, et al. *J Cell Sci* (May 2003). PMID:12665565. https://doi.org/10.1242/jcs.00391
24. † Metzger D, et al. Mammalian TAF(II)30 is required for cell cycle progression and specific cellular differentiation programmes. *EMBO J* (Sep 1999). PMID:10469660. https://doi.org/10.1093/emboj/18.17.4823
25. † Indra AK, et al. TAF10 is required for the establishment of skin barrier function in foetal, but not in adult mouse epidermis. *Dev Biol* (Sep 2005). PMID:16039642. https://doi.org/10.1016/j.ydbio.2005.05.043
26. † TAF8 patient reports: first case, https://pmc.ncbi.nlm.nih.gov/articles/PMC5985725; further patients, "Mutations in TAF8 cause a neurodegenerative disorder", https://discovery.ucl.ac.uk/id/eprint/10153123/
27. † SUPT7L variants with generalised lipodystrophy and progeroid features. *Hum Genet* (2024). https://link.springer.com/article/10.1007/s00439-024-02669-y

## Citations

1. https://www.uniprot.org/uniprotkb/Q8K0H5
2. https://doi.org/10.1242/dev.146902
3. https://doi.org/10.1016/j.celrep.2024.114791
4. https://pmc.ncbi.nlm.nih.gov/articles/PMC6465333
5. https://pubmed.ncbi.nlm.nih.gov/34634302/
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC4309443
7. https://pmc.ncbi.nlm.nih.gov/articles/PMC6446905
8. https://doi.org/10.1128/MCB.21.15.5109-5121.2001
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC156135
10. https://doi.org/10.1128/MCB.01370-14
11. https://doi.org/10.1073/pnas.1114941109
12. https://doi.org/10.1371/journal.pone.0000316
13. https://doi.org/10.1038/s41586-020-1933-5
14. https://doi.org/10.1101/2023.11.27.567046
15. https://doi.org/10.1038/s41594-023-01026-3
16. https://doi.org/10.1016/j.molcel.2008.07.013
17. https://doi.org/10.1016/0092-8674(94
18. https://doi.org/10.1016/S1097-2765(04
19. https://doi.org/10.1038/nsmb1045
20. https://doi.org/10.1016/j.molcel.2015.04.012
21. https://doi.org/10.1128/MCB.25.10.4092-4104.2005
22. https://doi.org/10.1242/jcs.00391
23. https://doi.org/10.1093/emboj/18.17.4823
24. https://doi.org/10.1016/j.ydbio.2005.05.043
25. https://pmc.ncbi.nlm.nih.gov/articles/PMC5985725
26. https://discovery.ucl.ac.uk/id/eprint/10153123/
27. https://link.springer.com/article/10.1007/s00439-024-02669-y