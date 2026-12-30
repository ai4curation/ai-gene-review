---
reference_id: DOI:10.1371/journal.pbio.2005895
extractor_version: 1
title: Integrative proteomics and bioinformatic prediction enable a high-confidence apicoplast proteome in malaria parasites
authors:
- Michael J. Boucher
- Sreejoyee Ghosh
- Lichao Zhang
- Avantika Lal
- Se Won Jang
- An Ju
- Shuying Zhang
- Xinzi Wang
- Stuart A. Ralph
- James Zou
- Joshua E. Elias
- Ellen Yeh
journal: PLOS Biology
year: '2018'
doi: 10.1371/journal.pbio.2005895
content_type: full_text_pdf
is_preprint: false
full_text_attempted: true
full_text_provider: unpaywall
full_text_url: "https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.2005895&type=printable"
oa_status: gold
license: cc-by
local_pdf_path: files/DOI_10.1371_journal.pbio.2005895.pdf
full_text_access_type: open
---

# Integrative proteomics and bioinformatic prediction enable a high-confidence apicoplast proteome in malaria parasites
**Authors:** Michael J. Boucher, Sreejoyee Ghosh, Lichao Zhang, Avantika Lal, Se Won Jang, An Ju, Shuying Zhang, Xinzi Wang, Stuart A. Ralph, James Zou, Joshua E. Elias, Ellen Yeh
**Journal:** PLOS Biology (2018)
**DOI:** [10.1371/journal.pbio.2005895](https://doi.org/10.1371/journal.pbio.2005895)

## Content

METHOD S AND RESOURC ES
Integrative proteomics and bioinformatic
prediction enable a high-confidence
apicoplast proteome in malaria parasites
Michael J. Boucher
ID
1,2
, Sreejoyee Ghosh
2
, Lichao Zhang
3
, Avantika Lal
4☯
, Se
Won Jang
5☯
, An Ju
6‡
, Shuying Zhang
6‡
, Xinzi Wang
6‡
, Stuart A. Ralph
7
, James Zou
8,9
,
Joshua E. Elias
3
, Ellen Yeh
1,2,4,9
*
1 Department of Microbiology and Immunology, Stanford University School of Medicine, Stanford, Californi a,
United States of America, 2 Departm ent of Biochemi stry, Stanford University School of Medicine, Stanford,
Californi a, United States of America, 3 Department of Chemical and System s Biology, Stanford Univers ity
School of Medicine, Stanford, Californi a, United States of America, 4 Department of Pathol ogy, Stanford
University School of Medicine, Stanford , California, United States of America, 5 Department of Computer
Science, Stanford Universit y, Stanford, Californi a, United States of America, 6 Department of Bioenginee ring,
Stanford Univers ity, Stanford, Californi a, United States of America, 7 Departm ent of Biochemi stry and
Molecular Biology, Bio21 Molecular Science and Biotechnology Institute, University of Melbourne, Parkvill e,
Vic, Australia, 8 Department of Biomed ical Data Science, Stanford University School of Medicine, Stanford,
Californi a, United States of America, 9 Chan Zuckerber g Biohub, San Francisco, Californi a, United States of
America
☯ These authors contributed equally to this work.
‡ These authors also contributed equally to this work.
* ellenyeh @stanford.e du
Abstract
Malaria parasites (Plasmodium spp.) and related apicomplexan pathogens contain a non-
photosynthetic plastid called the apicoplast. Derived from an unusual secondary eukaryote–
eukaryote endosymbiosis, the apicoplast is a fascinating organelle whose function and bio-
genesis rely on a complex amalgamation of bacterial and algal pathways. Because these
pathways are distinct from the human host, the apicoplast is an excellent source of novel
antimalarial targets. Despite its biomedical importance and evolutionary significance, the
absence of a reliable apicoplast proteome has limited most studies to the handful of pathways
identified by homology to bacteria or primary chloroplasts, precluding our ability to study the
most novel apicoplast pathways. Here, we combine proximity biotinylation-based proteomics
(BioID) and a new machine learning algorithm to generate a high-confidence apicoplast pro-
teome consisting of 346 proteins. Critically, the high accuracy of this proteome significantly
outperforms previous prediction-bas ed methods and extends beyond other BioID studies of
unique parasite compartmen ts. Half of identified proteins have unknown function, and 77%
are predicted to be important for normal blood-stage growth. We validate the apicoplast local-
ization of a subset of novel proteins and show that an ATP-binding cassette protein ABCF1 is
essential for blood-stage survival and plays a previously unknown role in apicoplast biogene-
sis. These findings indicate critical organellar functions for newly discovered apicoplast pro-
teins. The apicoplast proteome will be an important resource for elucidating unique pathways
derived from secondary endosymbiosis and prioritizing antimalarial drug targets.
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 1 / 29
a1111111111
a1111111111
a1111111111
a1111111111
a1111111111
OPEN ACCESS
Citation: Boucher MJ, Ghosh S, Zhang L, Lal A,
Jang SW, Ju A, et al. (2018) Integrative proteomics
and bioinformati c prediction enable a high-
confidence apicoplast proteome in malaria
parasites. PLoS Biol 16(9): e2005895. https://doi.
org/10.1371 /journal.pbio.2 005895
Academic Editor: Boris Striepen, University of
Pennsylva nia School of Veterinary Medicine,
United States of America
Received: March 6, 2018
Accepted: August 28, 2018
Published: Septembe r 13, 2018
Copyright: © 2018 Boucher et al. This is an open
access article distributed under the terms of the
Creative Commons Attribution License, which
permits unrestricte d use, distribu tion, and
reproduction in any medium, provided the original
author and source are credited.
Data Availabilit y Statement: Raw mass
spectrome try data are available via the Chorus
repository (https://ch orusproject.o rg/) with project
identifier 1440. Code related to the developm ent of
the PlastNN algorith m is available at https://github .
com/sjang 92/plastNN. All other relevant data are
within the paper and its Support ing Information
files.
Funding: National Institutes of Health https://www.
nih.gov/ (grant number K08 AI097239) . Awarded

Author summary
Plasmodium parasites, which cause malaria, and related pathogens belonging to the phy-
lum Apicomplexa contain a relict chloroplast called the apicoplast. During evolution, the
apicoplast lost photosynthetic functions but retained critical metabolic pathways that are
required for host cell infection. Because of its importance for parasite survival and its
unusual evolutionary origin, the apicoplast is of major interest for its unique biology and
its potential to yield new antimalarial drug targets. However, an accurate inventory of pro-
teins that localize to the apicoplast is lacking, hindering our ability to study the most novel
and biologically interesting aspects of apicoplast biology. To address this limitation, we
combine proximity biotinylation-based proteomics and a new machine learning algo-
rithm to identify apicoplast proteins in an accurate and unbiased manner. We identify
346 candidate apicoplast proteins with high confidence and find that many of these pro-
teins are new and expected to be important for parasite survival. This proteomic resource
will therefore be a valuable tool for elucidating the unique cell biology of the apicoplast
and for identifying new antimalarial drug targets.
Introduction
Identification of new antimalarial drug targets is urgently needed to address emerging resis-
tance to all currently available therapies. However, nearly half of the Plasmodium falciparum
genome encodes conserved proteins of unknown function [1], obscuring critical pathways
required for malaria pathogenesis. The apicoplast is an essential, nonphotosynthetic plastid
found in Plasmodium spp. and related apicomplexan pathogens [2, 3]. This unusual organelle
is an enriched source of both novel cellular pathways and parasite-specific drug targets [4]. It
was acquired by secondary (i.e., eukaryote–eukaryote) endosymbiosis and has evolutionarily
diverged from the primary endosymbiotic organelles found in model organisms. While some
aspects of apicoplast biology are shared with bacteria, mitochondria, and primary chloroplasts,
many are unique to the secondary plastid in this parasite lineage. For example, novel translo-
cons import apicoplast proteins through specialized membranes derived from secondary
endosymbiosis [5–8], while the parasite’s pared-down metabolism necessitates export of key
metabolites from the apicoplast using as-yet unidentified small molecule transporters [9, 10].
These novel cellular pathways, which are also distinct from human host cells, can be
exploited for antimalarial drug discovery. Indeed, antimalarials that target apicoplast pathways
are currently in use as prophylactics or partner drugs (doxycycline, clindamycin) or have been
tested in clinical trials (fosmidomycin) [11–15]. However, known apicoplast drug targets have
been limited to the handful of pathways identified by homology to plastid-localized pathways
in model organisms. Meanwhile, the number of druggable apicoplast targets, including those
in unique secondary plastid pathways, is likely more extensive [16].
A major hurdle to identifying novel, parasite-specific pathways and prioritizing new apico-
plast targets is the lack of a well-defined organellar proteome. So far, the apicoplast has not
been isolated in sufficient yield or purity for traditional organellar proteomics. Instead, large-
scale, unbiased identification of apicoplast proteins has relied on bioinformatic prediction of
apicoplast targeting sequences [17–19]. These prediction algorithms identify hundreds of
putative apicoplast proteins but contain numerous false positives. Confirmation of these low-
confidence candidate apicoplast proteins is slow due to the genetic intractability of P. falcipa-
rum parasites. Unbiased identification of apicoplast proteins in an accurate and high-
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 2 / 29
to E.Y. The funder had no role in study design, data
collection and analysis , decision to publish, or
preparation of the manuscript. National Institutes
of Health https://ww w.nih.gov/ (grant number DP5
OD012119) . Awarded to E.Y. The funder had no
role in study design, data collection and analysis,
decision to publish, or preparation of the
manuscript. Burrough s Wellcome Fund https://
www.bwf und.org/. Career Award for Medical
Scientists awarded to E.Y. The funder had no role
in study design, data collection and analysis ,
decision to publish, or preparation of the
manuscript. Chan Zuckerbe rg Biohub https://www.
czbiohub.or g/. E.Y. and J.Z. are Chan Zuckerberg
Biohub Investiga tors. The funder had no role in
study design, data collection and analysis, decision
to publish, or preparation of the manuscript.
Stanford Bio-X https://biox .stanford.edu /.
Interdiscipli nary Initiatives Seed Grant awarded to
E.Y. and J.E.E. The funder had no role in study
design, data collection and analysis, decision to
publish, or preparation of the manuscript. National
Science Foundation https://www. nsf.gov/. CRII
grant awarde d to J.Z. The funder had no role in
study design, data collection and analysis, decision
to publish, or preparation of the manuscript.
National Health and Medical Research Council
https://ww w.nhmrc.g ov.au/. RD Wright Biomedical
fellowship awarded to S.A.R. The funder had no
role in study design, data collection and analysis,
decision to publish, or preparation of the
manuscript. Stanford Graduate Fellowship https://
vpge.stanfor d.edu/fellows hips-fundin g/sgf. William
R. and Sara Hart Kimball fellowshi p awarded to M.
J.B. The funder had no role in study design, data
collection and analysis , decision to publish, or
preparation of the manuscript.
Competing interests : The authors have declared
that no competing interests exist.
Abbreviati ons: ABC, ATP-binding cassette; ACP,
acyl carrier protein; ACP
L
, ACP leader sequence;
ANOVA, analysis of variance; ApicoAP,
Apicomple xan Apicoplast Proteins algorithm; ATc,
anhydrotetr acycline; BioID, proximity -dependent
biotin identification; BiP, binding immunogl obulin
protein; BirA

, promiscuo us Escherichia coli biotin
ligase; CI, confidence interval; CID, collision-
induced dissociation; ClpP, caseinoly tic protease
subunit P; CRISPR, clustered regularly interspaced
short palindrom ic repeats; IFA,
immunoflu orescence analysis; DOZI, developm ent
of zygote inhibited; ER, endoplasm ic reticulum;
ERAD, ER-associate d degradation ; FN, false
negative; FP, false positive; GFP, green fluorescent
protein; HA, hemagglutin in; HCD, higher-energ y
collisional dissociation; IPP, isopenteny l

throughput manner would significantly enhance our ability to study novel apicoplast pathways
and validate new antimalarial drug targets.
Proximity-dependen t biotin identification (BioID) and other proximity-based proteomics
methods are attractive techniques for identification of organellar proteins [20, 21]. In BioID, a
promiscuous biotin ligase from Escherichia coli (BirA

) is fused to a bait protein and catalyzes
biotinylation of neighbor proteins in intact cells. Proximity labeling methods have been used
for unbiased proteomic profiling of subcellular compartments in diverse parasitic protozoa,
including Plasmodium spp. [22–29]. Here, we used BioID to perform large-scale identification
of P. falciparum apicoplast proteins during asexual blood-stage growth. Extending beyond pre-
vious BioID studies of unique parasite compartments, we achieved high positive predictive
value of true apicoplast proteins by implementing an endoplasmic reticulum (ER) negative
control to remove frequent contaminants expected based on the trafficking route of apicoplast
proteins. Furthermore, higher coverage was achieved by using the proteomic data set to
develop an improved neural network prediction algorithm, ApicoPLAST Neural Network
(PlastNN). We now report a high-confidence apicoplast proteome of 346 proteins rich in
novel and essential functions.
Results
The promiscuous biotin ligase BirA

is functional in the P. falciparum
apicoplast and endoplasmic reticulum
To target the promiscuous biotin ligase BirA

to the apicoplast, the N-terminus of a green fluo-
rescent protein (GFP)–BirA

fusion protein was modified with the apicoplast-targeting leader
sequence from acyl carrier protein (ACP) (Fig 1A). Since apicoplast proteins transit the para-
site ER en route to the apicoplast [30], we also generated a negative control in which GFP–
BirA

was targeted to the ER via an N-terminal signal peptide and a C-terminal ER-retention
motif (Fig 1A). Each of these constructs was integrated into an ectopic locus in Dd2
attB
para-
sites [31] to generate BioID–Ap and BioID–ER parasites (S1A Fig). Immunofluorescence colo-
calization and live imaging of these parasites confirmed GFP–BirA

localization to either the
apicoplast or the ER (Fig 1B and S1B Fig).
To test the functionality of the GFP–BirA

fusions in the apicoplast and ER, we labeled
either untransfected Dd2
attB
, BioID–Ap, or BioID–ER parasites with DMSO or 50 μM biotin
and assessed biotinylation by western blotting and fixed-cell fluorescent imaging. As has been
reported [28], significant labeling of GFP–BirA

-expressing parasites above background was
achieved even in the absence of biotin supplementation, suggesting that the 0.8 μM biotin in
standard parasite growth medium is sufficient for labeling (Fig 1C). Addition of 50 μM biotin
further increased protein biotinylation. Fluorescent imaging of biotinylated proteins revealed
staining that colocalized with the respective apicoplast- or ER-targeted GFP–BirA

fusion pro-
teins (Fig 1D). These results confirm that GFP–BirA

fusions are active in the P. falciparum
apicoplast and ER and can be used for compartment-specific biotinylation of proteins.
Proximity-dependen t labeling (BioID) generates an improved apicoplast
proteome data set
For large-scale identification of apicoplast proteins, biotinylated proteins from late-stage
BioID–Ap and BioID–ER parasites were purified using streptavidin-conjugated beads and
identified by mass spectrometry. A total of 728 unique P. falciparum proteins were detected in
the apicoplast and/or ER based on presence in at least 2 of 4 biological replicates and at least 2
unique spectral matches in any single mass spectrometry run (Fig 2A and S1 Table). The
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 3 / 29
pyrophosp hate; MS, mass spectrom etry; NPV,
negative predictive value; OrthoMCL-DB , Ortholog
Groups of Protein Sequence s database; PATS,
Predict Apicoplas t-Targeted Sequence s algorith m;
PlasmoAP, Plasmodium falciparum Apicoplast-
targeted Proteins algorithm; PlasmoDB ,
Plasmodiu m genome database; PlasmoGE M,
Plasmodiu m Genetic Modification project; PlastNN,
Apicoplas t Neural Network; PPV, positive predictive
value; ROC, receiver operating characteristi c; ROM,
rhomboid protease homolog; RPMI, Roswell Park
Memorial Institute; SD, standard deviation; SELMA,
symbiont- derived ERAD-like machine ry; SP, signal
peptide, TetR, tetracycline repressor ; TN, true
negative; TP, true positive.

abundance of each protein in apicoplast and ER samples was calculated by summing the total
MS1 area of all matched peptides and normalizing to the total MS1 area of all detected P. fal-
ciparum peptides within each mass spectrometry run.
To assess the ability of our data set to distinguish between true positives and negatives, we
generated control lists of 96 known apicoplast and 451 signal peptide-containing nonapico-
plast proteins based on published localizations and pathways (S2 Table). Consistent with an
enrichment of apicoplast proteins in BioID–Ap samples, we observed a clear separation of
known apicoplast and nonapicoplast proteins based on the apicoplast:ER abundance ratio (Fig
2A). Using receiver operating characteristic (ROC) curve analysis (Fig 2B), we set a threshold
of apicoplast:ER abundance ratio 5-fold for inclusion of 187 proteins in the BioID apicoplast
proteome, which maximized sensitivity while minimizing false positives (Fig 2A, dotted line;
S1 Table). This data set included 50 of the 96 positive control proteins for a sensitivity of 52%
(95% confidence interval (CI): 42%–62%). None of the original 451 negative controls were
Fig 1. The promis cuous biotin ligase BirA

biotinyla tes proteins in the P. falcipar um apicoplast and ER. (A) Schemati c (not to scale) of constructs for apicoplast -
and ER-targeting of GFP–BirA

. (B) Fixed-cell imaging of BioID–Ap and BioID–ER parasites stained with antibodies raised against the apicop last marker ACP or
the ER marker BiP, respectively. Scale bars, 5 μm. (C) Western blot of untreated and biotin-label ed Dd2
attB
, BioID–Ap, and BioID–ER parasites. (D) Fixed-cell
imaging of biotinylat ed proteins in biotin-label ed BioID–Ap and BioID–ER parasites. Scale bars, 5 μm. ACP, acyl carrier protein; ACP
L
, ACP leader sequenc e; BirA

,
promiscuo us E. coli biotin ligase; BioID, proximit y-dependent biotin identifica tion; BiP, binding immunogl obulin protein; ER, endoplasmi c reticu lum; GFP, green
fluorescent protein; SDEL, ER-retentio n motif; SP, signal peptide.
https://doi.o rg/10.1371/j ournal.pbio.20 05895.g001
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 4 / 29

present above the 5-fold enrichment threshold, but manual inspection of this list identified 5
likely false positives not present on our initial list (S1 Table) for a positive predictive value
(PPV; the estimated fraction of proteins on the list that are true positives) of 91% (95% CI:
80%–96%).
To benchmark our data set against the current standard for large-scale identification of api-
coplast proteins, we compared the apicoplast BioID proteome to the predicted apicoplast pro-
teomes from 3 published bioinformatic algorithms: Predict Apicoplast-Targeted Sequences
(PATS) [17], Plasmodium falciparum Apicoplast-targeted Proteins (PlasmoAP) [18], and Api-
complexan Apicoplast Proteins (ApicoAP) [19] (S3 Table). At 52% sensitivity, apicoplast
BioID identified fewer known apicoplast proteins than PATS or PlasmoAP, which had sensi-
tivities of 89% and 84%, respectively, but outperformed the 40% sensitivity of ApicoAP (Fig
2C). All 3 algorithms as well as apicoplast BioID achieved high negative predictive values
(NPV), since NPV is influenced by the larger number of true negatives (known nonapicoplast
proteins) than true positives (known apicoplast) from literature data (S2A Fig). We expected
that the advantages of apicoplast BioID would be its improved discrimination between true
and false positives (Fig 2A) and the ability to detect proteins without classical targeting
Fig 2. Accurate, unbiased identifica tion of apicoplast proteins using BioID. (A) Abundan ces of 728 proteins identified by mass
spectro metry in BioID–Ap and BioID–ER parasites. Protein abundance s were calculate d by summing the total MS1 area of all
matched peptides for a given protein and normalized by the total summed intensity of all P. falciparum peptides matched . Dotted line
represents 5-fold apicoplast:E R enrichment. (B) ROC curve used to identify the apicoplast :ER enrichmen t that maximized true
positives while minim izing false positives . Dotted lines denote the sensitivity and false positive rate of the 5-fold cutoff used. False
positive rates for hypothe tical 2-fold and 1-fold enrichme nts are shown for reference. (C) Sensitivities of BioID, PATS, PlasmoAP,
and ApicoAP based on identification of 96 known apicoplast proteins . (D) PPV of BioID, PATS, PlasmoAP, ApicoAP, and a data set
consisting of proteins predicted to localize to the apicoplast by all 3 bioinformat ic algorithms. Calculated as the number of true
positives divided by the total number of true positives and false positives . Error bars in (C) and (D) represent 95% confiden ce
intervals. Tabulated data are available in S1 Data. ApicoAP, Apicomplex an Apicoplast Proteins algorithm; BioID, proximity-
depende nt biotin identificatio n; ER, endoplasmic reticulum ; ND, not detected; PlasmoA P, Plasmodium falciparum Apicoplast-
targeted Proteins algorithm; PATS, Predict Apicoplast-Tar geted Sequences algorithm; PPV, positive predictiv e value; ROC, receiver
operating characterist ic.
https://d oi.org/10.1371 /journal.pbio.2 005895.g002
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 5 / 29

presequences. Indeed, bioinformatic algorithms had poor PPVs, ranging from 19%–36% com-
pared to the 91% PPV of BioID (Fig 2D). Even a data set consisting only of proteins predicted
by all 3 algorithms achieved a PPV of just 25%. Similarly, the specificity of BioID outperformed
that of the bioinformatic algorithms (S2B Fig). Consistent with the low PPVs of the bioinfor-
matic algorithms, many proteins predicted by these algorithms are not enriched in BioID–Ap
samples and are likely to be false positives (S3 Fig). Altogether, identification of apicoplast pro-
teins using BioID provided a dramatic improvement in prediction performance over bioinfor-
matic algorithms.
Apicoplast BioID identifies proteins of diverse functions in multiple
subcompartments
To determine whether lumenally targeted GFP–BirA

exhibited any labeling preferences, we
assessed proteins identified based on the presence of transmembrane domains, their suborga-
nellar localization, and their functions. First, we determined the proportion of the 187 proteins
identified by apicoplast BioID that are membrane proteins. To ensure that proteins were not
classified as membrane proteins solely due to misclassification of a signal peptide as a trans-
membrane domain, we considered a protein to be in a membrane only if it contained at least 1
predicted transmembrane domain more than 80 amino acids from the protein’s N-terminus
(as determined by annotation in the Plasmodium genome database [PlasmoDB]). These crite-
ria suggested that 11% of identified proteins (20/187) were likely membrane proteins (Fig 3A),
indicating that lumenal GFP–BirA

can label apicoplast membrane proteins.
Second, apicoplast proteins may localize to 1 or multiple subcompartments defined by the 4
apicoplast membranes. It was unclear whether BirA

targeted to the lumen would label pro-
teins in nonlumenal compartments. Based on literature descriptions, we classified the 96
known apicoplast proteins on our positive control list as either lumenal (present in lumenal
space or on the innermost apicoplast membrane) or nonlumenal (all other subcompartments)
and determined the proportion that were identified in our data set. Apicoplast BioID identified
56% (45/81) of the classified lumenal proteins and 33% (5/15) of the nonlumenal proteins (Fig
3B), suggesting that the GFP–BirA

bait used can label both lumenal and nonlumenal proteins
Fig 3. Diversit y of protein labeling by apicopla st BioID. (A) Fraction of proteins identified by apicoplast BioID that are predicted to localize to a
membrane. Proteins were considered “membr ane” if they had at least 1 transmembr ane domain annotate d in PlasmoDB ending >80 amino acids from the
annotated N-terminu s. (B) Number of lumen al and nonlumen al positive controls identified. Percentag es above bars indicate the percentage of known
proteins from each category identified. (C) Number of proteins from establishe d apicoplast pathways identified. Percentag es above bars indicate the
percentage of known proteins from each pathway identified. Tabulated data are available in S1 Data. BioID, proximi ty-dependent biotin identificatio n.
https://doi.org/10 .1371/journal.p bio.2005895. g003
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 6 / 29

but may have a preference for lumenal proteins (though this difference did not reach statistical
significance).
Finally, we characterized the functions of proteins identified by apicoplast BioID. We
grouped positive control apicoplast proteins into functional categories and assessed the pro-
portion of proteins identified from each functional group (Fig 3C). BioID identified a substan-
tial proportion (67%–100%) of proteins in 4 apicoplast pathways that are essential in blood-
stage and localize to the apicoplast lumen, specifically DNA replication, protein translation,
isoprenoid biosynthesis, and iron–sulfur cluster biosynthesis. Conversely, BioID identified few
proteins involved in heme or fatty acid biosynthesis (0% and 17%, respectively), which are
lumenal pathways that are nonessential in the blood-stage and which are likely to be more
abundant in other lifecycle stages [32–36]. We achieved moderate coverage of proteins
involved in protein quality control (44%) and redox regulation (38%). Consistent with the
reduced labeling of nonlumenal apicoplast proteins, only a small subset (29%) of proteins
involved in import of nuclear-encoded apicoplast proteins were identified. Overall, apicoplast
BioID identified soluble and membrane proteins of diverse functions in multiple apicoplast
compartments, with higher coverage for lumenal proteins required during blood-stage
infection.
The PlastNN algorithm expands the predicted apicoplast proteome with
high accuracy
Apicoplast BioID provided the first experimental profile of the blood-stage apicoplast prote-
ome but is potentially limited in sensitivity due to 1) difficulty in detecting low-abundance
peptides in complex mixtures, 2) inability of the promiscuous biotin ligase to access target pro-
teins that are buried in membranes or protein complexes, or 3) stage-specific protein expres-
sion. Currently available bioinformatic predictions of apicoplast proteins circumvent these
limitations, albeit at the expense of a low PPV (Fig 2D). We reasoned that increasing the num-
ber of high-confidence apicoplast proteins used to train algorithms could improve the accu-
racy of a prediction algorithm while maintaining high sensitivity. In addition, inclusion of
exported proteins that traffic through the ER, which are common false positives in previous
prediction algorithms, would also improve our negative training set.
We used our list of previously known apicoplast proteins (S2 Table) as well as newly identi-
fied apicoplast proteins from BioID (S1 Table) to construct a positive training set of 205 apico-
plast proteins (S4 Table). As a negative training set, we used our previous list of 451 signal
peptide-containing nonapicoplast proteins (S2 Table). For each of the 656 proteins in the
training set, we calculated the frequencies of all 20 canonical amino acids in a 50-amino acid
region immediately following the predicted signal peptide cleavage site. In addition, given that
apicoplast proteins have a characteristic transcriptional profile in blood-stage parasites [37]
and that analysis of transcriptional profiles has previously enabled identification of apicoplast
proteins in the related apicomplexan T oxoplasma gondii [38], we obtained transcript levels at 8
time points during intraerythrocytic development from previous RNA-Seq data [39]. Alto-
gether, each protein was represented by a vector of dimension 28 (20 amino acid frequencies
plus 8 transcript levels). These 28-dimensional vectors were used as inputs to train a neural
network with 3 hidden layers (Fig 4A and S5 Table). Six-fold cross-validation was used for
training, wherein the training set was divided into 6 equal parts (folds) to train 6 separate mod-
els. Each time, 5 folds were used to train the model and 1 fold to measure the performance of
the trained model.
We named this model PlastNN. PlastNN recognized apicoplast proteins with a cross-valida-
tion accuracy of 96 ± 2% (mean ± standard deviation (SD) across 6 models), along with
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 7 / 29

