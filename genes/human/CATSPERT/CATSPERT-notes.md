# CATSPERT (CatSper tau; C2CD6; ALS2CR11) - review notes

UniProt Q53TS8 (CTSRT_HUMAN). One C2 domain (residues 87-222 in the UniProt record), no
transmembrane segment; four splice isoforms, of which the long (L) and short (S) forms are
named in the mouse literature (file:human/CATSPERT/CATSPERT-uniprot.txt). HGNC renamed the
gene from C2CD6 (earlier ALS2CR11) to CATSPERT after the two 2022 mouse papers below.

## Status of provider deep research

See the last section of this file.

## What the product is

Both primary papers are abstract-only in the cache (the PMC full text could not be
retrieved), so everything below rests on the two abstracts and on the UniProt record, which
was curated from the full text of the first.

- Hwang et al. 2022 (Cell Rep): CatSper tau is a C2-domain subunit that can reach the
  flagellum on its own and targets the channel
  [source: PMID:34998468 "Here, we report CatSperτ, the C2cd6-encoded membrane-associating C2 domain protein, can independently migrate to the flagella and serve as a major targeting component of the CatSper channel complex."]. It is not needed to assemble a working channel
  [source: PMID:34998468 "CatSperτ targets the CatSper channel into the quadrilinear nanodomains in the flagella of developing spermatids, whereas it is dispensable for functional channel assembly."]. The C2 domain mediates contact with trafficking machinery
  [source: PMID:34998468 "CatSperτ interacts with ciliary trafficking machinery in a C2-dependent manner."]. Loss of function: [source: PMID:34998468 "CatSperτ loss of function in mice demonstrates that it is essential for sperm hyperactivated motility and male fertility."].
- Yang et al. 2022 (Development): independent identification as a complex subunit
  [source: PMID:34919125 "Here, we report identification of an uncharacterized protein, C2CD6, as a subunit of the mouse CatSper complex."], [source: PMID:34919125 "C2CD6 associates with the CatSper calcium-selective, core-forming subunits."]. Knockout
  [source: PMID:34919125 "Deficiency of C2CD6 depletes the CatSper nanodomains from the flagellum and results in male sterility."], [source: PMID:34919125 "C2CD6-deficient sperm are defective in hyperactivation and fail to fertilize oocytes both in vitro and in vivo."]. The channel
  still conducts, at a lower level [source: PMID:34919125 "CatSper currents are present but at a significantly lower level in C2CD6-deficient sperm."]. Partner
  [source: PMID:34919125 "C2CD6 interacts with EFCAB9, a pH-dependent calcium sensor in the CatSper complex."]. The authors' interpretation is a hypothesis
  [source: PMID:34919125 "We postulate that C2CD6 facilitates incorporation of the CatSper complex into the flagellar plasma membrane and may function as a calcium sensor."].

Reading: CATSPERT is an auxiliary, non-pore subunit. The pore is the CATSPER1-4
heterotetramer; CatSper tau delivers and arranges assembled channel complexes in the
principal-piece membrane. Calcium conductance is a property of the pore subunits: the
residual CatSper current in the knockout shows that the channel conducts without tau. No
calcium channel activity term exists on the human or mouse gene product in GOA (QuickGO,
Q53TS8 and A0A5F8MPU3), and none is proposed. The mouse rows from MGI use
`acts_upstream_of_or_within` for calcium ion transmembrane transport (GO:0070588), which is
the appropriate qualifier and is not transferred to human.

Whether the C2 domain binds calcium or phospholipid has not been shown in either abstract;
"membrane-associating" and "calcium-dependent, membrane-targeting C2 domain" are domain
descriptions, and the calcium-sensor role is explicitly postulated. No lipid-binding or
calcium-binding term is asserted.

## Where in spermiogenesis the product acts (disease literature)

Mouse model (two independent knockouts, above): the protein acts in developing (elongating)
spermatids, when CatSper complexes are delivered to the growing flagellum and laid down as
four longitudinal nanodomains. The defect is revealed in mature sperm as failure of
hyperactivated motility and of fertilisation. Neither abstract reports an acrosome or
head-shape defect; sperm fertilisation capacity is rescued by a calcium ionophore
[source: PMID:34919125 "Transient treatments with either Ca2+ ionophore, starvation, or a combination of both restore the fertilization capacity of C2CD6-deficient sperm."], which
places the defect at calcium entry in otherwise competent sperm.

Human disease: OMIM/UniProt list spermatogenic failure 68 (SPGF68), described as
globozoospermia. The whole basis is one patient in an exome study of 15 globozoospermia
patients:

