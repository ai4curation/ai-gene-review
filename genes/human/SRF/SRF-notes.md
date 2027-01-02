# SRF curation notes

## Manual literature synthesis

Automated Falcon and Perplexity-lite deep research were unavailable in this runtime, so this note records the manual synthesis used for the initial SRF review.

SRF is a nuclear MADS-box transcription factor. The original human cDNA paper identified SRF as a nuclear protein that binds the c-fos serum response element, drives SRE-dependent transcription in vitro, and binds DNA as a dimer [PMID:3203386].

The central core activity is sequence-specific DNA binding at serum response elements and CArG boxes, coupled to activation of RNA polymerase II transcription. SRF binds its target DNA through the MADS-box/DNA-binding region recorded by UniProt, homodimerizes on SRE DNA, and works with cofactors rather than as a lone process effector. Myocardin, MRTFA/MKL1, and MRTFB/MKL2 interact with SRF and stimulate SRF-dependent transcription [PMID:12397177; PMID:14565952]. Leupaxin and OLFM2 also act as SRF cofactors in smooth-muscle gene expression contexts [PMID:18497331; PMID:25298399].

Several direct human papers place SRF at specific target promoters: VEGF signaling in endothelial cells increases SRF DNA binding and immediate-early gene expression [PMID:15180964], SRF and MYOCD in brain vascular smooth muscle transactivate SREBP2 and regulate LRP1-dependent amyloid-beta clearance [PMID:19098903], SRF and TFAP2 bind the FXN promoter and enhance FXN transcription [PMID:20808827], and SRF/MKL1 binds the ITGB1 promoter in the RHOA/DIAPH1/SCAI invasion circuit represented by Reactome [PMID:19350017].

The smooth-muscle and myogenic rows are real peripheral consequences of SRF target-gene activation, not separate molecular functions. A number of rows transferred from mouse or rat remain plausible but were marked UNDECIDED where the cached evidence for this review did not verify the exact sign or tissue context, especially primary miRNA binding and neuronal or glucose-response processes.

## PAINT

`just paint-losses human SRF` reported no IRD or IKR loss on the human SRF lineage. The current PAINT slice for PTHR48019 places the ancestral MADS-box transcription-factor activities at the eukaryotic root and the serum-response element / positive Pol II transcription terms on the SRF/MCM1 subclade, with UniProtKB:P11831 itself among the experimental seeds.

## Restricted cell spreading in human epidermal keratinocytes

Connelly et al. varied the adhesive area available to individual human epidermal cells. Cells confined to small islands remained rounded and differentiated more frequently. [source: PMID:20581838 "Here, we employ micropatterned surfaces to identify the signalling pathways by which restricted ECM contact triggers human epidermal stem cells to initiate terminal differentiation."] [source: PMID:20581838 "On small (20 microm diameter) circular islands, keratinocytes remained rounded, and differentiated at higher frequency than cells that could spread on large (50 microm diameter) islands."]

Depleting either SRF or its cofactor MAL impaired differentiation. This puts SRF at the transcriptional step downstream of cell shape. The experiment varied adhesive area and did not measure matrix stiffness. [source: PMID:20581838 "Knockdown of SRF or its co-factor MAL inhibited differentiation, whereas overexpression of MAL stimulated SRF activity and involucrin expression."]