sensitivity of 95 ± 5% and PPV of 95 ± 4% (Fig 4B). This performance was higher than logistic
regression on the same data set (average accuracy = 91%; S6 Table). Combining the transcrip-
tome features and the amino acid frequencies improves performance; the same neural network
architecture with amino acid frequencies alone as input resulted in a lower average accuracy of
91%, while using transcriptome data alone resulted in an average accuracy of 90% (S6 Table).
Comparison of the performance of PlastNN to existing prediction algorithms indicates that
PlastNN distinguishes apicoplast and nonapicoplast proteins with higher accuracy than any
previous prediction method (Fig 4C). To identify new apicoplast proteins, PlastNN was used
to predict the apicoplast status of 450 predicted signal peptide-containing proteins that were
not in our positive or negative training sets. Since PlastNN is composed of 6 models, we desig-
nated proteins as “apicoplast” if plastid localization was predicted by 4 of the 6 models.
PlastNN predicts 118 out of the 450 proteins to be targeted to the apicoplast (S7 Table). Com-
bining these results with those from apicoplast BioID (S1 Table) and with experimental locali-
zation of proteins from the literature (S2 Table) yielded a compiled proteome of 346 putative
nuclear-encoded apicoplast proteins (S8 Table).
The apicoplast proteome contains novel and essential proteins
To determine whether candidate apicoplast proteins from this study have the potential to
reveal unexplored parasite biology or are candidate antimalarial drug targets, we assessed the
Fig 4. Improved predictio n of apicoplast proteins using the PlastN N algorithm . (A) Schemati c of the PlastNN algorithm. For each signal peptide-
containing protein, a region of 50 amino acids immediately following the signal peptide cleavage site was selected, and the frequenc ies of the 20
canonical amino acids in this region were calculated, resulting in a vector of length 20. Scaled RNA levels of the gene encoding the protein at 8 time
points were added, resulting in a 28-dimensional vector repres enting each protein. This was used as input to train a neural network with 3 hidden layers,
resulting in a prediction of whether the protein is targeted to the apicop last or not. (B) Table showing the performance of the 6 models in PlastNN. Each
model was trained on five-sixths of the training set and cross-valid ated on the remaining one-six th. Values shown are accurac y, sensitivity , specificity ,
NPV, and PPV on the cross-validat ion set. The final values reported are the average and standard deviatio n over all 6 models. (C) Compar ison of
accuracy, sensitivity, specifici ty, NPV, and PPV for 3 previous algorit hms and PlastNN. NPV, negative predictive value; PlastNN, Apicoplast Neural
Network; PPV, positive predictive value.
https://doi. org/10.1371/j ournal.pbio.2 005895.g004
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 8 / 29

