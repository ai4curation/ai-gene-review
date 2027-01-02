# CNGA4 (human, UniProtKB:Q8IV77) — research notes

Reviewer working notes for `CNGA4-ai-review.yaml`. Everything quoted here is marked
`[source: ...  "..."]` and is verbatim from the cited cached file.

## 1. What the protein is

Human CNGA4 is the **modulatory**, non-pore-forming alpha subunit of the olfactory
cyclic nucleotide-gated (CNG) channel. The native channel in olfactory sensory neurons is a
heterotetramer of two CNGA2 (the principal, pore-forming subunit), one CNGA4 and one CNGB1b,
in 2:1:1 stoichiometry.

From the entry's own `SQ` line: 575 residues, 65,999 Da
[source: file:human/CNGA4/CNGA4-uniprot.txt "SEQUENCE   575 AA;  65999 MW;"].
Rat Q64359 and mouse Q3UW12 are also 575 aa (EBI proteins API, retrieved 2026-12-31), and the
three are the only members of PANTHER subfamily PTHR45638:SF2 in the committed
representative-entry subset
[source: file:interpro/panther/PTHR45638/PTHR45638-entries.csv "Q8IV77,Cyclic nucleotide-gated channel alpha-4,protein,9606,Homo sapiens,Homo sapiens (Human),CNGA4,575,PTHR45638:SF2"].
Human, rat and mouse CNGA4 residue numbering therefore coincides, which matters below: I
checked Asp234, Leu292, Arg430 and Met475 in both the human sequence (from the entry's own SQ
block) and the rat sequence (EBI proteins API) and they are the same residue at the same
position in both.

Domain layout from the entry's own feature table: six transmembrane helices S1-S6 (39-60,
71-91, 117-135, 141-159, 167-190, 249-273) with the P-helix at 214-248, an ion-conduction
pathway at 164-272 and a selectivity filter at 231-234; cytoplasmic C-linker 274-350;
cyclic-nucleotide-binding domain 354-474; coiled coil 493-547; IQ-type motif 292-302.

## 2. The decisive new evidence: the human structure (PMID:41131016)

This paper is **not cited by any GOA row, not cited for any functional statement in the UniProt
entry, and absent from the Affinage record**. It is the only publication in this gene's
evidence base that assays the human protein.

- Human genes, recombinant: [source: PMID:41131016 "A tri-cistronic construct containing the human genes CNGA2, CNGA4, and CNGB1b"]
- Subunit arrangement: [source: PMID:41131016 "In the CNGA2/A4/B1b heterotetramer, the two principal A2 subunits are positioned diagonally rather than adjacently, yielding an A2-B1b-A2-A4 complex assembly"]
- CNGA4 is pore-lining: [source: PMID:41131016 "In the selectivity filter, A2 and A4 contain an acidic residue (Glu340 in A2 and Asp234 in A4) at the external entrance of the channel important for Ca2+ binding within the filter that blocks monovalent currents"]
- CNGA4 contributes gate residues: [source: PMID:41131016 "One layer consists of four phenylalanine residues from all subunits (Phe364 from A2, Phe258 from A4, and Phe872 from B1b), whereas the other layer consists of different residues, including Val368 from A2, Met262 from A4, and Ile876 from B1b."]
- CNGA4 binds cAMP: [source: PMID:41131016 "The density from the bound cAMP is visible in all CNBDs, which are highly conserved among all subunits"]
- CNGA4's own gate moves on cAMP activation: [source: PMID:41131016 "Phe258 and Met262 in A4 undergo a large rotation with a small translation"]
- CNGA4 relays gating to the neighbouring subunit: [source: PMID:41131016 "Arrows indicate the cAMP-induced movements relayed from the C-helix of A4 to the S6 of A2L."]
- Whole-channel biophysics: [source: PMID:41131016 "it can be activated by cytosolic cAMP with an EC50 of ~5 μM and blocked by extracellular Ca2+ with a Ki of about 160 μM"] and [source: PMID:41131016 "Curve is a least square fit to the Hill equation with EC50 = 4.9 ± 0.5 µM, and n = 1.51 ± 0.15."]
- CNGA4's C-terminal leucine zipper is structural: [source: PMID:41131016 "Among the three coiled-coil helices, a longer one is directly connected to the C-helix of the A4 subunit and has to be the A4 CLZ domain; the other two with equivalent lengths are therefore from the A2 CLZ domains."]
- Calmodulin, in the assembled channel, is on CNGB1b: [source: PMID:41131016 "Two lysine residues on CaM (K22 in the N-lobe and K95 in the C-lobe) participate in the inter-subunit cross-linking reactions, and they are exclusively cross-linked to the B1b subunit, confirming the close association between CaM and B1b"]

