# XRCC4 manual deep research

Falcon and Perplexity deep research were unavailable on 2026-11-29, so this
manual synthesis uses the fetched UniProt record, GOA rows, Reactome event
records, and cached primary papers.

## Core non-homologous end joining scaffold

XRCC4 is the non-catalytic partner of DNA ligase IV in canonical NHEJ. The first
LIG4/XRCC4 biochemical papers established that XRCC4 and LIG4 physically bind
and that XRCC4 stimulates ligation of double-strand break substrates:
[source: PMID:9242410 "Ligation of DNA double-strand breaks in a cell-free system by DNA ligase IV is increased fivefold by purified XRCC4 and seven- to eightfold when XRCC4 is co-expressed with DNA ligase IV."] and [source: PMID:9259561 "XRCC4 and DNA ligase IV copurified exclusively and virtually quantitatively over a variety of chromatographic steps."]. Crystal and BRCT-domain structures then resolved
the direct LIG4-binding interface on the XRCC4 coiled coil
[source: PMID:11702069 "In the complex, a single ligase chain binds asymmetrically to an Xrcc4 dimer."] [source: PMID:19332554 "The structure differs from the homologous Saccharomyces cerevisiae complex and reveals an extensive DNA ligase IV binding interface formed by a helix-loop-helix structure within the inter-BRCT linker region"].

XRCC4 has no ligase active site; its core molecular function is as an adaptor
within the LIG4-containing NHEJ apparatus. The cached UniProt record summarizes
that it "Acts as a scaffold protein that regulates recruitment of other proteins
to DNA double-strand breaks (DSBs)" and that it "Plays a key role in the NHEJ
ligation step of the broken DNA during DSB repair via direct interaction with
DNA ligase IV (LIG4)" [file:human/XRCC4/XRCC4-uniprot.txt].

## End-processing and bridging factors

XRCC4 links end processing to the LIG4 ligase. PNKP binds the CK2-phosphorylated
XRCC4 C-terminal tail through its FHA domain; disrupting the interaction
slowed cellular DSB repair and impaired in vitro end joining [source: PMID:15385968 "Disruption of the Xrcc4-PNK interaction in vivo is associated with increased radiosensitivity and slower repair kinetics of DSBs, in conjunction with a diminished efficiency of DNA end joining in vitro."]. A later reconstituted
PNKP-XRCC4-LigIV study showed that "the stable binding of PNKP in this complex
requires XRCC4 phosphorylation and that only one PNKP protomer binds per XRCC4
dimer" [PMID:28453785].

XLF/NHEJ1 directly binds the XRCC4-LIG4 complex and is a core NHEJ factor:
[source: PMID:16439205 "We show that XLF directly interacts with the XRCC4-Ligase IV complex in vitro and in vivo and that siRNA-mediated downregulation of XLF in human cell lines leads to radiosensitivity and impaired NHEJ."]. Structural
work showed alternating XRCC4-XLF filaments [source: PMID:21768349 "The X-ray structure reveals a filament arrangement for X4(1-157) and Cernunnos(1-224) homodimers mediated by repeated interactions through their N-terminal head domains."] and single-molecule DNA-bridging by mobile
XRCC4-XLF assemblies [source: PMID:27437582 "XRCC4-XLF complexes robustly bridge two independent DNA molecules and that these bridges are able to slide along the DNA."].

APTX and APLF are additional phospho-XRCC4 FHA-domain partners. The direct APLF
paper says "APLF interacts with XRCC1 in vivo and in vitro in a manner that is
stimulated by CK2" and that yeast two-hybrid assays also detected interaction
with XRCC4 and Ku86 [PMID:17353262]; the APLF/PALF endonuclease paper reports
that "PALF also interacts directly with KU86, LIGASEIV and phosphorylated XRCC4
proteins" [PMID:17396150].

## Cellular complexes and localizations

XRCC4 is a nuclear protein that transiently concentrates at double-strand-break
tracks and in LIG4-, Ku-, XLF-, and DNA-PK-containing NHEJ complexes. Laser DSB
experiments found that "Accumulation of XRCC4/ligase IV on DSBs depended on the
presence of Ku70/80, but not DNA-PK(CS)" and detected a direct Ku70-XRCC4
interaction [PMID:17124166]. A 2021 cryo-EM study assembled NHEJ
supercomplexes "composed of these core proteins and DNA" and showed that
mutations disrupting the structures harmed DNA repair [PMID:34352203].

XRCC4 is not a mitotic-condensed-chromosome protein. A condensin/LIG4 paper
found that LIG4 and hCAP-E colocalized on mitotic chromosomes but "the XRCC4
protein is excluded from the area of mitotic chromosomes" [PMID:12589063].

## Regulatory and non-core branches

Several interactions regulate or branch from the NHEJ core. FBXW7-dependent
K63-linked ubiquitylation of XRCC4 facilitates Ku association, chromatin
recruitment, and NHEJ repair [PMID:26774286]. IFFO1 forms a heterotetramer with
XRCC4 and uses it to immobilize broken DNA; the cached abstract reports that
"Inactivating IFFO1 or its interaction with XRCC4 or lamin A/C leads to
increases in both the mobility of broken ends and the frequency of chromosome
translocation" [PMID:31548606]. Caspase-cleaved XRCC4/C leaves the nucleus and
directly activates XKR4-dependent phospholipid scrambling in apoptotic cells
[source: PMID:33725486 "Protein interaction screening showed that the fragment interacts directly with the Xkr4 dimer to activate it."].

The newest row on `GO:0003677 DNA binding` rests on 2024 work on intrinsically
disordered regions of XRCC4 and XLF. That paper reported that the XRCC4
C-terminal region can make transient DNA contacts, but also states that "the
CTR of XRCC4 does not contribute notably to the DNA-binding capacity of the
full-length protein" [PMID:38898102]. PMID:10202163 separately showed that
"Xrcc4 binds DNA, and prefers DNA with nicks or broken ends." The 2024 row should
therefore be kept because full-length XRCC4 binds DNA, but not treated as proof
that the C-terminal transient contacts are the main full-length DNA-binding mode.
