# ETF1 notes

ETF1 (UniProt P62495; eukaryotic peptide chain release factor subunit 1, eRF1)
is the cytosolic class-1 release factor for canonical eukaryotic translation
termination. Human eRF1 forms the eRF1-eRF3-GTP ternary complex with GSPT1/eRF3a
or GSPT2/eRF3b, binds stop codons in the ribosomal A site, and uses its
conserved GGQ loop to induce peptidyl-tRNA hydrolysis [file:human/ETF1/ETF1-uniprot.txt
"Following GTP hydrolysis, eRF3 (GSPT1/ERF3A or GSPT2/ERF3B) dissociates,
permitting ETF1/eRF1 to accommodate fully in the A-site and mediate hydrolysis
of peptidyl-tRNA"]. The direct human GGQ-mutant paper showed that G183/G184
substitution abolishes release activity toward all three stops [PMID:10445876
"substitution of both glycyl residues in this motif, G183 and G184, causes
complete inactivation of the protein as a release factor toward all three stop
codons"], while reconstituted mammalian termination established that eRF1 both
recognizes UAA/UAG/UGA and induces peptidyl-tRNA hydrolysis [PMID:16777602
"Whereas eRF1 recognizes all three termination codons and induces hydrolysis of
peptidyl tRNA"]. Cryo-EM of mammalian termination complexes resolves eRF1 at
each stop codon in the A site and explains the sequence-specific mRNA
recognition [PMID:26245381 "Here we present cryo-electron microscopy (cryo-EM)
structures at 3.5-3.8 A resolution of mammalian ribosomal complexes containing
eRF1 interacting with each of the three stop codons in the A-site"]; older
photocrosslinking measured much tighter eRF1 binding at stop codons than at
sense codons [PMID:12909007 "Considering the KD values obtained for the stop,
s4UGG and sense codons (approximately 0.06 microM, 0.45 microM and 2.3 microM,
respectively)"].

ETF1's active compartment is the cytosol/cytosolic ribosome rather than the
nucleus. The direct localization row excluding nucleus is well supported by the
translation-factor export paper, which found that eRF1 is among the translation
factors "strictly excluded from nuclei" [PMID:12426392]. The cytosolic 80S
ribosome location is also mechanistically fixed by the eRF1-eRF3-GTP
pre-termination complex and ABCE1 recruitment after eRF3 release
[PMID:24335085 "eRF1 and eRF3 bind to the pre-termination complexes (pre-TCs)
as an eRF1-eRF3-GTP ternary complex, but peptide release does not occur until
eRF3 hydrolyzes GTP"; PMID:26245381 "Concomitant with these events, the ATPase
ABCE1 is recruited to the ribosome after eRF3 dissociation and, together with
eRF1, catalyses splitting of the ribosomal subunits to recycle
post-termination complexes"]. The broad cytoplasm rows are true but less
informative than cytosol/cytosolic ribosome.

The current PTHR10113 PAINT rows that reach human ETF1 are all on eukaryotic
nodes and agree with the review. PTN000012041 carries cytosol, translation
release factor complex, codon-specific translation release factor activity, and
sequence-specific mRNA binding; PTN000012042 adds cytoplasmic translational
termination. The family also contains archaeal aRF1 proteins, so the
cytoplasmic eukaryotic process is not family-root biology, but the current PAINT
placements do not propagate it into the archaeal leaves.

Some GOA rows reflect ETF1 as a substrate or execution factor rather than as the
writer/regulator. The protein methylation row from PMID:18539146 overstates
ETF1's role: N6AMT1/TRMT112 methylates human eRF1 rather than eRF1 catalyzing
that methyl transfer [PMID:18539146 "Here we show that the human proteins
methylate human and yeast eRF1.eRF3.GTP in vitro"]. The regulation of
translational termination rows likewise make the release factor sound like an
upstream regulator; ETF1 is the release factor that Shiftless uses for premature
termination during -1 programmed ribosomal frameshift inhibition
[PMID:30682371 "Downregulation of translation release factor eRF3 or eRF1
reduced SFL-mediated premature translation termination"].

The production GO-CAM `gomodel:63e5937500001319` matches the canonical
termination mechanism: GSPT1/eRF3 GTPase activity on the cytosolic ribosome
drives ETF1/eRF1 termination-factor activity, which then supports ABCE1
post-termination ribosome disassembly. GSPT1 has no local human gene review yet,
but ABCE1 already has a review accepting NTPase/ATPase-driven ribosome
disassembly on cytosolic ribosomes [PMID:20122402 "ABCE1 dissociates post-TCs
into free 60S subunits and mRNA- and tRNA-bound 40S subunits"].
