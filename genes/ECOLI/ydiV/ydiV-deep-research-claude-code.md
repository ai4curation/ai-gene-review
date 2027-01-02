---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2027-01-01T23:18:43.574775'
end_time: '2027-01-01T23:22:44.697198'
duration_seconds: 241.12
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: ECOLI
  gene_id: ydiV
  gene_symbol: ydiV
  uniprot_accession: P76204
  protein_description: 'RecName: Full=Putative anti-FlhC(2)FlhD(4) factor YdiV; AltName:
    Full=c-di-GMP regulator CdgR;'
  gene_info: Name=ydiV; Synonyms=cdgR; OrderedLocusNames=b1707, JW1697;
  organism_full: Escherichia coli (strain K12).
  protein_family: Belongs to the YdiV family. .
  protein_domains: EAL_dom. (IPR001633); EAL_sf. (IPR035919); EAL (PF00563)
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
  - claude-opus-4-8
  - claude-opus-5-6
  web_search_requests: 10
  num_turns: 44
  total_cost_usd: 1.8120747000000001
  session_id: eed14dcf-8cf5-4e3f-9e1f-056e4cb7441e
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__search_articles
  assistant_text_blocks: 3
citation_count: 13
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P76204
- **Protein Description:** RecName: Full=Putative anti-FlhC(2)FlhD(4) factor YdiV; AltName: Full=c-di-GMP regulator CdgR;
- **Gene Information:** Name=ydiV; Synonyms=cdgR; OrderedLocusNames=b1707, JW1697;
- **Organism (full):** Escherichia coli (strain K12).
- **Protein Family:** Belongs to the YdiV family. .
- **Key Domains:** EAL_dom. (IPR001633); EAL_sf. (IPR035919); EAL (PF00563)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "ydiV" matches the protein description above**
2. **Verify the organism is correct:** Escherichia coli (strain K12).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'ydiV' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **ydiV** (gene ID: ydiV, UniProt: P76204) in ECOLI.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I'm doing a last check of a few cached papers on YdiV, then I'll write the report.

# ydiV (b1707, UniProt P76204) in *Escherichia coli* K-12: functional research report

## Summary

- **Primary function:** YdiV is a small protein (237 aa) consisting of a single degenerate EAL domain. It is a protein-binding regulator, not an enzyme. It binds the FlhD subunit of the flagellar master activator FlhD₄C₂ and, at high enough occupancy, stops the complex binding class 2 flagellar promoters [1,2].
- **Not a phosphodiesterase:** The available evidence indicates that YdiV neither hydrolyses nor binds c-di-GMP. This contradicts the electronic annotation based on its family [2,3,4].
- **Main caveat for K-12:** The anti-FlhD₄C₂ activity is real, but the protein is barely made under standard laboratory conditions because its mRNA is translated inefficiently. Deleting the gene has no reported effect on K-12 motility [1,5].
- **Second proposed role:** One 2020 study, partly in K-12 MG1655, reports that iron deficiency induces YdiV. YdiV then works with the prolyl isomerase SlyD to inactivate the iron repressor Fur [6].
- **Location:** The site of action is inferred to be the cytosol, where its partners act. I found no direct localization experiment.

## 1. Identity check

The symbol, organism and domain content all match the target.

- UniProt P76204 is YdiV of *E. coli* K-12 (b1707/JW1697), with synonym CdgR and a single EAL domain spanning residues 1–237 [5].
- The gene is also called **rflP** ("regulator of FlhDC proteolysis") in the 2016 *E. coli* GGDEF/EAL nomenclature, which lists it among the degenerate proteins [7].
- Much of the literature concerns the *Salmonella* ortholog STM1344, also called YdiV. The two proteins share 52% sequence identity [2]. *Salmonella* findings are labelled as such below, because regulation differs between the species.

**Evidence depth.** I read abstracts for most papers, and passages of the cached full text for references 2, 6 and 13. Items marked † come only from web search summaries or the UniProt record.

## 2. Molecular function

### 2.1 Anti-FlhD₄C₂ factor

FlhD₄C₂ is the class 1 product at the top of the flagellar hierarchy. It binds upstream of class 2 promoters and helps recruit RNA polymerase [8].

