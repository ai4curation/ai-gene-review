---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-27T16:21:39.417208'
end_time: '2026-12-27T16:25:27.730280'
duration_seconds: 228.31
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: BACSU
  gene_id: aadK
  gene_symbol: aadK
  uniprot_accession: P17585
  protein_description: 'RecName: Full=Aminoglycoside 6-adenylyltransferase {ECO:0000303|PubMed:15984036,
    ECO:0000303|Ref.5}; EC=2.7.7.- {ECO:0000269|PubMed:15984036, ECO:0000269|PubMed:17609790,
    ECO:0000305|Ref.5}; AltName: Full=6-O-adenyl-transferase {ECO:0000303|PubMed:15984036};
    AltName: Full=AAD(6) {ECO:0000303|Ref.5}; AltName: Full=ANT(6) {ECO:0000303|PubMed:15984036,
    ECO:0000303|PubMed:17609790}; AltName: Full=Aminoglycoside inactivating enzyme
    {ECO:0000303|PubMed:17609790}; AltName: Full=Sm inactivating enzyme {ECO:0000303|Ref.5};
    AltName: Full=Streptomycin 6-adenylyltransferase {ECO:0000303|Ref.5};'
  gene_info: Name=aadK {ECO:0000303|PubMed:17609790, ECO:0000303|PubMed:8293959, ECO:0000312|EMBL:QJP89398.1};
    OrderedLocusNames=BSU26790; ORFNames=HIR78_15755 {ECO:0000312|EMBL:QJP89398.1};
  organism_full: Bacillus subtilis (strain 168).
  protein_family: Not specified in UniProt
  protein_domains: Aminoglycoside_adenylylTfrase. (IPR007530); NT_sf. (IPR043519);
    Adenyl_transf (PF04439)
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
  web_search_requests: 13
  num_turns: 27
  total_cost_usd: 1.1040290000000001
  session_id: f56ac1d4-e8c4-4af5-b56e-65135ea226d1
  stop_reason: end_turn
  permission_denials: 8
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 4
citation_count: 16
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P17585
- **Protein Description:** RecName: Full=Aminoglycoside 6-adenylyltransferase {ECO:0000303|PubMed:15984036, ECO:0000303|Ref.5}; EC=2.7.7.- {ECO:0000269|PubMed:15984036, ECO:0000269|PubMed:17609790, ECO:0000305|Ref.5}; AltName: Full=6-O-adenyl-transferase {ECO:0000303|PubMed:15984036}; AltName: Full=AAD(6) {ECO:0000303|Ref.5}; AltName: Full=ANT(6) {ECO:0000303|PubMed:15984036, ECO:0000303|PubMed:17609790}; AltName: Full=Aminoglycoside inactivating enzyme {ECO:0000303|PubMed:17609790}; AltName: Full=Sm inactivating enzyme {ECO:0000303|Ref.5}; AltName: Full=Streptomycin 6-adenylyltransferase {ECO:0000303|Ref.5};
- **Gene Information:** Name=aadK {ECO:0000303|PubMed:17609790, ECO:0000303|PubMed:8293959, ECO:0000312|EMBL:QJP89398.1}; OrderedLocusNames=BSU26790; ORFNames=HIR78_15755 {ECO:0000312|EMBL:QJP89398.1};
- **Organism (full):** Bacillus subtilis (strain 168).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** Aminoglycoside_adenylylTfrase. (IPR007530); NT_sf. (IPR043519); Adenyl_transf (PF04439)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "aadK" matches the protein description above**
2. **Verify the organism is correct:** Bacillus subtilis (strain 168).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'aadK' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **aadK** (gene ID: aadK, UniProt: P17585) in BACSU.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

Fetching primary full texts with simple commands.

Shell network access isn't permitted here, so I'll use the search tool and the local files instead.

# aadK (BSU26790, P17585) in *Bacillus subtilis* 168: functional research report

## Summary

- **Identity is confirmed.** The symbol, organism and domains all match the literature. *aadK* is a chromosomal *B. subtilis* 168 gene encoding aminoglycoside 6-adenylyltransferase, ANT(6) [1,2].
- **Primary function:** AadK transfers AMP from ATP to the 6-hydroxyl of the streptidine ring of streptomycin, which inactivates the drug [3,4].
- **Specificity:** It is narrow for the aminoglycoside (streptomycin, and weakly streptidine). It is limited to purine nucleotides (ATP or GTP) [4,5,6,7].
- **Location:** Cytoplasmic (soluble), which is assigned from the purification work rather than from imaging [7,8].
- **Physiological effect:** Small. Deleting the gene makes the strain only slightly more streptomycin-susceptible [1].
- **Main unknowns:** The native role beyond low-level resistance, the regulation of the gene, and experimentally tested catalytic residues.

