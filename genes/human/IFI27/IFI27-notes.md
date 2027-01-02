# Human IFI27 / ISG12a (P40305) review notes

Reviewed 2026-12-23 in the inflammasome/pyroptosis batch; IFI27 is the substrate in GO-CAM `639bc18f00000090`
("Isg12a K6-ubiquitination by TRIM21 leading to pyroptosis"), whose other gene, TRIM21, is being reviewed in
parallel. No provider deep-research file existed. PANTHER unreachable: no `IFI27-phylo.yaml`, no node placement
asserted, no IBA row overruled (all three IBA rows have direct human evidence and are ACCEPTed; note the gene
appears among its own PAINT seeds, which is expected, not circular).

## A 122-residue adaptor with four jobs

No catalytic domain; every function is "sit in a membrane and bring two things together", which is why
`GO:0060090` molecular adaptor activity is the molecular function of three of the four core functions.

1. **Mitochondrial apoptosis.** [source: PMID:18330707 "ISG12a enhanced etoposide induced cytochrome c release, Bax activation and loss of mitochondrial membrane potential"], blocked by BCL2 or pan-caspase inhibitor.
2. **Pyroptosis (this batch's reason).** [source: PMID:36426955 "TRIM21 interacts with ISG12a in viral infection and facilitates its translocation into the mitochondria by promoting its ubiquitination, thereby causing caspase 3 activation"] -> caspase-3 cleaves GSDME -> pore. UniProt adds the 'Lys-6' linkage.
3. **Anti-HCV.** [source: PMID:27194766 "Viral NS5A protein is targeted specifically by ISG12a, which mediates NS5A degradation via a ubiquitination-dependent proteasomal pathway"] via SKP2 recruitment; explicitly nonapoptotic.
4. **Nuclear arm.** [source: PMID:22427340 "ISG12 ... inhibits the transcriptional activities of NR4A1 by mediating its Crm1-dependent nuclear export"]; ISG12-deficient mice are protected from neointima formation, and that
   protection is NR4A1-dependent - the genetic interaction the IGI rows cite.

## Judgement calls

- **The localisation conflict.** UniProt states that "Exclusive localizations in either the nucleus or the
  mitochondrion have been reported". Both sets of rows are ACCEPTed where the evidence is direct (nuclear envelope,
  nuclear inner membrane, mitochondrion, mitochondrial membrane); **ER membrane is KEEP_AS_NON_CORE** (one study,
  tagged/ectopic constructs, no function placed there, and multi-pass topology is ECO:0000255 prediction, not assay);
  **mitochondrial outer membrane (Reactome TAS) is KEEP_AS_NON_CORE** because the primary papers resolve only
  "mitochondrial membrane". Raised as a `suggested_questions` entry.
- **GO:0005521 lamin binding (IDA, PMID:22427340): KEEP_AS_NON_CORE, not judged.** The entry is abstract-only and the
  abstract reports the NR4A1 work, not a lamin experiment; the curator read the full text, so the row is kept, with
  the note that no downstream consequence of lamin binding is known.
- **Adaptor-as-scaffold rows ACCEPTed** (GO:0043161, GO:0070936): the protein brings NS5A to SKP2 rather than
  catalysing ubiquitination - scaffold participation. Distinguished in the reasons from the separate fact that
  ISG12a is *itself* ubiquitinated by TRIM21.
- **GO:0060337 type I interferon signalling: KEEP_AS_NON_CORE.** This gene is chiefly an *output* of that pathway
  (ISRE/IRF/STAT elements in its promoter); the row rests on one feedback observation.
- **REMOVE (2):** bare GO:0005515 rows for the HCV polyprotein (P27958) and BCL2 (P10415), both named in the reason
  and both covered by informative terms elsewhere. The informative binding row GO:0061629 (NR4A1) is ACCEPTed.
- **TOO_GENERAL (1):** GO:0016020 membrane - three specific membranes are asserted.

## Validation

`just validate human IFI27` passes; `quote_check`: 202 quotes verified, 0 not found. The three Reactome reference titles were filled
from the cached entries at HEAD (`display_name`); `reactome/` is not materialised in this sparse checkout, so no
Reactome text is quoted.
