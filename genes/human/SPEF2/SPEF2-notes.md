# SPEF2 (sperm flagellar 2; KPL2; Chlamydomonas CPC1 homolog) - review notes

UniProt Q9C093 (SPEF2_HUMAN), 1822 aa. N-terminal calponin-homology (CH) domain, P-loop
NTPase (adenylate-kinase-like) region, C-terminal EF-hand pair and SPEF2_C domain
(file:human/SPEF2/SPEF2-uniprot.txt). PANTHER PTHR14919:SF0.

## Status of provider deep research

This review was made without provider deep research. The OpenScientist run for this gene was
queued by the coordinator but had not started when the review was finished, nor after a
further wait of about 15 minutes (checked at 05:02 UTC on 2026-12-05). The review was made
from the cached
publications listed below, the UniProt record, QuickGO and the PANTHER tree extract
(`SPEF2-phylo.yaml`). Abstract-only papers are marked; nothing is claimed from the unread
parts of those papers.

## What the product is

Two bodies of evidence describe two different roles.

### 1. Structural subunit of the axonemal central apparatus (C1b projection)

- The Chlamydomonas ortholog Cpc1 is a subunit of a central-pair-associated complex
  [source: PMID:15292403 "Western blots confirm that Cpc1 is one of six subunits in a 16S central pair-associated complex."], and its loss changes beat frequency
  [source: PMID:15292403 "Mutations at CPC1 disrupt assembly of a central pair microtubule-associated complex and alter flagellar beat frequency in Chlamydomonas."]
  (abstract only).
- Cryo-EM of the Chlamydomonas central apparatus places CPC1 as the backbone of the C1b
  projection [source: PMID:35578022 "Our structure shows that CPC1 serves as the rachis of the entire C1b arm."] and shows the arm depends on it [source: PMID:35578022 "Knock-out of the C1b component CPC1 leads to the loss of the entire C1b arm in C. reinhardtii"] (full text).
  The same paper notes the adenylate kinase domain is only a potential activity
  [source: PMID:35578022 "Besides its role as the C1b rachis, CPC1 also has an adenylate kinase domain for potential ATP-level regulation"].
- In human respiratory cilia SPEF2 is an axonemal, central-pair-associated protein whose
  presence depends on HYDIN [source: PMID:31545650 "the CP-associated protein SPEF2 is absent in HYDIN-mutant cells, revealing its dependence on functional HYDIN"] (abstract only).
- Mouse genetics treats Spef2 as a central pair apparatus gene of the C1b projection
  [source: PMID:32704025 "SPEF2, however, localizes to the C1b projection, so loss of SPEF2 and either CFAP221 or CFAP54 would likely disrupt two different protein complexes"]
  (full text; the localisation statement there is by reference to Chlamydomonas).

No enzymatic activity of the mammalian protein has been measured. The adenylate kinase
region is an inference from Chlamydomonas Cpc1, and even there it is described as
potential. No catalytic molecular function is asserted in this review.

### 2. Dynein-1 cargo linker in the spermatid manchette (proposed)

- Mouse SPEF2 localises to Golgi, manchette, basal body and midpiece during spermiogenesis
  [source: PMID:19889948 "In differentiating germ cells, SPEF2 protein is localized in the Golgi complex, manchette, basal body, and midpiece of the sperm tail."] and binds IFT20
  [source: PMID:19889948 "Using yeast two-hybrid assay and coimmunoprecipitation experiments, we identified an interaction between SPEF2 and the intraflagellar transport protein IFT20 in the testis."] (abstract only).
- Germ-cell-specific Spef2 knockout: [source: PMID:28619825 "We identified cytoplasmic dynein 1 and GOLGA3 as novel interaction partners for SPEF2."], [source: PMID:28619825 "SPEF2 and dynein 1 colocalize in the manchette and the inhibition of dynein 1 disrupts the localization of SPEF2 to the manchette."], [source: PMID:28619825 "Furthermore, the transport of a known SPEF2-binding protein, IFT20, from the Golgi complex to the manchette was delayed in the absence of SPEF2."]. The authors' own wording is hedged: [source: PMID:28619825 "These data indicate a possible novel role of SPEF2 as a linker protein for dynein 1-mediated cargo transport along microtubules."] (abstract only).
- Human in vitro interaction data: [source: PMID:34755699 "Furthermore, we showed that SPEF2 interacts with radial spoke head component 9 (RSPH9) and IFT20 in vitro"] (full text).

