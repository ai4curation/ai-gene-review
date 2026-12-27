---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-27T16:09:25.548565'
end_time: '2026-12-27T16:15:50.951708'
duration_seconds: 385.4
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: STAHA
  gene_id: lnuA
  gene_symbol: linA
  uniprot_accession: P06107
  protein_description: 'RecName: Full=Lincosamide resistance protein;'
  gene_info: Name=linA;
  organism_full: Staphylococcus haemolyticus.
  protein_family: Not specified in UniProt
  protein_domains: Aminoglyc_AdlTrfase. (IPR019646); NT_sf. (IPR043519); Aminoglyc_resit
    (PF10706)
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
  num_turns: 31
  total_cost_usd: 1.990707655
  session_id: 845a7bb3-a009-4623-bbe1-1cdbd58302f7
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 13
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P06107
- **Protein Description:** RecName: Full=Lincosamide resistance protein;
- **Gene Information:** Name=linA;
- **Organism (full):** Staphylococcus haemolyticus.
- **Protein Family:** Not specified in UniProt
- **Key Domains:** Aminoglyc_AdlTrfase. (IPR019646); NT_sf. (IPR043519); Aminoglyc_resit (PF10706)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "linA" matches the protein description above**
2. **Verify the organism is correct:** Staphylococcus haemolyticus.
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'linA' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **linA** (gene ID: lnuA, UniProt: P06107) in STAHA.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

PDF saved locally; reading it directly.

I now have the primary structural/biochemical paper in full plus the key supporting literature. Writing the report.

---

# Research Report: **linA / lnu(A)** (UniProt **P06107**) — Lincosamide O-nucleotidyltransferase of *Staphylococcus haemolyticus*

## Identity verification (passed)

The target is unambiguous and well-characterized. UniProt **P06107** (`LINA_STAHA`) is a 161-residue protein from *Staphylococcus haemolyticus* (NCBI taxon 1283), encoded by the gene historically named **linA** and now standardized as **lnu(A)** in the Lincosamide-NUcleotidyltransferase nomenclature and in CARD (ARO:3002835). The sequence derives from plasmid **pIP855** [PMID:3091456]. The UniProt domain signatures (IPR019646 *Aminoglyc_AdlTrfase*, the nucleotidyltransferase superfamily fold NT_sf / SSF81301, Pfam PF10706) and the two solved crystal structures (**PDB 4FO1** apo, **4WH5** lincomycin complex) all correspond to the same protein. The literature on linA/lnu(A) is directly about this protein and its close isoenzyme linA′/lnu(A′) from *S. aureus*. No ambiguity or cross-genus symbol confusion exists. I proceeded with full confidence.

One naming caution: the UniProt protein name "Lincosamide resistance protein" and the keyword `response to antibiotic` are generic. The actual molecular function — an **O-nucleotidyltransferase (adenylyltransferase)** — is established experimentally but is not captured by a specific GO molecular-function term (the project notes flag this as a GO ontology gap).

---

## 1. Primary molecular function — what reaction is catalyzed

**Lnu(A) is a lincosamide O-nucleotidyltransferase (adenylyltransferase; EC 2.7.7.–).** It inactivates lincosamide antibiotics by transferring a nucleoside-monophosphate group (physiologically AMP from ATP) onto a hydroxyl of the antibiotic's sugar moiety, releasing pyrophosphate. The modified antibiotic can no longer bind the 50S ribosomal 23S rRNA, so the drug loses its ability to block peptidyl transfer [Stogios et al. 2015, J Mol Biol 427:2229-2243, PMID:25900373; Brisson-Noël et al. 1988, J Biol Chem 263:15880-15887, PMID:2846528].

