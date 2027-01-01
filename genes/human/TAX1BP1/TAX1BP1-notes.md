# TAX1BP1 notes

## PN-relevant synthesis

- TAX1BP1 is well supported as a selective-autophagy receptor/cargo adaptor, especially in xenophagy and ubiquitin-condensate-directed autophagy [source: PMID:26451915 "Here, we demonstrate that myosin VI and TAX1BP1 are recruited to ubiquitylated Salmonella and play a key role in xenophagy."] (The Autophagy Receptor TAX1BP1 and the Molecular Motor Myosin VI Are Required for Clearance of Salmonella Typhimurium by Autophagy) [source: PMID:29940186 "TAX1BP1 may not only function as an autophagy receptor to recruit ubiquitylated substrates for autophagic degradation, but also serve as a Myosin VI cargo adaptor protein for mediating the maturation of autophagosome."] (Mechanistic Insights into Recognitions of Ubiquitin and Myosin VI by Autophagy Receptor TAX1BP1) [source: PMID:30459273 "NDP52 and TAX1BP1, two SKIP carboxyl homology (SKICH) domain-containing autophagy receptors, play crucial roles in selective autophagy."] (Mechanistic insights into the interactions of NAP1 with the SKICH domains of NDP52 and TAX1BP1).
- Cargo-coupled macroautophagy initiation is directly supported by FIP200 recruitment and local autophagosome formation [source: PMID:33226137 "TAX1BP1's ability to cluster FIP200 around NBR1 cargo and induce local autophagosome formation enforces cargo specificity and replaces the requirement for lipidated LC3."] (Receptor-mediated clustering of FIP200 bypasses the role of LC3 lipidation in autophagy) [source: PMID:34471133 "TAX1BP1 is the main driver of FIP200 recruitment and thus the autophagic degradation of p62-ubiquitin condensates."] (Reconstitution defines the roles of p62, NBR1 and TAX1BP1 in ubiquitin condensate formation and autophagy initiation).
- The TRIF paper supports a selective-autophagy receptor/adaptor interpretation and places the innate immune pathway effects in context [source: PMID:28898289 "TRIM32-mediated as well as poly(I:C)- and LPS-induced degradation of TRIF is inhibited by deficiency of TAX1BP1, a receptor for selective autophagy."] (TRIM32-TAX1BP1-dependent selective autophagic degradation of TRIF negatively regulates TLR3/4-mediated innate immune responses) [source: PMID:28898289 "TRIM32 negatively regulates TLR3/4-mediated immune responses by targeting TRIF to TAX1BP1-mediated selective autophagic degradation."] (TRIM32-TAX1BP1-dependent selective autophagic degradation of TRIF negatively regulates TLR3/4-mediated innate immune responses).
- Older immune-signaling work supports a valid but contextual A20-linked adaptor role [source: PMID:17703191 "Thus, TAX1BP1 is pivotal for the termination of NF-kappaB and JNK signaling by functioning as an essential regulator of A20."] (Essential role for TAX1BP1 in the termination of TNF-alpha-, IL-1- and LPS-mediated NF-kappaB and JNK signaling) [source: PMID:18239685 "Mechanistically, TAX1BP1 acts in NF-kappaB signalling as an essential adaptor between A20 and its targets."] (Inflammatory cardiac valvulitis in TAX1BP1-deficient mice through selective NF-kappaB activation).

## Conservative boundaries

- Mitochondrial localization is experimentally observed in virus infection [source: PMID:27736772 "Virus infection promotes the mitochondrial localization of TAX1BP1 and concomitant interaction with the mitochondrial adaptor MAVS."] (TAX1BP1 Restrains Virus-Induced Apoptosis by Facilitating Itch-Mediated Degradation of the Mitochondrial Adaptor MAVS), but the accessible local evidence here does not justify treating mitophagy as a standalone core TAX1BP1 annotation.
- TAX1BP1 is linked to late autophagy maturation through Myosin VI [source: PMID:26451915 "Our previous work demonstrated that myosin VI mediates the delivery of endocytic membranes to autophagosomes, a process that is required for autophagosome maturation and its fusion with the lysosome."] (The Autophagy Receptor TAX1BP1 and the Molecular Motor Myosin VI Are Required for Clearance of Salmonella Typhimurium by Autophagy), but the accessible TAX1BP1-specific evidence in this review is still indirect for a direct GO:0061909 autophagosome-lysosome fusion annotation.

## Description cleanup note

The YAML `description` field was revised to keep it as a standalone biological summary. Project-specific curation framing moved here instead.

- Moved out of the YAML description: the prior wording described the selective-autophagy cargo adaptor/receptor role as PN-relevant.

## 2026-11-03 ORGANELLES batch 4 (mitochondrion rows)

- Rows: GO:0005739 IEA (GO_REF:0000044, SL-0173; located_in) and IDA (PMID:27736772; is_active_in). Both stay KEEP_AS_NON_CORE; reasons extended.
- UniProt: Mitochondrion {ECO:0000269|PubMed:27736772} only; mapping sound.
- PMID:27736772 (abstract-only): [source: PMID:27736772 "Virus infection promotes the mitochondrial localization of TAX1BP1 and concomitant interaction with the mitochondrial adaptor MAVS."]; [source: PMID:27736772 "TAX1BP1 recruits the E3 ligase Itch to MAVS to trigger its ubiquitination and degradation"].
- is_active_in: defensible; the paper gives TAX1BP1 an adaptor activity at the MAVS platform (Itch recruitment), though only for the virus-induced pool.
- Outcome: root only. Soluble coiled-coil autophagy receptor recruited to the organelle surface (TRAF3/BRAF precedent); GO:0005741 not added.