novelty and essentiality of the identified proteins. We found that substantial fractions of the
BioID and PlastNN proteomes (49% and 71%, respectively) and 50% of the compiled apico-
plast proteome represented proteins that could not be assigned to an established apicoplast
pathway and therefore might be involved in novel organellar processes (Fig 5A). Furthermore,
we identified orthologs of identified genes in the 150 genomes present in the Ortholog Groups
of Protein Sequences database (OrthoMCL-DB) [40]: 39% of the compiled apicoplast prote-
ome were unique to apicomplexan parasites, with 58% of these proteins found only in Plasmo-
dium spp. (Fig 5B). Of the 61% of proteins that were conserved outside of the Apicomplexa,
we note that many of these contain conserved domains or are components of well-established
pathways, such as DNA replication, translation, and metabolic pathways (S8 Table). This anal-
ysis indicates that many of the newly identified proteins are significantly divergent from pro-
teins in their metazoan hosts.
Consistent with the critical role of the apicoplast in parasite biology, a genome-scale func-
tional analysis of genes in the rodent malaria parasite P. berghei showed that numerous apico-
plast proteins are essential for blood-stage survival [41]. Using this data set, we found that 77%
of proteins in the compiled apicoplast proteome that had P. berghei homologs analyzed by the
Plasmodium Genetic Modification project (PlasmoGEM) were important for normal blood-
stage parasite growth (Fig 5C). Notably, of 49 proteins that were annotated explicitly with
Fig 5. Apicopl ast BioID identifies novel and essential proteins. (A) Percentag e of proteins identified that have 1) annotate d gene products but
unknown function, 2) gene product s annotated explicitly with “unknow n function,” or 3) annotated gene products and functio n in a known
cellular pathway. (B) Percentage of proteins identified that are Plasmodium - or Apicomplexa -specific based on OrthoMCL -DB. (C) Percentage
of proteins identified that are essential, cause slow growth when deleted, or are dispen sable based on PlasmoGEM essentialit y data of P. berghei
orthologs [41]. (D) Percentage of proteins identified that were classified as mutable or nonmut able based on genome-sc ale transposon
mutagenes is in P. falciparum [42]. In each panel, absolute numbers of proteins are indicated within bars. Tabulated data are available in S1 Data.
BioID, proximity-de pendent biotin identificatio n; OrthoMCL -DB, Ortholog Groups of Protein Sequenc es database; PlasmoGEM , Plasmodium
Genetic Modificat ion project.
https://doi. org/10.1371/j ournal.pbio.2 005895.g005
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 9 / 29

“unknown function” in their gene description and for which essentiality data are available, 38
are important for normal parasite growth, indicating that the high rate of essentiality for apico-
plast proteins is true of both previously known and newly discovered proteins. In concordance
with the PlasmoGEM data, recent genome-scale transposon mutagenesis in P. falciparum [42]
identified 75% of proteins in the compiled apicoplast proteome as nonmutable (Fig 5D), sug-
gesting essential functions in the blood stage. Overall, these data suggest that we have identified
dozens of novel proteins that are likely critical for apicoplast biology.
Localization of candidate apicoplast proteins identifies novel proteins of
biological interest
Our analyses of the apicoplast BioID and PlastNN data sets suggested that these approaches
enabled accurate, large-scale identification of apicoplast proteins (Figs 2D and 4C) and
included many proteins of potential biological interest due to their novelty or their essentiality
in the blood stage (Fig 5). As proof of concept of the utility of these data sets, several newly
identified apicoplast proteins were experimentally validated. Fortuitously, while this manu-
script was in preparation, 7 new apicoplast membrane proteins in P. berghei were validated by
Sayers and colleagues [43]. Of these, apicoplast BioID identified the P. falciparum homologs of
3 proteins (PF3D7_1145500/AB CB3, PF3D7_0302600/AB CB4, and PF3D7_1021300), and
PlastNN identified 1 (PF3D7_0908100). In addition to these, we also selected 4 candidates
from apicoplast BioID and 2 from PlastNN to validate.
From the BioID list (S1 Table), we chose a rhomboid protease homolog ROM7
(PF3D7_13 58300) and 3 conserved Plasmodium proteins of unknown function
(PF3D7_1472800, PF3 D7_0521400, and PF3D7_0721100) and generated cell lines
expressing C-terminal GFP fusions from an ectopic locus in Dd2
attB
parasites. With
the exception of ROM7, which was chosen because of the biological interest of rhomboid
proteases, we focused on proteins of unknown function to begin characterizing the large
number of unannotated proteins in the Plasmodium genome (see Materials and methods
section for additional candidate selection criteria).
To assess the apicoplast localization of each candidate, we first detected the apicoplast-
dependent cleavage of each protein as a marker of its import. Most nuclear-encoded apicoplast
proteins are proteolytically processed to remove N-terminal targeting sequences following suc-
cessful import into the apicoplast [44, 45]. This processing is abolished in parasites rendered
“apicoplast-minus” by treatment with an inhibitor (actinonin) to cause apicoplast loss [16, 46].
Comparison of protein molecular weight in apicoplast-intact and -minus parasites showed
that ROM7, PF3D7_1472800, and PF3D7_0521400 (but not PF3D7_0721100) were cleaved in
an apicoplast-dependent manner (Fig 6A).
Next, we demonstrated colocalization of these 3 proteins with the apicoplast marker ACP
by co-immunofluorescence analysis (co-IFA; Fig 6B). ROM7, PF3D7_1472800, and
PF3D7_0521400 clearly colocalized with ACP. PF3D7_0721100 localized to few large puncta
not previously described for any apicoplast protein, which partly colocalized with the apico-
plast marker ACP (Fig 6B and S4 Fig) but also appeared adjacent to ACP staining (Fig 6B and
S4 Fig, arrowheads).
Finally, we localized the candidate–GFP fusions by live fluorescence microscopy and
assessed the apicoplast dependence of their localization. ROM7-GFP, PF3D7_1472800-G FP,
and PF3D7_0521400-GFP localized to branched structures characteristic of the apicoplast (S5
Fig). Upon actinonin treatment to render parasites “apicoplast-minu s,” these proteins misloca-
lized to diffuse puncta (S5 Fig) previously observed for known apicoplast proteins [46]. Inter-
estingly, while in untreated live parasites PF3D7_0721100-GFP again localized to a few large
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 10 / 29

bright puncta, this protein also relocalized to the typical numerous diffuse puncta seen for gen-
uine apicoplast proteins in apicoplast-minus parasites (S5 Fig).
Taken together, these data validate the apicoplast localization of ROM7, PF3D7_1472800,
and PF3D7_0521400. Though transit peptide cleavage and the characteristic branched struc-
ture were not detected for PF3D7_0721100, partial colocalization with ACP and the mislocali-
zation of PF3D7_0721100-GFP to puncta characteristic of apicoplast-minus parasites indicates
that this protein may also be a true apicoplast protein. Further studies using either endoge-
nously tagged protein or antibody raised against endogenous protein will be necessary to bet-
ter characterize this localization.
From the PlastNN list (S7 Table), we selected 2 proteins of unknown function, PF3D7_1349900
and PF3D7_1330100. As above, each protein was appended with a C-terminal GFP tag and
expressed as a second copy in Dd2
attB
parasites. In agreement with apicoplast localization for each
of these proteins, actinonin-mediated apicoplast loss caused loss of transit peptide processing (Fig
7A) and redistribution from a branched structure to diffuse puncta (S6 Fig). Furthermore, both
proteins colocalized with the apicoplast marker ACP (Fig 7B).
Altogether, we confirmed the apicoplast localization of 5 novel apicoplast proteins, with a
sixth protein (PF3D7_0721100) having potential apicoplast localization. These results, com-
bined with validation of 4 apicoplast membrane proteins predicted in our data sets by Sayers
and colleagues, show that the apicoplast BioID and PlastNN data sets can successfully be used
to prioritize apicoplast proteins of biological interest.
Fig 6. Localizat ion of candidate apicopla st proteins identified by BioID. (A) Transit peptide processing assay for C-termina lly GFP-
tagged candidates . Ring-stag e parasites were either untreated or treated with 10 μM actinonin/200 μM IPP for 3 days and protein processing
was assessed by western blot. (B) Fixed-cell imagin g of GFP-tagged candidate s in parasites stained with an antibody raised against the
apicop last marker ACP. ROM7–GFP-e xpressing parasites were also stained with anti-GFP antibody due to low signal from intrinsic GFP
fluores cence in fixed cells. Arrowhe ads indicate regions where PF3D7_07 21100-GFP puncta appear adjacent to as opposed to colocalizi ng
with ACP. Scale bars, 5 μm. ACP, acyl carrier protein; BioID, proximity -dependent biotin identificat ion; GFP, green fluoresce nt protein;
IPP, isopent enyl pyrophosp hate; ROM, rhomboid protease homolog.
https:// doi.org/10.1371 /journal.pbio .2005895.g006
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 11 / 29

A novel apicoplast protein ABCF1 is essential and required for organelle
biogenesis
Given the potential of ATP-binding cassette (ABC) proteins as drug targets, we sought to
experimentally validate the essentiality of newly discovered apicoplast ABC proteins and assess
their roles in metabolism or organelle biogenesis. Apicoplast BioID identified 4 ABC proteins:
3 ABCB-family proteins (ABCB3, ABCB4, and ABCB7) and an ABCF-family protein
(ABCF1). We expected that these proteins might be important for apicoplast biology, as
ABCB-family proteins are integral membrane proteins that typically act as small molecule
transporters, and ABCF-family proteins, which do not contain transmembrane domains, are
typically involved in translation regulation [47, 48]. We pursued reverse genetic characteriza-
tion of ABCB7 (PF3D7_1209900) and ABCF1 (PF3D7_0813700) , as the essentiality of ABCB3
and ABCB4 has been previously studied [43, 49].
To assess localization and function of ABCB7 and ABCF1, we modified their endogenous
loci to contain a C-terminal triple hemagglutinin (HA) tag and tandem copies of a tetracycline
repressor (TetR)-binding RNA aptamer in the 3
0
UTR of either gene (S7 Fig) [50, 51]. Co-IFA
confirmed ABCF1-3xHA colocalization with the apicoplast marker ACP (Fig 8A). ABCB7-
3xHA localized to elongated structures that may be indicative of an intracellular organelle but
rarely colocalized with ACP, indicating that it has a primarily nonapicoplast localization and is
likely a false positive from the BioID data set (S8A Fig).
Taking advantage of the TetR-binding aptamers in the 3
0
UTR of ABCF1, we determined
the essentiality and knockdown phenotype of this protein. In the presence of anhydrotetracy-
cline (ATc), a repressor comprised of TetR fused to the P. falciparum development of zygote
inhibited (DOZI) protein cannot bind the aptamer and ABCF1 is expressed. Upon removal of
ATc, binding of the TetR–DOZI repressor binding blocks gene expression [50, 51]. Knock-
down of ABCF1 caused robust parasite growth inhibition (Fig 8B and 8C). Growth inhibition
of ABCF1-deficient parasites was reversed in the presence of isopentenyl pyrophosphate (IPP)
(Fig 8C), which bypasses the need for a functional apicoplast [46], indicating that ABCF1 has
an essential apicoplast function. Essential apicoplast functions can be placed into 2 broad cate-
gories: those involved in organelle biogenesis and those involved solely in IPP production. Dis-
ruption of proteins required for organelle biogenesis causes apicoplast loss, while disruption of
Fig 7. Localizat ion of candidate apicoplast proteins identified by PlastNN. (A) Transit peptide processing assay for C-terminal ly GFP-
tagged candidates . Ring-stag e parasites were either untreated or treated with 10 μM actinonin/20 0 μM IPP for 3 days and protein
processing was assessed by western blot. (B) Fixed-cell imagin g of GFP-tagged candidate s in parasites stained with an antibody raised
against the apicoplast marker ACP. Scale bars, 5 μm. ACP, acyl carrier protein; GFP, green fluorescent protein; IPP, isopentenyl
pyrophosphat e; PlastNN, Apicoplas t Neural Network.
https://doi.org/10 .1371/journal.p bio.2005895 .g007
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 12 / 29