**Reaction and cofactor requirements** were defined biochemically in crude *S. haemolyticus* BM4610 and *S. aureus* BM4611 extracts: inactivation of both lincomycin and clindamycin "requires the presence of a nucleoside 5′-triphosphate (ATP, GTP, CTP, or UTP) as nucleotidyl donor and Mg²⁺ as cofactor" [PMID:2846528]. The enzyme therefore has **relaxed nucleotide-donor specificity** (any NTP) but an **absolute Mg²⁺ requirement**, consistent with the two-metal-ion nucleotidyltransferase chemistry of this fold.

**Substrate specificity (antibiotics):** Lnu(A) is a dedicated **lincosamide** enzyme. Its substrates are:
- **Lincomycin (LCM)** — the natural lincosamide
- **Clindamycin (CLI)** — the 7-chloro-7-deoxy semisynthetic lincosamide
- **Pirlimycin** — a veterinary lincosamide (listed by CARD as an affected drug)

It does **not** act on the chemically distinct aminoglycosides, despite sharing the ancestral nucleotidyltransferase fold with the aminoglycoside enzymes ANT(2″)/ANT(4′) [PMID:25900373].

**Measured kinetics (purified recombinant Lnu(A), continuous pyrophosphate assay, pH 7.5, 2 mM MgCl₂; Table 1 of PMID:25900373):**

| Substrate | k_cat (s⁻¹) | K_M (µM) | k_cat/K_M (s⁻¹M⁻¹) |
|---|---|---|---|
| Clindamycin (CLI) | 0.35 ± 0.01 | 4.2 ± 0.4 | 8 × 10⁴ |
| Lincomycin (LCM) | 0.42 ± 0.01 | 7.8 ± 0.5 | 5 × 10⁴ |
| ATP | 0.54 ± 0.01 | 160.8 ± 9.7 | 3 × 10³ |

Lnu(A) has **low-micromolar affinity for both lincosamides** and mid-micromolar affinity for ATP. Notably, by k_cat/K_M it is a slightly *better* catalyst on clindamycin than on lincomycin in vitro — a point that matters for the phenotype discussion below. These parameters are comparable to the structurally divergent orthologs Lnu(B) and Lnu(D), establishing that "a high variation in sequence does not translate into different chemistry" across the Lnu family [PMID:25900373].

### Site of modification — an important refinement over the original literature

The original 1988 study, using ³¹P/¹H NMR and periodate oxidation on the products from staphylococcal extracts, reported **lincomycin 3-(5′-adenylate)** and **clindamycin 4-(5′-adenylate)** — i.e., it concluded the two lincosamides were adenylylated at *different* positions, and named the enzyme the "3-lincomycin, 4-clindamycin O-nucleotidyltransferase" [PMID:2846528]. This "3/4" naming persists in several reviews.

The **2015 structural/NMR work supersedes this detail**: purified Lnu(A) (and Lnu(D), and the previously studied Lnu(B)) catalyze **3′-O-nucleotidylylation of both LCM and CLI** — modification of the **3′-hydroxyl of the methylthiolincosamide (galactose-like) sugar ring** in both antibiotics, shown directly by ¹H-NMR of the reaction products and corroborated by the crystal structure [PMID:25900373]. In the Lnu(A)–lincomycin complex the **3′-OH of the sugar is the catalytically positioned hydroxyl**, hydrogen-bonded to active-site residues and coordinating the magnesium ion. (The "position 3 vs 4" discrepancy reflects differing ring-numbering conventions for lincomycin vs clindamycin rather than a true mechanistic difference; the modern, structurally grounded statement is that Lnu(A) adenylylates the 3′-OH of the lincosamide sugar.) For GO/annotation purposes the defensible statement is **lincosamide O-adenylyltransferase acting on the lincosamide 3′-hydroxyl.**

---

## 2. Three-dimensional structure and catalytic mechanism

Lnu(A) is the first lincosamide nucleotidyltransferase of the *staphylococcal* Lnu(A) subfamily to be structurally characterized, and it is "the most distant branch" of the Lnu family relative to the previously studied Lnu(B)/LinB [PMID:25900373].