Limits stated plainly: the complex was reconstituted in HEK293F cells, not purified from human
olfactory epithelium (the authors argue the point by matching cAMP EC50, Ca2+ block and
Ca2+/CaM kinetics to the native channel); the open state is 3.59 Å while the closed state is
2.83 Å; the cAMP map shows occupancy, not an affinity; and no ion-substitution or
reversal-potential series was run, so the *selectivity* of the current is not measured here.
Residues 25-476 of A4 were modelled, so the structure does not resolve CNGA4's own
post-CNBD / IQ region beyond the CLZ coiled coil.

I verified the residue numbers against the entry's own sequence before using them: position 234
is Asp, 258 is Phe, 262 is Met, 266 is Ser, 292 is Leu, 430 is Arg and 475 is Met in human
Q8IV77 (computed from the SQ block of `CNGA4-uniprot.txt`, 2026-12-31).

## 3. CNGA4 cannot form a functional channel on its own

This is the fact the whole review turns on, and it is why UniProt's FUNCTION line is wrong
(section 7).

- [source: PMID:15572113 "... in the CNGA4 subunit that prevents its homomeric expression was localized to its C-linker, which connects the transmembrane domain to the binding domain and contains a tripeptide that decreases the efficacy of ligand gating."] (the elided opening words are the paper's own quotation marks around the word defect)
- [source: PMID:19822638 "Because CNGA4 and CNGB1b do not form functional channels by themselves, each transfected cell that did show cAMP-dependent current, as well as cyan and red fluorescence, was identified to express all three subunits."]
- The structure paper's own framing: [source: PMID:41131016 "The three principal components of CNG channels, namely rod CNGA1, olfactory CNGA2, and cone CNGA3, can form functional homotetrameric channels in heterologous expression systems."] — CNGA4 is not among them.

The one exception in the literature is a possible NO-gated homomer. UniProt's rat entry records
it only as a "May" statement citing PubMed:9208862 (EBI proteins API, 2026-12-31); no GO row
anywhere asserts it, and I propose none.

**This does not make CNGA4's channel-activity rows wrong.** GO:0005222's own definition
explicitly accommodates a constituent subunit:
QuickGO's definition of GO:0005222 (retrieved 2026-12-31) reads, in full: "Enables the
transmembrane transfer of a cation by a channel that opens when intracellular cAMP has been
bound by the channel complex or one of its constituent parts."
and GO:0017071 is worded the same way ("...or one of its constituent parts"). So `enables` on
CNGA4 is within the term's definition and I file **no** `WRONG_QUALIFIER` defect. I considered
and rejected that defect explicitly; `contributes_to` would also be defensible, but the
definition does not require it. In `core_functions` I nonetheless use
`contributes_to_molecular_function` for the channel activity, which is the schema's own device
for exactly this case.

## 4. What CNGA4 does inside the channel

**(a) It raises cAMP sensitivity through its own cyclic-nucleotide-binding site.**
Mutating CNGA4's conserved binding-site arginine in a fully assembled channel shifts cAMP
sensitivity fivefold:
[source: PMID:19822638 "Introducing the R/E exchange into CNGA4 caused a shift of K1/2cAMP from 7.3 µM to 37.6 ± 8.5 µM (five patches; Fig. 1 C, green)."]
and
[source: PMID:19822638 "either of the two subunits CNGA4 and CNGB1b can, by itself, dramatically increase the efficiency of channel operation at high cAMP concentrations"].
The arginine is R430 in CNGA4 — the paper names it
[source: PMID:19822638 "These residues are R538 in CNGA2 (Dhallan et al., 1990), R430 in CNGA4 (Bradley et al., 1994; Liman and Buck, 1994), and R657 in CNGB1b (Sautter et al., 1998; Bönigk et al., 1999) (Fig. 1 A)."]
— and human Q8IV77 position 430 is Arg, inside the CNBD (354-474), matching UniProt's own
by-similarity `BINDING 430` for both cAMP and cGMP. The species of the constructs is **not
stated** in this paper's Methods, which name only the vectors and their providers; the CNGA4
numbering it uses is shared by human and rat.

**(b) Its binding domain can couple ligand binding to opening on its own.**
[source: PMID:11696610 "When expressed in Xenopus oocytes, X-beta and X-alpha each formed functional homomeric channels activated by both cAMP and cGMP. This is the first demonstration that the beta subunit BD can couple ligand binding to activation in the absence of alpha subunit BD residues."]
The beta-subunit BD here is CNGA4's: the paper calls it "the beta subunit CNG5 from rat", and
CNG5 is CNGA4 (section 6). Note this is a **chimera**, not CNGA4, so it shows what CNGA4's
binding domain can do, not what CNGA4 does alone.

**(c) It binds cyclic nucleotide in the assembled channel and speeds deactivation.**
[source: PMID:27405959 "we show that in functional heterotetrameric channels not only the CNGA2 subunits and the CNGA4 subunit but also the CNGB1b subunit binds cyclic nucleotides and, moreover, also alone translates this signal to open the pore"]
and
[source: PMID:27405959 "it accelerates deactivation to a similar extent as does the CNGA4 subunit"].
Species and system: [source: PMID:27405959 "Rat olfactory channel subunits CNGA2 (accession No. AF126808), CNGA4 (accession No. U12623), and CNGB1b (accession No. AF068572), as well as all genetically modified subunit variants were subcloned in front of the T7 promoter of pGEMHEnew"] — **rat**, in *Xenopus* oocytes.

**(d) It sets cAMP-over-cGMP selectivity through one CNBD residue.**
[source: PMID:10777729 "Mutation of the methionine residue at position 475 in the beta subunit to a glutamic acid as in the alpha subunit (beta-M475E) reverted the K(1/2,cAMP)/K(1/2,cGMP) and K(1/2, cIMP)/K(1/2,cGMP) ratios of alpha+beta-M475E channels to be very similar to those of alpha channels."]
Species: [source: PMID:10777729 "We studied the molecular basis for the altered cAMP selectivity produced by one of the beta subunits (CNG5, CNCalpha4, OCNC2) using cloned rat olfactory CNG channels expressed in Xenopus oocytes."] — **rat**. Human residue 475 is also Met (checked against the SQ block), so the mutation maps cleanly.

**(e) It accelerates Ca2+/calmodulin-mediated desensitization — the odour-adaptation role.**
Mouse knockout, in native ORN patches:
[source: PMID:11739959 "For CNGA4 −/− channels, however, the decrease in current by the same concentrations of Ca 2+ and CaM was slowed by almost 70-fold ( Fig. 3, C and D )."]
and the whole-cell consequence
[source: PMID:11739959 "The response phenotype in the CNGA4 −/− mice was different, in that the desensitization rate was reduced by about eightfold ( Fig. 2, A and C )."]
and the cAMP-sensitivity consequence
[source: PMID:11739959 "Olfactory channels from the −/− animals exhibited a decreased affinity for cAMP, with a dose-response relation shifted by about 10-fold to higher cAMP concentrations"].
The same mice are behaviourally impaired:
[source: PMID:12649326 "Together, these results demonstrate that the ability of CNGA4 −/− mice to both detect and discriminate odors is significantly impaired in the presence of an adapting background odor."]
Confirmed independently in a second laboratory's channel-subunit study:
[source: PMID:11739960 "We show that this feedback requires two additional subunits of the native olfactory channel, CNGA4 and CNGB1b, even though the machinery for CaM binding and modulation is present in the principal subunit CNGA2."]
And for a non-volatile stimulus:
[source: PMID:16481428 "Disruption of the modulatory CNGA4 channel subunit reveals a profound defect in adaptation of peptide-evoked potentials in the MOE."]

All of (e) is **mouse in vivo**.

## 5. The calmodulin question — why I did NOT propose GO:0005516

Three independent lines say CNGA4 has a calmodulin-binding site:

1. [source: PMID:15195096 "Notably, in heteromeric channels, we found no role for CNGA2 in feedback modulation. Instead, an IQ-type calmodulin-binding site on CNGB1b and a similar but previously unidentified site on CNGA4 are necessary and sufficient."] — **rat**, native-composition channels; this is the paper behind UniProt's `MUTAGEN 292` on the human entry.
2. [source: PMID:17032767 "we found that the presence of 100 μM PIP 3 inhibited the binding of FLAG-tagged calmodulin to peptides containing the IQ motifs from CNGA4 (86.1 ± 0.06%; n = 9) and CNGB1b (87.4 ± 0.08%; n = 7)."] — a calmodulin overlay assay on a **rat** CNGA4 IQ peptide ([source: PMID:17032767 "WT bovine CNGA3, rat CNGA2, rat CNGA4, and rat CNGB1b, including the 5′ and 3′ untranslated regions, and all chimeras, were cloned into pcDNA3.0"]).
3. [source: PMID:21413724 "We examined the interaction of Ca(2+)-calmodulin with two recombinant proteins that encompass either of the two LQ sites. Comparing binding properties, we found that the LQ site of CNGB1 binds Ca(2+)-calmodulin at 10-fold lower Ca(2+) levels than the LQ site of CNGA4."] — binding is observed; the paper's argument is about its *physiological contribution*, not about whether it binds.

Against: the human structure's cross-linking puts CaM "exclusively" on B1b (quoted in section 2),
and two functional studies find the CNGA4 site dispensable once endogenous CaM is attached
([source: PMID:19822638 "Contrary to expectations, the CNGA4 subunit appears not to be involved in this process."];
[source: PMID:19822638 "In contrast, channels with their endogenous calmodulin still attached responded rapidly to the application of 20 µM Ca2+, even in the absence of CNGA4 (Fig. 2 A, right)."]).

**Comparator check (QuickGO, 2026-12-31).** GO:0005516 has 116,838 annotations in total
(exact-term; the is_a/part_of descendant-inclusive count is the same 116,838, since the term has
no is_a/part_of children with annotations), so the query returns positives. Queried
descendant-inclusive over is_a/part_of, **ten accessions** carry zero annotations to it: human
CNGA1 P29973, human CNGA2 Q16280, human CNGA3 Q16281, human CNGB1 Q14028, human CNGB3 Q9NQW8, rat
CNGA2 Q00195, rat CNGA4 Q64359, mouse CNGA2 Q62398, bovine CNGA1 Q00194 and bovine CNGA2 Q03041.
That is ten accessions covering six subunit types - CNGA1, CNGA2, CNGA3, CNGA4, CNGB1 and CNGB3 -
in four species: a systematic absence across the whole family, against forty years of CaM work on
these channels.

CLAUDE.md's rule is to read a systematic absence as a convention rather than a gap. Combined with
the live dispute and the human structural counter-evidence, I therefore propose no
`GO:0005516` row and record the question in `suggested_questions` instead. A reviewer could
reasonably disagree; the point is that the row would be contested on its own evidence, not that
the claim is baseless.

## 6. Nomenclature — where the Affinage record goes wrong

The 2001 nomenclature paper is in the gene's own UniProt reference list
([source: file:human/CNGA4/CNGA4-uniprot.txt "RP   NOMENCLATURE."]). The mapping that matters:

- **CNG5 = CNCalpha4 = OCNC2 = CNGA4** (the modulatory alpha subunit). Fixed from a cached
  abstract, not from memory: [source: PMID:10777729 "one of the beta subunits (CNG5, CNCalpha4, OCNC2)"].
- **CNG4.3 = CNGB1b** (the olfactory splice variant of the rod beta subunit, lacking the GARP
  domain): [source: PMID:9539801 "We have cloned a new type of CNG channel beta subunit (CNG4. 3) from rat olfactory epithelium. CNG4.3 derives from the same gene as the rod photoreceptor beta subunit (CNG4.1) but lacks the long, glutamic acid-rich domain found in the N terminus of CNG4.1."]

The Affinage record's 1998 row swaps these two aliases: it attributes PMID:9539801 to
"CNGA4 (CNG4.3)" and then calls CNGB1b "(CNG5)". PMID:9539801 is about CNGB1b throughout; its
title says so. Filed as a `WRONG_GENE_PRODUCT` defect against AFFINAGE.

Its 1996 row (PMID:8637879) says CNGA4 mRNA is expressed in the VNO "but not in main olfactory
epithelium neurons". The cited abstract says only
[source: PMID:8637879 "In contrast, VNO neurons do express a second olfactory CNG channel subunit (oCNC2)."]
— it makes no negative claim about the MOE. The negative claim is also refuted by the record's
own later rows: [source: PMID:11739959 "In situ hybridization experiments verified the presence of CNGA4 mRNA in ORNs of wild-type (+/+) and heterozygous (+/−) animals but not in null (−/−) mice"],
and the CNGA4-null MOE phenotypes of 2001/2003/2006 presuppose MOE expression. Filed as a
`WRONG_STATEMENT` defect.

Third Affinage defect: the record's `citations` slot omits PMID:41131016 (published
2025-10-23), although the record's own `affinage_run_date` is 2026-06-09. That omission is why
its whole mechanistic account is rodent and why it has no human structural evidence.