## Where in spermiogenesis the product acts (disease literature)

Defining patient papers (all abstract-only in the cache):

- Liu C et al. 2020 [source: PMID:31048344 "Two homozygous stop-gain variants (c.910C>T (p.Arg304*) and c.3400delA (p.Ile1134Serfs*13)) of the SPEF2 (sperm flagellar 2) gene were identified in two unrelated consanguineous families."]. All variants hit the long
  testis transcripts [source: PMID:31048344 "All these variants affected the long SPEF2 transcripts that are expressed in the testis and encode the IFT20 (intraflagellar transport 20) binding domain, important for sperm tail development."]. Protein is lost
  from sperm [source: PMID:31048344 "Our further functional studies using immunofluorescence assays showed the absence or a remarkably reduced staining of SPEF2 and of the MMAF-associated CFAP69 protein in the spermatozoa from SPEF2-affected subjects."].
- Liu W et al. 2019 [source: PMID:31151990 "Transmission electron microscope (TEM) analysis showed a disrupted axonemal structure with mitochondrial sheath defects in the patients' spermatozoa."].
- Sha et al. 2019 [source: PMID:31278745 "The spermatozoa harbored biallelic mutations and showed severe ultrastructural defects in the axoneme and mitochondrial sheath."].
- Tu et al. 2020: sperm lose the central pair while airway cilia keep it
  [source: PMID:31942643 "Ultrastructural analysis revealed normal 9 + 2 axonemes of respiratory cilia but consistently abnormal 9 + 0 axoneme or disordered accessory structures of sperm flagella, indicating different roles of SPEF2 in sperm flagella and respiratory cilia."]; the patients had airway symptoms [source: PMID:31942643 "Notably, all six patients exhibited PCD-like symptoms, including recurrent airway infections, bronchitis, and rhinosinusitis."].
- Cindric et al. 2020: a SPEF2 loss-of-function variant causes PCD with a central pair
  defect [source: PMID:31545650 "We identified a mutation of SPEF2 that is causative for PCD with a CP defect."].

Animal models:

- bgh mouse (nonsense Spef2): flagellum formation fails during spermatid elongation
  [source: PMID:21715716 "Histopathological, immunofluorescence, and electron microscopic analyses demonstrate that the male infertility results from shortened flagella and disorganized axonemal and accessory structures in elongating spermatids and mature sperm."]; airway
  cilia are structurally intact but slow [source: PMID:21715716 "In contrast to the sperm phenotype, electron microscopy demonstrates that mutant respiratory epithelial cilia are ultrastructurally normal, but video microscopic analysis shows that their beat frequency is lower than that of wild-type cilia."]; hydrocephalus and sinusitis
  [source: PMID:21715716 "Mice homozygous for the mutation big giant head (bgh) have several abnormalities commonly associated with PCD, including hydrocephalus, male infertility, and sinusitis."] (abstract only).
- Germ-cell-specific knockout: head shaping also fails [source: PMID:28619825 "In addition to defects in sperm tail development, we observed a duplication of the basal body and failure in manchette migration resulting in an abnormal head shape."].
- Pig immotile short-tail sperm defect: sperm-specific [source: PMID:16549801 "This disease specifically affects the axoneme structure of sperm flagella, whereas cilia in other tissues appear unaffected."] because the insertion disrupts a testis-predominant exon.
- Double mutants with other central-pair genes abort spermiogenesis
  [source: PMID:32704025 "Spermiogenesis is aborted in double homozygotes, with an absence of mature flagella on elongating spermatids and epididymal sperm."].