**Fold and architecture (PDB 4FO1 apo, 2.0 Å; 4WH5 LCM complex, 1.82 Å; both from *S. haemolyticus*, Se-Met, space group P2₁):**
- **Two-domain "Pacman" architecture.** An N-terminal **nucleotidyltransferase domain (NTD, residues ~4–96)**: a canonical NT fold with a curved central β-sheet (topology α1-β1-α2-β2-α3-β3-β4-β5) flanked by α-helices, forming one face of a large acidic active-site cleft. A structurally **novel C-terminal domain (CTD, residues ~97–161)**: four β-strands forming two β-hairpins (β6-β7, β8-β9) plus a small α-helix (α4) and an α5/α6 two-helix bundle.
- **The active site sits in the cleft between NTD and CTD** (volume ~1681 Å³, strongly acidic). In the apo structure a HEPES buffer molecule occupies this cavity; in 4WH5 lincomycin occupies the same position in both protomers [PMID:25900373].

**Catalytic / metal-binding residues (all Lnu(A) numbering; from Fig. 4 and text of PMID:25900373):**
- **D46, D48, D90** — three conserved acidic residues on strands β2 and β5 that line the cavity and **coordinate two Mg²⁺ ions** (together with ordered waters). One Mg²⁺ is fully coordinated (D46, D48, D90 side chains + waters); the second is five-coordinate (D46, D48 + three waters).
- **D90** — proposed **catalytic acid/base**, by direct analogy to the equivalent residue in the aminoglycoside enzyme ANT(2″)-Ia (Lnu(A) D46/D48/D90 superimpose on ANT(2″)-Ia D44/D46/D86).
- **D48, R78, D90** — hydrogen-bond the catalytically critical **3′-OH of the lincosamide sugar**, which also coordinates the magnesium; **H92** hydrogen-bonds the lincosamide.
- **Hydrophobic propylproline pocket (CTD):** W26, F114, W118, F119, I132, A136, F140 cradle the hydrophobic propylproline moiety of the antibiotic — these determine lincosamide (vs aminoglycoside) selectivity.

**Mechanism:** Like other NT-fold resistance enzymes, Lnu(A) catalyzes an **in-line nucleophilic attack of the antibiotic 3′-hydroxyl on the α-phosphate of the bound NTP**, with the two active-site Mg²⁺ ions (held by D46/D48/D90) stabilizing the transition state and the leaving pyrophosphate, and D90 acting as the general base to deprotonate the attacking hydroxyl. The products are the 3′-O-adenylylated (inactive) antibiotic and pyrophosphate. The nucleotide-binding subsite was inferred (no ATP-bound structure was obtained): an unoccupied ~1400 Å³ pocket adjacent to the α2/β2 NTD elements, the Mg²⁺ ions, and the sugar is appropriately placed, with R42 or R45 of the NTD proposed to contact the phosphate tail [PMID:25900373].

**Oligomeric state:** Lnu(A) is a **homodimer** (and possibly higher oligomers) in solution by analytical gel filtration, and the crystal asymmetric unit is a dimer with a 1032 Å² interface formed **exclusively through CTD–CTD (largely hydrophobic) contacts.** The dimer is functionally relevant: **Tyr144′ reaches across the dimer interface from the partner protomer to hydrogen-bond the bound lincosamide** — i.e., the active site is completed in *trans* by the second subunit [PMID:25900373]. This contrasts with ANT(2″)-Ia, which is monomeric (it lacks the α-helix that would support dimerization).