proteins involved in IPP production does not [16, 46, 52]. We determined whether knock-
down of ABCF1 caused apicoplast loss by assessing 1) absence of the apicoplast genome, 2)
loss of transit peptide processing of nuclear-encoded apicoplast proteins, and 3) relocalization
of apicoplast proteins to puncta. Indeed, the apicoplast:nuclear genome ratio drastically
decreased in ABCF1 knockdown parasites beginning 1 cycle after knockdown (Fig 8D), and
western blot showed that the apicoplast protein caseinolytic protease subunit P (ClpP) was not
processed in ABCF1 knockdown parasites (Fig 8E). Furthermore, IFA of the apicoplast marker
ACP confirmed redistribution from an intact plastid to diffuse cytosolic puncta (Fig 8F). In
contrast to ABCF1, a similar knockdown of ABCB7 caused no observable growth defect after 4
growth cycles despite significant reduction in protein levels (S8B and S8C Fig). Together, these
results show that ABCF1 is a novel and essential apicoplast protein with a previously unknown
function in organelle biogenesis.
Fig 8. ABCF1 is an essential apicoplast protein required for organelle biogenesis. (A) Fixed-cell imagin g of ABCF1-3x HA knockdown parasites stained with
antibodies raised against the HA tag and the apicop last marker ACP. Scale bar, 5 μm. (B-F) ABCF1-3x HA knockd own parasites were grown in the presence of ATc
(+ATc), the absence of ATc (-ATc), or the absence of ATc with IPP supplementati on (-ATc/+IPP ) for 4 growth cycles. (B) Western blot of ABCF1-3x HA
expression . (C) Parasite growth. At each time point, data are normali zed to the untreated (+ATc) control. Error bars represent standard deviation of the mean of 2
biological replicat es.

P < 0.05,
   
P < 0.0001 compared to untreat ed control, ††††P < 0.0001 compared to -ATc condition, repeated measures two-way ANOVA
with Tukey’s multipl e comparison s test. (D) Relative apicoplast:n uclear genome ratio as determined by quantit ative PCR. At each time point, data are normalized
to the untreated (+ATc) control. Error bars represent standard deviatio n of the mean of 2 biologica l replicates, each performed in technical triplicat e.
  
P < 0.001,
   
P < 0.0001, repeated measures two-wa y ANOVA with Sidak’s multiple comparison s test. (E) Western blot of ClpP processing . (F) Fixed-cell imagin g showing
ACP localizati on after 2 cycles of knockdown. Scale bars, 5 μm. Tabulat ed data for (C) and (D) are available in S1 Data. ABC, ATP-bindi ng cassette ; ACP, acyl
carrier protein; ATc, anhydro tetracycline; ANOVA , analysis of variance ; ClpP, caseinolyt ic protease subunit P; HA, hemagglutin in; IPP, isopentenyl
pyrophosp hate.
https://doi. org/10.1371/j ournal.pbio.2 005895.g008
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 13 / 29

Discussion
Since the discovery of the apicoplast, identification of its proteome has been a pressing prior-
ity. We report the first large-scale proteomic analysis of the apicoplast in blood-stage malaria
parasites, which identified 187 candidate proteins with 52% sensitivity and 91% PPV. A num-
ber of groups have also profiled parasite-specific membrane compartments using proximity
biotinylation but observed contamination with proteins in or trafficking through the ER, pre-
venting accurate identification of these proteomes without substantial manual curation and
validation [23, 24, 26–29]. This background labeling is expected since proteins traffic through
the ER en route to several parasite-specific compartments, including the parasitophorous vac-
uole, host cytoplasm, food vacuole, and invasion organelles. The high specificity of our apico-
plast BioID proteome depended on 1) the use of a control cell line expressing ER-localized
GFP–BirA

to detect enrichment of apicoplast proteins from background ER labeling and 2)
strong positive and negative controls to set an accurate threshold. We suspect a similar strategy
to detect nonspecific ER background may also improve the specificity of proteomic data sets
for other parasite-specific, endomembrane-derived compartments.
Leveraging our successful proteomic analysis, we used these empirical data as an updated
training set to also improve computational predictions of apicoplast proteins. PlastNN identi-
fied an additional 118 proteins with 95% sensitivity and 95% PPV. Although 2 previous predic-
tion algorithms, PATS and ApicoAP, also applied machine learning to the problem of transit
peptide prediction, we reasoned that their low accuracy arose from the small training sets used
(ApicoAP) and the use of cytosolic as well as endomembrane proteins in the negative training
set (PATS). By using an expanded positive training set based on proteomic data and limiting
our training sets to only signal peptide-containing proteins, we developed an algorithm with
higher sensitivity than BioID and higher accuracy than previous apicoplast protein prediction
models. Inevitably, some false positives from the BioID data set would have been used for neu-
ral network training and cross-validation. While this may slightly influence the PPV of the
PlastNN list, we expect that the substantially larger fraction of true positives in the training set
mitigated the effects of any false positives. Importantly, as more apicoplast and nonapicoplast
proteins in P. falciparum parasites are experimentally validated, updated training sets can be
used to retrain PlastNN. Moreover, PlastNN suggests testable hypotheses regarding the contri-
bution of sequence-based and temporal regulation to protein trafficking in the ER.
Overall, we have compiled a high-confidence apicoplast proteome of 346 proteins that are
rich in novel and essential functions (Fig 5). This proteome likely represents a majority of solu-
ble apicoplast proteins, since 1) our bait for proximity biotinylation targeted to the lumen and
2) most soluble proteins use canonical targeting sequences that can be predicted. An important
next step will be to expand the coverage of apicoplast membrane proteins, which more often
traffic via distinctive routes [53, 54]. Performing proximity biotinylation with additional bait
proteins may identify such atypical apicoplast proteins. In the current study, our bait was an
inert fluorescent protein targeted to the apicoplast lumen to minimize potential toxicity of the
construct. The success of this apicoplast GFP bait gives us confidence to attempt more chal-
lenging baits, including proteins localized to suborganellar membrane compartments or com-
ponents of the protein import machinery. Performing apicoplast BioID in liver and mosquito
stages may also define apicoplast functions in these stages. This compiled proteome represents
a substantial improvement upon previous bioinformatics predictions of apicoplast proteins
and provides a strong foundation for further refinement. In analogy to progress on the mam-
malian mitochondrial proteome, which over the course of decades has been expanded and
refined by a combination of proteomic, computational, and candidate-based approaches [55,
56], we expect that future proteomic, computational, and candidate-based approaches to
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 14 / 29

identify apicoplast proteins will be critical for ultimately determining a comprehensive apico-
plast proteome.
Organellar proteomes are valuable hypothesis-generating tools. Already several candidates
of biological interest based on their biochemical function annotations were validated. We
demonstrated an unexpected role for the ATP-binding cassette protein PfABCF1 in apicoplast
biogenesis. ABCF proteins are understudied compared to other ABC-containing proteins but
tend to have roles in translation regulation [47]. An E. coli homolog, EttA, regulates translation
initiation in response to cellular ATP levels [57, 58], and mammalian and yeast ABCF1 homo-
logs also interact with ribosomes and regulate translation [59–62]. By analogy, PfABCF1 may
regulate the prokaryotic translation machinery in the apicoplast, although the mechanistic
basis for the severe defect in parasite replication upon loss of PfABCF1 is unclear.
We also validated PfROM7 as an apicoplast-localized rhomboid protease. Rhomboid prote-
ases are a diverse family of intramembrane serine proteases found in all domains of life. In the
Apicomplexa, rhomboids have been studied primarily for their roles in processing adhesins on
the parasite cell surface [63], although the functions of most apicomplexan rhomboids are still
unknown. Little is known about ROM7 other than that it appears to be absent from coccidians
and was refractory to deletion in P. berghei [64, 65]. However, a rhomboid protease was
recently identified as a component of symbiont-derived ER-associated degradation (ERAD)-
like machinery (SELMA) that transports proteins across a novel secondary plastid membrane
in diatoms [66], indicating that ROM7 may similarly play a role in apicoplast protein import
in Plasmodium parasites. Neither PfABCF1 nor PfROM7 had known roles in the apicoplast
prior to their identification in this study, underscoring the utility of unbiased approaches to
identify new organellar proteins. Moreover, the apicoplast is one of few models for complex
plastids that permits functional analysis of identified proteins to investigate the molecular
mechanisms underpinning serial endosymbiosis. A summary of all candidate proteins vali-
dated in this study is shown in S9 Table.
A recent study aimed at identifying apicoplast membrane transporters highlights the diffi-
culty in identifying novel apicoplast functions in the absence of a high-confidence proteome
[43]. Taking advantage of the tractable genetics in murine Plasmodium species, Sayers and col-
leagues screened 27 candidates in P. berghei for essentiality and apicoplast localization. Follow-
ing >50 transfections, 3 essential and 4 nonessential apicoplast membrane proteins were
identified. One newly identified essential apicoplast membrane protein was then validated to
be required for apicoplast biogenesis in P. falciparum. In contrast, even though our study was
not optimized to identify membrane proteins, the combination of BioID and PlastNN identi-
fied 2 known apicoplast transporters, 4 of the new apicoplast membrane protein homologs,
and 56 additional proteins predicted to contain at least 1 transmembrane domain. A focused
screen of higher quality candidates in P. falciparum is likely to be more rapid and yield the
most relevant biology. Our high-confidence apicoplast proteome will streamline these labor-
intensive screens, focusing on strong candidates for downstream biological function elucida-
tion. As methods for analyzing gene function in P. falciparum parasites continue to improve,
this resource will become increasingly valuable for characterizing unknown organellar
pathways.
Materials and methods
Ethics statement
Human erythrocytes were purchased from the Stanford Blood Center (Stanford, California) to
support in vitro P. falciparum cultures. Because erythrocytes were collected from anonymized
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 15 / 29

donors with no access to identifying information, IRB approval was not required. All consent
to participate in research was collected by the Stanford Blood Center.
Parasite growth
P. falciparum Dd2
attB
[31] (MRA-843) were obtained from MR4. NF54
Cas9+T7 Polymerase
para-
sites [67] were a gift from Jacquin Niles. Parasites were grown in human erythrocytes (2%
hematocrit) obtained from the Stanford Blood Center in Roswell Park Memorial Institute
(RPMI) 1640 media (Gibco) supplemented with 0.25% AlbuMAX II (Gibco), 2 g/L sodium
bicarbonate, 0.1 mM hypoxanthine (Sigma), 25 mM HEPES, pH 7.4 (Sigma), and 50 μg/L gen-
tamicin (Gold Biotechnology) at 37 ˚C, 5% O
2
, and 5% CO
2
.
Vector construction
Oligonucleotides were purchased from the Stanford Protein and Nucleic Acid facility or IDT.
gBlocks were ordered from IDT. Molecular cloning was performed using In-Fusion cloning
(Clontech) or Gibson Assembly (NEB). Primer and gBlock sequences are available in S10
Table.
To generate the plasmid pRL2-ACP
L
-GFP for targeting transgenes to the apicoplast, the
first 55 amino acids from ACP were PCR amplified with primers MB015 and MB016 and
were inserted in front of the GFP in the pRL2 backbone [68] via the AvrII/BsiWI sites. To gen-
erate pRL2-ACP
L
-GFP-BirA

for targeting a GFP–BirA

fusion to the apicoplast, GFP was
amplified from pLN-ENR-GFP using primers MB087 and MB088, and BirA

was amplified
from pcDNA3.1 mycBioID (Addgene 35700) [20] using primers MB089 and MB090. These
inserts were simultaneously cloned into BsiWI/AflII-digested pRL2-ACP
L
-GFP to generate
pRL2-ACP
L
-GFP-BirA

. To generate pRL2-SP-GFP-BirA

-SDEL for targeting GFP–BirA

to
the ER, SP-GFP-BirA

-SDEL was PCR amplified from pRL2-ACP
L
-GFP-BirA

using primers
MB093 and MB094 and was cloned into AvrII/AflII-digested pRL2-ACP
L
-GFP. For GFP-tag-
ging to confirm localization of proteins identified by apicoplast BioID or PlastNN, full-length
genes were amplified from parasite cDNA with primers as described in S10 Table and were
cloned into the AvrII/BsiWI sites of pRL2-ACP
L
-GFP.
For CRISPR-Cas9–base d editing of endogenous ABCB7 and ABCF1 loci, sgRNAs were
designed using the eukaryotic CRISPR guide RNA/DNA design tool (http://grna.ctegd.uga.
edu/). To generate a linear plasmid for CRISPR-Cas9–based editing, left homology regions
were amplified with primers MB256 and MB257 (ABCB7) or MB260 and MB261 (ABCF1),
and right homology regions were amplified with MB258 and MB259 (ABCB7) or MB262 and
MB263 (ABCF1). For each gene, a gBlock containing the recoded coding sequence C-terminal
of the CRISPR cut site and a triple HA tag was synthesized with appropriate overhangs for
Gibson Assembly. This fragment and the appropriate left homology region were simulta-
neously cloned into the FseI/ApaI sites of the linear plasmid pSN054-V5. Next, the appropriate
right homology region and a gBlock containing the sgRNA expression cassette were simulta-
neously cloned into the AscI/I-SceI sites of the resultant vectors to generate the plasmids
pSN054-ABCB7-TetR-DOZI and pSN054-ABCF1-T etR-DOZI.
Parasite transfection
Transfections were carried out using variations on the spontaneous uptake method [69, 70]. In
the first variation, 100 μg of each plasmid was ethanol precipitated and resuspended in 30 μL
sterile TE buffer and was added to 150 μL packed RBCs resuspended to a final volume of
400 μL in cytomix. The mixture was transferred to a 0.2 cm electroporation cuvette (Bio-Rad)
and was electroporated at 310 V, 950 μF, infinity resistance in a Gene Pulser Xcell
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 16 / 29

