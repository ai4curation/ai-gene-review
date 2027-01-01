# AFUA_3G00590 notes

Perplexity deep research failed on 2026-12-03 because the configured
`templates/gene_research_go_focused.md` template was missing. The review below
therefore uses a manual synthesis of GOA-cited primary papers, Ebina et al.'s
cDNA-cloning paper, and the UniProt flat file; the broader
Ebina/Yokota/Kumagai *Biol. Pharm. Bull.* series was not exhaustively searched.

`AFUA_3G00590` encodes the aegerolysin Asp-hemolysin/Asp-HS. The 1977 purified
protein paper reported hemolytic activity toward chicken erythrocytes
[source: PMID:16196 "The optimum pH for the hemolytic activity of the toxin toward chicken erythrocytes was 5.0 at room temperature and it was active in the pH range of 3.5 to 10.5."]. That result explains why an aegerolysin-domain
InterPro2GO mapping exists for `GO:0019836`, but the mapping is too strong as an
A. fumigatus host-process claim: Wartenberg et al. found Asp-HS in the secretome
under all tested growth conditions and then showed that deleting `asp-HS`, its
non-secreted HS-like paralog, or both aegerolysins did not alter hemolysis,
cytotoxicity, or mouse virulence [source: PMID:21658997 "Furthermore, hemolysis and cytotoxicity was not altered in both single-deletion and double-deletion mutants lacking both aegerolysin genes. All mutant strains showed no attenuation in virulence in a mouse infection model for invasive pulmonary aspergillosis."].
Ebina et al. cloned the original Asp-hemolysin cDNA, which links the named
biochemical activity to the sequence record, although UniProt flags the
resulting BAA03951.1 sequence as frameshifted [source: PMID:8086452 "The nucleotide sequence of a cDNA encoding Asp-hemolysin from Aspergillus fumigatus was clarified."].

The direct molecular-function data are the LDL/OxLDL binding assays. Fukuchi et
al. measured native LDL binding by purified Asp-hemolysin [source: PMID:8913518 "Binding activity of Asp-hemolysin to low density lipoprotein (LDL) was measured. LDL binds to Asp-hemolysin with an affinity as high as the LDL receptor."]. Kudo et al. then showed binding to oxidized LDL as well as native
LDL [source: PMID:10375182 "Asp-hemolysin is a human low density lipoprotein (LDL) binding protein. We found evidence that Asp-hemolysin binds to oxidized LDL (oxLDL) as well as to LDL in a concentration-dependent manner."]. Recombinant
MBP-Asp-hemolysin retained Ox-LDL binding, connecting the cloned Q00050 coding
sequence to the purified protein's lipoprotein-binding activity [source: PMID:11824538 "Furthermore, in dot blot analysis, MBP-Asp-hemolysin fusion protein exhibited binding activity to Ox-LDL as did native Asp-hemolysin."].