**Evolutionary/structural relationships (Table 3, Fig. 2 of PMID:25900373):** Lnu(A) shares only **~27% identity with Lnu(C)/Lnu(D), ~19% with ANT(2″)-Ia, and just ~9% with Lnu(B)** — the Lnu family is extraordinarily sequence-diverse while converging on the same chemistry. The closest structural homologs are ANT(2″)-Ia (Z-score 16.2, 18% identity), the hypothetical NTase TM1012 from *Thermotoga maritima*, the *H. pylori* NTase JHP933, and various cellular nucleotidyltransferases (DNA pol β/λ, poly(U) polymerase, cGAMP synthase, CCA-adding enzymes). The authors conclude Lnu and ANT antibiotic NTases **evolved independently from ancestral cellular nucleotidyltransferases** ("protoresistance"), each recruiting a structurally distinct CTD to read a different antibiotic scaffold while conserving the catalytic NTD [PMID:25900373].

---

## 3. Subcellular localization

Lnu(A) is a small (161-aa, ~19 kDa) **soluble cytoplasmic enzyme**. It carries no signal peptide, no transmembrane segment, and no secretion/lipidation signal, consistent with the UniProt record (CHAIN 1–161, no topology features) and with the crystallized construct being a cytosolic globular protein purified from *E. coli* cytoplasm. Its substrates — lincomycin, clindamycin — and co-substrate (NTP + Mg²⁺) are intracellular, and its product must be generated inside the cell to prevent drug–ribosome engagement. There is no direct experimental localization study (e.g., fractionation or microscopy) of the native protein; the cytoplasmic assignment is a structure/sequence-based inference (ACT: an inferred, non-core "where" that follows from the biochemistry rather than a measured location). This matches the general mechanism of Lnu enzymes as cytoplasmic antibiotic-modifying enzymes [PMID:25900373; PMID:2846528].

---

## 4. Biological role and resistance phenotype — the pathway context

**The biological process is antibiotic (lincosamide) inactivation / antibiotic resistance** (GO:0046677 response to antibiotic / drug catabolic / antibiotic inactivation). Lnu(A) is not part of any host metabolic or signaling pathway; it is a **mobile, plasmid-borne resistance determinant** whose "pathway" is the enzymatic detoxification of an incoming drug.

**Genetic context and mobility:** linA/lnu(A) was first found on the small (2.5-kb) plasmid **pIP855** of *S. haemolyticus* BM4610 [Leclercq et al. 1985, AAC 28:421-424, PMID:3907492; PMID:3091456]. It is carried on a family of **small (~2.3–3.8 kb) rolling-circle-type staphylococcal plasmids** that typically encode only a *rep* gene and lnu(A); Lüthje & Schwarz 2007 characterized nine novel such plasmid types from bovine coagulase-negative staphylococci, with Lnu(A) proteins 91.3–100% identical and resistance level tracking lnu(A) transcript abundance [Lüthje & Schwarz 2007, J Antimicrob Chemother 59:600-606]. The gene is widespread and **not species-specific**, detected across staphylococcal species (including *S. aureus*, *S. haemolyticus*, *S. chromogenes*, *S. equorum*, *S. lugdunensis*, *S. hominis*, *S. rostri*) and transferable to enterococci [Leclercq et al. 1987, AAC 31:1887-1891, PMID:3439797; MDR-plasmid and WGS surveys].

**The characteristic "L phenotype" — resistance to lincomycin, apparent susceptibility to clindamycin.** This is the defining and clinically most important feature of lnu(A):
- lnu(A)-positive staphylococci are **highly resistant to lincomycin** (e.g., MIC ≈ 64 µg/mL in *S. haemolyticus* BM4610 / *S. aureus* BM4611) but **appear susceptible to clindamycin** (MIC ≈ 0.12 µg/mL) on routine testing [as summarized in Bozdogan et al. 1999, AAC 43:925-929; PMID:2846528].
- Because clindamycin's MIC stays below the resistance breakpoint, **the L phenotype is missed unless lincomycin (or pirlimycin) is tested** rather than clindamycin.
- The apparent clindamycin "susceptibility" is deceptive: Lnu(A) *does* adenylylate clindamycin in vitro (indeed with the best k_cat/K_M of its substrates), and the enzyme **abolishes the bactericidal activity of clindamycin** even where the MIC remains low [PMID:3439797, as cited by Achard et al. 2005, AAC 49:2716-2719, PMID:15980341]. Thus clindamycin is inactivated but a residual bacteriostatic effect keeps the MIC under the breakpoint — a mismatch between in-vitro MIC and true drug killing that has therapeutic-failure implications.
- Where lnu(A)-positive staphylococci are *constitutively* clindamycin-resistant (cMLS_B), that resistance comes from a co-carried *erm* (ribosomal methylase) gene, **not** from lnu(A) [*S. hominis* study, PMC4752575].

