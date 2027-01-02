---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-27T15:53:22.388414'
end_time: '2026-12-27T15:56:13.567187'
duration_seconds: 171.18
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: ENTCL
  gene_id: aac6-Ib
  gene_symbol: aac(6')-Ib
  uniprot_accession: A0A076UB44
  protein_description: 'RecName: Full=Aminoglycoside N(6'')-acetyltransferase type
    1 {ECO:0000256|ARBA:ARBA00017677}; EC=2.3.1.82 {ECO:0000256|ARBA:ARBA00012888};
    AltName: Full=AAC(6'')-I {ECO:0000256|ARBA:ARBA00079472}; AltName: Full=Aminoglycoside
    resistance protein {ECO:0000256|ARBA:ARBA00029660};'
  gene_info: Name=aac(6')-Ib {ECO:0000313|EMBL:AIK02012.1};
  organism_full: Enterobacter cloacae.
  protein_family: Not specified in UniProt
  protein_domains: Acyl_CoA_acyltransferase. (IPR016181); GNAT_dom. (IPR000182); N6_acetyl_AAC6.
    (IPR030971); Acetyltransf_8 (PF13523)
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
  web_search_requests: 7
  num_turns: 20
  total_cost_usd: 1.1901374000000002
  session_id: 96a0bca1-c828-438c-954f-ec3f2a2d2f87
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  assistant_text_blocks: 1
citation_count: 12
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** A0A076UB44
- **Protein Description:** RecName: Full=Aminoglycoside N(6')-acetyltransferase type 1 {ECO:0000256|ARBA:ARBA00017677}; EC=2.3.1.82 {ECO:0000256|ARBA:ARBA00012888}; AltName: Full=AAC(6')-I {ECO:0000256|ARBA:ARBA00079472}; AltName: Full=Aminoglycoside resistance protein {ECO:0000256|ARBA:ARBA00029660};
- **Gene Information:** Name=aac(6')-Ib {ECO:0000313|EMBL:AIK02012.1};
- **Organism (full):** Enterobacter cloacae.
- **Protein Family:** Not specified in UniProt
- **Key Domains:** Acyl_CoA_acyltransferase. (IPR016181); GNAT_dom. (IPR000182); N6_acetyl_AAC6. (IPR030971); Acetyltransf_8 (PF13523)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "aac(6')-Ib" matches the protein description above**
2. **Verify the organism is correct:** Enterobacter cloacae.
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'aac(6')-Ib' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **aac(6')-Ib** (gene ID: aac6-Ib, UniProt: A0A076UB44) in ENTCL.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

The gene is unambiguously identified. I have what I need to write the report.

---

# Research Report: *aac(6′)-Ib* — Aminoglycoside 6′-*N*-acetyltransferase type Ib (UniProt A0A076UB44, *Enterobacter cloacae*)

## Identity verification and summary

The target is confirmed, with no ambiguity. UniProt **A0A076UB44** is the product of the plasmid-borne gene *aac(6′)-Ib*, carried on plasmid pCY-MdT of the extensively drug-resistant, VIM-1–producing *Enterobacter cloacae* strain CY01 from China ([Yang et al. 2014, *Antimicrob Agents Chemother* 58:6328–6330, PMID:25114139](https://doi.org/10.1128/AAC.03060-14)). The CARD cross-reference in the UniProt record assigns this specific sequence to the **AAC(6′)-Ib8** allele (CARD ARO:3002579). The protein is 225 aa, with a C-terminal GNAT (GCN5-related *N*-acetyltransferase) domain (PROSITE PS51186, residues 49–216; Pfam PF13523 "Acetyltransf_8"; InterPro IPR000182 GNAT domain, IPR030971 N6_acetyl_AAC6) and a disordered N-terminal region (residues 1–34). The gene symbol, the EC number (**2.3.1.82**), the organism (*E. cloacae*), and the domain architecture are all mutually consistent and match an enormous, well-characterized literature on the AAC(6′)-Ib enzyme family. Everything below refers to this enzyme; the UniProt entry itself is a TrEMBL/computationally annotated record (protein existence level 4, "Predicted"), so the functional evidence comes from the characterized AAC(6′)-Ib enzyme of which this is an allelic variant.

One caveat worth stating up front: experimental biochemistry and structures were determined mostly on closely related AAC(6′)-Ib alleles (the canonical *Klebsiella pneumoniae*/Tn*1331* Ib, and variants Ib11, Ib-cr), which differ from the *E. cloacae* Ib8 allele by only a few residues, chiefly in a hypervariable N-terminal stretch and at a handful of specificity-determining positions. The core catalytic function is shared across the family; allele-specific substrate breadth is the main thing that varies (see below).

---

## 1. Primary molecular function: the reaction catalyzed and substrate specificity

**Core reaction.** AAC(6′)-Ib is a **coenzyme-A–dependent acetyltransferase** that transfers the acetyl group from **acetyl-CoA** to the amine at the **6′ position** of the 2-deoxystreptamine (ring I) of susceptible aminoglycoside antibiotics (EC 2.3.1.82):

> aminoglycoside + acetyl-CoA → N(6′)-acetyl-aminoglycoside + CoA + H⁺

The UniProt catalytic-activity annotation gives the Rhea-registered representative: kanamycin B + acetyl-CoA → N(6′)-acetylkanamycin B + CoA + H⁺ (RHEA:16449). *N*-acetylation of the 6′-amino group sterically and electrostatically abolishes the drug's high-affinity binding to its 16S rRNA target in the 30S ribosomal decoding (A) site, so the modified aminoglycoside can no longer cause mistranslation — this is the molecular basis of resistance ([Ramirez & Tolmasky 2010, *Drug Resist Updat* 13:151–171; family review](https://pmc.ncbi.nlm.nih.gov/articles/PMC3448186/)).

**Substrate specificity (aminoglycosides).** AAC(6′)-Ib is the single most clinically important aminoglycoside 6′-*N*-acetyltransferase. It is an **AAC(6′)-I-type** enzyme, meaning it confers resistance to **amikacin** (the defining feature of the type I vs type II split) in addition to **kanamycin, tobramycin, netilmicin, dibekacin, sisomicin, and 2′-N-ethylnetilmicin**. It does **not** efficiently acetylate **gentamicin C1** (which lacks a 6′-amino group on one component), nor **streptomycin** or **apramycin**; amikacin resistance but gentamicin-C-sparing is the clinical signature ([Ramirez, Nikolaidis & Tolmasky 2013, "Rise and dissemination of aminoglycoside resistance: the aac(6′)-Ib paradigm," *Front Microbiol* 4:121](https://www.frontiersin.org/articles/10.3389/fmicb.2013.00121/full)). The AAC(6′)-Ib enzyme accounts for the majority of the AAC(6′)-I activity in Gram-negative clinical isolates — it has been reported in **>70%** of AAC(6′)-I–producing Gram-negative clinical isolates ([Ramirez et al. 2013, *Front Microbiol*](https://www.frontiersin.org/articles/10.3389/fmicb.2013.00121/full)).

**Residue determinants of specificity.** Substrate breadth within the family is tuned by a few positions:
- Position **119** (**Leu vs Ser**) governs amikacin resistance: the amikacin-conferring Ib variants typically carry particular residues here, and single substitutions at 119 shift the amikacin phenotype ([Ramirez et al. 2013, *Front Microbiol*](https://www.frontiersin.org/articles/10.3389/fmicb.2013.00121/full); note that NCBI reports many Ib entries with the same name but non-identical sequences).
- Variants **AAC(6′)-Ib11** carry **Q106L/L107S** substitutions that broaden the resistance spectrum (adding, e.g., gentamicin activity). Structurally these substitutions lie *away* from the aminoglycoside-binding pocket, along the groove that binds the pantetheine arm of acetyl-CoA, and act by disrupting a flap region rather than by directly contacting the drug ([Maurice et al. 2008, *EMBO Rep* 9:344–349, doi:10.1038/embor.2008.9](https://doi.org/10.1038/embor.2008.9); PDB [2PR8](https://www.rcsb.org/structure/2PR8), [2PRB](https://www.rcsb.org/structure/2PRB)).

**The fluoroquinolone "cr" variant — an expanded substrate repertoire.** A medically important derivative, **AAC(6′)-Ib-cr**, carries two substitutions, **Trp102Arg and Asp179Tyr**, that together are necessary and sufficient to confer a *novel* second activity: *N*-acetylation of the **piperazinyl secondary amine of fluoroquinolones** such as **ciprofloxacin and norfloxacin**, reducing their activity. This was the first demonstration of an aminoglycoside-modifying enzyme acting on a chemically unrelated antibiotic class ([Robicsek et al. 2006, "Fluoroquinolone-modifying enzyme: a new adaptation of a common aminoglycoside acetyltransferase," *Nat Med* 12:83–88, PMID:16369542](https://www.nature.com/articles/nm1347)). Structural and kinetic analysis showed Tyr179 provides π-stacking against the quinolone ring and that the cr substitutions mildly reduce aminoglycoside activity while adding fluoroquinolone activity ([Vetting et al. 2008, "Mechanistic and structural analysis of AAC(6′)-Ib and its bifunctional, fluoroquinolone-active AAC(6′)-Ib-cr variant," *Biochemistry* 47:9825–9835, PMID:18710261](https://pmc.ncbi.nlm.nih.gov/articles/PMC2855648/)). The specific *E. cloacae* Ib8 allele in this record is not the cr variant (it would require those substitutions), but it belongs to the same readily-evolving family.

---

## 2. Enzymatic mechanism and structure

AAC(6′)-Ib adopts the canonical **GNAT fold** (GCN5-related *N*-acetyltransferase superfamily; SCOP Acyl-CoA N-acyltransferases, SSF55729), a mixed α/β fold with a central β-sheet that binds acetyl-CoA in a characteristic splayed "V" and positions the thioester for direct acetyl transfer. Cross-references in the UniProt record (CDD cd04301 NAT_SF; Gene3D 3.40.630.30; NCBIfam NF033074 "AAC_6p_Ib," TIGR04431) confirm the family assignment.

**Kinetic mechanism.** Initial-velocity and dead-end inhibition studies support an **ordered sequential (ternary-complex) mechanism** in which **acetyl-CoA binds first**, followed by the aminoglycoside acceptor; pH-dependence of the kinetic parameters indicates **acid/base-assisted direct acetyl transfer** (no covalent acyl-enzyme intermediate) ([Vetting et al. 2008, *Biochemistry*, PMID:18710261](https://pmc.ncbi.nlm.nih.gov/articles/PMC2855648/); consistent with Kim et al. 2007 reporting acetyl-CoA as the first substrate to bind). This "direct transfer within a ternary complex" is typical of GNAT acetyltransferases.

**Crystal structures.** Multiple structures of AAC(6′)-Ib and variants have been solved with donor and acceptor ligands:
- **Narrow-spectrum Ib** with coenzyme A at **1.8 Å**, and with CoA + kanamycin ([Maurice et al. 2008, *EMBO Rep*](https://doi.org/10.1038/embor.2008.9); PDB 2PRB).
- **AAC(6′)-Ib11** (broad-spectrum variant) at 2.1 Å (PDB [2PR8](https://www.rcsb.org/structure/2PR8)).
- Complexes with **CoA + kanamycin** (PDB [2QIR](https://www.rcsb.org/structure/2QIR), 2.40 Å) and **kanamycin C + acetyl-CoA** ([PDB 1V0C](https://www.rcsb.org/structure/1V0C), 2.20 Å).

A distinctive structural feature of Ib is a **long α-helical "flap" that lids the antibiotic-binding pocket**, with a loop contacting the aminoglycoside rings; this extended flap is specific to AAC(6′)-Ib. The spectrum-broadening Q106L/L107S substitutions act by **disrupting this flap region**, remodeling the acceptor site from a distance ([Maurice et al. 2008, *EMBO Rep*](https://doi.org/10.1038/embor.2008.9)).

**Oligomeric state — note a conflict.** The UniProt record for this entry annotates the subunit as a **homodimer** (ARBA computational prediction). However, direct solution studies (gel filtration) found that **wild-type AAC(6′)-Ib and AAC(6′)-Ib-cr are monomers**, while the broadened Ib11 shows a monomer/dimer equilibrium ([Vetting et al. 2008, PMID:18710261](https://pmc.ncbi.nlm.nih.gov/articles/PMC2855648/); [Maurice et al. 2008](https://doi.org/10.1038/embor.2008.9)). The experimental data favor a **monomer** as the functional species for the narrow-spectrum enzyme; the UniRule "homodimer" annotation on this TrEMBL record should be treated with caution.

---

## 3. Subcellular localization — where the enzyme acts

This has been directly tested. Although early work speculated that some aminoglycoside acetyltransferases might be periplasmic (consistent with intercepting the drug during uptake), AAC(6′)-Ib was shown to be **cytoplasmic**. Déry et al. used three independent approaches in *E. coli* carrying the Tn*1331*-encoded *aac(6′)-Ib*: (i) **spheroplast/periplasmic fractionation** showed most of the protein in the cytoplasm, not the periplasm; (ii) a **PhoA (alkaline phosphatase) gene fusion** confirmed a cytoplasmic disposition; and (iii) **fluorescence microscopy of an AAC(6′)-Ib–CFP fusion** showed the enzyme **evenly distributed throughout the cytoplasm** ([Dery et al. 2003, "The aminoglycoside 6′-N-acetyltransferase type Ib encoded by Tn1331 is evenly distributed within the cell's cytoplasm," *Antimicrob Agents Chemother* 47:2897–2902, PMC182613](https://pmc.ncbi.nlm.nih.gov/articles/PMC182613/)). This fits the catalytic chemistry: the enzyme requires **acetyl-CoA**, a cytoplasmic cofactor, so acetylation occurs on aminoglycoside molecules that have entered the cytoplasm, en route to (and competing with) their ribosomal target. The N-terminal region of the protein is variable among alleles and includes the disordered stretch (residues 1–34 in this entry); it does not function as a cleaved secretory signal peptide.

GO cellular-component terms are absent from the current annotation set for this entry, which is consistent with the TrEMBL/predicted status; the experimental evidence supports **cytoplasm (GO:0005737 / cytosol)** as the site of function.

---

## 4. Biological process / pathway context

The biological role is **antibiotic inactivation / antibiotic resistance** — the enzyme is a resistance determinant, not part of the host cell's endogenous metabolism. Its "pathway" is a **detoxification/drug-inactivation step**: it intercepts and chemically inactivates aminoglycosides in the cytoplasm before (or in competition with) their binding to the 30S ribosomal decoding site, thereby preventing the drug-induced translational miscoding and membrane damage that normally kill the cell ([Ramirez & Tolmasky 2010, *Drug Resist Updat*](https://pmc.ncbi.nlm.nih.gov/articles/PMC3448186/)). The current GOA annotations capture this at a coarse level: `GO:0047663 aminoglycoside 6′-N-acetyltransferase activity` (from EC mapping), `GO:0016407 acetyltransferase activity`, and `GO:0046677 response to antibiotic` — all electronic (IEA) inferences, appropriate given the record's predicted status.

**Genetic and dissemination context (why this allele exists in *E. cloacae* CY01).** The clinical significance of *aac(6′)-Ib* is amplified by its mobility:
- It is characteristically embedded as a **gene cassette in class 1 integrons** and within the transposon **Tn*1331*** (which bundles *aac(6′)-Ib* with *aadA*/*ant(3″)* and β-lactamase genes), enabling co-selection of multidrug resistance ([Ramirez et al. 2013, *Front Microbiol*](https://www.frontiersin.org/articles/10.3389/fmicb.2013.00121/full)).
- In strain CY01 specifically, the gene sits on the multidrug-resistance plasmid **pCY-MdT**, in a genome that also carries the carbapenemase **VIM-1** ([Yang et al. 2014, PMID:25114139](https://doi.org/10.1128/AAC.03060-14)) — a typical "resistome" clustering where the aminoglycoside acetyltransferase is one module among many.

**Clinical pathway note on newer drugs.** Because resistance depends on acetylating the 6′ position, aminoglycosides engineered to block that chemistry evade it: **plazomicin** carries a 6′-hydroxyethyl substituent that protects the 6′ amine from AAC(6′) enzymes, and plazomicin retains activity against the large majority of *aac(6′)-Ib*-carrying isolates (e.g., active against ~99% of *aac(6′)-Ib*⁺ isolates in one surveillance set, MIC₅₀/₉₀ 0.25/1 mg/L) ([Castanheira et al., SENTRY surveillance, discussed in plazomicin reviews](https://pmc.ncbi.nlm.nih.gov/articles/PMC7475792/)). This is direct functional corroboration that the 6′ amine is the enzyme's point of attack.

---

## 5. Evidence summary and confidence

| Claim | Evidence type | Strength | Key references |
|---|---|---|---|
| 6′-*N*-acetyltransferase, acetyl-CoA–dependent; EC 2.3.1.82 | Enzymology + structure (family) | Strong (experimental on close alleles) | Vetting 2008 (PMID:18710261); Maurice 2008 |
| Amikacin + kanamycin/tobramycin/netilmicin substrate spectrum; spares gentamicin C | Resistance profiling across isolates/variants | Strong | Ramirez et al. 2013 (*Front Microbiol*) |
| Ordered sequential mechanism, acetyl-CoA binds first; direct acid/base-assisted transfer | Steady-state kinetics, pH dependence, dead-end inhibition | Strong | Vetting 2008 (PMID:18710261) |
| GNAT fold; helical flap over acceptor site | X-ray crystallography (2PRB, 2PR8, 2QIR, 1V0C) | Strong | Maurice 2008; Vetting 2008 |
| Cytoplasmic localization | Fractionation + PhoA fusion + CFP microscopy | Strong (experimental) | Dery et al. 2003 (PMC182613) |
| cr variant also acetylates fluoroquinolones (Trp102Arg/Asp179Tyr) | Biochemistry + structure | Strong (for cr allele; not this allele) | Robicsek 2006 (PMID:16369542); Vetting 2008 |
| Monomer in solution (vs UniProt "homodimer") | Gel filtration | Moderate; conflicts with the record's ARBA annotation | Vetting 2008; Maurice 2008 |
| This allele = AAC(6′)-Ib8 on plasmid pCY-MdT, *E. cloacae* CY01 | Genome/plasmid sequencing; CARD assignment | Strong (for identity) | Yang 2014 (PMID:25114139); CARD ARO:3002579 |

**Bottom line.** A0A076UB44 is a plasmid-encoded **aminoglycoside 6′-*N*-acetyltransferase of the AAC(6′)-Ib family (allele Ib8)**. Its primary function is CoA-dependent acetylation of the 6′-amino group of 4,6-disubstituted 2-deoxystreptamine aminoglycosides — conferring amikacin/kanamycin/tobramycin resistance while sparing gentamicin C — via a monomeric GNAT-fold enzyme using an ordered, acetyl-CoA-first, ternary-complex mechanism. It functions in the **bacterial cytoplasm**, where it inactivates incoming aminoglycosides before they reach the ribosome, and its biological role is purely one of **antibiotic resistance**, propagated by integron/transposon mobility within multidrug-resistant *Enterobacter cloacae*.

---

### Sources
- [Vetting MW et al. 2008, *Biochemistry* 47:9825–9835 (PMID:18710261) — mechanism & structure of AAC(6′)-Ib and Ib-cr](https://pmc.ncbi.nlm.nih.gov/articles/PMC2855648/)
- [Maurice F et al. 2008, *EMBO Rep* 9:344–349 — crystal structures of narrow- and broad-spectrum variants](https://doi.org/10.1038/embor.2008.9) ([PDB 2PR8](https://www.rcsb.org/structure/2PR8), [2PRB](https://www.rcsb.org/structure/2PRB), [2QIR](https://www.rcsb.org/structure/2QIR), [1V0C](https://www.rcsb.org/structure/1V0C))
- [Robicsek A et al. 2006, *Nat Med* 12:83–88 (PMID:16369542) — AAC(6′)-Ib-cr fluoroquinolone-modifying variant](https://www.nature.com/articles/nm1347)
- [Dery KJ et al. 2003, *Antimicrob Agents Chemother* 47:2897–2902 (PMC182613) — cytoplasmic localization](https://pmc.ncbi.nlm.nih.gov/articles/PMC182613/)
- [Ramirez MS, Nikolaidis N & Tolmasky ME 2013, *Front Microbiol* 4:121 — the *aac(6′)-Ib* paradigm review](https://www.frontiersin.org/articles/10.3389/fmicb.2013.00121/full)
- [Ramirez MS & Tolmasky ME 2010, *Drug Resist Updat* 13:151–171 — aminoglycoside-modifying enzymes review](https://pmc.ncbi.nlm.nih.gov/articles/PMC3448186/)
- [Yang L et al. 2014, *Antimicrob Agents Chemother* 58:6328–6330 (PMID:25114139) — *E. cloacae* CY01 resistome / source of this sequence](https://doi.org/10.1128/AAC.03060-14)
- UniProt A0A076UB44; CARD ARO:3002579 (AAC(6′)-Ib8)

**Note on a database discrepancy worth flagging in the review:** the UniProt record's `SUBUNIT: Homodimer` line is an ARBA computational prediction that conflicts with the experimental gel-filtration finding that wild-type AAC(6′)-Ib is a **monomer**; and the record is protein-existence level 4 (Predicted), so its functional lines rest on homology to the experimentally characterized family members cited above rather than on data for this exact allele.

## Citations

1. https://doi.org/10.1128/AAC.03060-14
2. https://pmc.ncbi.nlm.nih.gov/articles/PMC3448186/
3. https://www.frontiersin.org/articles/10.3389/fmicb.2013.00121/full
4. https://doi.org/10.1038/embor.2008.9
5. https://www.rcsb.org/structure/2PR8
6. https://www.rcsb.org/structure/2PRB
7. https://www.nature.com/articles/nm1347
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC2855648/
9. https://www.rcsb.org/structure/2QIR
10. https://www.rcsb.org/structure/1V0C
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC182613/
12. https://pmc.ncbi.nlm.nih.gov/articles/PMC7475792/