One thing I checked and did **not** file: the record's 2025 row says the habenula paper
"identified Cnga4 as the primary CNG channel subtype responsible", where the abstract says
"suggested that Cnga4 ... was the primary candidate". The paper's Results close harder than its
abstract — [source: PMID:40168081 "These data collectively suggest that Cnga4 is a key subunit responsible for generating the long depolarizing phase of long-duration RDPs."] — on AAV-CRISPR
knockdown in the LHb, so the paraphrase is within the paper's own conclusion and I treat it as
acceptable rather than as a defect.

## 7. UniProt defect: "Pore-forming subunit"

Human Q8IV77's FUNCTION opens
[source: file:human/CNGA4/CNGA4-uniprot.txt "Pore-forming subunit of the olfactory cyclic nucleotide-gated channel."]
with `ECO:0000250|UniProtKB:Q64359`. Rat Q64359's own FUNCTION carries the identical opening
sentence with experimental evidence tags (EBI proteins API, retrieved 2026-12-31), so the error
is upstream of the human entry as well. In channel nomenclature "pore-forming" names the
principal subunit that can make a functional channel alone; for this channel that is CNGA2, and
every source in section 3 says CNGA4 is a *modulatory* subunit that cannot. The entry
contradicts itself two lines later with the SUBUNIT statement that lists CNGA4 as one of three
subunits at 2:1:1.