- [source: PMID:31985809 "In patient GL-4, a homozygous missense variant (c.338A > G; p.(His113Arg)) was found in C2 calcium-dependent domain-containing 6 (C2CD6, also known as ALS2CR11)"].
- The gene was nominated from an interaction map, at a time when no mouse model existed
  [source: PMID:31985809 "The involvement of C2CD6 in the acrosome formation and function is based on its interaction with SPATA16 and ZPBP."], [source: PMID:31985809 "We also identified mutations in three genes with a known link to acrosome biology, but for which no knockout mouse model is currently available."].
- The variant was classified as of uncertain significance and "Possibly causative" in the
  paper's table (full text read; the table text is not quoted because the cached table is
  run together).
- No replication: a cohort study examined 23 DPY19L2-negative patients for
  [source: PMID:33108537 "deleterious variants in the nine other genes described to be associated with globozoospermia in human (C2CD6, C7orf61, CCDC62, CCIN, DNAH17, GGN, PICK1, SPATA16, and ZPBP1)"] and found [source: PMID:33108537 "Only one homozygous novel truncating variant was identified in the GGN gene in one patient, confirming the association of GGN with globozoospermia."] (abstract only).

So the human gene-disease link is contested on two counts: it is a single missense variant
of uncertain significance without functional data, and the phenotype (round-headed,
acrosome-less sperm) is not the one the two mouse knockouts show (morphologically
unremarked sperm that cannot hyperactivate). The phenotype the mouse data predict for human
biallelic loss is CatSper-type infertility: normal count and morphology, failed
hyperactivation and failed IVF with rescue by ICSI. No such patient has been reported in the
papers read here.

## Annotation review decisions (summary)

- 57 bare `GO:0005515 protein binding` IPI rows, all from two proteome-scale yeast
  two-hybrid maps (PMID:25416956, 12 rows; PMID:32296183, 45 rows). None of the partners is
  a CatSper subunit, and neither paper characterises any CATSPERT interaction. Protein
  binding policy: REMOVE as uninformative; the interactions are not said to be false. A few
  partners (BBS4, KIFC3, AP2B1, VPS52, GOLGA2) are trafficking proteins, which is of interest
  given the reported C2-dependent interaction with ciliary trafficking machinery, but a
  binary two-hybrid hit does not support a specific molecular function term.
- `GO:0036128 CatSper complex` (ISS from mouse): ACCEPT, core. Two independent mouse papers.
- `GO:0097228 sperm principal piece` (IDA, PMID:34998468): ACCEPT; abstract-only, curator
  deferred to, and consistent with every other CatSper subunit.
- `GO:0098876 vesicle-mediated transport to the plasma membrane` (ISS from the mouse IDA):
  ACCEPT, core. This is the step the product itself performs.
- `GO:0030317 flagellated sperm motility`, `GO:0048240 sperm capacitation` (ISS from mouse
  IMP): KEEP_AS_NON_CORE. Hyperactivation fails without tau because the channel is not in
  place; tau does not itself generate or regulate the flagellar beat. These terms are
  carried by every auxiliary CatSper subunit (QuickGO: CATSPERD, CATSPERE, EFCAB9), so the
  rows follow the convention for this complex and are not removed.
- `GO:0007283 spermatogenesis` (ISS from mouse IMP): KEEP_AS_NON_CORE. The targeting step
  happens in spermatids, so the term is true as developmental context, but it is broad.

## Core function

Auxiliary targeting subunit of the CatSper channel complex: links assembled channel
complexes to trafficking machinery through its C2 domain and places them in the
quadrilinear nanodomains of the principal-piece membrane. Molecular function is given as
protein-macromolecule adaptor activity (GO:0030674); this is a reading of "targeting
component" plus "interacts with ciliary trafficking machinery", not a measured activity, and
MGI records no molecular function for the mouse protein (ND). No row of this term exists in
GOA and no NEW row is proposed, because the supporting papers are abstract-only here.

## Open questions

- What is the "ciliary trafficking machinery" that the C2 domain contacts, and is the
  contact direct?
- Does the C2 domain bind calcium and/or phospholipid, and is tau a calcium sensor of the
  complex as postulated?
- Is there any human infertility phenotype of biallelic CATSPERT loss, and is it
  CatSper-like (failed hyperactivation) or globozoospermia?
- Why is the CatSper current reduced and not abolished in the knockout: fewer channels in
  the membrane, or altered gating of the channels that arrive?

## Provider deep research

This review was made without provider deep research. An OpenScientist run for this gene was
started by the coordinator at 04:10 UTC on 2026-12-05 and was still running, with no report
written, when the review was finished and after a further wait of about 15 minutes (checked
at 05:02 UTC). The review rests on the cached publications cited above (the two defining
mouse papers are abstract-only), the UniProt record and QuickGO. If the report arrives, it
should be read against the points flagged here: the contested globozoospermia assignment,
and the molecular function, which is inferred.