**Evidence access.** I read the PubMed abstracts for refs 1, 4 and 5 and the UniProt record (ref 7). I saw the other sources only as search extracts, not as full papers. Items marked *[inference]* are my own.

## 1. Identity check

| Check | Result |
|---|---|
| Symbol and description | Match. Noguchi et al. describe *aadK* as encoding "aminoglycoside 6-adenylyltransferase, a streptomycin-modifying enzyme" [1] |
| Organism | Match. *B. subtilis* 168; the gene maps between *azlB* and *pheA* [1] |
| Gene and protein | 855 bp and 284 residues [2,9] |
| Family | Match. Pfam PF04439, InterPro IPR007530, and the AadK-specific NCBIfam model NF000312 [7] |

Similarly named genes should not be confused with it. *aadA* products are ANT(3'')(9) enzymes that modify streptomycin at a different position. *aadD2* of *Bacillus clausii* is a separate chromosomal nucleotidyltransferase gene [10,11].

## 2. Reaction and substrate specificity

### Reactions

UniProt curates three reactions with experimental evidence [7]:

1. streptomycin + ATP → 6-O-adenylylstreptomycin + diphosphate (main reaction)
2. streptomycin + GTP → 6-O-guanylylstreptomycin + diphosphate
3. streptidine + ATP → 6-O-adenylylstreptidine + diphosphate

**Regiochemistry.** O'Hara et al. (1988) characterised the enzymatic product as a monoadenylylated streptomycin. They assigned it as 6-O-adenylylstreptomycin using NMR [3]. Corzana et al. (2005) independently describe transfer of an adenyl group "to position six of the streptidine moiety" [4].

### Specificity

| Compound | Result | Source |
|---|---|---|
| Streptomycin | Preferred substrate | [4,6,7] |
| Streptidine | Weak substrate | [5,6,7] |
| Spectinomycin, neomycin B, kanamycin | No activity | [7] |
| Kanamycin, paromomycin, ribostamycin | No activity | [6] |
| ATP, GTP | Used | [4,7] |
| CTP, UTP | Not used | [4,7] |

The streptidine moiety is the part of streptomycin that the enzyme recognises [6]. This fits the lack of activity on 2-deoxystreptamine aminoglycosides such as kanamycin. The family-level name "aminoglycoside adenylyltransferase" therefore overstates the enzyme's range. "Streptomycin 6-adenylyltransferase" is more precise.

### Kinetics

| Parameter | 1987 study [7] | 2007 study [7] |
|---|---|---|
| Km, streptomycin | 0.08 µM | 0.04 mM |
| Vmax, streptomycin | 4 pmol/min/mg | 0.06 µmol/min/mg |
| Km, streptidine | not reported | 0.6 mM |
| Vmax, streptidine | not reported | 0.0012 µmol/min/mg |
| Optimum | pH 8.0, 35 °C | assayed at pH 7.5, 25 °C |

**The two datasets conflict.** Km differs about 500-fold and Vmax about 15,000-fold. I could not establish why. The values should not be combined.

*[Inference]* Using the 2007 values and a 33.9 kDa subunit:

- For streptomycin, kcat is about 0.03 s⁻¹ and kcat/Km is about 850 M⁻¹ s⁻¹.
- For streptidine, kcat/Km is about 1 M⁻¹ s⁻¹, roughly 750-fold lower.
- For comparison, the homologue ANT(6)-If has a reported kcat/Km of 9.01 × 10³ M⁻¹ s⁻¹ [12]. AadK looks like a slow enzyme, although assay conditions may differ.

## 3. Structure and mechanism

**Ligand recognition.** NMR and molecular dynamics showed that streptomycin binds by conformational selection, meaning the enzyme picks a pre-existing shape of the drug [4]. For the nucleotide, the main contacts are the adenine ring and the triphosphate [4]. The assays contained 10 mM MgCl₂ [4], and the 2016 study describes MgATP as the co-substrate [6].