electroporation system (Bio-Rad) before allowing parasites to invade. Drug selection was initi-
ated 3 days after transfection. Alternatively, 50 μg of each plasmid was ethanol precipitated
and resuspended in 0.2 cm electroporation cuvettes in 100 μL TE buffer, 100 μL RPMI 1640
containing 10 mM HEPES-NaOH, pH 7.4, and 200 μL packed uninfected RBCs. RBCs were
pulsed with 8 square wave pulses of 365 V x 1 ms separated by 0.1 s. RBCs were allowed to
reseal for 1 hour in a 37 ˚C water bath before allowing parasites to invade. Drug selection was
initiated 4 days after transfection. All transfectants were selected with 2.5 μg/mL Blasticidin S
(Research Products International). Additionally, BioID–ER parasites were selected with
125 μg/mL G418 sulfate (Corning), and ABCB7 and ABCF1 TetR-DOZI parasites were grown
in the presence of 500 nM ATc. Transfections for generating BioID constructs (Fig 1) and
expression of GFP-tagged candidates (Figs 6 and 7) were performed in the Dd2
attB
back-
ground. Transfections for CRISPR editing were performed with the NF54
Cas9+T7 Polymerase
background. Clonal lines of ABCF1 and ABCB7 knockdown parasites were obtained by limit-
ing dilution.
Correct modification of transfectant genomes was confirmed by PCR. Briefly, 200 μL of 2%
hematocrit culture was pelleted and resuspended in water, and 2 μL of the resulting lysate was
used as template for PCR with Phusion polymerase (NEB). PCR targets and their correspond-
ing primer pairs are as follows: integrated attL site, p1 + p2; integrated attR site, MW001 +
MW003; unintegrated attB site, MW004 + MW003; ABCB7 unintegrated left homology region
(LHR), MB269 + MB270; ABCB7 integrated LHR, MB269 + MB255; ABCB7 unintegrated
right homology region (RHR), MB281 + MB278; ABCB7 integrated RHR, MB276 + MB278;
ABCF1 unintegrated LHR, MB271 + MB272; ABCF1 integrated LHR, MB271 + MB255;
ABCF1 unintegrated RHR, MB282 + MB283; and ABCF1 integrated RHR, MB276 + MB283.
Biotin labeling
To label parasites for analysis by streptavidin blot, fixed imaging, or mass spectrometry, cul-
tures of majority ring-stage parasites were treated with 50 μM biotin or with a DMSO vehicle-
only control. Cultures were harvested for analysis 16 hours later as majority trophozoites and
schizonts.
Actinonin treatment and IPP rescue
To generate apicoplast-minus parasites, ring-stage cultures were treated with 10 μM actinonin
(Sigma) and 200 μM IPP (Isoprenoids, LLC) and cultured for 3 days before analysis.
Western blotting
Parasites were separated from RBCs by lysis in 0.1% saponin and were washed in PBS. Parasite
pellets were resuspended in PBS containing 1X NuPAGE LDS sample buffer with 50 mM DTT
and were boiled at 95 ˚C for 10 min before separation on NuPAGE or Bolt Bis-Tris gels and
transfer to nitrocellulose. Membranes were blocked in 0.1% Hammarsten casein (Affymetrix)
in 0.2X PBS with 0.01% sodium azide. Antibody incubations were performed in a 1:1 mixture
of blocking buffer and Tris-Buffered Saline with Tween 20 (TBST; 10 mM Tris, pH 8.0, 150
mM NaCl, 0.25 mM EDTA, 0.05% Tween 20). Blots were incubated with primary antibody for
either 1 hour at room temperature or at 4 ˚C overnight at the following dilutions: 1:20,000
mouse-α-GFP JL-8 (Clontech 632381); 1:20,000 rabbit-α-Plasmodium aldolase (Abcam
ab207494); 1:1,000 rat-α-HA 3F10 (Sigma 11867423001); 1:4,000 rabbit-α-PfClpP [71]. Blots
were washed once in TBST and were incubated for 1 hour at room temperature in a 1:10,000
dilution of the appropriate secondary antibody: IRDye 800CW donkey-α-rabbit; IRDye 680LT
goat-α-mouse; IRDye 680LT goat-α-rat (LI-COR Biosciences). For detection of biotinylated
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 17 / 29

proteins, blots were incubated with 1:1,000 IRDye 680RD streptavidin for 1 hour at room tem-
perature. Blots were washed 3 times in TBST and once in PBS before imaging on a LI-COR
Odyssey imager.
Microscopy
For live imaging, parasites were settled onto glass-bottomed microwell dishes (MatTek P35G-
1.5-14-C) or Lab-Tek II chambered coverglass (ThermoFisher 155409) in PBS containing
0.4% glucose and 2 μg/mL Hoechst 33342 stain (ThermoFisher H3570).
For fixed imaging of biotinylated proteins in cells, biotin-labeled parasites were processed
as in Tonkin and colleagues [72], with modifications. Briefly, parasites were washed in PBS
and were fixed in 4% paraformaldehyde (Electron Microscopy Science 15710) and 0.015% glu-
taraldehyde (Electron Microscopy Sciences 16019) in PBS for 30 min. Cells were washed once
in PBS, resuspended in PBS, and allowed to settle onto poly-L-lysine-coated coverslips (Corn-
ing) for 60 min. Coverslips were then washed once with PBS, permeabilized in 0.1% Triton X-
100 in PBS for 10 min and washed twice more in PBS. Cells were treated with 0.1 mg/mL
sodium borohydride in PBS for 10 min, washed once in PBS, and blocked in 3% BSA in PBS.
To visualize biotin-labeled proteins, coverslips were incubated with 1:1,000 AlexaFluor
546-conjugated streptavidin (ThermoFisher S11225) for 1 hour followed by 3 washes in PBS.
No labeling of GFP was necessary, as these fixation conditions preserve intrinsic GFP fluores-
cence [72]. Coverslips were mounted onto slides with ProLong Gold antifade reagent with
DAPI (ThermoFisher) and were sealed with nail polish prior to imaging.
For immunofluorescence analysis, parasites were processed as above except that fixation
was performed with 4% paraformaldehyde and 0.0075% glutaraldehyde in PBS for 20 min,
and blocking was performed with 5% BSA in PBS. Following blocking, primary antibodies
were used in 5% BSA in PBS at the following concentrations: 1:500 rabbit-α-PfACP [73];
1:1,000 rabbit-α-PfBip1:1,000 (a gift from Sebastian Mikolajczak and Stefan Kappe); 1:500
mouse-α-GFP JL-8 (Clontech 632381); 1:100 rat-α-HA 3F10 (Sigma 11867423001). Coverslips
were washed 3 times in PBS, incubated with goat-α-rat 488 (ThermoFisher A-11006), goat-α-
mouse 488 (ThermoFisher A11029), or donkey-α-rabbit 568 (ThermoFisher A10042) second-
ary antibodies at 1:3,000, and washed 3 times in PBS prior to mounting as above.
Live and fixed cells were imaged with 100X, 1.4 NA or 100X, 1.35 NA objectives on an
Olympus IX70 microscope with a DeltaVision system (Applied Precision) controlled with
SoftWorx version 4.1.0 and equipped with a CoolSnap-HQ CCD camera (Photometrics).
Images were taken in a single z-plane, with the exception of those presented in Figs 1D, 8A
and S8A, which were captured as a series of z-stacks separated by 0.2-μm intervals, decon-
volved, and displayed as maximum intensity projections. Brightness and contrast were
adjusted in Fiji (ImageJ) for display purposes. Image capture and processing conditions were
identical for micrographs of the same cell line when multiple examples are displayed (S4 Fig)
or when comparing untreated to actinonin-treated cells (S5 and S6 Figs).
Biotin pulldowns, mass spectrometry, and data analysis
Biotin-labeled parasites were harvested by centrifugation and were released from the host RBC
by treatment with 0.1% saponin/PBS. Parasites were washed twice more with 0.1% saponin/
PBS, followed by PBS and were either used immediately for analysis or were stored at −80 ˚C.
Parasite pellets were resuspended in RIPA buffer [50 mM Tris-HCl, pH 7.4, 150 mM NaCl,
0.1% SDS, 0.5% sodium deoxycholate, 1% Triton X-100, 1 mM EDTA] containing a protease
inhibitor cocktail (Pierce) and were lysed on ice for 30 min with occasional pipetting. Insoluble
debris was removed by centrifugation at 16,000 xg for 15 min at 4 ˚C. Biotinylated proteins
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 18 / 29

were captured using High Capacity Streptavidin Agarose beads (Pierce) for 2 hours at room
temperature. Beads were then washed 3 times with RIPA buffer, 3 times with SDS wash buffer
[50 mM Tris-HCl, pH 7.4, 150 mM NaCl, 2% SDS], 6 times with urea wash buffer [50 mM
Tris-HCl, pH 7.4, 150 mM NaCl, 8 M urea], and 3 times with 100 mM ammonium bicarbon-
ate. Proteins were reduced with 5 mM DTT for 60 min at 37 ˚C, followed by treatment with 14
mM iodoacetamide (Pierce) at room temperature for 45 min. Beads were washed once with
100 mM ammonium bicarbonate and were digested with 10 μg/mL trypsin (Promega) at 37 ˚C
overnight. The following day, samples were digested with an additional 5 μg/mL trypsin for
3–4 hours. Digested peptides were separated from beads by addition of either 35% or 50% final
concentration acetonitrile, and peptides were dried on a SpeedVac prior to desalting with C18
stage tips.
Desalted peptides were resuspended in 0.1% formic acid and analyzed by online capillary
nanoLC-MS/MS. Samples were separated on an in-house–made 20-cm reversed phase column
(100-μm inner diameter, packed with ReproSil-Pur C18-AQ 3.0 μm resin [Dr. Maisch
GmbH]) equipped with a laser-pulled nanoelectrospray emitter tip. Peptides were eluted at a
flow rate of 400 nL/min using a 2-step linear gradient including 2%–25% buffer B in 70 min
and 25%–40% B in 20 min (buffer A, 0.2% formic acid and 5% DMSO in water; buffer B, 0.2%
formic acid and 5% DMSO in acetonitrile) in an Eksigent ekspert nanoLC-425 system (AB
Sciex). Peptides were then analyzed using an LTQ Orbitrap Elite mass spectrometer (Thermo
Scientific). Data acquisition was executed in data-dependent mode, with full MS scans
acquired in the Orbitrap mass analyzer with a resolution of 60,000 and m/z scan range of 340–
1,600. The top 20 most abundant ions with intensity threshold above 500 counts and charge
states 2 and above were selected for fragmentation using collision-induced dissociation (CID)
with isolation window of 2 m/z, normalized collision energy of 35%, activation Q of 0.25, and
activation time of 5 ms. The CID fragments were analyzed in the ion trap with rapid scan rate.
In additional runs, the top 10 most abundant ions with intensity threshold above 500 counts
and charge states 2 and above were selected for fragmentation using higher-energy collisional
dissociation (HCD) with isolation window of 2 m/z, normalized collision energy of 35%, and
activation time of 25 ms. The HCD fragments were analyzed in the Orbitrap with a resolution
of 15,000. Dynamic exclusion was enabled with repeat count of 1 and exclusion duration of 30
s. The AGC target was set to 1,000,000; 50,000; and 5,000 for full FTMS scans, FTMSn scans,
and ITMSn scans, respectively. The maximum injection time was set to 250 ms, 250 ms, and
100 ms for full FTMS scans, FTMSn scans and ITMSn scans, respectively.
The resulting spectra were searched against a “target-decoy” sequence database [74] con-
sisting of the PlasmoDB protein database (release 32, released April 19, 2017), the Uniprot
human database (released February 2, 2015), and the corresponding reversed sequences using
the SEQUEST algorithm (version 28, revision 12). The parent mass tolerance was set to
50 ppm and the fragment mass tolerance to 0.6 Da for CID scans, 0.02 Da for HCD scans.
Enzyme specificity was set to trypsin. Oxidation of methionines was set as variable modifica-
tion, and carbamidomethy lation of cysteines was set as static modification. Peptide identifica-
tions were filtered to a 1% peptide false discovery rate using a linear discriminator analysis
[75]. Precursor peak areas were calculated for protein quantification.
Apicoplast protein prediction algorithms and positive/negative control
apicoplast proteins
To generate updated lists of PATS-predicted apicoplast proteins, nuclear-encoded P. falcipa-
rum 3D7 proteins (excluding pseudogenes) from PlasmoDB version 28 (released March 30,
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 19 / 29

2016) were used to check for existence of a putative bipartite apicoplast targeting presequence
using the artificial neural network predictor PATS [17].
Updated PlasmoAP-predicted apicoplast proteins were identified using the PlasmoDB ver-
sion 32 proteome (released April 19, 2017) by first checking for the presequence of a predicted
signal peptide using the neural network version of SignalP version 3.0 [76] and were consid-
ered positive if they had a D-score above the default cutoff. The SignalP C-score was used to
predict the signal peptide cleavage position, and the remaining portion of the protein was
inspected for presence of a putative apicoplast transit peptide using the rules described for
PlasmoAP [18], implemented in a Perl script.
P. falciparum proteins predicted to localize to the apicoplast by ApicoAP were accessed
from the original paper [19]. Genes predicted to encode pseudogenes were excluded.
A positive control list of 96 high-confidence apicoplast proteins (S2 Table) was generated
based on either (1) published localization of that protein in Plasmodium parasites or T. gondii
or (2) presence of that protein in either the isoprenoid biosynthesis or fatty acid biosynthesis/
utilization pathways. To generate a negative control list of potential false positives, nuclear-
encoded proteins (excluding pseudogenes) predicted to contain a signal peptide were identi-
fied as above, and 451 of these proteins were designated as negative controls based on GO
terms, annotations, and the published literature.
Feature extraction for neural network
To generate the positive training set for PlastNN, we took the combined list of previously
known apicoplast proteins (S2 Table) and apicoplast proteins identified by BioID (S1 Table)
and removed proteins that (1) were likely false positives based on our negative control list (S2
Table) or published localization data, (2) were likely targeted to the apicoplast without the
canonical bipartite N-terminal leader sequence, or (3) did not contain a predicted signal pep-
tide based on the SignalP 3.0 D-score. This yielded a final positive training set of 205 proteins
(S4 Table). The negative training set was the previously generated list of known nonapicoplast
proteins (S2 Table). The test set for PlastNN consisted of 450 proteins predicted to have a sig-
nal peptide by the SignalP 3.0 D-score that were not in the positive or negative training sets.
For each protein in our training and test sets, we took the 50 amino acids immediately after
the end of the predicted signal peptide (according to the SignalP 3.0 C-score) and calculated
the frequency of each of the 20 amino acids in this sequence. The length of 50 amino acids was
chosen empirically by trying lengths from 20–100; highest accuracy was obtained using 50.
Scaled FPKM values at 8 time points during intraerythrocytic development were obtained
from published RNA-Seq [39]. By combining the amino acid frequencies with the 8 transcrip-
tome values, we represented each protein in our training and test sets by a feature vector of
length 28.
Neural network training and cross-validation
To train the model, the 205 positive and 451 negative training examples were combined and
randomly shuffled. The training set was divided into 6 equal folds, each containing 109 or 110
examples. We trained models using 6-fold cross-validation; that is, we trained 6 separate mod-
els with the same architecture, each using 5 of the 6 folds for training and then using the 1
remaining fold as a cross-validation set to evaluate performance. Accuracy, sensitivity, speci-
ficity, NPV, and PPV are calculated on this cross-validation set. The final reported values of
accuracy, sensitivity, specificity, NPV, and PPV are the average and standard deviation over all
6 models. When predicting on the test set, the final predictions are generated by a majority
vote of all 6 models.
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 20 / 29