Nuance worth stating, because it is the reason I ask for a rewording rather than a deletion:
CNGA4 **does** line the pore in the human structure (Asp234 in the filter, Phe258/Met262 in the
gate, Ser266 at the inner entrance). "Pore-lining but modulatory" is the accurate description;
"pore-forming subunit of the channel" is not.

Filed against UNIPROT with `record: UniProtKB:Q8IV77`, `slot: CC:FUNCTION`,
`defect_type: WRONG_STATEMENT`, `requested_change: CHECK` (per `docs/source_defects.md`, a
WRONG_STATEMENT on cited source text takes CHECK and a verbatim `asserted_value`).

A second UniProt observation, filed as `MISSING_STATEMENT`: the entry already cross-references
PDB 9UPF and 9UPG and carries HELIX/STRAND features with `ECO:0007829|PDB:9UPG`, so the
structure is known to the entry, but none of its functional annotation cites PMID:41131016 and
every BINDING, TRANSMEM, REGION and SITE feature still carries `ECO:0000250|UniProtKB:P29973`
(human CNGA1) rather than evidence from the human CNGA4 structure itself.

## 8. Localisation

The channel works in the membrane of the non-motile sensory cilium of olfactory sensory neurons.
In mouse, all three subunits are there, and losing CNGA4 keeps the channel out:

