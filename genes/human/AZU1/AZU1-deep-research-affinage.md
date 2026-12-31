---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/AZU1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P20160
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 25
citation_count: 25
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for AZU1 (human)

## Current model (mechanistic narrative)

AZU1 (CAP37/azurocidin/heparin-binding protein, HBP) is a serine-protease-homolog stored in neutrophil azurophilic granules that has lost catalytic activity through substitutions at two of the three catalytic-triad residues (His41→Ser, Ser175→Gly), yet functions as a pleiotropic innate-immune mediator released extracellularly upon neutrophil activation [PMID:2332502, PMID:1919011]. It is a glycoprotein sharing ~45% identity with neutrophil elastase, with three N-glycosylation sites and an atomic-resolution structure that confirms its protease-fold scaffold [PMID:2226832, PMID:9761855]; it is synthesized as glycosylated proazurocidin forms whose 7-residue N-terminal propeptide is removed in stepwise fashion during granule targeting [PMID:10534120]. Released AZU1 acts as a chemoattractant for monocytes, T cells, and neutrophils and recruits leukocytes in vivo [PMID:2332502, PMID:8621683, PMID:9271589]. A central vascular role is that β2-integrin– or LTB4/BLT1-driven neutrophil degranulation releases AZU1, which induces Ca²⁺-dependent endothelial cytoskeletal rearrangement, intercellular gap formation, and vascular hyperpermeability, and promotes Ca²⁺-dependent arrest of monocytes on endothelium [PMID:11590435, PMID:15879141, PMID:19151333]. AZU1 also amplifies monocyte/macrophage responses to LPS: it is internalized by an F-actin- and endosomal-acidification-dependent route into a prelysosomal compartment, a step required for enhancing LPS-induced TNF-α production, with prolonged exposure conversely desensitizing macrophages to LPS [PMID:9605157, PMID:10201953, PMID:15275964]. Its activities are spatially partitioned across distinct domains — an antibacterial/LPS-binding domain at residues 20–44, a PKC-stimulating domain near residues 95–122/113–120, and a multifunctional domain (residues 120–146) governing epithelial migration and antibacterial potency — and glycosylation is dispensable for folding but required for cytokine-stimulating activity [PMID:8506327, PMID:8830799, PMID:9761855, PMID:10548047, PMID:25412625]. In corneal epithelium AZU1 drives chemotaxis and wound healing through PKCδ activation (Thr505 phosphorylation) and modulates inflammatory signaling by binding S100A9 and TLR4 [PMID:24008408, PMID:25028358, PMID:32298435].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008289 lipid binding, GO:0048018 receptor ligand activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0031410 cytoplasmic vesicle, GO:0005576 extracellular region, GO:0005768 endosome
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction
- **partners:** S100A9, TLR4, PKCD
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1990 | High | CAP37 (AZU1) is a monocyte-specific chemoattractant purified from human neutrophil azurophilic granules. Sequence analysis of the first 42 N-terminal amino acids showed strong homology to serine proteases, but a critical substitution of serine for histidine at position 41 indicated lack of serine protease activity, confirmed by failure to bind tritiated diisopropyl fluorophosphate. ~89% of total CAP37 is released extracellularly during phagocytosis of S. aureus. | PMID:2332502 | The Journal of clinical investigation |
| 1990 | High | CAP37 (AZU1) is a single-chain 222 amino acid glycoprotein with three N-glycosylation sites (Asn-100, Asn-114, Asn-145) and 45% sequence identity to human neutrophil elastase. Despite structural homology to serine proteinases, the active site serine and histidine residues are replaced, explaining the absence of serine protease activity. | PMID:2226832 | FEBS letters |
| 1991 | High | CAP37 cDNA cloned from HL-60 library encodes a 251-amino acid protein with a 26-residue signal peptide and a 7-amino acid propeptide at the N-terminus, plus 8 intramolecular cysteines. Sequence confirms CAP37 lacks serine protease activity due to mutations at two of the three catalytic triad residues (His→Ser at position 41; Ser→Gly at position 175). CAP37 mRNA is expressed in undifferentiated HL-60 cells but not in mature neutrophils. | PMID:1919011 | Journal of immunology |
| 1993 | High | A synthetic peptide corresponding to residues 20–44 of CAP37 (NQGRHFCGGALIHARFVMTAASCFQ) mimics both the antibacterial and LPS-binding activities of native CAP37. Bactericidal activity is pH-dependent (maximal at pH 5.0–5.5). Free sulfhydryl groups and/or the disulfide bridge between Cys-26 and Cys-42 are required for activity; substitution of serines for cysteines eliminates bactericidal activity. This identifies residues 20–44 as the principal antibacterial domain of CAP37. | PMID:8506327 | Proceedings of the National Academy of Sciences of the United States of America |
| 1993 | High | CAP37 (AZU1), despite lacking proteolytic activity due to active-site mutations, retains the ability to bind bovine pancreatic trypsin inhibitor (BPTI) with a dissociation constant Kd = 0.1 µM. This was demonstrated by affinity chromatography to immobilized BPTI and by competition with plasmin in inhibition kinetics experiments. | PMID:7685280 | European journal of biochemistry |
| 1996 | High | CAP37 (AZU1) released from IL-8-stimulated or fMLP-stimulated neutrophils acts as a T-cell chemoattractant, active at 1–100 ng/ml. CAP37 also induces neutrophil and mononuclear cell infiltration in vivo following subcutaneous injection in mice. | PMID:8621683 | The Journal of biological chemistry |
| 1996 | Medium | CAP37 stimulates protein kinase C (PKC) activity in endothelial cells in a time- and dose-dependent fashion, comparable in magnitude to phorbol myristate acetate. A monospecific anti-CAP37 antiserum inhibited this activity. Overlapping peptide mapping identified residues 95–122 as the PKC-stimulating domain, which is distinct from the antibacterial/endotoxin-binding domain (residues 20–44). | PMID:8830799 | Journal of leukocyte biology |
| 1996 | Medium | Recombinant HBP/CAP37 produced in a baculovirus/insect cell system is correctly processed at the N-terminus, has a molecular weight of ~27.237 kDa corresponding to 225 amino acids, retains monocyte chemotactic activity, and dose-dependently stimulates LPS-induced cytokine (TNF-α, IL-1, IL-6) release from human monocytes, confirming its pleiotropic activity. | PMID:8706818 | FEBS letters |
| 1997 | High | Azurocidin/CAP37 is a chemoattractant for monocytes (0.05–5 µg/ml) and neutrophils, in addition to its previously known T-cell chemoattractant activity, as demonstrated by purification from neutrophil granules and checkerboard analysis. | PMID:9271589 | The Journal of experimental medicine |
| 1998 | Medium | HBP/CAP37 is internalized by monocytes in an energy-dependent process within 30 min, as demonstrated by confocal microscopy at 4°C vs. 37°C. HBP binds monocytes with high affinity but does not bind the LPS receptor CD14. HBP alone stimulates TNF-α production from monocytes and has an additive effect on LPS-induced TNF-α and PGE2 production. | PMID:9605157 | Journal of immunology |
| 1998 | Medium | HBP/CAP37 functions as an opsonin for S. aureus, increasing phagocytosis of HBP-opsonized bacteria in monocytes (but not granulocytes), and enhances superoxide production in both monocytes and granulocytes. Binding of HBP to S. aureus was demonstrated by flow cytometry. | PMID:9793796 | Inflammation |
| 1998 | High | Atomic resolution (1.1 Å) crystal structure of human HBP/CAP37 was determined. The final model contains 221 of 225 amino acid residues, three glycosylation units, one chloride ion, and 323 water molecules. A putative PKC activation site was identified involving residues 113–120. | PMID:9761855 | Acta crystallographica. Section D, Biological crystallography |
| 1999 | High | Endocytosis of HBP/CAP37 is essential for its ability to enhance LPS-induced TNF-α release from monocytes. Inhibitors of endocytosis (colchicine, cytochalasin D, NH4Cl, bafilomycin A1) blocked both FITC-HBP binding/uptake and the HBP-mediated enhancement of LPS-induced TNF-α. Transport to an activating compartment requires intact F-actin polymerization and endosomal acidification. | PMID:10201953 | Journal of immunology |
| 1999 | High | Biosynthesis of azurocidin (AZU1) in myeloid cells involves: synthesis of two proazurocidin forms (34.5 and 37 kDa) differing in carbohydrate content, maturation of high-mannose to complex glycans (EndoH resistance), and stepwise proteolytic removal of the 7-amino acid N-terminal propeptide (first 5 residues, then a dipeptide) involving at least two processing enzymes sensitive to Gly-Phe-diazomethyl ketone, bestatin, or leupeptin. Azurocidin is targeted to granules even without the N-terminal propeptide. | PMID:10534120 | Journal of leukocyte biology |
| 1999 | High | Removal of all three N-glycosylation sites of HBP/CAP37 does not alter its secondary or tertiary structure (RMSD 0.24 Å on Cα atoms vs glycosylated form) as determined by X-ray crystallography at 2.1 Å. However, non-glycosylated HBP (ng-HBP) mediates only very limited stimulation of LPS-induced cytokine release from monocytes, demonstrating that glycosylation is required for this biological activity but not for overall protein folding. | PMID:10548047 | Protein science |
| 2001 | High | Upon neutrophil adhesion to the endothelial lining, β2 integrin signaling triggers release of HBP/CAP37 from neutrophil granules. Released HBP induces Ca²⁺-dependent cytoskeletal rearrangement and intercellular gap formation in endothelial cell monolayers in vitro, and increases macromolecular efflux in microvessels in vivo. Selective inactivation of HBP prevents neutrophil-induced endothelial hyperpermeability. | PMID:11590435 | Nature medicine |
| 2001 | High | Two HBP/CAP37 mutants ([R23S,F25E]HBP and [G175Q]HBP) were produced to probe ligand binding sites. The G175Q mutation eliminates BPTI binding and greatly reduces LPS-induced cytokine release from monocytes, but does not affect lipid A/LPS binding. The R23S,F25E mutations, despite extensive structural changes, do not affect lipid A/LPS binding, BPTI binding, or LPS-induced cytokine release, indicating that the proposed lipid A/LPS binding site (Arg23/Phe25) is not the primary LPS-binding site. | PMID:11170199 | Proteins |
| 2004 | High | CAP37 induces Ca²⁺-dependent arrest of monocytes on endothelium by binding to the endothelial surface following neutrophil adhesion (via CD18/β2-integrin-dependent secretion). Immobilized recombinant HBP induced arrest specifically of monocytes (not neutrophils or lymphocytes) on activated endothelium or selectin/VCAM-1-coated plates. HBP treatment of monocytic cells evoked rapid cytosolic Ca²⁺ increase, and BAPTA-AM abolished HBP-induced monocyte arrest. | PMID:15879141 | Journal of immunology |
| 2004 | Medium | CAP37 is internalized by murine peritoneal macrophages via fluid-phase endocytosis, accumulating in a prelysosomal compartment but not in recycling endosomes or the trans-Golgi network. Prolonged exposure to CAP37 desensitizes macrophages to LPS, reducing c-Jun phosphorylation (JNK pathway readout) and diminishing the ability of macrophages to bind LPS. | PMID:15275964 | Immunology letters |
| 2009 | High | LTB4 stimulates HBP/CAP37 release from human neutrophils via the BLT1 receptor. This release is blocked by protein phosphatase-1 inhibitor (30 µM) and wortmannin (0.5 µM), implicating PI3K signaling in degranulation. Selective removal of HBP from LTB4-stimulated neutrophil supernatants significantly reduces both endothelial cell Ca²⁺ mobilization in vitro and vascular permeability increase in vivo, attributing these effects primarily to HBP. | PMID:19151333 | FASEB journal |
| 2013 | High | CAP37 promotes human corneal epithelial cell (HCEC) chemotaxis via PKCδ. CAP37 treatment increased PKCδ protein levels, induced PKCδ phosphorylation at Thr505, and directly activated PKCδ kinase activity. Inhibition of PKC (by calphostin C, Ro-31-8220, phorbol esters depleting PKC isoforms) and siRNA knockdown of PKCδ significantly reduced CAP37-mediated HCEC migration. Pertussis toxin also inhibited CAP37-induced chemotaxis, implicating a Gi protein. | PMID:24008408 | Investigative ophthalmology & visual science |
| 2014 | High | CAP37 accelerates corneal wound closure in vitro and in vivo, and this effect is mediated through PKCδ. Immunohistochemistry revealed local increases in PKCδ along wound edges in CAP37-treated corneas. In vivo, PKCδ siRNA significantly reduced CAP37-induced corneal wound healing, establishing a causal mechanistic link. | PMID:25028358 | Investigative ophthalmology & visual science |
| 2014 | Medium | A multifunctional domain of CAP37 between amino acids 120–146 was identified. Peptide analogs in this region induce corneal epithelial cell migration, possess antibacterial and LPS-binding activity, and promote in vivo corneal wound healing. The amino acid identity at position 132 (H vs. R) specifically determines cell migration and in vivo wound healing activity, while position 131 (W vs. Q) influences antibacterial potency against Gram-negative P. aeruginosa. | PMID:25412625 | Journal of leukocyte biology |
| 2020 | Medium | CAP37 and four derived peptides encompassing two regions of CAP37 bind the extracellular protein S100A9 with high affinity, as identified by a TriCEPS-based ligand-receptor glycocapture method and confirmed by ELISA. CAP37 and the S100A9-binding peptides also directly interact with TLR4 (a known S100A9 receptor). CAP37 partially activates TLR4 and, along with all four peptides, inhibits TLR4 activation by S100A9, identifying a mechanism by which CAP37 modulates inflammatory signaling in corneal epithelial cells. | PMID:32298435 | Investigative ophthalmology & visual science |
| 2025 | Low | AZU1 promotes cellular oxidative stress via the p38/MAPK signaling pathway under hypobaric hypoxia conditions. In HUVEC cells, AZU1 was upregulated under hypobaric hypoxia, and knockdown of AZU1 mitigated the reduction in cell proliferation, angiogenesis, and oxidative stress damage induced by acute hypobaric hypoxia. | PMID:40722939 | Antioxidants (Basel, Switzerland) |

## Citations

- PMID:10201953
- PMID:10534120
- PMID:10548047
- PMID:11170199
- PMID:11590435
- PMID:15275964
- PMID:15879141
- PMID:19151333
- PMID:1919011
- PMID:2226832
- PMID:2332502
- PMID:24008408
- PMID:25028358
- PMID:25412625
- PMID:32298435
- PMID:40722939
- PMID:7685280
- PMID:8506327
- PMID:8621683
- PMID:8706818
- PMID:8830799
- PMID:9271589
- PMID:9605157
- PMID:9761855
- PMID:9793796
