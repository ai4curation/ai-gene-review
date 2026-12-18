## 2026-12-05 manual review notes

Perplexity deep research was unavailable (`Provider 'perplexity' not available`), so this review uses the cached GOA primary papers, Reactome event summaries, and the UniProt record directly.

TBL1X is a core WD40/F-box-like subunit of the NCOR/SMRT/HDAC3 transcription corepressor machinery. Human N-CoR purifications contained TBL1 and TBLR1, TBL1/TBLR1 associated with N-CoR through their N-terminal and WD40 regions, bound histones H2B and H4 in vitro, and were functionally redundant but required for unliganded thyroid-hormone-receptor repression [PMID:12628926]. A follow-up histone-code paper showed that TBL1 and TBLR1 bind hypoacetylated H2B/H4 and are needed to target SMRT/N-CoR complexes to chromatin at the D1 promoter [PMID:15601853].

TBL1X and TBL1XR1 also act as Wnt/beta-catenin transcription cofactors. Li and Wang reported that Wnt signaling induced beta-catenin/TBL1-TBLR1 interactions and mutually dependent recruitment to Wnt target-gene promoters, with TBL1-TBLR1 depletion inhibiting Wnt-induced gene expression and oncogenic growth [PMID:18193033]. An earlier abstract-only paper identified Ebi/TBL1X in a separate Siah-1/SIP/Skp1 complex that binds beta-catenin and promotes beta-catenin degradation after p53 induction, so the Wnt-positive arm captured here is not the only beta-catenin-facing TBL1X mechanism [PMID:11389839].

The HDAC3/NCOR/TBL1/TBLR1 complex has a non-transcriptional mitotic-spindle localization, but the cached paper directly tested HDAC3 and N-CoR knockdown rather than demonstrating that TBL1X or TBL1XR1 execute the spindle-attachment function themselves; the spindle rows are therefore kept as non-core location rows [PMID:18326024].

PMID:18374649 supports the ligand/phosphorylation-regulated exchange of corepressors at promoters but does not make TBL1X a protease; the broad `proteolysis` row is only kept as true in the more precise context of TBL1X-linked proteasome-mediated corepressor turnover.

TBL1X mutations cause CHNG8, a congenital central hypothyroidism syndrome that UniProt notes can include hearing loss in some patients. The GO:0007605 `sensory perception of sound` row is still over-annotated because this phenotype is a downstream consequence of TBL1X-dependent thyroid-axis regulation, not evidence that the nuclear NCOR/SMRT subunit performs the sensory process.

The Reactome TAS rows all assert `nucleoplasm`; although most cached event summaries describe pathway-level PPAR, LXR, Notch, or RXR events rather than exposing the exact event compartment, the Reactome CSL-NCOR event explicitly places TBL1X/TBL1XR1-containing NCOR machinery with DNA-bound transcriptional complexes, so the repeated nucleoplasm assertions are accepted.