- [source: PMID:16980309 "In wild-type mice, all three olfactory CNG channel subunits were highly enriched in the cilia"]
- [source: PMID:16980309 "Together, these results indicated that, in the absence of either CNGB1 or CNGA4, the olfactory CNG channel fails to be routed to the cilia and accumulates in subciliary regions of the ORNs"]
- in-vivo co-assembly: [source: PMID:16980309 "Indeed, in immunoprecipitates obtained with an anti-CNGA2 antibody, CNGA4 was detected."]
- the ciliary-targeting determinant itself is on CNGB1b, not CNGA4:
  [source: PMID:16782012 "Here, we show that heteromeric assembly with CNGB1b, containing a critical carboxy-terminal motif (RVxP), is required for ciliary trafficking of olfactory CNG channels."]

Mouse Q3UW12 carries GO:0098804 by IDA from PMID:16980309, assigned by UniProt (QuickGO,
2026-12-31), so both human GO:0098804 rows (the GO_REF:0000024 ISS and the GO_REF:0000107
Ensembl Compara projection) rest on real donor evidence. They are one transfer per method from
the same donor, not a curator slip, so no duplicate defect is filed.

**Reactome.** All four TAS rows come from the "VxPx cargo-targeting to cilium" pathway. I read
the three cached reaction entries. None names CNGA4, and none carries a participant list in the
cache, so how CNGA4 enters them cannot be checked here. The premise invites the same query the
CNGA2 review raised: scanning human CNGA4's sequence for V-x-P-x returns exactly two hits,
V42-F-P-V and V202-Y-P-D, and neither is cytoplasmic (TOPO_DOM cytoplasmic regions in this entry
are 1-38, 92-116, 160-166 and 274-575; 42 is inside TRANSMEM 39-60 and 202 inside the
extracellular TOPO_DOM 191-213). There is no R-V-x-P at all. So human CNGA4 carries no
cytoplasmic VxPx motif, and its ciliary delivery is supplied by CNGB1b's RVxP. Raised as a
`CHECK` query on the Reactome rows, not asserted as an error.