In *S. aureus* the isoenzyme **linA′/lnu(A′)** (BM4611) is 93% identical at the DNA level and differs from Lnu(A) by only **14 amino acid substitutions** over the 161-residue protein; the two are functionally equivalent "3-lincomycin, 4-clindamycin O-nucleotidyltransferases" [PMID:2846528]. lnu(A) in MRSA ST398 (livestock-associated) produces the same high-level-lincomycin-resistant / clindamycin-susceptible phenotype [Lozano et al. 2011, Clin Microbiol Infect].

**Clinical/veterinary relevance:** lnu(A) is common in animal-associated and some human staphylococci, frequently on mobilizable small plasmids co-located with other resistance genes, and is monitored because the L-phenotype can lead to **under-reporting of lincosamide resistance and to clindamycin treatment failure** when only clindamycin is tested [reviews; recent lincosamide-resistance review Yang et al. 2024, Clin Microbiol Rev 37:e00161-23].

---

## 5. Summary of the core function (for annotation)

- **Molecular function:** lincosamide **O-adenylyltransferase / nucleotidyltransferase** — transfers NMP (AMP from ATP; also accepts GTP/CTP/UTP) onto the **3′-hydroxyl** of the lincosamide sugar, with an absolute **Mg²⁺** requirement; two-metal-ion NT-fold chemistry; D46/D48/D90 bind Mg²⁺, D90 the likely catalytic base [PMID:25900373; PMID:2846528]. GO lacks a specific term for this activity; `GO:0016740` transferase activity (or a nucleotidyltransferase child, `GO:0016779`) is the closest interim MF, and a dedicated **lincosamide O-nucleotidyltransferase** term is a justified ontology proposal.
- **Substrates:** lincomycin, clindamycin, pirlimycin (lincosamides only; not aminoglycosides). Low-µM K_M for the antibiotics; k_cat/K_M ≈ 8×10⁴ (CLI), 5×10⁴ (LCM) M⁻¹s⁻¹.
- **Localization:** soluble cytoplasmic enzyme; functional **homodimer** with the active site completed in *trans* (Tyr144′) [PMID:25900373].
- **Biological process:** enzymatic **inactivation of lincosamide antibiotics → antibiotic resistance** (GO:0046677 / antibiotic catabolism); a plasmid-encoded mobile resistance determinant, not part of host metabolism.
- **Phenotype:** high-level lincomycin resistance with apparent (but false) clindamycin susceptibility — the "L phenotype"; clindamycin's bactericidal activity is nonetheless abolished.
- **Structures:** PDB **4FO1** (apo, 2.0 Å) and **4WH5** (lincomycin complex, 1.82 Å), *S. haemolyticus*.

