# ETF1 notes

ETF1 (UniProt P62495; eukaryotic peptide chain release factor subunit 1, eRF1)
is the cytosolic class-1 release factor for canonical eukaryotic translation
termination. Human eRF1 forms the eRF1-eRF3-GTP ternary complex with GSPT1/eRF3a
or GSPT2/eRF3b, binds stop codons in the ribosomal A site, and uses its
conserved GGQ loop to induce peptidyl-tRNA hydrolysis [source: file:human/ETF1/ETF1-uniprot.txt "Following GTP hydrolysis, eRF3 (GSPT1/ERF3A or GSPT2/ERF3B) dissociates, permitting ETF1/eRF1 to accommodate fully in the A-site and mediate hydrolysis of peptidyl-tRNA"]. The direct human GGQ-mutant paper showed that G183/G184
substitution abolishes release activity toward all three stops [source: PMID:10445876 "substitution of both glycyl residues in this motif, G183 and G184, causes complete inactivation of the protein as a release factor toward all three stop codons"], while reconstituted mammalian termination established that eRF1 both
recognizes UAA/UAG/UGA and induces peptidyl-tRNA hydrolysis [source: PMID:16777602 "Whereas eRF1 recognizes all three termination codons and induces hydrolysis of peptidyl tRNA"]. Cryo-EM of mammalian termination complexes resolves eRF1 at
each stop codon in the A site and explains the sequence-specific mRNA
recognition [source: PMID:26245381 "Here we present cryo-electron microscopy (cryo-EM) structures at 3.5-3.8 Å resolution of mammalian ribosomal complexes containing eRF1 interacting with each of the three stop codons in the A-site."]; older
photocrosslinking measured much tighter eRF1 binding at stop codons than at
sense codons [source: PMID:12909007 "Considering the KD values obtained for the stop, s4UGG and sense codons (approximately 0.06 microM, 0.45 microM and 2.3 microM, respectively)"].

ETF1's active compartment is the cytosol/cytosolic ribosome rather than the
nucleus. The direct localization row excluding nucleus is well supported by the
translation-factor export paper, which found that eRF1 is among the translation
factors "strictly excluded from nuclei" [PMID:12426392]. The cytosolic 80S
ribosome location is also mechanistically fixed by the eRF1-eRF3-GTP
pre-termination complex and ABCE1 recruitment after eRF3 release
[source: PMID:24335085 "eRF1 and eRF3 bind to the pre-termination complexes (pre-TCs) as an eRF1-eRF3-GTP ternary complex, but peptide release does not occur until eRF3 hydrolyzes GTP"] [source: PMID:26245381 "Concomitant with these events, the ATPase ABCE1 is recruited to the ribosome after eRF3 dissociation and, together with eRF1, catalyses splitting of the ribosomal subunits to recycle post-termination complexes"]. The broad cytoplasm rows are true but less
informative than cytosol/cytosolic ribosome.

The current PTHR10113 PAINT rows that reach human ETF1 are all on eukaryotic
nodes and agree with the review. PTN000012041 carries cytosol, translation
release factor complex, codon-specific translation release factor activity, and
sequence-specific mRNA binding; PTN000012042 adds cytoplasmic translational
termination. The family also contains archaeal aRF1 proteins, so the
cytoplasmic eukaryotic process is not family-root biology, but the current PAINT
placements do not propagate it into the archaeal leaves.

ETF1 also performs the stop-codon recognition and peptide-release step at
premature termination codons during nonsense-mediated decay. PMID:19417104
places eRF1 and eRF3 in the SURF complex and states that accumulated
ribosome:UPF1:eRF1:eRF3:EJC complexes physically bridge the ribosome and EJC
through eRF1, eRF3 and UPF1 [source: PMID:19417104 "SMG-1 and Upf1 transiently form a surveillance complex termed ... SURF ... that includes eRF1 and eRF3 on post-spliced mRNAs during recognition of PTC"]. That makes ETF1 a direct
participant in NMD recognition, not merely the substrate or output of the
pathway. As a comparator check, local UPF1, UPF2 and UPF3B reviews carry
GO:0000184, and a read-only QuickGO query on 2026-11-28 found a human GSPT1
GO:0000184 TAS row while GSPT2 returned no GO:0000184 rows.

Some GOA rows reflect ETF1 as a substrate or execution factor rather than as the
writer/regulator. The protein methylation row from PMID:18539146 overstates
ETF1's role: N6AMT1/TRMT112 methylates human eRF1 rather than eRF1 catalyzing
that methyl transfer [source: PMID:18539146 "Here we show that the human proteins methylate human and yeast eRF1.eRF3.GTP in vitro"]. The regulation of
translational termination rows likewise make the release factor sound like an
upstream regulator; ETF1 is the release factor that Shiftless uses for premature
termination during -1 programmed ribosomal frameshift inhibition
[source: PMID:30682371 "Downregulation of translation release factor eRF3 or eRF1 reduced SFL-mediated premature translation termination"].

The production GO-CAM `gomodel:63e5937500001319` matches the canonical
termination mechanism: GSPT1/eRF3 GTPase activity on the cytosolic ribosome
drives ETF1/eRF1 termination-factor activity, which then supports ABCE1
post-termination ribosome disassembly. GSPT1 has no local human gene review yet,
but ABCE1 already has a review accepting NTPase/ATPase-driven ribosome
disassembly on cytosolic ribosomes [source: PMID:20122402 "ABCE1 dissociates post-TCs into free 60S subunits and mRNA- and tRNA-bound 40S subunits"].

The second ETF1 production GO-CAM, `gomodel:63d320cd00001733`, covers RNF14- and
RNF25-dependent K6 ubiquitination and degradation of stalled eRF1. That model
uses ETF1's normal `GO:0003747` release-factor activity and is consistent with
the RNF14/RNF25 row in this review, but it was left unreviewed because the
family PR focuses on the conserved release-factor mechanism and ETF1 is the
quality-control substrate rather than the E3 ligase in the stalled-ribosome
model.

The Shiftless/-1PRF evidence also uses ETF1 as the eRF1 effector recruited to
prematurely terminate -1PRF products [source: PMID:30682371 "Downregulation of translation release factor eRF3 or eRF1 reduced SFL-mediated premature translation termination"]. GO:0006449 makes ETF1 sound like the upstream
regulator, so the existing rows are over-annotated; a future focused review
should ask whether a direct term exists for eRF1-mediated premature termination
during Shiftless inhibition of programmed frameshifting.
