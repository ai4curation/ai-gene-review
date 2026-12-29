# TLE3 manual review notes

Falcon and Perplexity were unavailable for this family, so the TLE3 review uses the cached primary literature, UniProtKB, Reactome, and PTHR10814 PAINT files.

TLE3 retains the canonical full-length Groucho/TLE role in the nucleus as a transcriptional corepressor recruited to transcription factors, including LEF/TCF in Wnt OFF-state complexes. The PTHR10814 PAINT call at `PTN000850324` is therefore appropriate for transcription corepressor activity, transcription regulator complex, nucleus, and negative regulation of canonical Wnt signaling. PMID:22304967 adds TLE3-specific evidence in the canonical Wnt pathway: XIAP binds and monoubiquitylates TLE3 in the nucleus and weakens its TCF7L2 association during Wnt activation.

TLE3 also has a direct adipocyte transcriptional coregulator role. PMID:21459326 reports that TLE3 is a PPAR-gamma/Wnt integrator that enhances PPAR-gamma activity and antagonizes beta-catenin/TCF4 during adipogenesis. PMID:23473036 extends this to white-versus-brown adipocyte identity: TLE3 disrupts the PRDM16-PPAR-gamma interaction and shifts the program toward lipid-storage/white-fat genes while suppressing thermogenic brown-fat genes.

Generic interactome IPI rows were not kept as bare `GO:0005515`. The TBX18 paper cited in the TLE3 record supports a DNA-binding transcription-factor interaction; the CHERP/CSTF2/KRTAP15-1 screen rows do not establish a specific evolved TLE3 molecular activity.

As with other full-length TLEs, Reactome correctly places TLE3 in Wnt promoter regulatory complexes but several GOA rows overstate the exact subnuclear compartment as `nucleoplasm`. The review accepts nucleus and chromatin while not accepting unsupported nucleoplasm specificity.

Manual HPA subcellular lookup on 2026-12-08: the Human Protein Atlas TLE3 subcellular page reported `Localized to the Nucleoplasm (supported)`, summarized `Mainly localized to the nucleoplasm. In addition localized to the cytosol`, and listed antibody HPA054116 staining as `Nucleoplasm` in A-431, HeLa and U2OS cells.