## 9. PAINT / IBA reading

`data.pantherdb.org` is blocked here, so `just phylo` could not be run and there is no
`CNGA4-phylo.yaml`; the `missing_tree_evidence` warning is expected. I overrule no IBA row, so
no tree citation is needed for a verdict. Read offline instead from
`interpro/panther/PTHR45638/PTHR45638-paint.tsv` (14 lines including the header).

Seed lists, compared **item by item** with each GOA row's WITH/FROM column and with dates:

| term | node | GOA date | extract date | seeds |
|---|---|---|---|---|
| GO:0005222 | PTN000025806 (taxon:33213) | 20240801 | 20240801 | identical, 6 seeds |
| GO:0030553 | PTN000025806 (taxon:33213) | 20240801 | 20240801 | identical, 7 seeds |
| GO:0007606 | PTN000025806 (taxon:33213) | 20250408 | 20250408 | identical, 5 seeds |
| GO:0005223 | PTN000811708 (taxon:6072) | 20240801 | 20240801 | identical, 15 seeds |
| GO:0098655 | PTN000811708 (taxon:6072) | 20240801 | 20240801 | identical, 4 seeds |
| GO:0005886 | PTN000811708 (taxon:6072) | 20260530 | 20260828 | extract **drops** RGD:621809; GOA 13, extract 12 |
| GO:0017071 | PTN000811708 (taxon:6072) | 20211209 | 20260828 | extract **adds** UniProtKB:Q16281 and UniProtKB:Q9NQW8; GOA 6, extract 8 |

The two mismatches are both rows where the extract post-dates the GOA row, which is the expected
direction. Every seed resolved (QuickGO for UniProt accessions; NCBI eutils for MGI, WB and FB
ids; EBI proteins API and EBI dbfetch uniprotxml cross-references for RGD ids — all 2026-12-31):

- RGD:2367 = rat Cnga2 (Q00195); RGD:619844 = rat **Cnga4** (Q64359); RGD:621809 = rat Cngb1
  (A0A8I5ZN27); RGD:621815 = rat Cnga1; RGD:70948 = rat Cnga3
- MGI:MGI:108040 = mouse Cnga2; MGI:MGI:1341818 = mouse Cnga3; MGI:MGI:2664099 = mouse **Cnga4**;
  MGI:MGI:2664102 = mouse Cngb1; MGI:MGI:88436 = mouse Cnga1; MGI:MGI:1353562 = mouse Cngb3
- UniProtKB:P29973 human CNGA1; Q00194 bovine CNGA1; Q16281 human CNGA3; Q29441 bovine CNGA3;
  Q28181 bovine CNGB1; Q14028 human CNGB1; Q9NQW8 human CNGB3; Q03041 bovine CNGA2
