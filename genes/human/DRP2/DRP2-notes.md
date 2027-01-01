# DRP2 (Q13474) — research notes

Human dystrophin-related protein 2. UniProt Q13474, 957 aa, 107,962 Da (read off the
`SQ   SEQUENCE   957 AA;  107962 MW;` line of `DRP2-uniprot.txt`, not from a paper abstract),
reviewed, protein existence 1, gene on Xq22. Two annotated isoforms: Q13474-1 (displayed) and
Q13474-2 (VSP_042662, residues 1–78 missing); nothing isoform-specific is known.

Domain layout from the UniProt feature table: Spectrin repeat 1 (102–179), Spectrin repeat 2
(231–337), WW domain (358–383), **degenerate** ZZ-type zinc finger (605–661), disordered
low-complexity tail (877–923). Two phosphosites (Ser748, Thr910) carried by similarity from mouse
Q05AA6. This is the architecture of the short dystrophin isoform Dp116 minus the actin-binding
head — i.e. a C-terminal scaffolding module with no catalytic domain.

## Why this gene is in the batch

`DRP2-goa.tsv` carries **15 rows over 10 distinct terms** and **no positive experimental row**:
4 IBA (`GO_REF:0000033`), 8 IEA (3 × `GO_REF:0000120`, 2 × `GO_REF:0000002`, 1 ×
`GO_REF:0000044`, 2 × `GO_REF:0000107`), 2 ISS (`GO_REF:0000024`) and 1 TAS (PMID:8640231,
assigned by PINC). **Six of the fifteen** trace to rat Drp2 `UniProtKB:Q9EPA0` and **one** to
mouse Drp2 `UniProtKB:Q05AA6` (counted in the gene's own GOA file). The whole GOA picture of this
gene is therefore a rodent picture plus one 1996 cloning paper — and, as set out below, the rodent
picture that got propagated is the *brain* one, while the rodent and human picture that did not
get propagated at all is the *Schwann cell* one.

## Key literature

### Human, direct

- **"Absence of Dystrophin Related Protein-2 disrupts Cajal bands in a patient with Charcot-Marie-Tooth disease" (PMID:26227883) (** Brennan et al. 2015, Neuromusc Disord) (**)** — the single
  most informative paper on the human protein; **full text cached**. Hemizygous nonsense
  c.805C>T (Q269*). Localisation in healthy human skin: *"Immunofluorescence studies revealed a
  lack of DRP2 staining in all myelinated nerves obtained from the skin biopsies of our patient
  whereas in healthy controls we consistently observed a patchy pattern of DRP2 immunofluorescence
  which appears to overly the myelin sheath"*, with two independent antibodies (exon-4 peptide
  2222 and C-terminal 2164) and three controls. Ultrastructure: *"No distinct abaxonal appositions
  were observed in the patient, with most myelinated axons demonstrating a circumferential band of
  Schwann cell cytoplasm surrounding the abaxonal myelin"*, against *"In contrast, abaxonal
  appositions were readily identified in healthy control dermal nerves"*. Internodal length was
  **normal** (mean 89.52 µm, comparable to published controls), α/β-dystroglycan staining was
  unchanged, and α-tubulin staining was unchanged — so the lesion is the apposition/Cajal band
  architecture, not myelin formation, not the dystroglycan subunits, not the microtubule network.
- **[PMID:29473052** Roda et al. 2018, Neurol Genet**]** — second human patient, novel hemizygous
  c.1039C>T (Q347*), **full text cached**. Sural-nerve EM: *"prominent variability in myelin
  thickness with many thinly myelinated fibers and some abnormally thick myelinated fibers"* and
  *"many fibers with delamination of myelin, occasional Cajal bands, rare tomaculae, rare active
  demyelination, and rare miniature onion bulbs indicative of prior demyelination and attempted
  remyelination"*. Also the source of the protein length used above: *"a 957 amino acid protein"*.
- **[PMID:38513194** Sivera et al. 2024, Neurology**]** — nine patients, seven Spanish families,
  four likely-pathogenic truncating variants; abstract only. *"Immunostaining in intradermal nerve
  fibers demonstrated the absence of DRP2 and electron microscopy revealed abnormal myelin
  thickness that was also detectable in the sural nerve sections."* X-linked: *"men harboring
  hemizygous DRP2 variants presented with an intermediate form of CMT, whereas heterozygous women
  were asymptomatic"*. Onset 36.6 ± 16 years.