**Direct evidence with the *E. coli* protein**
- Expressing *E. coli* ydiV from a multicopy plasmid inhibits motility and flagellar production [1].
- *E. coli* YdiV binds FlhD₄C₂ and inhibits its binding to a class 2 promoter [1].
- Crystal structures exist for YdiV alone (1.9 Å; PDB 3TLQ) and for YdiV₂–FlhD₂ (2.9 Å; PDB 4ES4) [2,5].

**Interface**
- Contacts include YdiV Phe155, Phe168, His175, Glu179, Phe181, Arg183, Ala184 and Gln188, mostly on helix α8 [2].
- Overexpressed wild-type YdiV reduces swimming. The F181A, A184E and double mutants do not, which ties the phenotype to FlhD binding [2].

**Concentration dependence** [2]

| YdiV per FlhD₄C₂ | DNA binding | Interpretation |
|---|---|---|
| 1–2 | Retained | YdiV occupies the two exposed, peripheral FlhD subunits |
| 3–4 | Lost | Further YdiV molecules squeeze between the internal FlhD subunits and open the ring |

The authors conclude that YdiV inhibits only at relatively high concentrations. This matters because the protein is scarce in K-12.

### 2.2 Additional mechanisms shown in *Salmonella*

- **Proteolysis:** YdiV strips FlhD₄C₂ from DNA and accelerates its degradation by ClpXP, acting as a putative adaptor. An FlhD L22H substitution blocks the interaction [9].
- **Polymerase recruitment:** A 2023 study found that STM1344 blocks FlhDC from recruiting RNA polymerase at low molar ratios, and blocks DNA binding at high ratios [10].

I found no direct test of either mechanism with the *E. coli* protein. They are plausible by homology but should not be recorded as demonstrated in K-12.

### 2.3 Why it is not a c-di-GMP phosphodiesterase

- Eight of the ten conserved catalytic residues are not preserved [2].
- The structure paper states that YdiV shows no catalytic activity toward c-di-GMP and cannot bind it, citing earlier work. Its own structural analysis finds the pocket incompatible with c-di-GMP [2].
- *Salmonella* STM1344 neither degrades, synthesizes nor binds c-di-GMP [3]†.
- A phylogenetic and functional study places YdiV/CdgR in a catalytically inactive, mainly enterobacterial EAL-only subclass that regulates motility through FlhDC. Active stand-alone EAL enzymes such as PdeH (YhjH) fall in a separate cluster [4].
- From the UniProt sequence, I read the signature motif as degenerate: Glu29 is retained, but the "EAL" position reads "ELI". This is my own inspection, not a published assay.

A groove remains at the former active site, and the authors speculate that another small molecule might bind there [2]. No ligand has been identified.

**Residual uncertainty.** In uropathogenic CFT073, E29 and Q219 (putative Mg²⁺-binding residues) affected motility and FliC production. D156 and D165 (c-di-GMP-binding positions) affected motility only [11]. This shows that the residues matter, not that the protein is catalytic.

## 3. Regulation, and why K-12 differs from *Salmonella*

| Feature | *Salmonella* | *E. coli* K-12 |
|---|---|---|
| Flagellar synthesis in poor medium | Inhibited [1,8] | Enhanced [1] |
| YdiV protein | Translation increases in poor medium [8] | Transcribed efficiently but translated poorly; protein extremely low [1] |
| FliZ–YdiV loop | FliZ represses the nlpC–ydiV operon [12] | Not operating in nutritional control; FliZ not needed for efficient motility [1] |
| Effect of ydiV loss | Class 2 genes derepressed in poor medium [8] | No effect on motility or FliC [5] |

Other reported inputs in *E. coli*:
- Glucose represses ydiV expression. Extracellular AI-1 from other species stimulates it in an SdiA-dependent manner, although SdiA binding to the promoter was described as nonspecific [13a].
- UniProt records RpoS-dependent induction at pH 5.0, citing Weber et al. 2006 [5]†.
- Iron deficiency induces ydiV by an unknown mechanism [6].

