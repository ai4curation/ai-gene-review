---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/RAG2
affinage_run_date: 2026-06-10T06:43:36
uniprot_accession: P55895
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 30
citation_count: 33
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for RAG2 (human)

## Current model (mechanistic narrative)

RAG2 is an essential subunit of the lymphoid-specific recombinase that initiates V(D)J recombination, the process that assembles antigen-receptor genes, and its expression alone correlates precisely with recombinase activity across cell types [PMID:2360047]. RAG2 acts with RAG1 to build a stable, sequence-specific protein-DNA complex at recombination signal sequences (RSSs): RAG2 contributes directly to DNA binding through basic residues, extends and stabilizes contacts through the spacer into the heptamer-proximal region, and suppresses RAG1's promiscuous non-specific binding to sharpen RSS selectivity [PMID:9166431, PMID:9671477, PMID:9697841, PMID:11684024, PMID:19232525]. The catalytically active species is an (RAG1-RAG2)2 heterotetramer containing two molecules of each protein, with RAG2 positioned at the tip of each arm; cryo-EM and crystal structures establish base-flipping, RSS distortion, a two-metal-ion cleavage mechanism, and an asymmetric architecture underlying the 12/23 rule [PMID:10373515, PMID:26548953, PMID:25707801]. The complex nicks and forms hairpins at coding ends and, after cleavage, holds the broken DNA in a stable post-cleavage synaptic complex with HMG proteins and DNA-PK components [PMID:9019407, PMID:9094713, PMID:10330156]. The non-core RAG2 C-terminus is a multilayered genome-stability module: it harbors a noncanonical PHD finger that reads H3K4me3 (and is enhanced by H3R2me2) to license cleavage and target the recombinase to active chromatin genome-wide, while RAG1 binding is confined to RSSs [PMID:15964836, PMID:18033247, PMID:18025461, PMID:20398922, PMID:21149691]. This same C-terminus and the adjacent acidic hinge stabilize the post-cleavage complex to channel ends into classical NHEJ, enforce locus accessibility, and suppress transposition; its loss in vivo causes impaired lymphoid development, destabilized post-cleavage complexes, and oncogenic chromosomal translocations [PMID:9707447, PMID:12531919, PMID:12682025, PMID:12682024, PMID:21368836, PMID:23994475, PMID:26833222]. RAG2 abundance is restricted to G0/G1 by CDK-dependent Thr-490 phosphorylation that triggers nuclear export and Skp2-SCF-mediated ubiquitin-proteasomal degradation at the G1-to-S transition [PMID:8146183, PMID:8986717, PMID:12205088, PMID:15949444]. Mutations clustered in the PHD finger underlie human immunodeficiencies including SCID [PMID:15964836, PMID:18033247, PMID:18025461].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140097 catalytic activity, acting on DNA, GO:0003677 DNA binding, GO:0042393 histone binding, GO:0008289 lipid binding, GO:0098772 molecular function regulator activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-73894 DNA Repair, R-HSA-168256 Immune System, R-HSA-1640170 Cell Cycle
- **partners:** RAG1, HMGB1, SKP2, P27KIP1, XLF
- **complexes:** (RAG1-RAG2)2 recombinase heterotetramer, post-cleavage synaptic complex, Skp2-SCF ubiquitin ligase (substrate)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1990 | High | RAG1 and RAG2 together synergistically activate V(D)J recombination when co-transfected into fibroblasts, with at least a 1000-fold increase in recombination frequency over RAG1 alone; RAG2 encodes a 527 amino acid protein whose expression correlates precisely with V(D)J recombinase activity across species. | PMID:2360047 | Science |
| 1994 | High | RAG2 protein is phosphorylated at Thr-490 by cyclin-dependent kinase(s), leading to its rapid degradation; RAG2 accumulates preferentially in G0/G1 and declines by at least 20-fold before S phase entry, restricting V(D)J recombination to G0/G1. | PMID:8146183 | Proceedings of the National Academy of Sciences |
| 1996 | High | A conserved degradation signal in RAG2, including an essential CDK phosphorylation site at Thr-490, governs periodic destruction of RAG2 during cell division; mutation of Thr-490 to Ala abolishes periodic degradation and relieves restriction of V(D)J recombination intermediates to G0/G1 in transgenic mice. | PMID:8986717 | Immunity |
| 1997 | High | RAG1 and RAG2 form a stable protein-DNA complex (stable cleavage complex) with recombination signal sequences requiring both the conserved heptamer and nonamer motifs and both proteins; this complex can nick or form hairpins depending on divalent cation present (Ca2+ traps pre-cleavage complex, Mg2+ or Mn2+ supports cleavage). | PMID:9019407 | Cell |
| 1997 | High | After DNA cleavage, RAG1, RAG2, HMG-1/HMG-2, and components of DNA-dependent protein kinase (DNA-PK) form a stable post-cleavage synaptic complex with signal ends; this complex is resistant to nuclease and can be immunoprecipitated. | PMID:9094713 | Cell |
| 1997 | High | RAG1 and RAG2 cooperate in RSS binding: RAG1 alone shows only 3–5-fold preference for RSS over random DNA and contacts primarily the nonamer; addition of RAG2 increases specificity and stability of the complex and extends protein contacts through the spacer into the heptamer-proximal region, with DNA distortion near the coding/signal border. | PMID:9166431, PMID:9671477, PMID:9697841 | Journal of Experimental Medicine / Molecular and Cellular Biology |
| 1998 | High | RAG1 and RAG2 together function as a transposase, capable of excising DNA containing recombination signals and inserting it into target DNA with short target DNA duplications flanking the transposed fragment, demonstrating the evolutionary origin of the V(D)J system from a transposable element. | PMID:9723614, PMID:9727489 | Nature / Cell |
| 1998 | High | RAG1 and RAG2 can reverse the cleavage reaction by joining a recombination signal sequence to a broken coding sequence end, creating hybrid joints in vitro, providing a mechanistic explanation for hybrid joints observed in vivo. | PMID:9535663 | Science |
| 1998 | Medium | The C-terminus of RAG2 (non-core region), though dispensable for catalysis and DH-JH joining, is essential for efficient VH-DJH rearrangement at the IgH locus, revealing a dual role for RAG2 in both catalysis and governing access to particular loci. | PMID:9707447 | EMBO Journal |
| 1999 | High | RAG1 and RAG2 possess an intrinsic single-stranded nuclease activity capable of nicking hairpin coding ends near the hairpin tip (Mg2+) or 5 nt 5' of the tip (Mn2+), suggesting RAG proteins initiate hairpin opening and contribute to P nucleotide generation in V(D)J recombination. | PMID:10330156 | Molecular and Cellular Biology |
| 1999 | Medium | The RAG1/RAG2 complex active in cleavage is a tetramer containing two molecules of each protein; after cleavage, both DNA products (coding and signal ends) remain held together in a stable protein-DNA complex. | PMID:10373515 | Molecular and Cellular Biology |
| 2001 | High | RAG2 directly participates in DNA binding: five basic residue mutants of RAG2 are deficient in DNA binding by the RAG1-RAG2 complex while retaining normal RAG1 interaction, demonstrating direct involvement of RAG2 in RSS recognition. | PMID:11684024 | Molecular Cell |
| 2002 | Medium | RAG2 degradation occurs via cytoplasmic sequestration followed by ubiquitin/proteasome-mediated degradation; Thr-490 phosphorylation mediates nuclear-to-cytoplasmic translocation, and inhibition of this phosphorylation by p27Kip1 stabilizes RAG2 in the nucleus. | PMID:12205088 | Journal of Biological Chemistry |
| 2002 | Medium | Assembly of the RAG1/RAG2 synaptic complex on a single recombination signal can occur prior to the arrival of the second signal; this pre-synaptic complex contains a dimer of RAG2 and at least a trimer of RAG1, and remains inactive for double-strand break formation until the second complementary signal activates it, possibly through a conformational change. | PMID:11739723 | Molecular and Cellular Biology |
| 2003 | High | Deletion of the RAG2 C-terminus leads to impaired lymphoid development in mice with reduced B and T cell numbers and reduced chromosomal V(D)J recombination, demonstrating the in vivo importance of the non-core RAG2 region. | PMID:12531919 | Proceedings of the National Academy of Sciences |
| 2003 | High | The C-terminal portion of full-length RAG2 suppresses transposition in vitro: unlike core RAG2, full-length RAG2 blocks transposition of signal ends following V(D)J cleavage, suggesting this non-catalytic domain prevents transposition in developing lymphocytes. | PMID:12682025, PMID:12682024 | EMBO Journal |
| 2003 | High | RAG-mediated transposition is suppressed by physiological concentrations of GTP and by the full-length RAG2 C-terminus; both GTP and full-length RAG2 block transposition by inhibiting non-covalent capture of target DNA; Ca2+ can stimulate transposition overcoming both inhibitory mechanisms. | PMID:12682024 | EMBO Journal |
| 2005 | High | The RAG2 C-terminus contains a noncanonical PHD finger domain (determined by NMR); all non-core RAG2 mutations linked to immunodeficiencies cluster within this PHD finger at zinc-coordinating residues or residues adjacent to an alpha-helix that participates in phosphoinositide binding; PHD finger mutations affect intramolecular interactions and modulate recombination activity. | PMID:15964836 | Journal of Biological Chemistry |
| 2005 | High | The Skp2-SCF ubiquitin ligase mediates ubiquitylation of RAG-2 at the G1-to-S transition both in vitro and in vivo, directly linking V(D)J recombination to cell cycle control via the ubiquitin-proteasomal pathway. | PMID:15949444 | Molecular Cell |
| 2007 | High | The RAG2 C-terminal PHD finger specifically recognizes histone H3 trimethylated at lysine 4 (H3K4me3); crystal structure of RAG2 PHD bound to H3K4me3 reveals the molecular basis of recognition; mutations abrogating H3K4me3 binding severely impair V(D)J recombination in vivo; reducing H3K4me3 levels decreases V(D)J recombination; a conserved tryptophan W453 is essential for binding and is mutated in immunodeficiency patients. | PMID:18033247 | Nature |
| 2007 | High | The RAG2 PHD finger simultaneously recognizes two distinct histone modifications: H3K4me3 and dimethyl-R2 (H3R2me2); unlike other PHD domains, RAG2-PHD substitutes a carboxylate with a Tyr, allowing enhanced rather than inhibited binding when R2 is dimethylated; five residues involved in histone recognition are mutated in SCID patients. | PMID:18025461 | Proceedings of the National Academy of Sciences |
| 2009 | Medium | RAG2 suppresses non-sequence-specific DNA binding by RAG1: RAG1 alone exhibits high-affinity non-sequence-specific DNA binding that masks RSS-specific interaction; addition of RAG2 suppresses this non-specific binding, greatly increasing the differential affinity of the RAG complex for RSS over non-RSS sites. | PMID:19232525 | Journal of Molecular Biology |
| 2010 | High | RAG2 binds at thousands of sites genome-wide containing H3K4me3, while RAG1 binding is restricted to recombination signal sequences; each RAG protein independently localizes within recombination centers in a developmental stage- and lineage-specific manner in vivo. | PMID:20398922 | Cell |
| 2010 | High | The C-terminal regions of RAG1 (aa 1009–1040) and RAG2 PHD domain (aa 388–520) collaborate to inhibit the hairpinning stage of DNA cleavage; the RAG2 C-terminus destabilizes the RAG-DNA precleavage complex, and this inhibition is reversed by binding of the PHD domain to H3K4me3; H3K4me3 also alleviates PHD-mediated inhibition of transposition. | PMID:21149691 | Proceedings of the National Academy of Sciences |
| 2011 | High | The RAG2 C-terminus (non-core region) is critical for maintaining genomic stability: thymocytes from core Rag2 (Rag2c/c) mice show dramatic disruption of Tcrα/δ locus integrity; Rag2c/c p53-/- mice rapidly develop thymic lymphomas with complex chromosomal translocations involving Tcrα/δ and Igh loci; core RAG2 severely destabilizes the RAG post-cleavage complex, similar to ATM deficiency. | PMID:21368836 | Nature |
| 2013 | Medium | RAG2's acidic hinge region is critical for stabilizing the post-cleavage complex and directing repair to classical NHEJ; mutations reducing the hinge's negative charge destabilize the PCC, allow alternative NHEJ to repair RAG-mediated DSBs, and reduce genomic stability in developing lymphocytes. | PMID:23994475 | Cell Reports |
| 2015 | High | Cryo-EM structures of synaptic RAG complexes at up to 3.4 Å resolution reveal: (RAG1-RAG2)2 forms a closed conformation with base flipping and base-specific RSS recognition; distortion at RSS-coding segment junctions and base flipping in coding segments demonstrate a two-metal-ion catalytic mechanism; induced asymmetry via tilting of the nonamer-binding domain dimer of RAG1 upon HMGB1-bent 12-RSS or 23-RSS binding underlies the molecular mechanism for the 12/23 rule. | PMID:26548953 | Cell |
| 2015 | High | Crystal structure of the mouse RAG1-RAG2 complex at 3.2 Å resolution reveals a Y-shaped 230 kDa RAG1-RAG2 heterotetramer with intertwined RAG1 N-terminal domains forming a stalk; each RAG1-RAG2 heterodimer forms one arm with the active site in the middle and RAG2 at its tip; architectural similarity to hairpin-forming transposases Hermes and Tn5 supports evolutionary conservation. | PMID:25707801 | Nature |
| 2016 | Medium | RAG2 enhances transposition by an ancestral Transib transposase and enables V(D)J recombination by RAG1 alone; RAG2 is implicated in imposing the 12/23 rule, as RAG1 alone performs recombination without 12/23 asymmetric substrate requirement. | PMID:27056670 | Genes & Development |
| 2016 | High | RAG2 (together with XLF/Cernunnos) participates in the DNA repair phase of V(D)J recombination: in Rag2c/c (C-terminus deleted) mice, XLF deficiency causes profound lymphopenia, severe V(D)J recombination defect, and genomic instability at V(D)J sites, revealing a functional interplay between the RAG2 C-terminus and XLF in repairing RAG-induced DSBs. | PMID:26833222 | Nature Communications |

## Citations

- PMID:10330156
- PMID:10373515
- PMID:11684024
- PMID:11739723
- PMID:12205088
- PMID:12531919
- PMID:12682024
- PMID:12682025
- PMID:15949444
- PMID:15964836
- PMID:18025461
- PMID:18033247
- PMID:19232525
- PMID:20398922
- PMID:21149691
- PMID:21368836
- PMID:2360047
- PMID:23994475
- PMID:25707801
- PMID:26548953
- PMID:26833222
- PMID:27056670
- PMID:8146183
- PMID:8986717
- PMID:9019407
- PMID:9094713
- PMID:9166431
- PMID:9535663
- PMID:9671477
- PMID:9697841
- PMID:9707447
- PMID:9723614
- PMID:9727489