- WB:WBGene00006526 = *C. elegans* tax-4; WB:WBGene00006525 = tax-2; WB:WBGene00000562 = cng-1
- FB:FBgn0261612 = *D. melanogaster* CngA; FB:FBgn0266346 = CngB; FB:FBgn0259145 = CG42260

CNGA4's own rat and mouse orthologues (RGD:619844, MGI:MGI:2664099) are among the seeds for
three rows. Per CLAUDE.md that is the expected marker of experimental grounding on the target's
own lineage, not circularity, and none of these sources is marked CIRCULAR_OR_REDUNDANT.

One IRD in the extract: `PTHR45638 PTN002900733 GO:0007606 P IRD true PANTHER:PTN000025806
taxon:117571 20250408`. It withdraws sensory perception of chemical stimulus at a node whose
seed is the node the CNGA4 row descends from; since the CNGA4 GO:0007606 row still exists and
carries the same 20250408 date as the IRD, the loss does not lie on the path to this gene.

**Family cross-check:** there is no `interpro/panther/PTHR45638/PTHR45638-review.yaml` in this
checkout, so `family_gene_crosscheck` has nothing to run against and no
`FAMILY_GENE_DISAGREEMENT` is possible. I also REMOVE no term, so the check would be vacuous
either way.

## 10. ISS rows (GO_REF:0000024) — donor verification

Four ISS rows, from two donors, both verified through the EBI proteins API (2026-12-31) as
genuine one-to-one CNGA4 orthologues in PTHR45638:SF2, both 575 aa:

- **UniProtKB:Q64359 = CNGA4_RAT**, donor for GO:0006813, GO:0006814, GO:0006816. QuickGO shows
  the rat entry carrying all three experimentally and assigned by **UniProt**: GO:0006813 IDA
  PMID:10377344, GO:0006814 IDA PMID:10377344, GO:0006816 IDA PMID:9878057. Every transferred
  term is held by the donor; this is not the "donor does not carry the term" case.
- **UniProtKB:Q3UW12 = CNGA4_MOUSE**, donor for GO:0098804. QuickGO: GO:0098804 IDA from
  PMID:16980309, assigned by **UniProt**.

I checked assigners in QuickGO rather than assuming them from the database's reputation.

## 11. Descendant check on the orthologues (and why no GO:0007608 row)

Mouse Cnga4 carries **GO:0007608 sensory perception of smell** by IMP twice, from PMID:11739959
and PMID:12649326, assigned by MGI (QuickGO, 2026-12-31); rat Cnga4 carries GO:0007608 by ISO
(GO_REF:0000121, RGD). GO:0007608 is an is_a descendant of GO:0007606, which this gene already
carries (QuickGO ancestors of GO:0007608 include GO:0007606). CLAUDE.md's flat rule forbids a
NEW term that is an ancestor or descendant of one the gene already carries, so I propose no
GO:0007608 row and put it in `suggested_questions`. Because GO:0007608 is therefore **not**
asserted on this gene, GO:0007606 cannot be TOO_GENERAL either (TOO_GENERAL needs an asserted
descendant), and it is accepted.

This is the opposite of what the partner subunit's review does, so the divergence is declared in
`suggested_questions` with the file cited by path. `genes/human/CNGA2/CNGA2-ai-review.yaml` adds
GO:0007608 as a NEW row by IMP from PMID:28572688 and marks that gene's GO:0007606 row
TOO_GENERAL in consequence. Both genes carry GO:0007606 by IBA from GO_REF:0000033 on the same
PANTHER node, PTN000025806, with seed lists that match item for item (FB:FBgn0259145,
MGI:MGI:108040, MGI:MGI:2664099, PANTHER:PTN000025806, WB:WBGene00000562, WB:WBGene00006526),
checked against both files on 2026-12-31. The difference is not a reading of the same evidence:
CNGA2 has human pedigrees with truncating variants causing isolated congenital anosmia, which fix
which chemical sense the parent leaves open, and CNGA4 has no human olfactory phenotype data at
all. Had CNGA4 the same human genetics, the same NEW-plus-TOO_GENERAL pair would follow.

## 12. Isoform 2