Neural networks were trained using the RMSProp optimization algorithm with a learning
rate of 0.0001. Tensorflow version 1.4.1 was used to build and train the neural network. Logis-
tic regression on the same data set was carried out using the caret package (version 6.0–77) in
R version 3.3.3.
Analyses of apicoplast proteome data sets
The BioID apicoplast proteome and the predicted proteomes from PATS, PlasmoAP, Api-
coAP, and PlastNN were analyzed according to the following formulae:
Accu racy ¼ ðTP þ TNÞ=ðTP þ FP þ TN þ FNÞ
Sens iti vity ¼ TP=ðTP þ FNÞ
Spe cifi city ¼ TN=ðTN þ FPÞ
Negat ive Pre dicti ve V al ue ðNPVÞ ¼ TN=ðTN þ FNÞ
Posi tiv e Pre dic tiv e V al ue ðPPVÞ ¼ TP=ðTP þ FPÞ
Abbreviations are as follows: TP, true positive; TN, true negative; FP, false positive; FN,
false negative.
Because none of the 451 negative control proteins from the original list (S2 Table) were
identified in our 187-protein BioID proteome, we manually inspected the BioID list, identified
5 likely false positives, and added these to the negative control list for the purposes of analyses
presented in Fig 2 and S2 Fig.
Protein novelty analysis
Proteins in the apicoplast proteome were manually categorized for having a potentially novel
function based on PlasmoDB version 33 (released June 30, 2017) gene product annotations.
Gene products with annotations that could clearly assign a given protein to an established cel-
lular pathway were labeled as “Known Pathway;” gene products with a descriptive annotation
that did not clearly suggest a cellular pathway were labeled as “Annotated Gene Product,
Unknown Function;” and gene products that explicitly contained the words “unknown func-
tion” were labeled as “Unknown Function”.
OrthoMCL-DB orthology analysis
To analyze the conservation of candidate apicoplast proteins identified by apicoplast BioID,
OrthoMCL-DB ortholog group IDs were obtained from PlasmoDB. Based on OrthoMCL-DB
version 5 (released July 23, 2015), each ortholog group was then categorized as being present
only in Plasmodium spp., only in Apicomplexa, or present in at least 1 organism outside of the
Apicomplexa.
Gene essentiality analysis
Genome-scale essentiality data for P. berghei or P. falciparum genes were accessed from the
original manuscripts [41, 42].
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 21 / 29

Selection of candidates for experimental localization
To facilitate molecular cloning, proteins identified by BioID or PlastNN were candidates for
GFP tagging only if their corresponding gene sizes were less than 2 kb. With the exception of
ROM7, which was selected based on the biological interest of rhomboid proteases, we focused
on localizing conserved Plasmodium genes of unknown function due to interest in functional
characterization of the Plasmodium genome. PF3D7_1472800, PF3D7_0521400 and
PF3D7_0721100 (all from the BioID list) were chosen due to their diverse apicoplast:ER
enrichment rankings in the BioID list (S1 Table) (PF3D7_1472800 ranked number 52/187 and
was identified exclusively in BioID-Ap samples; PF3D7_0521400 ranked number 131/187 and
was found in both samples but was enriched nearly 400-fold in BioID-Ap samples; and
PF3D7_0721100 ranked 184/187 and was enriched in BioID-Ap samples only slightly above
our 5-fold cutoff). From the PlastNN list, PF3D7_1349900 and PF3D7_1330100 were selected
solely based on being proteins of unknown function with small gene sizes. Because of the small
sample sizes of proteins selected for GFP-tagging and the nonrandom nature of selecting can-
didates, we note that the results of our experimental validation should not be extrapolated to
be representative of the PPVs of the BioID and PlastNN data sets as a whole.
Parasite growth time courses
Sorbitol-synchronized ABCB7 and ABCF1 TetR-DOZI parasites were washed multiple times
to remove residual ATc and were returned to culture medium containing 500 nM ATc,
200 μM IPP (Isoprenoids, LLC), or no supplements. Samples for growth assays, DNA isolation,
or western blotting were harvested every other day when the majority of parasites were tropho-
zoites and schizonts. For growth assays, parasites were fixed in 1% paraformaldehyde in PBS
and were stored at 4 ˚C until completion of the time course. Samples were then stained with
50 nM YOYO-1 and parasitemia was analyzed on a BD Accuri C6 flow cytometer. Samples for
DNA isolation and western blotting were treated with 0.1% saponin in PBS to release parasites
from the erythrocyte, washed in PBS, and stored at −80 ˚C until analysis.
Quantitative PCR
Total parasite DNA was isolated from time course samples using the DNeasy Blood & Tissue
Kit (Qiagen). Quantitative PCR was performed using Power SYBR Green PCR Master Mix
(Thermo Fisher), with primers CHT1 F and CHT1 R targeting the nuclear gene chitinase or
TufA F and TufA R targeting the apicoplast gene elongation factor Tu (0.15 μM final concen-
tration each primer) [46]. Quantitative PCR was performed on an Applied Biosystems
7900HT Real-Time PCR System with the following thermocycling conditions: initial denatur-
ation 95 ˚C/10 min, 35 cycles of 95 ˚C/1 min, 56 ˚C/1 min, 65 ˚C/1 min, final extension 65 ˚C/
10 min. Relative quantification of each target was performed using the ΔΔC
t
method.
Statistics
95% confidence intervals were determined using the GraphPad QuickCalc for confidence
interval of a proportion via the modified Wald method (https://www.graphpad.com /
quickcalcs/confInterval1/). Two-way ANOVAs were performed in GraphPad Prism version
7.04.
Supporting information
S1 Fig. Integration and expression of BioID-Ap and BioID-ER constructs in Dd2
attB
para-
sites. (A) PCR products showing integrated attL and attR sites or unintegrated attB site. (B)
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 22 / 29

Live-cell imaging of Hoechst-stained BioID-Ap and BioID-ER parasites. Scale bars, 5 μm.
BioID, proximity-dependent biotin identification; ER, endoplasmic reticulum.
(TIF)
S2 Fig. Comparison of negative predictive values and specificities of apicoplast BioID and
bioinformatic prediction algorithms. (A) NPV and (B) specificity of apicoplast BioID, PATS,
PlasmoAP, and ApicoAP. Error bars represent 95% confidence intervals. Tabulated data are
available in S1 Data. ApicoAP, Apicomplexan Apicoplast Proteins algorithm; BioID, proxim-
ity-dependent biotin identification; NPV, negative predictive value; PATS, Predict Apicoplast-
Targeted Sequences algorithm; PlasmoAP, Plasmodium falciparum Apicoplast-targeted Pro-
teins algorithm.
(TIF)
S3 Fig. Bioinformatically predicted apicoplast proteins are not clearly distinguishable
based on apicoplast:ER abundance ratio. Proteins predicted to localize to the apicoplast by
(A) PATS, (B) PlasmoAP, or (C) ApicoAP are highlighted in each graph. Data points are iden-
tical to those in Fig 2A. ER, endoplasmic reticulum; ApicoAP, Apicomplexan Apicoplast Pro-
teins algorithm; PATS, Predict Apicoplast-Targeted Sequences algorithm; PlasmoAP,
Plasmodium falciparum Apicoplast-targeted Proteins algorithm.
(TIF)
S4 Fig. Additional fixed-cell images of PF3D7_0721100-GFP localization.
PF3D7_0721100-GFP parasites were stained with an antibody against the apicoplast marker
ACP. Arrowheads indicate regions where PF3D7_0721100-GF P puncta appear adjacent to as
opposed to colocalizing with ACP. Scale bars, 5 μm. ACP, acyl carrier protein; GFP, green fluo-
rescent protein.
(TIF)
S5 Fig. Live-cell imaging of candidate apicoplast proteins identified by BioID. Parasites
expressing C-terminally GFP-tagged candidate proteins from apicoplast BioID were either
untreated (apicoplast-intact) or treated with 10 μM actinonin/200 μM IPP (apicoplast-dis-
rupted) for 3 days prior to imaging. Scale bars, 5 μm. BioID, proximity-dependent biotin iden-
tification; GFP, green fluorescent protein; IPP, isopentenyl pyrophosphate.
(TIF)
S6 Fig. Live-cell imaging of candidate apicoplast proteins identified by PlastNN. Parasites
expressing C-terminally GFP-tagged candidate proteins from PlastNN were either untreated
(apicoplast-intact) or treated with 10 μM actinonin/200 μM IPP (apicoplast-disrupted) for 3
days prior to imaging. Scale bars, 5 μm. GFP, green fluorescent protein; IPP, isopentenyl pyro-
phosphate; PlastNN, Apicoplast Neural Network.
(TIF)
S7 Fig. Generation of ABCB7 and ABCF1 TetR-DOZI conditional knockdown cell lines.
(A) Schematic of CRISPR-Cas9–based endogenous editing to generate conditional knock-
down cell lines. (B) PCR products showing integrated or unintegrated LHR and RHR sites in
parental NF54
Cas9+T7 Polymerase
or clonal genome-edited parasites. CRISPR, clustered regularly
interspaced short palindromic repeats; DOZI, development of zygote inhibited; GOI, gene of
interest; LHR, left homology region; RHR, right homology region; TetR, tetracycline repres-
sor.
(TIF)
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 23 / 29

S8 Fig. ABCB7 is a probable nonapicoplast protein for which knockdown does not cause
growth inhibition. (A) Fixed-cell imaging of ABCB7-3xHA knockdown parasites stained with
antibodies raised against the HA tag and the apicoplast marker ACP. Scale bar, 5 μm. (B–C)
ABCB7-3xHA knockdown parasites were grown in the presence of ATc (+ATc) or the absence
of ATc (−ATc) for 4 growth cycles. (B) Western blot of ABCB7-3xHA expression. (C) Parasite
growth. At each time point, data are normalized to the untreated (+ATc) control. Error bars
represent standard deviation of the mean of 2 biological replicates. Tabulated data for (C) are
available in S1 Data. ABC, ATP-binding cassette; ACP; acyl carrier protein; ATc, anhydrote-
tracycline; HA, hemagglutinin.
(TIF)
S1 Table. Abundances of 728 P . falciparum proteins identified by mass spectrometry in 2
biological replicates and with 2 unique peptides in at least 1 mass spectrometry run.
(XLSX)
S2 Table. Positive and negative control apicoplast proteins used in this study.
(XLSX)
S3 Table. Proteins predicted to localize to the apicoplast by PATS, PlasmoAP, and Api-
coAP.
(XLSX)
S4 Table. Positive training set used to develop PlastNN.
(XLSX)
S5 Table. Layer dimensions for PlastNN neural network.
(DOCX)
S6 Table. Performance of different models in cross-validation.
(DOCX)
S7 Table. Results of PlastNN prediction algorithm.
(XLSX)
S8 Table. Compiled list of 346 candidate apicoplast proteins based on localization in the
published literature, BioID, and PlastNN.
(XLSX)
S9 Table. Summary of BioID and PlastNN candidate localization data from this study and
Sayers and colleagues.
(DOCX)
S10 Table. Primer and gBlock sequences used in this study.
(XLSX)
S1 Data. Spreadsheet containing tabulated data for Figs 2A, 2B, 2C, 2D, 3A, 3B, 3C, 5A,
5B, 5C, 5D, 8C, 8D, S2A, S2B, and S8C.
(XLSX)
Acknowledgmen ts
We thank Jacquin Niles for providing the NF54
Cas9+T7 Polymerase
cell line and pSN054-V5 plas-
mid, Sean Prigge for α-PfACP antibody, Sebastian Mikolajczak and Stefan Kappe for α-PfBiP
antibody, and Walid Houry for α-PfClpP antibody. We also thank Julian Lutze for assistance
with molecular cloning of candidate apicoplast genes.
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 24 / 29