- [PMID:43213903 Klimova et al. 2026, Front Genet] — a first-intron donor-site variant
  (c.-167+1G>T) with RNA and luciferase evidence of reduced *DRP2* expression, in a patient with
  distal motor neuropathy. Expression-level mechanism rather than protein truncation; not used for
  any annotation here, but it is further human loss-of-function support for the same phenotype.
- [PMID:8640231 Roberts et al. 1996] — the cloning paper, abstract only. All it reports about
  localisation or function is expression: *"It is expressed principally in the brain and spinal
  cord, and is similar in overall structure to the Dp116 dystrophin isoform."* UniProt's
  TISSUE SPECIFICITY line (*"Detected in fetal brain."*, ECO:0000269) is keyed to this paper.
  **No developmental assay is reported in the abstract.** This matters because the one TAS row on
  the gene cites exactly this paper for `GO:0007417` central nervous system development.

### Rodent, the real mechanism

- **[PMID:11430802** Sherman et al. 2001, Neuron**]** — mouse; abstract only. *"Here we
  characterize a dystroglycan-dystrophin-related protein 2 (DRP2) complex at the surface of
  myelin-forming Schwann cells."* *"The complex is clustered by the interaction of DRP2 with
  L-periaxin, a homodimeric PDZ domain-containing protein."* *"In the absence of L-periaxin, DRP2
  is mislocalized and depleted, although other dystrophin family proteins are unaffected."*
  Closing inference: *"Hence, the DRP2-dystroglycan complex likely has a distinct function in the
  terminal stages of PNS myelinogenesis, possibly in the regulation of myelin thickness."*
  Mouse Drp2 Q05AA6 carries its only experimental rows from this paper: `GO:0005515` IPI with
  `PR:O55103` (periaxin) and `PR:Q62165` (dystroglycan), and `GO:0005886` IDA (MGI).
- **[PMID:22764250** Sherman et al. 2012, J Neurosci**]** — the Drp2-null mouse; abstract only
  (PMC3400949 has no downloadable PDF in this environment). *"These appositions contain a
  dystroglycan complex that includes periaxin and dystrophin-related protein 2 (Drp2)."* *"We show
  that periaxin and Drp2 are not only both required to form appositions, but they must also
  interact."* *"Drp2-null Schwann cells have disrupted appositions and Cajal bands, and they
  undergo focal hypermyelination and concomitant demyelination."* Crucially: *"Nevertheless, they
  do not have the short internodal lengths and associated reduced nerve conduction velocity seen
  in the absence of periaxin"*, and the conclusion *"We conclude that the primary role of the
  dystroglycan complex in appositions is to stabilize and limit the radial growth of myelin."*
- **[PMID:23152929** Fuhrmann-Stroissnigg et al. 2012, PLoS One**]** — not about DRP2, but it is
  the one **cached full text** with a mouse DRP2 localisation statement in Results: *"During
  postnatal development and in the adult, DRP2 was expressed in characteristic clusters at the
  abaxonal Schwann cell membrane"*, and in Discussion that MAP1B loss did not *"alter the
  characteristic organization of DRP2 in clusters at the abaxonal Schwann cell membrane"*.
  This is the `GO:0005886` EXP row on mouse Q05AA6.
- **[PMID:11083927** Roberts & Sheng 2000, Mol Cell Neurosci**]** — **rat** brain, abstract only.
  *"The DRP2 protein is associated with brain membrane fractions and highly enriched in the
  postsynaptic density."* *"Immunohistochemistry shows DRP2 to be widely distributed in a punctate
  pattern on neuronal dendrites and in neuropil, with particular concentration in regions of the
  brain involved in cholinergic synaptic transmission."* The functional claim is explicitly
  speculative: *"our findings may suggest a role for DRP2 in the organization of central
  cholinergic synapses"*. **Every CNS/synaptic row on human DRP2 descends from this one paper.**
- [PMID:9245586 Dixon et al. 1997, J Mol Biol] — mouse *Drp2* transcript survey by RT-PCR and in
  situ hybridisation; expression only, abstract only.

### Not used for annotation