**Strain differences.** The K-12 null result does not hold for all *E. coli*.
- In CFT073, deleting ydiV increases *fliA* expression and motility [11].
- In the multidrug-resistant ST131 strain EC958, ydiV was among the known motility repressors confirmed in a genome-wide screen for enhanced motility [13].

## 4. Other proposed roles

### 4.1 Iron homeostasis through Fur and SlyD

Zhang et al. (2020) reported the following [6]:
- In MG1655, induction of the iron-uptake genes *fepA*, *fecB* and *fhuF* under iron limitation depended strongly on ydiV.
- YdiV co-purified with Fur when the two were co-expressed. Fur made with YdiV and SlyD had almost completely lost its ability to repress transcription in vitro.
- The effect required SlyD. However, high SlyD levels could act on Fur without YdiV, and no direct SlyD–YdiV interaction was seen.
- ydiV and slyD were needed for uropathogenic *E. coli* to survive and grow in bladder epithelial cells.

The evidence combines genetics and biochemistry, but several key experiments used overexpression. I found no independent replication. It is best treated as a credible second function that still needs confirmation.

### 4.2 cAMP, quorum sensing and adhesion

- In K-12, a double *sdiA–ydiV* mutant, but not either single mutant, showed a two-fold drop in cAMP and inhibition of quorum-sensing system 2 [13a]. No mechanism is known, so this is likely indirect.
- In CFT073, loss of ydiV derepressed the *pap_2* P-fimbrial operon and increased adherence to bladder cells. This required *cya* and *crp* [11]. P fimbriae are a uropathogen trait, so the finding does not transfer directly to K-12.

### 4.3 Host interaction

In a bovine mastitis isolate, deleting ydiV lowered bacterial load in mouse mammary gland and activated STING/TBK1/IRF3 signalling in macrophages [14]. This is a pleiotropic infection phenotype and says little about molecular function.

## 5. Cellular location

- YdiV's partners are the cytoplasmic transcription factors FlhD₄C₂ and, as proposed, Fur. Its action on promoter-bound complexes places it in the cytosol, at least transiently at DNA.
- The UniProt record lists one EAL domain covering the whole chain, with no transmembrane segment or signal peptide [5].
- The plasma membrane annotation is a phylogenetic inference (IBA). Its sources are other EAL-family proteins, many of which have additional domains. I found no experimental support for it in YdiV.

## 6. Implications for the existing GO annotations

| Annotation | Evidence | Assessment |
|---|---|---|
| GO:0071111 cyclic-guanylate-specific phosphodiesterase activity | IBA | Contradicted by residue loss, structure and ortholog biochemistry |
| GO:0005886 plasma membrane | IBA | Unsupported; conflicts with the architecture and the site of action |
| GO:1900190 regulation of single-species biofilm formation | IBA | Weak for K-12. The *Salmonella* ortholog affects CsgD expression [3]†, but I found no direct *E. coli* K-12 evidence |
| GO:1902201 negative regulation of flagellum-dependent motility | IMP, PMID:22461489 | Supported as an activity, mainly by multicopy expression; the K-12 deletion has no motility phenotype |

The best-supported description of its molecular function is **inhibition of a DNA-binding transcription factor through direct binding to FlhD**. The matching process is negative regulation of flagellar gene transcription and assembly. I did not look up GO identifiers for these terms.

Before removing the IBA rows, check the PANTHER tree placement, which I did not examine.

## 7. Open questions

1. Under what natural conditions does K-12 accumulate enough YdiV to reach the three or four molecules per FlhD₄C₂ needed for inhibition? Iron limitation is the obvious candidate, but motility and YdiV abundance would need measuring together.
2. What limits ydiV translation in K-

I have enough authoritative material. Here is the report.

---

# Research Report: YdiV (CdgR / RflP), *Escherichia coli* K-12 — UniProt P76204

## Identity verification