Reading: SPEF2 acts in elongating spermatids (mouse steps 9-16), at two places. In the
manchette/Golgi it is on the delivery route for tail components (IFT20), and in the
growing flagellum it is a central-apparatus component. Human sperm without SPEF2 have
short, absent, coiled or bent flagella with missing central pair (9+0) and disordered
mitochondrial sheath; these are assembly defects, not a motility-only defect. In airway
cilia the same loss leaves a 9+2 axoneme that beats abnormally, i.e. there the protein is
a functional part of an axoneme that is built without it.

## Other phenotypes

- Bone: [source: PMID:29339787 "In Spef2 KO mice, long bones (tibia and femur) were shorter compared to wild type, and X-ray analysis revealed reduced bone mineral content."],
  [source: PMID:29339787 "Furthermore, we showed that the in vitro differentiation of osteoblasts isolated from Spef2 KO animals was compromised."] (full text). Mechanism unknown;
  possibly through cilia.
- Hydrocephalus and sinusitis in bgh mice are consequences of impaired motile-cilium
  function (ependymal flow, mucociliary clearance), not evidence of a morphogenetic role.

## Annotation review decisions (summary)

- Mouse-derived ISS process rows all trace to the bgh paper PMID:21715716 (QuickGO,
  Q8C9J3: IMP rows for GO:0003351, GO:0007283, GO:0007288, GO:0048705, GO:0048854,
  GO:0060541). Brain morphogenesis and respiratory system development are phenotype
  read-outs of ciliary dysmotility and are marked over-annotated; skeletal system
  morphogenesis is kept as non-core because an independent knockout study supports a bone
  phenotype.
- `GO:0005576 extracellular region` is a logical inference from the process term
  GO:0003351 (GO_REF:0000108). SPEF2 is an intracellular axonemal and manchette protein;
  the inference is wrong for the gene product and is removed.
- Cytoplasm rows: eukaryote cytoplasm policy; Golgi apparatus is kept, so cytoplasm is
  TOO_GENERAL.
- The PANTHER tree (PTHR14919, node PTN002686642 at Euteleostomi) has the mouse seed as a
  one-to-one ortholog and no duplication on the path; no IBA row is overruled. No PAINT
  loss on the lineage (`just paint-losses human SPEF2`).
- A NEW cellular-component row, GO:1990716 axonemal central apparatus, is proposed (ISS
  from Chlamydomonas Cpc1 structure plus the human HYDIN-dependence data). Comparator
  check (QuickGO, term id queried directly): see the note in the review row.
- No NEW rows are proposed for the three other terms used in `core_functions` that GOA does
  not carry (GO:0005198 structural molecule activity, GO:0030674 protein-macromolecule
  adaptor activity, GO:1990953 intramanchette transport), so `just validate` reports them as
  "not reflected in existing_annotations". The structural role is an inference from the
  Chlamydomonas structure, the adaptor role is called "possible" by its own authors, and
  intramanchette transport is carried in GOA by very few genes (mouse Spag17 and Cep131 in
  the QuickGO query made for this review); none of these meets the bar for adding an
  annotation that curators have not made.

## Modules

Existing cilium modules (`modules/cilium_lifecycle.yaml`,
`modules/intraflagellar_transport.yaml`, `modules/intraflagellar_transport_core.yaml`,
`modules/primary_cilium_life_cycle.yaml`, `modules/ciliary_transition_zone.yaml`) do not
model the motile axoneme; `cilium_lifecycle` lists "the motile axoneme (outer and inner
dynein arms, radial spokes, central pair)" among parts not yet modelled. SPEF2 is not an
IFT train subunit (it binds IFT20 in the spermatid cytoplasm/manchette, upstream of the
flagellum), so it does not belong in the IFT modules. It would be a part of a future
axonemal central apparatus (C1b projection) module, with HYDIN, CFAP221, CFAP54 and
SPAG6/SPAG16/SPAG17. No module was edited.

## Open questions

- Is the adenylate-kinase-like P-loop region of mammalian SPEF2 catalytically active?
- Why does loss of SPEF2 remove the whole central pair in sperm (9+0) but leave a 9+2
  axoneme in airway cilia? Isoform usage (long testis transcripts) is the usual
  explanation but has not been tested directly.
- Is the manchette/dynein-1 linker role separable from the axonemal role (separation of
  function alleles)?