The entry has two isoforms. Isoform 2 (Q8IV77-2) applies VSP_039919 (1-40 missing), VSP_039920
(424-456 replaced) and VSP_039921 (457-575 missing). Compared with the entry's own feature
coordinates: it removes the first two residues of TRANSMEM 39-60 (S1), the C-helix half of the
cyclic-nucleotide-binding domain (354-474 is cut from 424), and the whole COILED 493-547 that
forms the CLZ coiled coil the structure resolves. The IQ-type motif at 292-302 is retained. No
GOA row is isoform-specific and no functional study uses isoform 2, so the review makes no
isoform-specific claim; this is recorded here because the displayed isoform is the one every
annotation is about.

## 13. Non-olfactory biology

[source: PMID:40168081 "The prolonged depolarizing phase of long‐RDPs was mediated by cyclic nucleotide‐gated (CNG) channels, which were activated via electrical coupling formed between neurons and non‐neuronal cells."]
— mouse lateral habenula, AAV-CRISPR knockdown. No GO term is proposed from it: it is one
laboratory, one brain region, mouse only, and the mechanism (what the channel does there, with
which partner subunits) is not resolved. Recorded in `suggested_questions`.

Human expression resources in the entry are not olfactory-dominated
([source: file:human/CNGA4/CNGA4-uniprot.txt "HPA; ENSG00000132259; Group enriched (fallopian tube, testis)."]),
but HPA's tissue panel contains no olfactory epithelium, so this is weak and is deliberately not
used as an argument anywhere in the review. Protein existence is PE 1.

## 14. Verdicts at a glance

Counted from the gene's own `CNGA4-goa.tsv` on 2026-12-31 (`cut -f9,10 | sort | uniq -c`):
22 rows, 18 distinct terms. 7 IBA (GO_REF:0000033), 7 IEA (5 InterPro2GO GO_REF:0000002, 1 Ensembl
Compara GO_REF:0000107, 1 combined-IEA GO_REF:0000120), 4 ISS (GO_REF:0000024), 4 Reactome TAS.
By aspect: 10 CC, 7 BP, 5 MF. The review file holds those 22 rows plus one NEW row, 23 in all;
the figures below were recomputed from the finished YAML with a parser, not counted by eye.

- **ACCEPT — 11 rows, 9 terms.** GO:0005222, GO:0005886, GO:0006814, GO:0006816, GO:0007606,
  GO:0017071, GO:0098655 (one row each); GO:0060170 and GO:0098804 (two rows each).
- **KEEP_AS_NON_CORE — 6 rows, 4 terms.** GO:0005223, GO:0006813, GO:0030553 (one row each);
  GO:0030660 (three rows, one per Reactome reaction).
- **TOO_GENERAL — 5 rows, 5 terms.** GO:0005216, GO:0005221, GO:0006811, GO:0016020, GO:0055085.
- **NEW — 1 row.** GO:0030552 cAMP binding, IDA, PMID:41131016.
- **REMOVE, MARK_AS_OVER_ANNOTATED, MODIFY, UNDECIDED — none.** Nothing on this entry is false;
  the entry's weaknesses are granularity, species and provenance, not accuracy.
- No term receives two different actions (checked with a parser over the finished file).
- **Nine source defects**, on four rows: one WRONG_STATEMENT and one MISSING_STATEMENT against
  UNIPROT and one WRONG_GENE_PRODUCT and one MISSING_STATEMENT against AFFINAGE, all on the
  GO:0005222 row; one WRONG_STATEMENT against AFFINAGE on the GO:0007606 row; and four
  WRONG_GENE_PRODUCT queries against REACTOME, one on each of the four Reactome rows.

## 15. Open questions

- Should GO:0005516 be on the CNG subunits at all (section 5)?
- Does human CNGA4 loss cause an olfactory phenotype? No human CNGA4 variant has been reported
  in congenital anosmia, where CNGA2 has three pedigrees.
- Why does GOA give CNGA4 cGMP binding and no cAMP binding, when the physiological ligand is
  cAMP and the human structure resolves cAMP in its CNBD? Same gap as on CNGA2, CNGA3 and the
  rodent orthologues.
- Is the NO-gated CNGA4 homomer (PubMed:9208862, recorded in rat UniProt as a "May" statement)
  real, and does it exist in human?