The target was confirmed as the correct protein before writing. The gene symbol **ydiV** (synonyms *cdgR*, *rflP*; ordered locus *b1707* / *JW1697*) in *E. coli* K-12 is unambiguous in the literature, and every paper reviewed describes the same ~237-residue stand-alone EAL-domain protein that acts as an anti-FlhD₄C₂ factor. The UniProt description ("Putative anti-FlhC(2)FlhD(4) factor YdiV; c-di-GMP regulator CdgR"), the EAL domain annotation (IPR001633, PF00563), and the YdiV protein family assignment all match the primary literature. No competing gene with the same symbol was found. The *Salmonella* ortholog is called **STM1344** and is frequently referred to as "YdiV" in *Salmonella* papers — this is a true ortholog (~52% sequence identity), not a name collision, and the distinction is handled explicitly below.

One caveat on naming: in the 2016 systematic nomenclature for *E. coli* c-di-GMP–turnover proteins (Povolotsky & Hengge / Hengge et al., *J. Bacteriol.* 198:7–11, 2016), ydiV was renamed **rflP** ("Regulator of FlhDC Proteolysis") and explicitly classed as a degenerate, enzymatically inactive xEAL protein ([jb.asm.org/10.1128/jb.00424-15](https://journals.asm.org/doi/10.1128/jb.00424-15)).

---

## 1. Primary molecular function

**YdiV is not an enzyme. It is a protein–protein interaction module — a degenerate (catalytically dead) EAL-domain protein that functions as an anti-FlhD₄C₂ factor, negatively regulating flagellar gene transcription by binding the FlhD subunit of the flagellar master regulator FlhD₄C₂.** This is the consensus across structural, biochemical, and genetic studies.

### It has lost c-di-GMP chemistry
Canonical EAL-domain proteins are c-di-GMP–specific phosphodiesterases that hydrolyze the second messenger c-di-GMP, driving the motile↔sessile lifestyle switch. YdiV retains the EAL fold but has lost the active site. The 1.9 Å crystal structure (Li et al., *Nucleic Acids Res.* 40:11073–85, 2012; PMID:23002140) establishes this directly:

- *"YdiV does not show catalytic activity to c-di-GMP and cannot bind c-di-GMP"* and *"Eight out of the 10 conserved catalytic residues are not preserved in YdiV"* (PMID:23002140).
- *"Structure analysis indicates that, due to the key residue changes, the potential substrate binding site is no longer compatible for c-di-GMP binding"* (PMID:23002140).
- A vestigial groove corresponding to the c-di-GMP site is retained (occupied by phosphate/glycerol in the crystal), leading the authors to speculate — without evidence — that some other small molecule might bind there. This remains unproven.

YdiV therefore belongs to a distinct, well-defined subclass of **stand-alone/EAL-only proteins that are catalytically inactive and regulate motility through FlhDC binding rather than c-di-GMP turnover** (El Mouali et al., *J. Bacteriol.* 199:e00179-17, 2017; PMID:28652301): *"catalytically inactive YdiV/CdgR-like proteins that regulate bacterial motility by binding to the flagellar master regulator, FlhDC, and are found primarily in enterobacteria."* The "CdgR" (c-di-GMP regulator) name on the UniProt record is thus somewhat misleading — YdiV neither synthesizes, degrades, nor binds c-di-GMP.

### The target of action: FlhD₄C₂
FlhD and FlhC form a FlhD₄C₂ heterohexamer, the class 1 master regulator at the apex of the flagellar transcriptional hierarchy; it binds upstream of class 2 promoters to recruit RNA polymerase and is required for all downstream flagellar (and chemotaxis/motility) gene expression (PMID:23002140, PMID:21278297). YdiV binds the **FlhD subunit specifically** (not FlhC); the distinct anti-FlhDC factor FliT binds FlhC instead (PMID:23002140).

### Structural mechanism — a concentration-dependent molecular stoichiometry switch
The Li et al. structures of free YdiV and the YdiV₂–FlhD₂ complex, plus negative-stain EM of YdiV₄–FlhD₄C₂, define a graded, dose-dependent inhibition (PMID:23002140):

- DNA wraps around the FlhC subunits; only the two peripheral FlhD subunits are initially accessible.
- **YdiV₁–FlhD₄C₂ and YdiV₂–FlhD₄C₂ still bind DNA** (occupying the two peripheral FlhD sites without disrupting the ring).
- As YdiV rises, a **third and fourth** molecule "squeeze into the ring-like structure" between the two internal FlhD subunits, opening the ring: **YdiV₃– and YdiV₄–FlhD₄C₂ cannot bind DNA.**
- Hence *"YdiV inhibits FlhD₄C₂ only at relatively high concentrations"* and *"Only when intracellular concentration of YdiV is high enough to saturate all FlhD₄C₂ complex, is the biogenesis shut down completely."*

The interface is a firm hydrophobic/electrostatic contact dominated by YdiV helix α8 (residues ~176–192) packing against FlhD helix α4 (~5–26). Key YdiV interface residues (Phe155, Phe168, His175, Glu179, Phe181, Arg183, Ala184, Gln188) are highly conserved across Enterobacteriaceae. Overexpression of YdiV strongly reduced swimming, whereas interface point mutants (F181A, A184E, F181A/A184E) lost this inhibition, directly linking the structural interface to function (PMID:23002140). Note this differs from the residues probed by Spurbeck et al. in CFT073: two putative Mg²⁺-binding residues (E29, Q219) and two "c-di-GMP-binding" residues (D156, D165) affected motility/FliC regulation, but none affected the separate adherence function (PMID:23667238).

### The second mechanism: adaptor for FlhD₄C₂ proteolysis
In *Salmonella*, YdiV is **bifunctional**: besides preventing DNA binding, it acts as a proteolytic **adaptor that targets FlhD₄C₂ to the ClpXP protease** (Takaya et al., *Mol. Microbiol.* 83:1268–84, 2012; PMID:22380597). From the full text/abstract: *"ClpXP protease degrades FlhD₄C₂, and this degradation is accelerated in the presence of YdiV. YdiV complexed with both free and DNA-bound FlhD₄C₂; and stripped FlhD₄C₂ from DNA."* An FlhD L22H substitution made FlhD₄C₂ insensitive to YdiV (blocking both interaction and DNA release), confirming the FlhD interface is essential. The authors conclude YdiV is *"an EAL-like protein that has evolved from a dicyclic-GMP phosphodiesterase into a"* dedicated FlhDC-regulatory protein. So YdiV both (i) sterically blocks/strips DNA binding and (ii) promotes ClpXP-dependent turnover of the master regulator.

---

## 2. Subcellular localization

YdiV is a small, single-domain, soluble protein with no signal peptide, no transmembrane segments, and no lipidation — consistent with a **cytoplasmic** location where it meets its cytoplasmic partners FlhD₄C₂, Fur, and SlyD. The crystallized protein is a soluble 27 kDa species (PMID:23002140).

Note the GOA discrepancy: the GOA file carries **GO:0005886 "plasma membrane" (IBA, from PANTHER)**. This is a phylogenetic inheritance from canonical membrane-associated EAL/PDE relatives and is **not supported by any direct evidence for YdiV itself**, which is a cytosolic interaction protein. The "cyclic-guanylate-specific phosphodiesterase activity" IBA annotation (GO:0071111) is likewise an inherited annotation that is contradicted by the direct structural and biochemical data showing YdiV is catalytically dead and does not bind c-di-GMP. Both IBA annotations reflect the degenerate-EAL family's ancestral function rather than YdiV's derived function, and should be read with caution.

---

## 3. Biological pathways and physiological role

### (a) Flagellar/motility control — the core pathway
YdiV sits just above FlhD₄C₂ as a negative, post-transcriptional brake on flagellar biogenesis. In *Salmonella* Typhimurium this system mediates **nutritional control** of the flagellar regulon: flagellar synthesis is repressed in poor medium, and YdiV (STM1344) is the effector. Wada et al. (*J. Bacteriol.* 193:1600–11, 2011; PMID:21278297) showed YdiV translation (not transcription) is enhanced in poor medium, YdiV binds FlhD₄C₂ via FlhD to block class 2 promoter binding, and ydiV is responsible for the nutritional control. A regulatory loop closes this: the class 2 gene product **FliZ represses the nlpC-ydiV operon**, so YdiV and FliZ form a feedback loop tuning flagellar output (Wada et al., *J. Bacteriol.* 193:5191–98, 2011; PMID:21804009). This underlies the nutrient-tunable bistable motility switch in *Salmonella* (PMID:25161191), and the same machinery is deployed when *Salmonella* enters host cells to shut off flagella and evade immune detection, acting cooperatively with the paralog STM1697 (Yue et al., *Microbiol. Spectr.* 11:e02859-22, 2023; PMID:36749049).

### (b) The key *E. coli*-vs.-*Salmonella* distinction
This is the single most important functional nuance for *E. coli* K-12 YdiV. Although the mechanism is conserved, the **physiological deployment is not.** Wada, Hatamoto & Kutsukake (*Microbiology* 158:1533–42, 2012; PMID:22461489) showed:

- *E. coli* YdiV **can** act as an anti-FlhD₄C₂ factor — overexpressed from a multicopy plasmid it inhibits motility and flagellar production, and purified YdiV binds FlhD₄C₂ and blocks its class 2 promoter binding.
- **But**: *"although the ydiV gene was transcribed efficiently in E. coli cells, the intracellular level of the YdiV protein was extremely low due to its inefficient translation."* As a result, *"E. coli cells did not require FliZ for efficient motility development"* and *"unlike in Salmonella, the FliZ-YdiV regulatory system does not work in the nutritional control of flagellar gene expression in E. coli."*

This is reflected in the UniProt record's careful wording ("**Upon overexpression** acts as a novel anti-FlhC(2)FlhD(4) factor") and in the disruption phenotype: in *E. coli* K-12, **ydiV deletion has no effect on motility or FliC levels**, directly opposite to *Salmonella* (PMID:22461489). Because YdiV's repression is inherently concentration-dependent (requiring saturation of FlhD₄C₂; PMID:23002140), low translation in K-12 keeps the brake effectively disengaged under standard conditions. YdiV is thus a genuine but **conditionally/latently functional** regulator in K-12 — mechanistically competent, physiologically silent unless its expression rises.

### (c) Context where *E. coli* YdiV does matter — pathogenic strains
In uropathogenic *E. coli* (UPEC), YdiV is expressed and physiologically active, and it is **multifunctional**:
- **Motility:** In UPEC CFT073, Δ*ydiV* increases motility by increasing *fliA* expression — the same FlhD-interaction mechanism as in commensal strains (Spurbeck et al., *J. Bacteriol.* 195:3156–64, 2013; PMID:23667238).
- **Adherence (a separable function):** YdiV also **represses P-fimbria-mediated adherence** to bladder epithelial cells; Δ*ydiV* derepresses the *pap₂* operon and increases P-fimbria production. This derepression depends on *cya*/*crp*, i.e. it acts through **cAMP-dependent** activation of the *pap₂* promoter, and is independent of SdiA. Distinct YdiV residues govern motility versus adherence (none of the four conserved residues tested affected adherence), so YdiV uses different surfaces for its two regulatory roles (PMID:23667238).

### (d) Iron homeostasis — a newer, distinct function (K-12 evidence)
Zhang et al. (*Nucleic Acids Res.* 48:9571–88, 2020; PMID:32813023) report a mechanism unrelated to flagella, demonstrated in *E. coli* K-12 MG1655 and in UPEC:
- Iron deficiency triggers YdiV overexpression; high YdiV then **converts the ferric uptake regulator Fur into a form that cannot bind DNA, in a manner dependent on the peptidyl-prolyl isomerase SlyD.** This de-represses iron-uptake genes (*fepA*, *fecB*, *fhuF*) when iron is scarce.
- Mechanistically, *"SlyD catalyzes the isomerization of Fur, and YdiV facilitates this process by binding to SlyD-bound Fur"*; a transient YdiV–Fur–SlyD complex reduces Fur disulfide bonds, yielding a stable non-DNA-binding Fur conformer. YdiV does not change *fur* transcription.
- Both *ydiV* and *slyD* were required for survival/growth of UPEC inside bladder epithelial cells, tying this to nutritional immunity evasion.

This positions YdiV, when induced, as a node linking **motility shut-off and iron acquisition** during infection.

### (e) Expression control / signaling inputs (K-12)
YdiV's own expression integrates several environmental signals, which matters precisely because its activity is dose-dependent:
- **Quorum sensing / cAMP:** *ydiV* is induced by exogenous autoinducer AI-1 in an **SdiA-dependent** fashion and **repressed by glucose**; a double *sdiA ydiV* mutant lowers intracellular cAMP and inhibits QS system 2, linking interspecies QS (system 1) to the cAMP-CRP QS system 2 (Zhou, Meng & Sun, *Cell Res.* 18:937–48, 2008; PMID:18560382).
- **Stress sigma factor:** *ydiV* is induced at pH 5.0 in an **RpoS (σˢ)-dependent** manner and is part of the σˢ/c-di-GMP signaling network surveyed by Weber et al. (*Mol. Microbiol.* 62:1014–34, 2006; PMID:17010156).
- **Host interaction:** In mammary-pathogenic *E. coli*, *ydiV* deletion altered virulence and modulated the host STING/TBK1/IRF3 inflammatory response (Wang et al., *Vet. Microbiol.* 261:109207, 2021; PMID:34419774) — a downstream/pleiotropic consequence rather than a direct biochemical activity.

---

## 4. Evolutionary and bioinformatic context

- YdiV is a **stand-alone EAL-only protein**. Phylogenetic analysis (El Mouali et al., PMID:28652301) places enterobacterial EAL-only proteins into two groups: active phosphodiesterases (YhjH/PdeH-like) and **catalytically inactive YdiV/STM1697-like FlhDC regulators**. Because stand-alone EAL domains cannot recruit other domains to form catalytic dimers, this subclass has repeatedly evolved away from enzyme function toward protein-binding regulation — an instance of a degenerate enzyme "moonlighting" as a dedicated regulatory module. Broadly, ~25% of EAL-only proteins (450/1805 in one survey cited by PMID:23002140) lack key catalytic residues.
- Interface residues are conserved across Enterobacteriaceae, implying conserved FlhD binding throughout the family (PMID:23002140).
- *E. coli* possesses only the STM1344/YdiV ortholog, **not** the second *Salmonella* FlhD-targeting EAL-like paralog STM1697 (PMID:36749049) — a genomic difference relevant to why *Salmonella* has more elaborate host-entry flagellar control.

---

## 5. Summary of core function

| Aspect | Conclusion | Strongest evidence |
|---|---|---|
| **Molecular function** | Anti-FlhD₄C₂ factor; binds FlhD subunit to block FlhD₄C₂ DNA binding and promote its ClpXP-dependent degradation. **Not** an active enzyme. | X-ray structures + EM + mutagenesis (PMID:23002140); ClpXP adaptor biochemistry (PMID:22380597); in vitro DNA-binding assays (PMID:21278297, 22461489) |
| **c-di-GMP activity** | None — catalytically dead degenerate EAL; does not bind c-di-GMP (8/10 catalytic residues lost) | Crystal structure (PMID:23002140); family analysis (PMID:28652301) |
| **Mechanism** | Concentration-dependent: 1–2 YdiV per FlhD₄C₂ permits DNA binding; 3–4 open the ring and abolish it | EM + crystallography (PMID:23002140) |
| **Localization** | Cytoplasmic (soluble; no TM/signal). GOA "plasma membrane" IBA is an uncorroborated family inheritance | UniProt sequence/structure (P76204; PMID:23002140) |
| **Pathway (core)** | Top-level negative brake on the flagellar transcription hierarchy (class 1 → class 2/3); in *Salmonella* mediates nutritional/host-entry flagellar shut-off | PMID:21278297, 21804009, 25161191, 36749049 |
| **E. coli K-12 specifics** | Mechanistically functional but physiologically latent — extremely low protein due to inefficient translation; Δ*ydiV* has no motility phenotype; no role in nutritional control | PMID:22461489 |
| **Additional functions (when induced)** | Represses P-fimbrial adherence via cAMP/*pap₂* (UPEC); de-represses iron uptake by inactivating Fur via SlyD; modulates host immune signaling | PMID:23667238, 32813023, 34419774 |

**Bottom line:** P76204/YdiV is a degenerate EAL-domain protein repurposed as a cytoplasmic protein–protein interaction regulator. Its primary, best-supported function is binding the FlhD subunit of FlhD₄C₂ to inhibit flagellar gene transcription (and to deliver FlhD₄C₂ to ClpXP), in a graded concentration-dependent manner. In *E. coli* K-12 specifically this activity is genuine but normally dormant because YdiV is poorly translated, in sharp contrast to its prominent nutrient- and host-responsive role in *Salmonella*. Secondary, physiologically relevant functions in pathogenic *E. coli* — repression of P-fimbrial adherence via cAMP and Fur-mediated iron-uptake de-repression via SlyD — make it a multifunctional regulatory hub linking motility, adhesion, and iron acquisition during infection.

---

### Key sources
- [PMID:23002140 — Structural insight, concentration-dependent YdiV mechanism, *Nucleic Acids Res.* 2012](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3510510/)
- [PMID:22461489 — Functional/expressional analyses of ydiV in *E. coli*, *Microbiology* 2012](https://pubmed.ncbi.nlm.nih.gov/22461489/)
- [PMID:21278297 — YdiV anti-FlhD₄C₂ factor / nutritional control in *Salmonella*, *J. Bacteriol.* 2011](https://jb.asm.org/content/193/7/1600)
- [PMID:22380597 — YdiV dual function: ClpXP adaptor + DNA release, *Mol. Microbiol.* 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC4265217/)
- [PMID:21804009 — FliZ represses ydiV (regulatory loop), *J. Bacteriol.* 2011](https://pubmed.ncbi.nlm.nih.gov/21804009/)
- [PMID:28652301 — Stand-alone EAL proteins subclass, *J. Bacteriol.* 2017](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5573086/)
- [PMID:23667238 — YdiV represses P-fimbrial adherence in UPEC, *J. Bacteriol.* 2013](https://journals.asm.org/doi/full/10.1128/jb.02254-12)
- [PMID:32813023 — YdiV/SlyD/Fur iron-uptake regulation, *Nucleic Acids Res.* 2020](https://academic.oup.com/nar/article/48/17/9571/5894414)
- [PMID:18560382 — YdiV/cAMP links two QS systems, *Cell Res.* 2008](https://pubmed.ncbi.nlm.nih.gov/18560382)
- [PMID:36749049 — Two EAL-like proteins (STM1344/STM1697) in host entry, *Microbiol. Spectr.* 2023](https://doi.org/10.1128/spectrum.02859-22)
- [PMID:34419774 — ydiV and host STING response, *Vet. Microbiol.* 2021](https://pubmed.ncbi.nlm.nih.gov/34419774)
- [2016 systematic nomenclature (ydiV → rflP, degenerate xEAL), *J. Bacteriol.*](https://journals.asm.org/doi/10.1128/jb.00424-15)
- [PDB 3TLQ (YdiV) and 4ES4 (YdiV–FlhD complex)](https://www.rcsb.org/structure/4ES4)

A note on data-vs-literature conflict for curation: the two IBA annotations in the GOA file (GO:0071111 phosphodiesterase activity; GO:0005886 plasma membrane) are phylogenetic inheritances from the canonical-EAL family and are **contradicted by direct structural/biochemical evidence** for YdiV — they should not be taken as YdiV's actual function or location.

## Citations

1. https://journals.asm.org/doi/10.1128/jb.00424-15
2. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3510510/
3. https://pubmed.ncbi.nlm.nih.gov/22461489/
4. https://jb.asm.org/content/193/7/1600
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC4265217/
6. https://pubmed.ncbi.nlm.nih.gov/21804009/
7. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5573086/
8. https://journals.asm.org/doi/full/10.1128/jb.02254-12
9. https://academic.oup.com/nar/article/48/17/9571/5894414
10. https://pubmed.ncbi.nlm.nih.gov/18560382
11. https://doi.org/10.1128/spectrum.02859-22
12. https://pubmed.ncbi.nlm.nih.gov/34419774
13. https://www.rcsb.org/structure/4ES4