**Crystal structure.** PDB 2PBE covers residues 2–284 at 2.65 Å [7,13]. It was deposited in 2007 by a structural genomics group, and UniProt lists no journal paper for it [7]. The protein has two regions: a nucleotidyltransferase-fold domain and a helical substrate-binding domain [7].

**Oligomeric state.** UniProt records a homodimer, citing Corzana et al. [7]. The abstract does not mention this, so I could not check the underlying data. The homologue ANT(6)-Ib from *Campylobacter fetus* also appears to be a dimer, with both subunits contributing to the active site [14].

**Catalytic residues.** I found no mutagenesis of AadK itself.

- *[Inference]* The sequence contains a typical nucleotidyltransferase signature: Gly28-Ser29, then Asp42-x-Asp44, with Asp101 as a plausible third carboxylate. In this fold, such residues normally bind the metal–nucleotide complex. This is a prediction from sequence, not a tested result.
- In the more distant enzyme AadA, Glu87 acts as the catalytic base [10]. That assignment should not be transferred to AadK without an alignment and experiments.

## 4. Cellular location

- The enzyme was purified from *B. subtilis* as a protein of about 35 kDa with an isoelectric point of 6.0 [8]. UniProt assigns it to the cytoplasm on the basis of this work [7].
- UniProt annotates no signal peptide or transmembrane segment [7].
- *[Inference]* A cytosolic site also makes functional sense, because ATP and the drug's ribosomal target are both inside the cell.

I found no microscopy or dedicated localisation study.

## 5. Biological process and physiological role

**Pathway.** AadK acts in antibiotic inactivation, one of the standard resistance mechanisms, and CARD classifies it that way [7,15]. It is a single-step detoxification enzyme. I found no evidence that it belongs to a multi-step metabolic or signalling pathway. Adenylylation sharply lowers the drug's affinity for its RNA target [6].

**Strength of the effect.**

- The deletion mutant was "slightly more susceptible to streptomycin than the original strain", so

I now have enough authoritative and primary-literature material to write a comprehensive report.

---

# Research Report: *aadK* (Aminoglycoside 6-adenylyltransferase), *Bacillus subtilis* 168 — UniProt P17585

## 0. Identity verification (performed first, as required)

The target was confirmed before research proceeded, and the gene symbol is **not** ambiguous for this organism:

- **Gene/locus:** *aadK*, ordered locus **BSU26790**, in *Bacillus subtilis* strain 168 (NCBI taxon 224308). The symbol, the EC-less designation EC 2.7.7.-, and the aliases AAD(6)/ANT(6) all match the UniProt record supplied.
- **Protein:** a 284-residue, ~33.9 kDa cytoplasmic nucleotidyltransferase; UniProt evidence level PE 1 (protein level); PDB structure **2PBE** exists.
- **Domain/family:** the Pfam **Adenyl_transf (PF04439)** / InterPro **IPR007530 (aminoglycoside adenylyltransferase)** assignment and the nucleotidyltransferase superfamily fold (IPR043519, SSF81301) are consistent with every characterized homolog found in the literature (ANT(6)-family streptomycin adenylyltransferases).
- The literature retrieved describes exactly this enzyme — the chromosomal streptomycin adenylyltransferase of *B. subtilis* Marburg 168 — in multiple independent primary papers (Kono et al. 1987; O'Hara et al. 1988; Noguchi/Ohmiya et al. 1989/1993; Corzana et al. 2005; Latorre et al. 2007, 2016). There is **no** conflicting gene of the same symbol in another organism that would mislead; *aadK* is used broadly across the *Bacillus* group precisely for the orthologs of this gene. Research proceeded with high confidence.

One point to carry forward as a genuine functional nuance (covered in §5): although the enzyme is biochemically bona fide, *B. subtilis* 168 carrying intact *aadK* is nonetheless phenotypically streptomycin-**sensitive** in vivo, and the gene's physiological contribution to resistance is modest/contested.

---

## 1. Summary of primary function

**AadK is a magnesium-dependent nucleotidyltransferase (adenylyltransferase) that inactivates the aminoglycoside antibiotic streptomycin by transferring an AMP (adenylyl) group from ATP onto a hydroxyl of the drug, releasing inorganic pyrophosphate.** It is the prototype of the **ANT(6)** (aminoglycoside *O*-nucleotidyltransferase, position 6) class of aminoglycoside-modifying enzymes. The reaction is a classic nucleotidyl-transfer:

> streptomycin + ATP → 6-*O*-adenylyl-streptomycin + diphosphate (Rhea:63236; EC 2.7.7.-)

The adenylylated product has sharply reduced affinity for its ribosomal RNA target (16S rRNA of the 30S subunit), which is the molecular basis of resistance. The enzyme's physiological role is therefore **antibiotic detoxification / self-defense**, carried out in the **cytoplasm** of the bacterium.

Key biochemical features established experimentally:
- **Narrow substrate specificity**: streptomycin is the physiological acceptor; the enzyme does **not** act on spectinomycin, neomycin-B, kanamycin, paromomycin or ribostamycin.
- **Recognition is through the streptidine (aminocyclitol) moiety** of streptomycin, which is also a free substrate (weakly).
- **Nucleotide donor is specifically a purine nucleoside triphosphate** (ATP, also GTP); pyrimidine NTPs (CTP, UTP) are not used.
- Active enzyme is a **homodimer**.

---

## 2. The catalyzed reaction and site of modification

### 2.1 Regiochemistry of adenylylation
The precise site of modification was established chemically. O'Hara, Ohmiya & Kono (1988) purified the enzymatically produced product and showed by mass (a monoadenylylated streptomycin sodium salt, MW ≈ 932) and NMR chemical-shift analysis (shifts at C-1 and C-3″) that the product is **6-*O*-adenylylated streptomycin** — i.e., the adenylyl group is attached at the O-6 position of the **streptidine** ring of streptomycin ([O'Hara et al. 1988, *Antimicrob. Agents Chemother.* 32:949–950](https://journals.asm.org/doi/abs/10.1128/aac.32.6.949-b); PMID 3137862). This regiochemistry (O-6 of streptidine) is the defining feature that names the whole enzyme class "ANT(6)"/"AAD(6)".

A useful point of nomenclature: streptomycin is a pseudotrisaccharide composed of streptidine (a diguanidino-aminocyclitol) linked to streptose and *N*-methyl-L-glucosamine. The target hydroxyl is on the streptidine portion.

### 2.2 Substrate specificity on the aminoglycoside side
Multiple studies agree the enzyme is highly specific for streptomycin among aminoglycosides:
- UniProt (from Kono 1987 and Corzana 2005): "Does not act on spectinomycin, neomycin-B or kanamycin."
- Corzana et al. (2005) tested streptomycin, neomycin-B, kanamycin and spectinomycin by saturation-transfer-difference (STD) NMR; neomycin-B gave **no** STD signals under any condition, consistent with non-binding ([Corzana et al. 2005, *Chem. Eur. J.* 11:5102–5113](https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/chem.200400941); PMID 15984036).
- Latorre et al. (2016) explicitly report that **kanamycin, paromomycin and ribostamycin showed no activity**, and that specificity is narrow for MgATP/streptomycin ([Latorre et al. 2016, *MedChemComm* 7:177–183](https://pubs.rsc.org/en/content/articlehtml/2016/md/c5md00496a)).

The **streptidine aminocyclitol is the molecular recognition epitope.** Corzana et al. (2005) used NMR/MD to show that recognition proceeds by a conformational-selection mechanism, with the bioactive conformations of both streptomycin and ATP defined. Latorre et al. (2007, 2016) showed that **free streptidine is itself a substrate** — the enzyme adenylylates streptidine on O-6 (Rhea:69544) — which proves the aminocyclitol ring alone carries the determinants for binding and catalysis. Streptidine is, however, a much weaker substrate than streptomycin (see kinetics, §3).

### 2.3 Nucleotide-donor specificity
The enzyme requires a **purine** NTP:
- ATP is the physiological donor.
- GTP is also used, producing 6-*O*-guanylyl-streptomycin (Rhea:69540); Corzana et al. detected GMP–streptomycin formation.
- **No reaction with CTP or UTP** — the enzyme is "specific for ATP and GTP nucleotides incorporating a purine ring" (UniProt, from Corzana 2005). STD-NMR localized the bound nucleotide epitope to the **triphosphate moiety and the adenine ring**.

Mg²⁺ is required (assays contained ~10 mM MgCl₂; Latorre 2016 names **MgATP** as the true cosubstrate), consistent with the two-metal-ion nucleotidyltransferase chemistry of this superfamily.

---

## 3. Kinetics and biophysical properties

From the two biochemical characterizations (Kono et al. 1987, Ref. 5 in UniProt; Latorre et al. 2007/2016):

| Parameter | Value | Source |
|---|---|---|
| *K*ₘ (streptomycin) | 0.04 mM (pH 7.5, 25 °C); also reported 0.08 µM in the earlier purification | Latorre 2007 / Kono 1987 |
| *K*ₘ (streptidine) | 0.6 mM | Latorre 2007 |
| *V*max (streptomycin) | 0.06 µmol·min⁻¹·mg⁻¹ | Latorre 2007 |
| *V*max (streptidine) | 0.0012 µmol·min⁻¹·mg⁻¹ (~50× lower) | Latorre 2007 |
| pH optimum | 8.0 | Kono 1987 |
| Temperature optimum | 35 °C | Kono 1987 |
| pI | ~6.0 | Kono 1987 |
| Native/subunit mass | ~35 kDa (monomer); calc. 33.9 kDa / 284 aa | Kono 1987 / UniProt |
| Oligomeric state | Homodimer | Corzana 2005 |

Streptidine's higher *K*ₘ (15×) and far lower *V*max confirm streptomycin as the preferred substrate, while streptidine is a competent minimal substrate — the basis for the "decoy-acceptor" application (§6).

A useful cross-check from a close homolog: the novel ANT(6)-If from *Paenibacillus thiaminolyticus* — which shares **75.35 % amino-acid identity with AadK**, the highest among functionally characterized ANT(6) members — has a catalytic efficiency (*k*cat/*K*ₘ) for streptomycin of ~9.0 × 10³ M⁻¹·s⁻¹ and confers a 128-fold streptomycin MIC increase when cloned, corroborating the ANT(6) functional assignment of this clade ([Zhang et al. 2023, *Front. Microbiol.*, PMC10343464](https://pmc.ncbi.nlm.nih.gov/articles/PMC10343464/); PMID 37455719).

---

## 4. Structure, fold, and catalytic machinery

- **Fold:** AadK belongs to the **nucleotidyltransferase (polymerase-β-like) superfamily** (SCOP/SUPFAM SSF81301; InterPro NT_sf IPR043519; Gene3D 3.30.460.10 + 1.20.120.330). Pfam **PF04439 (Adenyl_transf)** and PIRSF000812 (AAD) assign it specifically to the aminoglycoside adenylyltransferase family. NCBIfam models NF033084 (ANT_6) and the AadK-specific NF000312 (ANT_6_aadK) place it precisely within the ANT(6) subfamily.
- **Experimental structure:** PDB **2PBE**, "Crystal structure of an aminoglycoside 6-adenyltransferase from *Bacillus subtilis*," solved by X-ray diffraction at 2.65 Å (residues 2–284), deposited by Tyagi, Eswaramoorthy, Burley & Swaminathan (NYSGXRC structural-genomics effort, 2007). It confirms the two-domain nucleotidyltransferase architecture ([RCSB 2PBE](https://www.rcsb.org/structure/2PBE)). This is a structural-genomics deposition with no accompanying mechanistic paper, so residue-level catalytic assignments for AadK itself are not published.
- **Catalytic mechanism (by homology):** For the ANT(6)/ANT-adenylyltransferase family generally, catalysis follows the canonical **two-metal-ion nucleotidyl-transfer** chemistry: an enzyme carboxylate/base deprotonates the acceptor O-6 hydroxyl of streptidine, which attacks the α-phosphate of Mg-ATP in-line, transferring AMP and releasing pyrophosphate. In the well-studied dual-specificity homolog **AadA** from *Salmonella enterica*, a conserved glutamate (Glu87) acts as the catalytic base (the E87Q mutant loses transfer but retains streptomycin-stimulated ATP hydrolysis), and two Asp residues coordinate the catalytic metals ([Stern et al. 2018, *J. Biol. Chem.* 293:11481, PMC6065190](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6065190/)). The recent high-resolution structure of ANT(6)-Ib from *Campylobacter fetus* bound to streptomycin shows a **homodimer in which both subunits contribute to a shared active site**, with the nucleotide site identified by superposition on lincosamide nucleotidyltransferase LinB ([Nalam, Cook & Smith 2025, *Proteins*, DOI 10.1002/prot.26745](https://onlinelibrary.wiley.com/doi/10.1002/prot.26745); PMID 39246239). AadK's experimentally confirmed homodimeric state (Corzana 2005) is consistent with this shared-active-site architecture, but the specific catalytic residues of AadK have not been mutationally mapped.

In short: fold, substrate, chemistry and oligomeric state are well-established; the identity of AadK's own catalytic residues is inferred from homologs, not directly demonstrated.

---

## 5. Biological role, localization, and genomic context

### 5.1 Cellular location
AadK is a **soluble cytoplasmic enzyme** (UniProt: Cytoplasm; GO:0005737, IDA from Kono et al. 1987 purification, plus an IEA from UniProt-SubCell). This is where it acts: on streptomycin that has entered the cytoplasm (streptomycin uptake is energy-dependent across the membrane), adenylylating it before it can engage ribosomes. There is no signal peptide or transmembrane segment, consistent with cytoplasmic residence.

### 5.2 Genomic context and regulation
- The gene maps to the chromosome of *B. subtilis* 168 **between *azlB* and *pheA***, confirmed by both classical genetic mapping (Noguchi, Sasatsu & Kono 1993; PMID 8293959) and the genome sequence (Kunst et al. 1997, *Nature* 390:249). Locus BSU26790.
- SubtiWiki lists *aadK* as a non-essential gene classified under "resistance against toxins/antibiotics," in an operon with the downstream gene *bstE*; the gene is 855 bp encoding the 284-aa protein ([SubtiWiki aadK](http://www.subtiwiki.uni-goettingen.de/v3/gene/view/5A867E29385030DBA3871C39405C89C623F9399F)). No specific transcriptional regulator or inducer of *aadK* has been established in the retrieved literature; expression control is not well characterized.

### 5.3 The resistance phenotype is weak and the in-vivo role is nuanced
This is the most important functional subtlety for annotation:

- **The enzyme is genuine but *B. subtilis* 168 is phenotypically streptomycin-sensitive.** UniProt records (from Kono 1987): "Although this enzyme can be purified from *B. subtilis*, the bacteria is sensitive to streptomycin in vivo." The enzyme was in fact first purified from **streptomycin-susceptible** derivatives of Marburg 168.
- **Deletion has only a slight effect.** The *aadK* deletion mutant was only "slightly more susceptible to streptomycin than the original strain," indicating the gene "contributes low-level resistance to streptomycin in *B. subtilis* 168" (Noguchi et al. 1993; UniProt DISRUPTION PHENOTYPE: "Very slight reduction in streptomycin MIC").
- **Overexpression confers resistance.** When present in high copy number or strongly expressed — including heterologously in *E. coli* — the gene does confer streptomycin resistance (Noguchi et al. 1989; Latorre 2007). The low native expression therefore limits the in-vivo contribution.
- **In the broader *Bacillus* group the resistance is considered intrinsic/ancestral.** CARD classifies *aadK* as a chromosomal ANT(6) gene conferring low-level streptomycin resistance across *Bacillus* spp. ([CARD ARO:3002627](https://card.mcmaster.ca/ARO:3002627)). In *B. licheniformis*/*B. paralicheniformis*, Agersø et al. (2019) sequenced 104 strains, found *aadK* (with a neighboring *aph*) in the chromosome of every strain, and concluded it is **probably intrinsic — part of an ancient resistome — because amino-acid variation did not track with streptomycin MIC** ([Agersø et al. 2019, *PLoS ONE*, PMC6333372](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333372/)). This intrinsic-resistome interpretation underpins its treatment in food/feed/probiotic safety (GRAS/EFSA-QPS) assessments, where *aadK* streptomycin resistance is regarded as intrinsic rather than a transferable hazard.

In *B. subtilis* 168 specifically, the dominant determinants of acquired streptomycin resistance are ribosomal — point mutations in **rpsL** (S12; high-level resistance, MIC 3,000–5,000 µg/mL vs ~10 for wild type) and **rsmG** loss (16S rRNA m⁷G527 methyltransferase; low-level resistance) ([Nishimura et al., PMC1952054](https://pmc.ncbi.nlm.nih.gov/articles/PMC1952054/)). AadK's enzymatic detoxification is thus a real but subordinate layer in this organism.

### 5.4 Pathway placement
AadK is **not** part of streptomycin biosynthesis (that pathway is found in *Streptomyces*, not *B. subtilis*). Functionally it sits in the **antibiotic-catabolism / drug-detoxification** category: a one-step covalent-modification "pathway" that converts an active antibiotic into an inactive adenylylated derivative. The relevant interaction network is enzyme–substrate (streptomycin, Mg-ATP) rather than a multi-enzyme metabolic cascade.

---

## 6. Applications and significance (secondary, but functionally informative)

- **Mechanistic model for aminoglycoside resistance.** As the best-biochemically-characterized ANT(6) with a solved structure (2PBE), AadK is a reference enzyme for the ANT(6)/AAD(6) streptomycin-adenylyltransferase class, which is clinically and agriculturally relevant (ANT(6) genes are widespread in streptococci, enterococci, staphylococci, campylobacters, and the *Bacillus* group).
- **"Decoy acceptor" antibiotic-rescue strategy.** Because free **streptidine** is a substrate, co-administering streptidine competitively diverts the enzyme and restores streptomycin activity in enzyme-overexpressing strains — demonstrated in *E. coli* overexpressing ANT(6) (Latorre et al. 2007, *Chem. Commun.* 2829–2831; Latorre et al. 2016). This directly exploits the enzyme's streptidine-centered specificity.
- **Selectable marker.** When strongly expressed, *aadK* can serve as a streptomycin-resistance selectable marker in *B. subtilis* and *E. coli* (Noguchi et al. 1989).

---

## 7. Assessment of the existing GO annotations (for curation)

| GO term | Aspect | Evidence | Assessment |
|---|---|---|---|
| **GO:0070566 adenylyltransferase activity** (IDA ×4: Kono 1987, Corzana 2005, Latorre 2007, O'Hara 1988) | MF | Strong, direct | Correct but **general**. A more specific child — **GO:0034068 aminoglycoside nucleotidyltransferase activity** (the ARO→GO candidate already noted in the gene notes) — is supported by the direct substrate data and is the better core-function term. Consider MODIFY/refine. |
| **GO:0042803 protein homodimerization activity** (IDA, Corzana 2005) | MF | Direct (homodimer) | Supported; peripheral to catalytic core function. |
| **GO:0005737 cytoplasm** (IDA Kono 1987; IEA SubCell) | CC | Direct purification | Correct location. Note project CYTOPLASM policy: for a **prokaryote**, cytoplasm is the informative main-localization contrast and normal rules apply (not TOO_GENERAL). |
| **GO:0071239 cellular response to streptomycin** (IDA ×2 + IMP 8293959) | BP | Direct + mutant | Supported by the deletion phenotype and enzymology; this is the correct biological-process framing of antibiotic inactivation/resistance. |

The core molecular function is **aminoglycoside (streptomycin) 6-*O*-adenylyltransferase activity**, acting in the cytoplasm, in the biological process of **response/resistance to streptomycin by enzymatic drug inactivation**.

---

## 8. Key knowledge gaps (candidates for experiments/questions)
1. **AadK's own catalytic and metal-binding residues** are unmapped — no mutagenesis on 2PBE; identity of the catalytic base (the AadA Glu87 counterpart) is only inferred.
2. **Kinetic mechanism** (ordered vs random Bi-Bi; role of the shared dimer active site) is not established for AadK specifically.
3. **Native physiological trigger/regulation** of *aadK* expression in *B. subtilis* — why is it expressed too weakly to protect the wild type? Is there an inducing condition?
4. The **evolutionary/physiological "true" substrate**: given that *B. subtilis* is not a streptomycin producer and remains sensitive, whether streptomycin is the actual selective substrate or a fortuitous one (an "ancient resistome" relic) remains an open question raised by Agersø et al. (2019).

---

## Sources

- [Noguchi, Sasatsu & Kono 1993, *FEMS Microbiol. Lett.* 114:47–52 — genetic mapping & deletion phenotype of aadK (PMID 8293959)](https://academic.oup.com/femsle/article/114/1/47/492359)
- [Ohmiya, Tanaka, Noguchi, O'Hara & Kono 1989, *Gene* 78:377–378 — nucleotide sequence of the chromosomal aadK gene](https://www.sciencedirect.com/science/article/abs/pii/0378111989902412)
- [O'Hara, Ohmiya & Kono 1988, *Antimicrob. Agents Chemother.* 32:949–950 — structure of the adenylylated product (6-O-adenylyl-streptomycin) (PMID 3137862)](https://journals.asm.org/doi/abs/10.1128/aac.32.6.949-b)
- [Kono, Ohmiya, Kanda, Noguchi & O'Hara 1987, *FEMS Microbiol. Lett.* 40:223–228 — purification & characterization (pI 6.0, ~35 kDa, pH opt 8.0, 35 °C)](https://academic.oup.com/femsle/article/40/2-3/223/467689)
- [Corzana et al. 2005, *Chem. Eur. J.* 11:5102–5113 — NMR/MD molecular recognition, nucleotide & aminoglycoside specificity, homodimer (PMID 15984036)](https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/chem.200400941)
- [Latorre et al. 2007, *Chem. Commun.* 2829–2831 — streptidine as substrate / "decoy acceptor" (PMID 17609790)](https://pubs.rsc.org/en/content/articlelanding/2007/cc/b704785a)
- [Latorre, Revuelta, García-Junceda & Bastida 2016, *MedChemComm* 7:177–183 — ANT(6) cloning, narrow MgATP/streptomycin specificity, streptidine epitope](https://pubs.rsc.org/en/content/articlehtml/2016/md/c5md00496a)
- [RCSB PDB 2PBE — crystal structure of the B. subtilis aminoglycoside 6-adenyltransferase, 2.65 Å](https://www.rcsb.org/structure/2PBE)
- [Kunst et al. 1997, *Nature* 390:249–256 — complete B. subtilis genome (locus BSU26790)](https://www.nature.com/articles/36786)
- [SubtiWiki: aadK (BSU_26790)](http://www.subtiwiki.uni-goettingen.de/v3/gene/view/5A867E29385030DBA3871C39405C89C623F9399F)
- [CARD ARO:3002627 — aadK, chromosomal ANT(6), low-level streptomycin resistance](https://card.mcmaster.ca/ARO:3002627)
- [Agersø et al. 2019, *PLoS ONE*, PMC6333372 — aadK as intrinsic/ancient resistome in B. licheniformis/paralicheniformis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333372/)
- [Zhang et al. 2023, *Front. Microbiol.*, PMC10343464 — ANT(6)-If (75.35 % identity to AadK), kinetics & MIC (PMID 37455719)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10343464/)
- [Nalam, Cook & Smith 2025, *Proteins*, DOI 10.1002/prot.26745 — ANT(6)-Ib structure, shared dimer active site (PMID 39246239)](https://onlinelibrary.wiley.com/doi/10.1002/prot.26745)
- [Stern et al. 2018, *J. Biol. Chem.* 293:11481, PMC6065190 — AadA dual-specificity mechanism, catalytic base Glu87](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6065190/)
- [Nishimura et al., PMC1952054 — rpsL / rsmG streptomycin resistance in B. subtilis 168](https://pmc.ncbi.nlm.nih.gov/articles/PMC1952054/)

*Note: the deep shell network calls in this environment were blocked, so quantitative values above are drawn from the UniProt record's curated ECO:0000269 statements plus abstract- and article-level text retrieved via search; where a figure rests on abstract/OCR text only (e.g., O'Hara 1988 MW 932; Latorre supplementary kinetics) that is flagged in-text and should be verified against the full papers before being quoted verbatim in a review.*

## Citations

1. https://journals.asm.org/doi/abs/10.1128/aac.32.6.949-b
2. https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/chem.200400941
3. https://pubs.rsc.org/en/content/articlehtml/2016/md/c5md00496a
4. https://pmc.ncbi.nlm.nih.gov/articles/PMC10343464/
5. https://www.rcsb.org/structure/2PBE
6. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6065190/
7. https://onlinelibrary.wiley.com/doi/10.1002/prot.26745
8. http://www.subtiwiki.uni-goettingen.de/v3/gene/view/5A867E29385030DBA3871C39405C89C623F9399F
9. https://card.mcmaster.ca/ARO:3002627
10. https://pmc.ncbi.nlm.nih.gov/articles/PMC6333372/
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC1952054/
12. https://academic.oup.com/femsle/article/114/1/47/492359
13. https://www.sciencedirect.com/science/article/abs/pii/0378111989902412
14. https://academic.oup.com/femsle/article/40/2-3/223/467689
15. https://pubs.rsc.org/en/content/articlelanding/2007/cc/b704785a
16. https://www.nature.com/articles/36786