- [source: PMID:40360616 "DRP2 promotes EMT ... for LUAD treatment"] (Chen et al. 2025, Sci Rep) — full
  text cached; **internally contradictory and low quality**, see the Affinage section below. The
  title and every Results paragraph say DRP2 *promotes* EMT and that knockdown *inhibits*
  migration, invasion and the G1→S transition; the abstract says the opposite (*"DRP2 knockdown
  accelerated LUAD progression via the EMT pathway"*). The paper also puts the gene on *"the Xp22
  region"* (it is Xq22), renders dystroglycan as "gluconic anhydride", and reports *"an elevated
  expression pattern of DRP2 in bronchial epithelial cells (exemplified by BEAS-2B) compared to
  NSCLC cell lines"* two sections after concluding that DRP2 is overexpressed in LUAD. Nothing
  here is annotatable, in either direction.
- [PMID:41122306, 2025, Clin Med Insights Case Rep] — *DRP2* variant in two consanguineous
  patients with autism. A two-patient case report with no functional work; noted only because
  PMID:29473052's introduction refers to an autism association.

## Evidence for and against each annotated claim

| Term | Rows | Verdict | Why |
|---|---|---|---|
| GO:0005886 plasma membrane | IBA (is_active_in), IEA (located_in) | ACCEPT ×2 | Peripheral membrane protein on the Schwann cell surface; mouse IDA (PMID:11430802) and EXP (PMID:23152929); human IF on myelinated dermal nerves (PMID:26227883). |
| GO:0060090 molecular adaptor activity | IBA | ACCEPT | The protein's actual job: it clusters β-dystroglycan with L-periaxin and has no catalytic domain. |
| GO:0016010 dystrophin-associated glycoprotein complex | IBA | ACCEPT | Named complex in UniProt SUBUNIT; mouse IPI with both partners. |
| GO:0014069 postsynaptic density | IEA, ISS | KEEP_AS_NON_CORE ×2 | Rat donor Q9EPA0 genuinely carries it (SynGO, 3 × IDA + 1 × IEP, PMID:11083927); real but peripheral to the Schwann-cell function and unverified in human. |
| GO:0030425 dendrite | IEA | KEEP_AS_NON_CORE | Rat donor carries it by IDA (RGD, same paper). |
| GO:0043204 perikaryon | IEA (SL-0197), ISS | KEEP_AS_NON_CORE ×2 | Rat donor carries it by EXP (UniProt, same paper); the abstract does not itself name the perikaryon. |
| GO:0008270 zinc ion binding | IEA (IPR000433) | KEEP_AS_NON_CORE | ZZ finger present but UniProt calls it degenerate; no metal measured in any species. |
| GO:0007417 central nervous system development | IEA (IPR017433), TAS | MARK_AS_OVER_ANNOTATED ×2 | Rests on CNS *expression*, not on any developmental assay; human hemizygous nulls have a peripheral neuropathy with normal cognition. |
| GO:0050808 synapse organization | IBA, IEA | MARK_AS_OVER_ANNOTATED ×2 | Whole chain traces to the rat RGD IMP on PMID:11083927, whose own abstract only speculates. |
| GO:0098978 glutamatergic synapse | IEA | MARK_AS_OVER_ANNOTATED | SynGO assigned a neurotransmitter identity the paper does not assay; the paper's own emphasis is *cholinergic*. |

### The CNS-development rows

Both rows assert `involved_in GO:0007417`, and both rest on expression. The TAS cites
PMID:8640231, which reports brain/spinal-cord expression and structural similarity to Dp116 and
nothing else in its abstract. The IEA comes from `InterPro:IPR017433` "Dystrophin-related_2" —
the DRP2-family signature itself — so the InterPro2GO mapping asserts that membership of this
family *is* involvement in CNS development. The same mapping puts the same row on rat Q9EPA0 and
mouse Q05AA6, confirming it is family-level and not entry-level. Against it: every functional
observation in any species is in **peripheral** nerve (Schwann cells), and the human hemizygous
nulls in PMID:26227883, PMID:29473052 and PMID:38513194 present with late-onset length-dependent
peripheral neuropathy with explicitly normal cognition. That is not a CNS-development phenotype.
Neither row is REMOVEd: CNS expression is real and the mapping is not demonstrably false, but the
`involved_in` claim is an over-annotation, and both the InterPro mapping and the PINC TAS are
filed as structured source defects (as `CHECK` queries, since neither full text was read).

### The synapse-organization chain

Four rows across three terms descend from one rat paper:

1. RGD made `GO:0050808` **IMP** on rat Q9EPA0 from PMID:11083927 (verified in QuickGO; assigner
   RGD, not MGI). The cached abstract describes Westerns, subcellular fractionation and
   immunohistochemistry — no perturbation — and ends with *"may suggest a role"*. An IMP cannot be
   read off that abstract, but the full text is not cached, so this is filed as a `CHECK` query at
   `SUSPECTED` confidence, not as a deletion.
2. GO_Central propagated it to human and mouse as IBA at node `PANTHER:PTN002641111`, with the rat
   gene (`RGD:621750`) as the only non-node seed.
3. Ensembl Compara re-transferred the rat row to human as `GO_REF:0000107` IEA.
4. SynGO independently annotated the same paper to `GO:0014069` (3 × IDA + 1 × IEP) and
   `GO:0098978` (3 × IDA + 1 × IEP) on the rat entry, and Ensembl transferred the latter to human.

The localisation half of that chain is sound: a PSD fraction enriched in DRP2 and punctate
dendritic staining are what the paper reports, and the PSD, dendrite and perikaryon rows are kept
(non-core). The two halves that are not sound are the *process* claim (`GO:0050808`) and the
*neurotransmitter identity* (`GO:0098978`). `GO:0014069` and `GO:0098978` are **not** parent and
child — both sit under `GO:0045202` synapse, with `GO:0014069` reached via
`GO:0098794` postsynapse / `GO:0099572` postsynaptic specialization (QuickGO ancestry, checked) —
so keeping one and faulting the other is coherent rather than contradictory. The distinction is
that a biochemical PSD preparation demonstrates the structure but says nothing about which
transmitter the synapse uses, and the only transmitter the paper names is acetylcholine.

### Zinc

The ZZ-type finger is annotated `FT ZN_FING 605..661 /note="ZZ-type; degenerate"` with four
Zn(2+) `BINDING` sites (610, 613, 634, 637) from `PROSITE-ProRule:PRU00228`. Reading the residues
off the sequence in `DRP2-uniprot.txt`: positions 605–661 are
`KHQTKCSICRQCPIKGFRYRSLKQFNVDICQTCFLTGRASKGNKLHYPIMEYYTPTT`, with cysteines at 610, 613, 616,
634 and 637 and histidines at 606 and 650. So the region retains two CxxC pairs — one complete
C4 site — where dystrophin's intact ZZ domain supports two zinc sites. Zinc binding is therefore
plausible for one site and is not contradicted, but **no metal has been measured for DRP2 in any
species**, and the claim rests entirely on the signature. Kept as non-core rather than accepted or
marked over-annotated, with the degeneracy stated.

## PANTHER / propagation audit

`data.pantherdb.org` is blocked in this environment, so `just phylo` could not be run and there is
no `DRP2-phylo.yaml`. `interpro/panther/PTHR12268/` holds **only** `PTHR12268-metadata.yaml`:
there is no `PTHR12268-paint.tsv` (the real PAINT export) and no `PTHR12268-entries.csv`
(the representative-entry subset), so neither the node placement nor the seed list could be
checked against PAINT, and the `missing_tree_evidence` warning on the overruled IBA row is
expected. The three nodes cited on this gene are `PTN000263007` (plasma membrane + molecular
adaptor activity), `PTN000937183` (DGC) and `PTN002641111` (synapse organization).

Two WITH/FROM accessions were resolved against the EBI proteins API: `UniProtKB:P11532` is human
dystrophin (DMD) and `UniProtKB:P46939` is human utrophin (UTRN). The MGI, RGD, WB and ZFIN
identifiers on these rows could **not** be resolved here — alliancegenome.org is refused by this
environment's network settings and QuickGO does not serve MOD gene identifiers as gene products —
so no gene symbol is asserted for any of them anywhere in the review.

The declared family is itself worth noting: UniProt places Q13474 in `PTHR12268`, whose PANTHER
name is "KCMF1 and Dystrophin" and which integrates into `IPR050774` "KCMF1/Dystrophin". That is a
heterogeneous family lumping ZZ-domain E3 ligases with the dystrophin clade, which is the likely
route by which a ZZ-finger zinc-binding mapping reaches this entry. (The family description in
that metadata file is flagged `llm: true, checked: false`, so it is not cited as evidence.)

## Curation gaps found

1. **Neither mouse nor rat Drp2 carries any myelination term.** Enumerating all annotations in
   QuickGO (mouse Q05AA6: 29 rows; rat Q9EPA0: 23 rows — exact-term counts, every row inspected,
   not descendant-inclusive totals) returns nothing under `GO:0042552` myelination, for the exact
   term or any descendant. Yet the Drp2-null mouse phenotype (PMID:22764250) is the canonical
   Cajal-band/myelin-thickness phenotype. The comparator check settles that this is a gap and not
   a convention: **mouse periaxin O55103 carries `GO:0032287` peripheral nervous system myelin
   maintenance by IMP (PMID:10839370, UniProt) and `GO:0032290` PNS myelin formation by IMP**, and
   human PRX Q9BXM0 carries `GO:0032287` by IBA. The query returns positives, so the absence on
   Drp2 is real rather than an artefact of a malformed query. The same term is proposed as a NEW
   row for human DRP2 in this review, on human evidence; the rodent omission is a curation gap for
   MGI/RGD and is recorded here and in `suggested_questions`, not as a `knowledge_gaps` entry.
2. **No GO term exists for the abaxonal apposition or for the Cajal band.** Searching QuickGO for
   "Cajal band" returns only I band, A band, M band, septin band, preprophase band and Cajal body.
   The nearest existing terms are `GO:0035748` myelin sheath abaxonal region (used here) and
   `GO:0035750` protein localization to myelin sheath abaxonal region. A child of `GO:0035748` for
   the adhesion zone itself is proposed in `proposed_new_terms`.
3. **`GO:0035750` is probably true of DRP2 but was not asserted here.** UniProt states *"Required
   for normal PRX location at appositions between the abaxonal surface of the myelin sheath and the
   Schwann cell plasma membrane."* by similarity from mouse Q05AA6, which is exactly that term's
   definition. The primary evidence is in PMID:22764250, whose full text is not cached, and the
   direction shown in the cached abstracts is the reverse one (periaxin is required for DRP2
   localisation, PMID:11430802). Left as a question rather than a NEW row.
4. The two Reactome pathways on the UniProt record, `R-HSA-9619665` (EGR2 and SOX10-mediated
   initiation of Schwann cell myelination) and `R-HSA-9913351` (Formation of the
   dystrophin-glycoprotein complex), have **no cached entry** under `reactome/`, so nothing is
   quoted from them. Neither appears as a GOA row on this gene, so no row depends on them.

## The Affinage record

`DRP2-deep-research-affinage.md` is broadly right about the mechanism and is cited in the review
for the periaxin-DRP2-dystroglycan complex. Four defects, all filed as structured
`source_defects`:

1. **`GO:0005654` nucleoplasm** appears in the record's `localization` field. Nothing in any of
   the six papers it cites, in UniProt, or in GOA places DRP2 in the nucleus or nucleoplasm, and
   none of its own dated findings mentions a nuclear observation. Unsupported.
2. **The LUAD finding is inverted.** The record reports *"DRP2 knockdown in LUAD cells accelerated
   cancer progression via the EMT pathway"* and its narrative promotes that to *"places DRP2 as a
   restraint on lung adenocarcinoma progression"*. PMID:40360616 is titled "DRP2 **promotes** EMT"
   and its Results report that knockdown *reduced* migration, invasion and S-phase entry. The
   error originates in the paper's own abstract, which contradicts its title and Results; the
   record copied it, and then built a narrative claim on it that the paper never makes.
3. **No finding carries a species label.** The PSD/dendrite finding is rat (the paper's own title
   says so), the Cajal band finding is mouse, and both are written as statements about DRP2 with
   no organism given, in a record whose narrative opens on the human protein. For a gene where
   six of fifteen GOA rows are rodent transfers, that is the provenance that matters most.
4. **Reactome grounding is uninformative.** `R-HSA-1266738` Developmental Biology and
   `R-HSA-1643685` Disease are top-level Reactome buckets. The record omits the two
   DRP2-specific pathways that UniProt itself cross-references.

Credit where due: the record's `complexes: periaxin-DRP2-dystroglycan complex`, its `partners: PRX, DAG1`
and its `molecular_activity: GO:0060090 molecular adaptor activity` are all correct and agree with
the verdicts reached here independently, and its 2012 and 2024 findings are accurate summaries.

## Open questions

- What does DRP2 *do* molecularly beyond bridging β-dystroglycan and periaxin? The adaptor role is
  established at the level of "both partners are required and must interact"; no interface has
  been mapped, no affinity measured, and the roles of the two spectrin repeats, the WW domain and
  the degenerate ZZ finger are untested.
- Does the ZZ region bind zinc at all?
- Is the rat PSD localisation a real second site of action, or a brain-specific pool with no
  function? Human hemizygous nulls have normal cognition, which argues against a major CNS role
  but does not exclude one.
- What is the function of Cajal bands themselves? PMID:26227883 notes *"As yet the function of
  Cajal bands has not been determined"* and its own tubulin result argues against the historical
  nutritive/microtubule-transport proposal.