Author Contributions
Conceptualization: Michael J. Boucher, Ellen Yeh.
Funding acquisition: Stuart A. Ralph, James Zou, Joshua E. Elias, Ellen Yeh.
Investigation: Michael J. Boucher, Sreejoyee Ghosh.
Resources: Lichao Zhang, Stuart A. Ralph, Joshua E. Elias.
Software: Avantika Lal, Se Won Jang, An Ju, Shuying Zhang, Xinzi Wang, Stuart A. Ralph,
James Zou.
Supervision: James Zou, Joshua E. Elias, Ellen Yeh.
Writing – original draft: Michael J. Boucher, Ellen Yeh.
Writing – review & editing: Michael J. Boucher, Sreejoyee Ghosh, Lichao Zhang, Avantika
Lal, Se Won Jang, An Ju, Shuying Zhang, Xinzi Wang, Stuart A. Ralph, James Zou, Joshua
E. Elias, Ellen Yeh.
References
1. Aurrecoech ea C, Barreto A, Basenko EY, Brestelli J, Brunk BP, Cade S, et al. EuPathDB: the eukary-
otic pathoge n genomics database resource. Nucleic Acids Res. 2017; 45(D1):D58 1–91. https:// doi.org/
10.1093/ nar/gkw110 5 PMID: 27903906; PMCID: PMC5210 576.
2. McFadden GI, Reith ME, Munholland J, Lang-Unnas ch N. Plastid in human parasites. Nature. 1996;
381(6582) :482. https:// doi.org/10.10 38/38148 2a0 PMID: 8632819.
3. Kohler S, Delwiche CF, Denny PW, Tilney LG, Webster P, Wilson RJ, et al. A plastid of probable green
algal origin in Apicomple xan parasites. Science. 1997; 275(5305) :1485–9. PMID: 9045615.
4. van Dooren GG, Striepen B. The algal past and parasite present of the apicoplas t. Annu Rev Microbiol .
2013; 67:271– 89. https://doi.or g/10.114 6/annurev-m icro-092412 -155741 PMID: 23808340.
5. Spork S, Hiss JA, Mandel K, Sommer M, Kooij TW, Chu T, et al. An unusual ERAD-like complex is tar-
geted to the apicoplast of Plasmodiu m falciparum . Eukaryot Cell. 2009; 8(8):1134– 45. https://doi.or g/
10.1128/ EC.00083-09 PMID: 19502583; PMCID: PMC272556 1.
6. Kalanon M, Tonkin CJ, McFad den GI. Character ization of two putative protein translocati on compo-
nents in the apicoplas t of Plasmodi um falciparum . Eukaryot Cell. 2009; 8(8):1146– 54. https://doi.or g/
10.1128/ EC.00061-09 PMID: 19502580; PMCID: PMC272555 6.
7. Agrawal S, van Dooren GG, Beatty WL, Striepen B. Genetic evidence that an endosymbion t-deriv ed
endoplas mic reticulu m-associated protein degradat ion (ERAD) system functions in import of apicoplast
proteins. J Biol Chem. 2009; 284(48):33 683–91 . https://doi.or g/10.1074 /jbc.M109.04 4024 PMID:
19808683; PMCID: PMC2785 210.
8. Agrawal S, Chung DW, Ponts N, van Dooren GG, Prudhom me J, Brooks CF, et al. An apicopla st local-
ized ubiquit ylation system is required for the import of nuclear-encod ed plastid proteins. PLoS Pathog.
2013; 9(6):e1003 426. https://doi.or g/10.1371/ journal.ppa t.1003426 PMID: 23785288; PMCID:
PMC368173 6.
9. Ralph SA, van Dooren GG, Waller RF, Crawfo rd MJ, Fraunh olz MJ, Foth BJ, et al. Tropical infectious
diseases: metabolic maps and functions of the Plasmodi um falciparum apicoplas t. Nat Rev Microbiol.
2004; 2(3):203–1 6. https://doi.or g/10.1038/n rmicro843 PMID: 150831 56.
10. Sheiner L, Vaidya AB, McFadde n GI. The metabolic roles of the endosym biotic organelles of Toxo-
plasma and Plasmodi um spp. Curr Opin Microbiol. 2013; 16(4):452– 8. https://doi.or g/10.101 6/j.mib.
2013.07. 003 PMID: 23927894; PMCID: PMC376739 9.
11. Jomaa H, Wiesner J, Sanderbra nd S, Altincicek B, Weidemeyer C, Hintz M, et al. Inhibito rs of the non-
mevalonate pathway of isoprenoid biosynthesis as antimalarial drugs. Science. 1999; 285(5433) :1573–
6. PMID: 104775 22.
12. Dahl EL, Shock JL, Shenai BR, Gut J, DeRisi JL, Rosenthal PJ. Tetracycline s specifica lly target the api-
coplast of the malaria parasite Plasmodi um falcipar um. Antimicro b Agents Chem other. 2006; 50
(9):3124–3 1. https://do i.org/10.1128 /AAC.003 94-06 PMID: 16940111 ; PMCID: PMC1 563505.
13. Dahl EL, Rosenthal PJ. Multiple antibiotics exert delayed effects against the Plasmodiu m falciparum
apicoplas t. Antimicro b Agents Chemo ther. 2007; 51(10):348 5–90. https:// doi.org/10.11 28/AAC.0 0527-
07 PMID: 176986 30; PMCID: PMC204329 5.
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 25 / 29

14. Goodman CD, Su V, McFadden GI. The effects of anti-bacteria ls on the malaria parasite Plasmodi um
falciparum . Mol Biochem Parasito l. 2007; 152(2):181 –91. https://doi. org/10.1016/j .molbiopa ra.2007.01.
005 PMID: 172891 68.
15. Stanway RR, Witt T, Zobiak B, Aepfelbac her M, Heussle r VT. GFP-target ing allows visualiza tion of the
apicoplas t throughout the life cycle of live malaria parasite s. Biol Cell. 2009; 101(7):415 –30. https://doi.
org/10.1042/ BC20080202 PMID: 19143588.
16. Amberg-J ohnson K, Hari SB, Ganesa n SM, Lorenzi HA, Sauer RT, Niles JC, et al. Small molecule inhi-
bition of apicomple xan FtsH1 disrupts plastid biogenes is in human pathogens. eLife. 2017; 6:e2986 5.
https://doi.or g/10.755 4/eLife.29865 PMID: 28826494; PMCID: PMC557691 8.
17. Zuegge J, Ralph S, Schmuker M, McFadde n GI, Schneider G. Decipheri ng apicoplast targeting signals
—feature extraction from nuclear-encod ed precurso rs of Plasmodi um falcipar um apicopla st proteins .
Gene. 2001; 280(1–2):1 9–26. PMID: 11738814.
18. Foth BJ, Ralph SA, Tonkin CJ, Struck NS, Fraunh olz M, Roos DS, et al. Dissecting apicopla st targeting
in the malaria parasite Plasmodi um falciparum . Science. 2003; 299(5607) :705–8. https://doi.or g/10.
1126/scien ce.10785 99 PMID: 12560551 .
19. Cilingir G, Broschat SL, Lau AO. ApicoAP: the first computation al model for identifyin g apicopla st-tar-
geted proteins in multiple species of Apicompl exa. PLoS ONE. 2012; 7(5):e3659 8. https://doi.or g/10.
1371/journa l.pone.0 036598 PMID: 2257419 2; PMCID: PMC334492 2.
20. Roux KJ, Kim DI, Raida M, Burke B. A promiscuou s biotin ligase fusion protein identifi es proximal and
interactin g proteins in mammalian cells. J Cell Biol. 2012; 196(6):801 –10. https:// doi.org/10.10 83/jcb.
201112098 PMID: 22412018; PMCID: PMC330870 1.
21. Rhee HW, Zou P, Udeshi ND, Martell JD, Mootha VK, Carr SA, et al. Proteom ic mapping of mitochon-
dria in living cells via spatially restricted enzyma tic tagging. Science. 2013; 339(6125) :1328–31. https://
doi.org/10.11 26/science.12 30593 PMID: 23371551; PMCID: PMC391682 2.
22. Morriswood B, Havlicek K, Demmel L, Yavuz S, Sealey-C ardona M, Vidilaseris K, et al. Novel bilobe
components in Trypanoso ma brucei identifie d using proximity-d ependent biotinyla tion. Eukaryot Cell.
2013; 12(2):356– 67. https://doi.or g/10.1128/ EC.00326-12 PMID: 23264645; PMCID: PMC357129 6.
23. Chen AL, Kim EW, Toh JY, Vashisht AA, Rashoff AQ, Van C, et al. Novel components of the Toxo-
plasma inner membrane complex revealed by BioID. mBio. 2015; 6(1):e0235 7–14. https://doi.or g/10.
1128/mB io.02357-14 PMID: 2569159 5; PMCID: PMC433757 4.
24. Nadipur am SM, Kim EW, Vashisht AA, Lin AH, Bell HN, Coppens I, et al. In vivo biotinyla tion of the
Toxoplasm a parasitophor ous vacuole reveals novel dense granule proteins importan t for parasite
growth and pathogenes is. mBio. 2016; 7(4):e0080 8–16. https://doi. org/10.1128/m Bio.00808- 16 PMID:
27486190; PMCID: PMC4981 711.
25. Dang HQ, Zhou Q, Rowlett VW, Hu H, Lee KJ, Margolin W, et al. Proximity interacti ons among basal
body compone nts in Trypanoso ma brucei identify novel regulators of basal body biogenes is and inheri-
tance. mBio. 2017; 8(1):e0212 0–16. https://doi.or g/10.112 8/mBio.021 20-16 PMID: 28049148; PMCID:
PMC521050 0.
26. Chen AL, Moon AS, Bell HN, Huang AS, Vashisht AA, Toh JY, et al. Novel insights into the composition
and function of the Toxoplasm a IMC sutures. Cell Microbiol . 2017; 19(4):e126 78. https://doi.or g/10.
1111/cmi.12 678 PMID: 27696623; PMCID: PMC590969 6.
27. Kehrer J, Frischknec ht F, Mair GR. Proteom ic analysis of the Plasmodi um berghe i gametoc yte egres-
some and vesicular bioID of osmiophil ic body proteins identifies merozoite TRAP-li ke protein (MTRAP)
as an essential factor for parasite transmiss ion. Mol Cell Proteomic s. 2016; 15(9):2852 –62. https://doi.
org/10.1074/ mcp.M116.058 263 PMID: 27371728; PMCID: PMC501330 3.
28. Khosh-Na ucke M, Becker J, Mesen-R amirez P, Kiani P, Birnbaum J, Frohlke U, et al. Identificati on of
novel parasito phorous vacuole proteins in P. falcipar um parasite s using BioID. Int J Med Microbiol .
2018; 308(1):13– 24. https://doi.or g/10.1016/ j.ijmm.2017 .07.007 PMID: 28784333.
29. Schnider CB, Bausch-F luck D, Bruhlmann F, Heussler VT, Burda PC. BioID reveals novel proteins of
the Plasmodi um parasito phorous vacuole membrane . mSpher e. 2018; 3(1):e0052 2–17. https:// doi.org/
10.1128/ mSphere.0052 2-17 PMID: 294044 13; PMCID: PMC578424 4.
30. Waller RF, Reed MB, Cowman AF, McFadden GI. Protein trafficking to the plastid of Plasmodium falcip-
arum is via the secretory pathway. EMBO J. 2000; 19(8):1794 –802. https://doi.or g/10.109 3/emboj/19. 8.
1794 PMID: 107752 64; PMCID: PMC302007 .
31. Nkrumah LJ, Muhle RA, Moura PA, Ghosh P, Hatfull GF, Jacobs WR Jr., et al. Efficient site-specific
integration in Plasmodi um falcipar um chromosom es mediated by mycoba cteriophage Bxb1 integrase.
Nat Methods. 2006; 3(8):615–2 1. https://doi.or g/10.1038/ nmeth904 PMID: 16862136; PMCID:
PMC294341 3.
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 26 / 29

