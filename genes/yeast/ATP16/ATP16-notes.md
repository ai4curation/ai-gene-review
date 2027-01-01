# ATP16 (Saccharomyces cerevisiae) Curation Notes — Batch 60 (`PANTHER:PTHR13822`)

## Gene & Orthology Summary
- **Symbol / Systematic / SGD / UniProt**: `ATP16` (`YDL004W`), `SGD:S000002162`, `UniProtKB:Q12165` (`SV=1`, 160 aa).
- **PANTHER Family / Subfamily**: `PANTHER:PTHR13822` (*`ATP SYNTHASE DELTA/EPSILON CHAIN`*), `PTHR13822:SF7` (*`ATP SYNTHASE SUBUNIT DELTA, MITOCHONDRIAL`*).
- **Sequence & Structural Architecture**:
  - Synthesized as a 160-residue precursor with an experimentally sequenced 22-residue N-terminal mitochondrial presequence (`1-22`), yielding the 138-residue mature delta subunit (`23-160`, 14,555 Da) [PMID:8026496].
  - Directly resolved in X-ray crystal structures of yeast F1-ATPase (`PMID:17082766`, PDB `2HLD`) and F1-c10 subcomplexes (`PMID:10576729`, PDB `2XOK`, `3ZIA`) and cryo-EM reconstructions of intact yeast F1Fo-ATP synthase (`PMID:18722382`, PDB `6CP6`, `7TJY`).
  - Forms the foot of the F1 central stalk together with Atp3p (gamma) and supernumerary Atp15p (mitochondrial epsilon), making extensive contacts with the interhelical loops of 6-7 subunits of the 10-mer Fo c-ring (Atp9p) [PMID:10576729; PMID:17082766].
  - Strictly retains the Fo c-ring coupling loop (`His67`/`Pro69` in `66-NHVPT-70`, corresponding to `P30049:His73/Pro75`) and the beta-sandwich hydrophobic core residues (`Pro76` and `Val99`, corresponding to `P30049:Pro82` and `Val106`), while lacking the bacterial `atpC` C-terminal `I(L)DXXRA` regulatory ATP-binding motif (`118-FSQENI-123`, `Asn122` at `P0A6E6:Arg94`) [file:interpro/panther/PTHR13822/PTHR13822-bioinformatics/RESULTS.md].
  - Disruption of `ATP16` (`ATP16::URA3`) destabilizes the F1 catalytic sector and triggers 100% cytoplasmic petite (`rho-`/`rho0`) mtDNA loss due to uncoupled Fo proton-leak toxicity upon central-stalk loss [PMID:8026496].

## Provider & Database Source-Defect Audit
1. **SGD Curated Gene Description (`ATP16-deep-research-sgd.md`)**:
   - Accurately identifies Atp16p as the delta subunit of the central stalk of mitochondrial F1Fo ATP synthase and notes its mitochondrial phosphorylation (`PMID:17761666`, `PMID:24769239`), **but** misattributes complex-level F1 translational activation (`"F1 translationally regulates ATP6 and ATP8 expression to achieve a balanced output of ATP synthase genes encoded in nucleus and mitochondria"`) to `ATP16` (`SGD:S000002162`).
   - Primary experimental study Rak & Tzagoloff (2009, `PMID:19841266`) explicitly demonstrated that `atp16` (`delta`) and `atp3` (`gamma`) null strains could not be directly assayed due to 100% `rho-` mtDNA loss, that `atp15` (`epsilon`) mutants with depleted gamma/delta still translate `ATP6`/`ATP8`, and concluded: `"Taken together these results point to soluble α or β subunit alone, the αβ dimer or the α 3 β 3 hexamer as the minimal structural elements of F 1 required for activation of translation."` Recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defect` (`resource: SGD`, `cause: SCOPE_OVER_REACH`).
2. **UniProtKB `Q12165` (`ATP16-uniprot.txt`) `CC:SUBUNIT` Defect**:
   - `CC:SUBUNIT` erroneously uses chloroplastic/bacterial nomenclature (`"F-type ATPases have 2 components, CF(1) - the catalytic core - and CF(0) - the membrane proton channel... CF(0) has three main subunits: a, b and c"`) on yeast **mitochondrial** `ATP16`, contradicting `CC:FUNCTION` directly above (`"F(1) - containing the extramembraneous catalytic core, and F(0) - containing the membrane proton channel"`) and the cited yeast mitochondrial F1-c10 paper (`PMID:10576729`). Recorded as a `CONFIRMED` `WRONG_STATEMENT` `source_defect` (`resource: UNIPROT`).
3. **GOA Row Decisions**:
   - `GO:0045259`, `GO:0015986`, `GO:0046933` (with `CONFIRMED` `WRONG_QUALIFIER` `enables -> contributes_to` on `InterPro:IPR001469`), `GO:0005743`, `GO:0005739` (kept per `projects/ORGANELLES.md`): `ACCEPT`.
   - `GO:0016887` (`ATP hydrolysis activity`, `contributes_to`, `IDA` `PMID:18722382`): `KEEP_AS_NON_CORE` (isolated yeast F1Fo/F1 exhibits coupled rotary ATP hydrolysis in vitro, secondary to physiological `GO:0046933` ATP synthesis).
   - `GO:0016020` (`membrane`, `IEA` `ARBA:ARBA00028763`): `TOO_GENERAL` (subsumed by `GO:0005743` `mitochondrial inner membrane`).