### Highest-value evidence
- **Primary structural + enzymatic:** Stogios, Evdokimova, Morar, Koteva, Wright, Courvalin, Savchenko (2015) *J Mol Biol* 427:2229-2243 [PMID:25900373; PDB 4FO1, 4WH5] — the definitive mechanism, structure, kinetics, dimerization, and 3′-OH site assignment for Lnu(A) itself.
- **Original biochemistry:** Brisson-Noël, Delrieu, Samain, Courvalin (1988) *J Biol Chem* 263:15880-15887 [PMID:2846528] — NTP+Mg²⁺ requirement, product identification, linA/linA′ comparison.
- **Gene/sequence & plasmid origin:** Brisson-Noël & Courvalin (1986) *Gene* 43:247-253 [PMID:3091456]; Leclercq et al. (1985) *AAC* 28:421-424 [PMID:3907492].
- **Phenotype/epidemiology:** Leclercq et al. (1987) *AAC* 31:1887-1891 [PMID:3439797]; Lüthje & Schwarz (2007) *J Antimicrob Chemother* 59:600-606; Yang et al. (2024) *Clin Microbiol Rev* 37:e00161-23.

**Sources:**
- [Stogios et al. 2015, J Mol Biol — PMC4433856](https://pmc.ncbi.nlm.nih.gov/articles/PMC4433856) (read in full via the HHS Public Access author manuscript PDF)
- [RCSB PDB 4WH5 (Lnu(A)–lincomycin complex)](https://www.rcsb.org/structure/4WH5) · [RCSB PDB 4FO1 (apo Lnu(A))](https://www.rcsb.org/structure/4FO1)
- [Brisson-Noël et al. 1988, J Biol Chem (abstract)](https://pubmed.ncbi.nlm.nih.gov/2846528/) · [Brisson-Noël & Courvalin 1986, Gene](https://doi.org/10.1016/0378-1119(86)90213-1)
- [Leclercq et al. 1985, AAC — PMC180265](https://pmc.ncbi.nlm.nih.gov/articles/PMC180265) · [Leclercq et al. 1987, AAC — PMC175821](https://pmc.ncbi.nlm.nih.gov/articles/PMC175821/)
- [Bozdogan et al. 1999 (linB; linA/linA′ background) — PMC89227](https://pmc.ncbi.nlm.nih.gov/articles/PMC89227) · [Achard et al. 2005 (lnu(C); clindamycin bactericidal point) — PMC1168647](https://pmc.ncbi.nlm.nih.gov/articles/PMC1168647)
- [CARD lnuA (ARO:3002835)](https://card.mcmaster.ca/ontology/39269) · [Yang et al. 2024, Clin Microbiol Rev review](https://journals.asm.org/doi/full/10.1128/cmr.00161-23)
- [Kløve et al. 2023, Vet Sci (S. rostri lnuA)](https://doi.org/10.3390/vetsci10090530) · [S. lugdunensis lnu(A) plasmid 2022 — PMC9380557](https://pmc.ncbi.nlm.nih.gov/articles/PMC9380557/)

**Key uncertainties / notes for curation:** (i) The "3-lincomycin / 4-clindamycin" position language from the 1988 paper is superseded by the 2015 NMR+structural assignment of **3′-OH modification for both** substrates — annotate the modified position accordingly. (ii) No ATP-bound structure exists; the nucleotide subsite and the D90-as-base role are strong inferences (from ANT(2″)-Ia homology), not directly proven by mutagenesis — **no Lnu(A) active-site mutants were tested** in the 2015 study. (iii) Subcellular localization is inferential (sequence/structure), not experimentally measured. (iv) GO currently has no specific lincosamide-nucleotidyltransferase MF term — this is a genuine ontology gap worth a term request.

## Citations

1. https://pmc.ncbi.nlm.nih.gov/articles/PMC4433856
2. https://www.rcsb.org/structure/4WH5
3. https://www.rcsb.org/structure/4FO1
4. https://pubmed.ncbi.nlm.nih.gov/2846528/
5. https://doi.org/10.1016/0378-1119(86
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC180265
7. https://pmc.ncbi.nlm.nih.gov/articles/PMC175821/
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC89227
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC1168647
10. https://card.mcmaster.ca/ontology/39269
11. https://journals.asm.org/doi/full/10.1128/cmr.00161-23
12. https://doi.org/10.3390/vetsci10090530
13. https://pmc.ncbi.nlm.nih.gov/articles/PMC9380557/