32. Yu M, Kumar TR, Nkrumah LJ, Coppi A, Retzlaf f S, Li CD, et al. The fatty acid biosynthesis enzyme
FabI plays a key role in the developme nt of liver-sta ge malarial parasites. Cell Host Microbe. 2008; 4
(6):567–78 . https://doi. org/10.1016/j .chom.2008. 11.001 PMID: 190642 57; PMCID: PMC264611 7.
33. Vaughan AM’ O’Neill MT, Tarun AS, Camargo N, Phuong TM, Aly AS, et al. Type II fatty acid synthesis
is essential only for malaria parasite late liver stage developme nt. Cell Microbiol. 2009; 11(3):506– 20.
https://doi.or g/10.111 1/j.1462-582 2.2008.0 1270.x PMID: 19068099; PMCID: PMC268866 9.
34. Pei Y, Tarun AS, Vaughan AM, Herman RW, Soliman JM, Erickson- Wayman A, et al. Plasmodi um
pyruvate dehydrogenas e activity is only essential for the parasite’s progres sion from liver infection to
blood infection. Mol Microbiol . 2010; 75(4):957– 71. https://doi.or g/10.1111/ j.1365-2958 .2009.07034 .x
PMID: 204872 90.
35. Nagaraj VA, Sunda ram B, Varadara jan NM, Subramani PA, Kalappa DM, Ghosh SK, et al. Malaria par-
asite-synthe sized heme is essential in the mosquito and liver stages and complem ents host heme in the
blood stages of infection. PLoS Pathog. 2013; 9(8):e1003 522. https://doi.or g/10.137 1/journal.pp at.
1003522 PMID: 23935500; PMCID: PMC373125 3.
36. Ke H, Sigala PA, Miura K, Morrisey JM, Mather MW, Crowley JR, et al. The heme biosynthesis pathway
is essential for Plasmodi um falcipar um develop ment in mosquito stage but not in blood stages. J Biol
Chem. 2014; 289(50):34 827–37. https://doi.or g/10.107 4/jbc.M114.6 15831 PMID: 25352601; PMCID:
PMC426388 2.
37. Bozdech Z, Llinas M, Pulliam BL, Wong ED, Zhu J, DeRisi JL. The transcriptom e of the intraeryt hrocytic
develop mental cycle of Plasmodi um falciparum . PLoS Biol. 2003; 1(1):E5. https://doi.or g/10.1371 /
journal.pbio .0000005 PMID: 12929205; PMCID: PMC176545 .
38. Sheiner L, Demerly JL, Poulsen N, Beatty WL, Lucas O, Behnke MS, et al. A systematic screen to dis-
cover and analyze apicoplast protein s identifies a conserv ed and essential protein import factor. PLoS
Pathog. 2011; 7(12):e100 2392. https://doi.or g/10.137 1/journal.pp at.10023 92 PMID: 22144892;
PMCID: PMC322879 9.
39. Bartfai R, Hoeijmakers WA, Salcedo-Amay a AM, Smits AH, Janssen-Mege ns E, Kaan A, et al. H2A.Z
demarcate s intergenic regions of the Plasmodi um falciparum epigen ome that are dynamic ally marked
by H3K9ac and H3K4m e3. PLoS Pathog. 2010; 6(12):e100 1223. https://doi.or g/10.1371 /journal.ppa t.
1001223 PMID: 21187892; PMCID: PMC300297 8.
40. Chen F, Mackey AJ, Stoeckert CJ Jr., Roos DS. OrthoMCL -DB: queryin g a comprehe nsive multi-spe-
cies collection of ortholog groups. Nucleic Acids Res. 2006; 34(Datab ase issue):D363– 8. https:// doi.
org/10.1093/ nar/gkj123 PMID: 163818 87; PMCID: PMC134748 5.
41. Bushell E, Gomes AR, Sanderson T, Anar B, Girling G, Herd C, et al. Functiona l profiling of a Plasmo-
dium genome reveals an abundance of essential genes. Cell. 2017; 170(2):260 –72.e8. https://doi.or g/
10.1016/ j.cell.2017.06. 030 PMID: 28708996; PMCID: PMC5509 546.
42. Zhang M, Wang C, Otto TD, Oberstaller J, Liao X, Adapa SR, et al. Uncovering the essential genes of
the human malaria parasite Plasmodi um falciparum by saturatio n mutagenesi s. Science. 2018; 360
(6388):eaa p7847. https:// doi.org/10.11 26/scienc e.aap7847 PMID: 297249 25.
43. Sayers CP, Mollard V, Buchan an HD, McFadd en GI, Goodman CD. A genetic screen in rodent malaria
parasites identifies five new apicopla st putative membrane transport ers, one of which is essential in
human malaria parasites. Cell Microbiol . 2018; 20(1):e127 89. https://doi.or g/10.1111/ cmi.12789 PMID:
28902970.
44. Waller RF, Keeling PJ, Donald RG, Striepen B, Handman E, Lang-Un nasch N, et al. Nuclear-e ncoded
proteins target to the plastid in Toxoplasm a gondii and Plasmodi um falcipar um. Proc Natl Acad Sci U S
A. 1998; 95(21):123 52–7. PMID: 9770490; PMCID: PMC22835.
45. van Dooren GG, Su V, D’Ombrain MC, McFadden GI. Processin g of an apicoplas t leader sequence in
Plasmodi um falcipar um and the identifi cation of a putative leader cleavage enzyme. J Biol Chem . 2002;
277(26):23 612–9. https:// doi.org/10.10 74/jbc.M201 748200 PMID: 11976331.
46. Yeh E, DeRisi JL. Chemical rescue of malaria parasite s lacking an apicoplas t defines organelle function
in blood-stage Plasmodi um falciparum . PLoS Biol. 2011; 9(8):e1001 138. https://doi. org/10.1371/
journal.pbio .1001138 PMID: 21912516; PMCID: PMC316616 7.
47. Kerr ID. Seque nce analysis of twin ATP binding cassette protein s involved in translational control, anti-
biotic resistanc e, and ribonucleas e L inhibition. Biochem Biophys Res Commun . 2004; 315(1):166 –73.
https://doi.or g/10.101 6/j.bbrc.20 04.01.044 PMID: 150134 41.
48. Dean M, Annilo T. Evolution of the ATP-bindi ng cassette (ABC) transporter superfami ly in vertebr ates.
Annu Rev Genomic s Hum Genetic s. 2005; 6:123–4 2. https://doi.or g/10.114 6/annurev.gen om.6.
080604.162 122 PMID: 16124856.
49. Rijpma SR, van der Velden M, Annoura T, Matz JM, Kenthirapa lan S, Kooij TW, et al. Vital and dispens-
able roles of Plasmodi um multidrug resistance transpor ters during blood- and mosquito- stage develop -
ment. Mol Microbiol . 2016; 101(1):78– 91. https://doi.or g/10.1111/m mi.13373 PMID: 26991313.
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 27 / 29

50. Goldfless SJ, Wagner JC, Niles JC. Versati le control of Plasmodi um falcipar um gene expression with
an inducible protein-R NA interacti on. Nat Commun . 2014; 5:5329. https:// doi.org/10.10 38/
ncomms6 329 PMID: 2537048 3; PMCID: PMC422386 9.
51. Ganesan SM, Falla A, Goldfless SJ, Nasamu AS, Niles JC. Synthetic RNA-prote in modules integr ated
with native translati on mechanism s to control gene expression in malaria parasites. Nature Commun .
2016; 7:10727 . https://doi.or g/10.103 8/ncomms 10727 PMID: 26925876; PMCID: PMC4773 503.
52. Wu W, Herrera Z, Ebert D, Baska K, Cho SH, DeRisi JL, et al. A chemical rescue screen identifies a
Plasmodi um falcipar um apicopla st inhibitor targeting MEP isopren oid precursor biosynthesis . Antimi-
crob Agents Chemother. 2015; 59(1):356– 64. https://doi.or g/10.1128 /AAC.03342 -14 PMID: 25367906;
PMCID: PMC429137 2.
53. Mullin KA, Lim L, Ralph SA, Spurck TP, Handm an E, McFadden GI. Membrane transporters in the relict
plastid of malaria parasites. Proc Natl Acad Sci U S A. 2006; 103(25):95 72–7. https://d oi.org/10.107 3/
pnas.060 2293103 PMID: 167602 53; PMCID: PMC148044 8.
54. Parsons M, Karnatak i A, Feagin JE, DeRoche r A. Protein trafficking to the apicopla st: deciphe ring the
apicomple xan solution to secondar y endosym biosis. Eukaryot Cell. 2007; 6(7):1081– 8. https://doi. org/
10.1128/ EC.00102-07 PMID: 17513565; PMCID: PMC195110 2.
55. Calvo SE, Mootha VK. The mitochondr ial proteome and human disease. Annu Rev Genom ics Hum
Genetics. 2010; 11:25–4 4. https://doi.or g/10.1146 /annurev-gen om-082 509-141720 PMID: 20690818;
PMCID: PMC439789 9.
56. Calvo SE, Clauser KR, Mootha VK. MitoCarta2. 0: an updated inventor y of mamma lian mitochondrial
proteins. Nucleic Acids Res. 2016; 44(D1):D12 51–7. https://d oi.org/10.109 3/nar/gkv10 03 PMID:
26450961; PMCID: PMC4702 768.
57. Boel G, Smith PC, Ning W, Englander MT, Chen B, Hashem Y, et al. The ABC-F protein EttA gates ribo-
some entry into the translation elongation cycle. Nat Struct Mol Biol. 2014; 21(2):143– 51. https://doi.
org/10.1038/ nsmb.2740 PMID: 24389466; PMCID: PMC41 01993.
58. Chen B, Boel G, Hashem Y, Ning W, Fei J, Wang C, et al. EttA regulates translation by binding the ribo-
somal E site and restrictin g ribosome -tRNA dynamics. Nat Struct Mol Biol. 2014; 21(2):152– 9. https://
doi.org/10.10 38/nsmb.274 1 PMID: 243894 65; PMCID: PMC414314 4.
59. Vazquez de Aldana CR, Marton MJ, Hinnebusch AG. GCN20, a novel ATP binding cassette protein,
and GCN1 reside in a complex that mediates activation of the eIF-2 alpha kinase GCN2 in amino acid-
starved cells. EMBO J. 1995; 14(13):318 4–99. PMID: 7621831; PMCID: PMC3943 80.
60. Marton MJ, Vazque z de Aldana CR, Qiu H, Chakrabur tty K, Hinnebusch AG. Evidence that GCN1 and
GCN20, translati onal regulators of GCN4, function on elongating ribosome s in activation of eIF2alpha
kinase GCN2. Mol Cell Biol. 1997; 17(8):4474 –89. PMID: 9234705; PMCID: PMC232301 .
61. Tyzack JK, Wang X, Belsham GJ, Proud CG. ABC50 interacts with eukaryotic initiation factor 2 and
associates with the ribosome in an ATP-depen dent manner. J Biol Chem . 2000; 275(44):34 131–9.
https://doi.or g/10.107 4/jbc.M0028 68200 PMID: 10931828.
62. Paytubi S, Wang X, Lam YW, Izquierdo L, Hunter MJ, Jan E, et al. ABC50 promotes translati on initiati on
in mammalian cells. J Biol Chem. 2009; 284(36):24 061–73. https:// doi.org/10.10 74/jbc.M109 .031625
PMID: 195709 78; PMCID: PMC278200 0.
63. Sibley LD. The roles of intramemb rane proteases in protozoa n parasites. Biochim Biophys Acta. 2013;
1828(12):2 908–15. https:// doi.org/10.10 16/j.bba mem.2013.04 .017 PMID: 24099008; PMCID:
PMC379320 8.
64. Dowse TJ, Soldati D. Rhomboid- like proteins in Apicompl exa: phyloge ny and nomenclatu re. Trends
Parasitol. 2005; 21(6):254– 8. https://doi.or g/10.101 6/j.pt.2005. 04.009 PMID: 15922242 .
65. Lin JW, Meireles P, Prudenc io M, Engelm ann S, Annoura T, Sajid M, et al. Loss-of-fu nction analyses
defines vital and redundant functions of the Plasmodi um rhombo id protea se family. Mol Microbiol .
2013; 88(2):318– 38. https://doi.or g/10.1111/ mmi.12187 PMID: 23490234.
66. Lau JB, Stork S, Moog D, Schulz J, Maier UG. Protein-pr otein interactions indicate compos ition of a 480
kDa SELMA complex in the second outermost membrane of diatom complex plastids. Mol Microbiol .
2016; 100(1):76– 89. https://doi.or g/10.1111/ mmi.13302 PMID: 26712034.
67. Sidik SM, Huet D, Ganesa n SM, Huynh MH, Wang T, Nasamu AS, et al. A genome-wi de CRISPR
screen in Toxoplasma identifies essential apicomple xan genes. Cell. 2016; 166(6):142 3–35.e12.
https://doi.or g/10.101 6/j.cell.20 16.08.019 PMID: 275944 26; PMCID: PMC501792 5.
68. Balabask aran Nina P, Morrisey JM, Ganesan SM, Ke H, Pershing AM, Mather MW, et al. ATP synthas e
complex of Plasmodi um falciparum : dimeric assemb ly in mitochondr ial membrane s and resistance to
genetic disruption. J Biol Chem. 2011; 286(48):41 312–22. https://d oi.org/10.107 4/jbc.M111.2 90973
PMID: 219848 28; PMCID: PMC330884 3.
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 28 / 29

69. Deitsch K, Driski ll C, Wellems T. Transforma tion of malaria parasite s by the spontaneous uptake and
expression of DNA from human erythro cytes. Nucleic Acids Res. 2001; 29(3):850– 3. PMID: 11160909;
PMCID: PMC30384.
70. Wagner JC, Platt RJ, Goldfless SJ, Zhang F, Niles JC. Efficient CRISPR- Cas9-mediate d genome edit-
ing in Plasmodi um falcipar um. Nat Methods. 2014; 11(9):915 –8. https://doi.or g/10.1038 /nmeth.306 3
PMID: 251086 87.
71. El Bakkouri M, Pow A, Mulichak A, Cheung KL, Artz JD, Amani M, et al. The Clp chaperones and prote-
ases of the human malaria parasite Plasmodi um falciparum . J Mol Biol. 2010; 404(3):456 –77. https://
doi.org/10.10 16/j.jmb.20 10.09.051 PMID: 208877 33.
72. Tonkin CJ, van Dooren GG, Spurck TP, Struck NS, Good RT, Handm an E, et al. Localizatio n of orga-
nellar proteins in Plasmodi um falciparum using a novel set of transfection vectors and a new immunoflu-
orescence fixation method. Mol Biochem Parasitol. 2004; 137(1):13– 21. https://doi.or g/10.101 6/j.
molbiop ara.2004.05.0 09 PMID: 152799 47.
73. Gallagher JR, Prigge ST. Plasmodi um falciparum acyl carrier protein crysta l structures in disulfide-
linked and reduced states and their prevalenc e during blood stage growth. Proteins. 2010; 78(3):575–
88. https://doi. org/10.1002/p rot.2258 2 PMID: 19768685; PMCID: PMC280578 2.
74. Elias JE, Gygi SP. Target-decoy search strategy for increased confidence in large-scale protein identifi -
cations by mass spectrometr y. Nat Methods. 2007; 4(3):207–1 4. https://doi.or g/10.103 8/nmeth10 19
PMID: 173278 47.
75. Huttlin EL, Jedrychow ski MP, Elias JE, Goswam i T, Rad R, Beauso leil SA, et al. A tissue-specific atlas
of mouse protein phospho rylation and expression . Cell. 2010; 143(7):117 4–89. https://doi.or g/10.1016/
j.cell.201 0.12.001 PMID: 211830 79; PMCID: PMC303596 9.
76. Bendtsen JD, Nielsen H, von Heijne G, Brunak S. Improved predicti on of signal peptide s: SignalP 3.0. J
Mol Biol. 2004; 340(4):783 –95. https://doi.or g/10.101 6/j.jmb.200 4.05.028 PMID: 15223320.
Apicopla st proteome in Plasmodium falciparum
PLOS Biology | https://doi.or g/10.137 1/journal.pb io.2005895 Septemb er 13, 2018 29 / 29