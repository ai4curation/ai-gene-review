# UNC13C (Q8NB66, Munc13-3) — research notes

Reviewer working notes for the GO annotation review. Every quotation below carries a
`[source: ...]` marker; unquoted sentences are the reviewer's own summary.

## 1. What the entry is

UniProt Q8NB66 `UN13C_HUMAN`, 2214 residues, 250,911 Da, sequence version 3 (read off the
entry's own `SQ` line: [source: file:human/UNC13C/UNC13C-uniprot.txt "SEQUENCE   2214 AA;  250911 MW;"]).
One protein product; the entry has no `VAR_SEQ` features, so UniProt lists no alternative
isoforms (`grep -c VAR_SEQ` over the entry returns 0).

Domain architecture, read off the entry's own feature table: a phorbol-ester/DAG-type zinc
finger (the C1 domain) at 1097–1147 [source: file:human/UNC13C/UNC13C-uniprot.txt "ZN_FING         1097..1147"],
C2 1 (the C2B domain) at 1203–1327, MHD1 at 1637–1780, MHD2 at 1886–2028 and C2 2 (the C2C
domain) at 2044–2169. CDD matches are C1_Munc13-2-like, C2B_Munc13 and C2C_Munc13: there is
no C2A match, consistent with Munc13-3 lacking the N-terminal C2A domain of Munc13-1. The
N-terminal half carries seven MobiDB-lite disordered regions and two predicted coiled coils.
Family: [source: file:human/UNC13C/UNC13C-uniprot.txt "SIMILARITY: Belongs to the unc-13 family."]

PANTHER places the protein in family PTHR10480 (name read from
`interpro/panther/panther.obo`: PROTEIN UNC-13 HOMOLOG) and subfamily PTHR10480:SF2 (name from
the same file: PROTEIN UNC-13 HOMOLOG C). `interpro/panther/PTHR10480/` holds only
`PTHR10480-entries.csv` and `PTHR10480-metadata.yaml`; there is **no** `PTHR10480-review.yaml`
and **no** `PTHR10480-paint.tsv` in this checkout, so no family review can conflict with this
gene review and no PAINT extract could be quoted. The entries file is a 10-protein
representative subset (the metadata records 9051 family proteins), and it lists the nine
vertebrate family members used as comparators below plus *C. elegans* unc-13.

Expression. UniProt: [source: file:human/UNC13C/UNC13C-uniprot.txt "TISSUE SPECIFICITY: Exclusively expressed in brain."]
The entry's HPA cross-reference records [source: file:human/UNC13C/UNC13C-uniprot.txt "HPA; ENSG00000137766; Tissue enhanced (brain, retina)."]

Curated localisation and function, both transferred by similarity (`ECO:0000250`) from the rat
orthologue:
[source: file:human/UNC13C/UNC13C-uniprot.txt "SUBCELLULAR LOCATION: Cytoplasm. Membrane; Peripheral membrane protein. Presynaptic cell membrane; Peripheral membrane protein."]
[source: file:human/UNC13C/UNC13C-uniprot.txt "Note=Localized to presynaptic structures."]
[source: file:human/UNC13C/UNC13C-uniprot.txt "FUNCTION: May play a role in vesicle maturation during exocytosis as a target of the diacylglycerol second messenger pathway."]
[source: file:human/UNC13C/UNC13C-uniprot.txt "SUBUNIT: Interacts with STX1A and/or STX1B1, VAMP2 and SNAP25."]

One curated caveat matters for two of the rows reviewed:
[source: file:human/UNC13C/UNC13C-uniprot.txt "The C2 domains are not involved in calcium-dependent phospholipid binding."]
On the human entry this carries `ECO:0000250`; on the rat entry Q62770 the same comment carries
no evidence tag at all (read from the entry's UniProt XML through EBI dbfetch, 2027-01-01), so
its provenance is not traceable. It is narrowly about *calcium-dependent* phospholipid binding
and does not deny either Ca(2+) binding or Ca(2+)-independent lipid binding.

## 2. The GOA file, counted

Counts are from the gene's own `UNC13C-goa.tsv` (`tail -n +2 | cut -f<n> | sort | uniq -c`):

- 24 annotation rows over 22 distinct GO terms. Two terms carry two rows each: GO:0007268
  chemical synaptic transmission (one IEA from InterPro2GO, one ISS) and GO:0042734
  presynaptic membrane (one IBA `is_active_in`, one IEA `located_in`). No two rows are
  byte-identical (`sort | uniq -c | awk '$1>1'` over the data rows returns nothing), so there
  is no duplicate-assertion defect to file.
- Evidence codes: 10 IBA, 12 IEA, 1 ISS, 1 TAS. **There is no experimental row of any kind.**
- References: GO_REF:0000033 (PANTHER/PAINT) 10, GO_REF:0000002 (InterPro2GO) 4,
  GO_REF:0000107 (Ensembl Compara) 4, GO_REF:0000044 (UniProt SubCell keyword) 3,
  GO_REF:0000120 (ARBA) 1, GO_REF:0000024 (ISS) 1, PMID:15217342 1.
- Assigned by: GO_Central 10, Ensembl 4, InterPro 4, UniProt 4, ParkinsonsUK-UCL 2.
- Aspects: 12 cellular_component, 7 biological_process, 5 molecular_function.

`gocams/index.tsv` (12552 lines) contains no row for Q8NB66 or UNC13C, so there is no cached
GO-CAM model to argue with.

## 3. WITH/FROM identifiers, resolved

Resolved by fetching each candidate UniProt entry's own XML from EBI dbfetch
(`db=uniprotkb&format=uniprotxml`) and reading its cross-reference back, as the batch-14
correction requires; `rest.uniprot.org` and `data.pantherdb.org` are blocked here.

| WITH/FROM id | resolves to | relationship to UNC13C |
|---|---|---|
| RGD:619722 | Q62768, rat Unc13a (Munc13-1) | paralogue |
| RGD:619723 | Q62769, rat Unc13b (Munc13-2) | paralogue |
| RGD:628592 | Q62770, rat Unc13c (Munc13-3) | **orthologue** |
| MGI:MGI:3051532 | Q4KUS2, mouse Unc13a (Munc13-1) | paralogue |
| MGI:MGI:1342278 | Q9Z1N9, mouse Unc13b (Munc13-2) | paralogue |
| FB:FBgn0025726 | NCBI Gene 43841, *Drosophila melanogaster* unc-13 (CG2999) | sole fly family member |
| UniProtKB:Q8K0T7 | mouse Unc13c (Munc13-3) | **orthologue** |
| PANTHER:PTN000049880 | PAINT node | UNRESOLVED; `data.pantherdb.org` blocked |
| PANTHER:PTN000826129 | PAINT node | UNRESOLVED; `data.pantherdb.org` blocked |

FBgn0025726 was resolved through NCBI eutils (`esearch` on db=gene, then `esummary` on GeneID
43841), which returns *Drosophila melanogaster* unc-13. Note that the mouse orthologue
MGI:MGI:2149021 (Q8K0T7) appears in **no** IBA WITH/FROM column on this entry; the mouse ids
that do appear are both paralogues.

No `UNC13C-phylo.yaml` exists and `just phylo` cannot be run, because `data.pantherdb.org` is
blocked in this environment. Every verdict below that overrules an IBA therefore carries no
tree citation and will raise the expected `missing_tree_evidence` warning; the reasons say so.

## 4. The primary literature

All functional evidence is rodent. There is no experiment on the human protein.

### 4.1 Mouse Munc13-3 knockout: release probability at cerebellar synapses (PMID:11150314, full text cached)

Munc13-3 is cerebellum-restricted and presynaptic:
[source: PMID:11150314 "Munc13-3 protein is almost exclusively present in the molecular layer in which the parallel fiber axons of granule cells terminate on dendrites of Purkinje neurons"]
Loss of Munc13-3 raises paired-pulse facilitation at parallel fibre–Purkinje cell synapses:
[source: PMID:11150314 "At interstimulus intervals of up to 200 msec, a significant enhancement of the mean paired-pulse facilitation ratio was detected in cerebellar slices lacking Munc13-3"]
Synapse ultrastructure, including docked-vesicle number, is unchanged:
[source: PMID:11150314 "the number of synapses per squared micrometer of section, the number of vesicles per synapse, the size of active zones, and the number of docked vesicles per micrometer active zone were not affected by the Munc13-3 mutation"]
Inhibitory transmission onto Purkinje cells is not strongly affected:
[source: PMID:11150314 "Our data suggest that synaptic vesicle priming at GABAergic synapses terminating on Purkinje cells is not strongly affected by Munc13-3 loss"]

(Important caveat for the priming row: this paper does not measure priming. Its own wording is
an inference — [source: PMID:11150314 "it is likely that Munc13-3-loss leads to a reduction in release probability at parallel fiber"]
— from the paired-pulse data plus what was known of Munc13-1. The priming claim is established
by PMID:22966208 and PMID:25355221 below, not here.)

The same paper also states the family's lipid-sensing architecture:
[source: PMID:11150314 "Munc13 proteins contain a phorbol ester-binding C 1 domain and two C 2 domains"]
(the odd spacing is how the cached text renders the subscripts).

### 4.2 Superpriming at granule cell to basket cell synapses (PMID:25355221, abstract only)

`full_text_available: false` for this entry, so every quote here is from the abstract.
[source: PMID:25355221 "A quantal analysis revealed that neither the charge of single quanta nor the binominal parameter N were affected by loss of Munc13-3 but that pr was almost halved in Munc13-3(-/-)."]
[source: PMID:25355221 "Neither presynaptic Ca(2+) influx was affected by deletion of Munc13-3 nor replenishment of the readily releasable vesicle pool."]
[source: PMID:25355221 "However, a high concentration of EGTA led to a reduction in EPSCs that was significantly stronger in Munc13-3(-/-)."]
The authors conclude that Munc13-3 adds a step of molecular and/or positional superpriming
[source: PMID:25355221 "that substantially increases the efficacy of Ca(2+)-triggered release"]
(the word superpriming sits inside double quotes in the abstract, which a markdown quote marker
may not contain, so it is named here rather than quoted).

This is the sharpest mechanistic statement available: what Munc13-3 contributes is not the
docking step and not readily-releasable-pool refilling, but tighter positional coupling of
already-docked vesicles to Ca(2+) channels.

### 4.3 Ca(2+)/calmodulin control of Munc13-3 priming (PMID:22966208, full text cached)

[source: PMID:22966208 "Munc13s are presynaptic proteins that mediate synaptic vesicle priming and thereby control the size of the readily releasable pool of vesicles."]
[source: PMID:22966208 "We identified a single functional Ca(2+)/calmodulin binding site in these isoforms and provide structural evidence that all Munc13s employ a common mode of interaction with calmodulin despite the lack of sequence homology between their Ca(2+)/calmodulin binding sites."]
[source: PMID:22966208 "Electrophysiological analysis showed that, during high-frequency activity, Ca(2+)/calmodulin binding positively regulates the priming activity of bMunc13-2 and Munc13-3"]

The functional site was mapped by mutating the hydrophobic anchor residue: in the paper's
Results, GST–Munc13-3 fragments carrying F962R lose calmodulin binding
[source: PMID:22966208 "Munc13-3 F962R and GST–Munc13-3 F787R/F962R"] while the F787R mutation
does not abolish it. The rescue electrophysiology was done in mouse Munc13-1/2 double-knockout
autaptic hippocampal neurons; the cached text does not state the species of the GST fragments,
and ParkinsonsUK-UCL placed the resulting IDA on the **rat** entry Q62770 (QuickGO,
2027-01-01).

Residue mapping done here, not in the paper: rat Q62770 (sequence version 3) residue 962 is
Phe, in the window `PKRIRPSFKEAALRAYKKQMAELEEK`; human Q8NB66 (sequence version 3) carries that
identical 26-residue window beginning ten residues later, with Phe at 972. The offset is
exactly +10 across the window, so the anchor residue of the single functional
Ca(2+)/calmodulin site is retained in human UNC13C as Phe972. Both sequences were read from
their own records (human from the cached `-uniprot.txt`, rat from dbfetch XML); the
correspondence is a reviewer alignment of an identical window, not a claim the paper makes.

### 4.4 Calyx of Held, presynapse, and the negative-regulation row (PMID:23658173, abstract only)

`full_text_available: false`; quotes are from the abstract.
[source: PMID:23658173 "We addressed this issue at the calyx of Held synapse, a giant glutamatergic synapse that we found to express all these Munc13 isoforms."]
[source: PMID:23658173 "we conclude that Munc13-2 and Munc13-3 isoforms limit the ability of Munc13-1 to regulate calcium-dependent replenishment of readily releasable pool and slow pool to fast pool conversion in central synapses."]
Adverse detail that the same abstract supplies, and which the calyx row has to live with:
[source: PMID:23658173 "Quantitative immunohistochemistry using Munc13-fluorescent protein knock-in mice revealed that Munc13-1 is the most highly expressed Munc13 isoform at the calyx and the only one highly colocalized with Bassoon at the active zone."]
So Munc13-3 is present at the calyx but, unlike Munc13-1, is not concentrated at the active
zone there. This is the paper behind the mouse IDA rows for GO:0044305 calyx of Held and
GO:0098793 presynapse and behind the mouse IGI for GO:0031914 negative regulation of synaptic
plasticity (QuickGO on Q8K0T7, 2027-01-01).

Note the tension with §4.3: PMID:22966208 reports Ca(2+)/CaM binding *positively* regulating
Munc13-3 priming and producing short-term enhancement, while PMID:23658173 reports Munc13-2/3
*limiting* Munc13-1-dependent pool replenishment. These are different synapses and different
mechanisms and both can hold; neither refutes the other.

### 4.5 Hippocampal expression and acoustic startle (PMID:25617111, full text cached)

[source: PMID:25617111 "Munc13-3-EGFP immunoreactivity in the hippocampus was restricted to the middle and outer laminae of the dentate gyrus molecular layer"]
[source: PMID:25617111 "indicating that Munc13-3 is subcellularly targeted to presynaptic terminals in a subset of glutamatergic neurons"]
[source: PMID:25617111 "mice showed a significant reduction in their startle response over a broad range of stimulus intensities, especially at higher stimulus intensities, as compared to their wild-type littermates"]
Family framing from its introduction:
[source: PMID:25617111 "Their function is to prime secretory vesicles for Ca2+-triggered exocytosis in neurons and neuroendocrine cells."]
[source: PMID:25617111 "Munc13 proteins contain a conserved C-terminal domain that promotes the assembly of SNARE complexes for vesicle priming"]

The dentate-gyrus signal is in perforant-path terminals, i.e. presynaptic to granule-cell
dendrites. GO has no cellular-component term for a perforant-path synapse, so this extends the
known expression pattern without supporting a new CC row.

### 4.6 Rat expression and syntaxin binding (PMID:9895278, abstract only)

`full_text_available: false`.
[source: PMID:9895278 "In an analysis of subcellular brain fractions with isoform-specific antibodies, we show that the novel Munc13 proteins are enriched in synapses."]
[source: PMID:9895278 "Immunocytochemical examination of rat cerebellar sections indicates that Munc13-3, like Munc13-1, is concentrated in presynaptic terminals."]
[source: PMID:9895278 "Our results characterize Munc13 proteins as a family of neuron-specific, synaptic molecules that bind to syntaxin, an essential mediator of neurotransmitter release."]
This is the reference behind the rat Munc13-3 IDA rows for GO:0017075 syntaxin-1 binding,
GO:0019905 syntaxin binding and GO:0030672 synaptic vesicle membrane (QuickGO on Q62770,
2027-01-01). The two quotable assays in the abstract are a subcellular fractionation and
cerebellar immunocytochemistry; neither resolves a sub-synaptic membrane, which is why the
GO:0030672 row is treated as an over-annotation below rather than accepted.

### 4.7 The family's founding paper (PMID:7559667, abstract only)

`full_text_available: false`.
[source: PMID:7559667 "Munc13s are large, brain-specific proteins with divergent N termini but conserved C termini containing C1- and C2-domains."]
[source: PMID:7559667 "Specific antibodies demonstrated that Munc13-1 is a peripheral membrane protein that is enriched in synaptosomes and localized to plasma membranes but absent from synaptic vesicles."]
[source: PMID:7559667 "Our data suggest that the function of unc-13 in C. elegans is conserved in mammals and that Munc13s act as plasma membrane proteins in nerve terminals."]
The antibody experiment is explicitly on Munc13-1, not Munc13-3; it is cited below as the
family-level reason to doubt a synaptic-vesicle-membrane location, not as data on this gene.

### 4.8 The neuromuscular junction does not contain Munc13-3 (PMID:15988013, full text cached)

This is the paper that grounds the only experimental GO:0031594 rows among the nine vertebrate
UNC13 accessions queried in §7 (mouse Unc13a IDA and mouse Unc13b IDA, both assigned by MGI;
QuickGO exact-term query, 2027-01-01), and it reports directly that the third isoform is absent
there:
[source: PMID:15988013 "NMJ axon terminals contain Munc13-1 and ubMunc13-2, but neither bMunc13-2 nor Munc13-3, as determined by Western blot analysis of muscle membrane preparations"]
[source: PMID:15988013 "As predicted by the lack of Munc13-3 immunoreactivity in NMJ terminals, our analyses showed no difference between Munc13-1/2-DKO"]
[source: PMID:15988013 "We found the murine NMJ to contain Munc13-1 and ubMunc13-2, but not bMunc13-2, Munc13-3, or the more distantly related BAP3, and only trace amounts of Munc13-4."]

### 4.9 Dense-core vesicles: Munc13-3 tested and negative (PMID:26575293, full text cached)

This is the paper behind the only experimental GO:0061789 rows among the nine vertebrate UNC13
accessions queried in §7 (rat Unc13a IGI and rat Unc13b IGI, assigned by ARUK-UCL; QuickGO
exact-term query, 2027-01-01). It tested Munc13-3 as well:
[source: PMID:26575293 "Munc13-3 was not detected."] (figure legend, adrenal gland)
[source: PMID:26575293 "Although we did not detect Munc13-3 in the adrenal gland, we wanted to rule out possible physiological effects of protein expression below the detection limit of Western blot analysis (Figure 1C), and included Unc13cKO mice in our analysis. However, as expected, LDCV exocytosis in Unc13cKO chromaffin cells was not perturbed (Figure 2B,D)."]

The negative test is in chromaffin cells, a tissue where the protein is not expressed, so it
shows that Munc13-3 does not prime adrenal large dense-core vesicles. It does **not** exclude a
role at neuronal dense-core vesicles, which nobody has tested. That is why GO:0061789 is marked
over-annotated here rather than removed, while GO:0031594 — contradicted in the relevant
tissue — is removed.

### 4.10 Human genetics (PMID:41399760, full text cached)

Eleven patients from nine families with biallelic UNC13C single-nucleotide variants and severe
neurodevelopmental impairment; all are classified as variants of unknown significance, and six
missense variants reconstructed in the single *Drosophila* unc13 gene changed neither Mendelian
ratios, negative geotaxis nor lifespan. Two variants in unstructured regions reduced ethanol
sensitivity and one in the C1 domain increased it. Nothing in this paper bears on a GO term for
the human protein, and the fly work measures the fly protein.

One numbering trap, which the Affinage record fell into (§6). The abstract names the C1 variant
[source: PMID:41399760 "the Thr1729Met substitution within the C1"] while the paper's own
Results name the same variant in human numbering:
[source: PMID:41399760 "In contrast, variant #5, i.e., unc13T1104M, is localised in the C-terminal C1 domain"]
The figure legend states [source: PMID:41399760 "Amino acid numbering refers to the human protein."]
for the variant positions in Fig. 1A. Checked against the sequences: Q8NB66 residue 1104 is Thr
and lies inside the 1097–1147 C1 zinc finger, whereas Q8NB66 residue 1729 is Phe and lies inside
MHD1 (1637–1780). The docking section of the same paper models the *Drosophila* protein and
names fly residues W1744 and R1784 beside T1729M, so 1729 is the Drosophila Unc13 numbering.
The human variant is **Thr1104Met**; Thr1729Met is the fly allele.

The paper's own introduction is also the clearest statement of how the C1 and C2B domains gate
the MUN domain:
[source: PMID:41399760 "The C1 and C2 domains cooperate in the inhibition of the MUN domain"]
[source: PMID:41399760 "which is lifted when C1 binds diacylglycerol (DAG) or when the C2B domain binds Ca++ or phospholipids"]

### 4.11 Oral squamous cell carcinoma (PMID:31440468, full text cached)

[source: PMID:31440468 "overexpression of UNC13C inhibited migration and invasion capacities of SCC-9 and SAS cells compared with the empty plasmid transfected cells"]
This is a gain-of-function experiment in two carcinoma lines, on a protein UniProt records as
exclusively brain-expressed. Under the repository's rule that an overexpression result read as
participation is a misreading, it supports no GO term and no NEW row was proposed from it. It
is kept in the references list with `relevance: LOW` so that a later reviewer does not have to
re-find it.

## 5. The mouse and rat orthologue records (QuickGO, 2027-01-01)

A QuickGO `geneProductId` search returns 39 annotation rows on mouse Q8K0T7 and 37 on rat
Q62770 (row counts for those gene products, not term counts). What matters here:

Mouse Q8K0T7 carries an experimental row for every term transferred from it onto this entry, so
no donor row is stale or missing. Six terms come from it: four through Ensembl Compara
(`ECO:0000265`, GO_REF:0000107), one through the ARBA combined pipeline (GO_REF:0000120) and one
through ISS (GO_REF:0000024):

- GO:0016079 synaptic vesicle exocytosis — IDA and IMP, SynGO, PMID:11150314
- GO:0098688 parallel fiber to Purkinje cell synapse — IDA and IMP, SynGO, PMID:11150314
- GO:0044305 calyx of Held — IDA, SynGO (two rows) and ParkinsonsUK-UCL, PMID:23658173
- GO:0031914 negative regulation of synaptic plasticity — IGI, ParkinsonsUK-UCL,
  PMID:23658173, with UniProtKB:Q9Z1N9
- GO:0098793 presynapse (the ARBA row's co-donor) — IDA, SynGO (two rows) and
  ParkinsonsUK-UCL, PMID:23658173
- GO:0007268 chemical synaptic transmission (the ISS donor) — IMP, MGI, PMID:11150314

Assigners were read from QuickGO's `assignedBy` field, not assumed: the synaptic rows are
**SynGO** and **ParkinsonsUK-UCL**, with MGI holding only the GO:0007268 IMP and a TAS row.
That matters because `just export-source-defects` routes by `resource`.

Rat Q62770 (the orthologue that is itself an IBA seed) carries the family's direct
molecular-function evidence:

- GO:0005516 calmodulin binding — IDA, ParkinsonsUK-UCL, PMID:22966208
- GO:0016082 synaptic vesicle priming — IMP, ParkinsonsUK-UCL, PMID:22966208
- GO:0017075 syntaxin-1 binding and GO:0019905 syntaxin binding — IDA, ParkinsonsUK-UCL,
  PMID:9895278
- GO:0030672 synaptic vesicle membrane — IDA, ParkinsonsUK-UCL, PMID:9895278

Curation gap worth recording: mouse Q8K0T7 has **no** calmodulin-binding or syntaxin-binding
experimental row, and appears in no WITH/FROM column on the human entry even though it is the
mouse orthologue. Conversely the human ISS row's donor Q8K0T7 does carry GO:0007268, so ISO
would also have fitted that row; the settled convention in this repository keeps ISS, and the
reason on that row says so.

## 6. The Affinage record

`UNC13C-deep-research-affinage.md` is a provider file and was not edited. Its narrative is
accurate on the cerebellar priming and superpriming story and adds nothing the primary papers
do not already say, so it is cited on no annotation row; that is recorded in its
`reference_review`. Three things were checked and two are wrong:

1. Its `uniprot_accession` is Q8NB66, which is this gene. (Named, not quoted: the quote checker
   does not treat a provider record's front matter as quotable text.)
2. Its 2025 finding and its narrative both attribute the fly allele number to the human
   protein: [source: file:human/UNC13C/UNC13C-deep-research-affinage.md "A C1 domain within the protein has been implicated in ethanol sensitivity through a Thr1729Met substitution that alters conformation and exposes an ethanol-binding site"]
   As §4.10 shows, residue 1729 of Q8NB66 is Phe and sits in MHD1; the human variant is
   Thr1104Met. Filed as a `WRONG_STATEMENT` source defect on the Affinage reference.
3. Its 2002 finding omits the species of the dark-rearing experiment. PMID:12351735's abstract
   is explicit that the work is in cats ("In cats, electrophysiologically assessed neuronal
   plasticity is minimal until approximately 3 weeks" — quoted in prose here rather than as a
   marker because the sentence is given for species attribution, not as evidence for a row).
   Recorded in the `reference_review` rather than as a separate defect, since nothing in the
   record is false, only incomplete.

Its only pathway grounding is Reactome R-HSA-112316. `reactome/R-HSA-112316.md` is cached; it
is Reactome's top-level Neuronal System pathway and the cached entry holds only a summary with
no participant list, so it neither names UNC13C nor supports any row. Nothing from it is
quoted. No Reactome row appears on this gene in GOA.

## 7. Comparator checks across the UNC13 family (QuickGO, 2027-01-01)

Run with `goUsage=exact` and `geneProductId` restricted to the nine vertebrate family members
in `PTHR10480-entries.csv` (human UNC13A Q9UPW8, UNC13B O14795, UNC13C Q8NB66; mouse Unc13a
Q4KUS2, Unc13b Q9Z1N9, Unc13c Q8K0T7; rat Unc13a Q62768, Unc13b Q62769, Unc13c Q62770). All
counts below are exact-term, not descendant-inclusive.

- **GO:0031594 neuromuscular junction** — 15 rows, which break down as 9 + 2 + 2 + 2: one IBA
  from PTN000049880 on each of the nine entries, all with the same two mouse seeds; two RGD ISO
  rows on rat Unc13a and rat Unc13b; two UniProt ARBA rows (GO_REF:0000117) on mouse Unc13a and
  mouse Unc13b; and exactly two experimental rows, the mouse Unc13a IDA and the mouse Unc13b
  IDA, both from PMID:15988013, the paper that shows Munc13-3 is absent from the NMJ. No
  Munc13-3 orthologue has an experimental row.
- **GO:0061789 dense core granule priming** — 15 rows, breaking down the same way as 9 + 2 + 2
  + 2: the IBA on all nine entries, seeded from the two rat paralogues; two GO Central ISO rows
  on mouse Unc13a and mouse Unc13b; two UniProt ARBA rows on rat Unc13a and rat Unc13b; and
  exactly two experimental rows, the rat Unc13a IGI and the rat Unc13b IGI, both from
  PMID:26575293, the paper whose Unc13cKO chromaffin cells showed no defect.
- **GO:0030672 synaptic vesicle membrane** — 11 rows, breaking down as 9 + 1 + 1: the IBA on
  all nine entries, one GO Central ISO row on mouse Unc13c seeded from RGD:628592, and one
  experimental row, the rat Munc13-3 IDA from PMID:9895278. For this term, then, the node is
  seeded by the orthologue itself, which is why the verdict is over-annotation with a CHECK
  query rather than removal.

PTN000049880 is the node behind seven of the ten IBA rows on this entry (synaptic vesicle
priming, neuromuscular junction, glutamatergic transmission, presynaptic membrane, terminal
bouton, synaptic vesicle membrane, dense core granule priming); PTN000826129 is behind the
other three (plasma membrane, calmodulin binding, syntaxin-1 binding). One node asserting a
family-wide repertoire is exactly how a brain-exclusive, cerebellum-restricted member acquires
a neuromuscular and an adrenal claim.

## 8. Term relationships used in the verdicts (QuickGO ancestors, `relations=is_a,part_of`, 2027-01-01)

QuickGO, not OLS, was the source, per the standing instruction in this project.

- GO:0016082 synaptic vesicle priming — closure includes GO:0016079 synaptic vesicle
  exocytosis, GO:0007268 chemical synaptic transmission and the root GO:0008150. It does
  **not** include GO:0035249.
- GO:0035249 synaptic transmission, glutamatergic — closure includes GO:0007268 and the root
  GO:0008150, and not GO:0016082. So GO:0016082 and GO:0035249 are both descendants of
  GO:0007268 and neither is an `is_a`/`part_of` ancestor or descendant of the other.
- GO:0061789 dense core granule priming — closure includes GO:0017156, GO:1990504 and the root
  GO:0008150; it does **not** include GO:0007268.
- GO:0098793 presynapse — an `is_a`/`part_of` ancestor of GO:0048786 presynaptic active zone,
  GO:0042734 presynaptic membrane, GO:0043195 terminal bouton, GO:0030672 synaptic vesicle
  membrane and GO:0044305 calyx of Held, all of which are on this gene. It is **not** an
  ancestor of GO:0098688 parallel fiber to Purkinje cell synapse (whose closure includes
  GO:0060076 excitatory synapse, GO:0045202, GO:0030054 and the root GO:0005575) nor of
  GO:0031594 neuromuscular junction (which sits directly under GO:0045202).
- GO:0042734 presynaptic membrane — closure includes GO:0005886 plasma membrane, GO:0016020
  membrane, GO:0097060 synaptic membrane, GO:0098793 and the root GO:0005575.
- GO:0030672 synaptic vesicle membrane — closure includes GO:0005737 cytoplasm, GO:0016020,
  GO:0008021 synaptic vesicle, GO:0098793 and the root GO:0005575.
- GO:0044305 calyx of Held and GO:0043195 terminal bouton are siblings under GO:0044306 neuron
  projection terminus; neither is in the other's closure.

All 22 term ids in the GOA file were checked in QuickGO: every one resolves, none is obsolete,
and every label matches the GOA file.

## 9. Verdict summary

Core: synaptic vesicle priming (GO:0016082) at the presynaptic active zone (GO:0048786),
enabled by syntaxin-1 binding (GO:0017075), with Ca(2+)/calmodulin (GO:0005516) and
diacylglycerol (GO:0019992) as the two ligand-sensing inputs.

Kept as non-core: calcium ion binding, phospholipid binding, cytoplasm, terminal bouton, calyx
of Held, negative regulation of synaptic plasticity.

Too general (each entailed by a more specific term asserted in this review): membrane, plasma
membrane, presynapse, and both chemical synaptic transmission rows. Cytoplasm is deliberately
not in that list: the only cellular-component term on this gene that QuickGO places under
GO:0005737 is GO:0030672 synaptic vesicle membrane, which this review marks over-annotated, so
no asserted term entails the cytoplasm row and the TOO_GENERAL test is not met. It is kept as
non-core instead, which projects/CYTOPLASM.md permits and which its status as a keyword
propagation requires, since such a row can never be MODIFY.

Over-annotated: synaptic vesicle membrane, dense core granule priming. Removed: neuromuscular
junction.

No NEW row is proposed. There is no human experimental evidence for any term, so there is
nothing to add to an existing row under the batch policy either. Two candidate
cellular-component terms were considered and both were dropped. GO:0098978 glutamatergic synapse
is not barred as redundant — QuickGO's is_a and part_of closures show it is neither an ancestor
nor a descendant of GO:0098688, which sits under GO:0060076 excitatory synapse — but the mouse
donor does not carry it, the only evidence is VGLUT1 colocalisation in mouse, and the review
already asserts both GO:0035249 synaptic transmission, glutamatergic and GO:0098688, so a third
statement of the same fact would add coverage without adding information. A perforant-path
synapse term does not exist in GO at all, so the dentate gyrus finding has nowhere to go.

## 10. Open questions

- No assay of any kind has been done on the human protein. Whether human UNC13C is expressed in
  cerebellar granule cells, and whether the biallelic neurodevelopmental variants are
  loss-of-function, are both open.
- Does Munc13-3 prime neuronal dense-core vesicles? The only test was in chromaffin cells,
  where it is not expressed.
- Is Munc13-3 ever on a vesicle membrane, or only on the active-zone plasma membrane? The rat
  IDA rests on a fractionation whose full text is not cached here.
- GO has no term for the superpriming step PMID:25355221 describes — an increase in release
  probability that changes neither quantal size, nor release-site number, nor pool
  replenishment, and that manifests as tighter positional coupling to Ca(2+) channels. Raised
  in `suggested_questions` rather than as a proposed term, because GO:0016082 covers the
  priming claim and a new sibling would need GO's own judgement on whether superpriming is a
  separate process.
