# VSV L (large polymerase) — curation notes

UniProt: **P03523** (POLN_VSIVA), *Vesicular stomatitis Indiana virus* (strain San Juan), NCBI taxon 11285 (strain-level; entry taxon shown below). Gene name `L`. PE 1 (evidence at protein level). Length 2109 aa. Single multifunctional non-structural enzyme (not a cleaved polyprotein), so no `functional_isoforms` are needed.

## What this protein is

The L protein of VSV is the catalytic subunit of the viral RNA-dependent RNA polymerase. With its non-catalytic cofactor P it synthesises all viral RNA (replicase + transcriptase), and it additionally carries out **all three cap-forming/cap-methylating reactions** on viral mRNA in its accessory domains: a GDP polyribonucleotidyltransferase (PRNTase) that builds the cap, and the two cap methyltransferase activities (ribose 2'-O then guanine-N7), plus a GTPase that generates the GDP acceptor.

Key point for this review: VSV (a non-segmented negative-strand / Mononegavirales virus) caps by a **PRNTase mechanism** that is mechanistically distinct from the eukaryotic/host mRNA guanylyltransferase (GO:0004484). In the host enzyme GTP is the donor (GMP transferred onto ppRNA). In VSV L the **5'-triphosphorylated nascent RNA (pppRNA) is the donor** and **GDP is the acceptor**: a covalent L–pRNA (enzyme–pRNA) intermediate forms, and pRNA is transferred onto GDP to make the GpppA-RNA cap. This is RHEA:65436 / EC 2.7.7.88.

> UniProt P03523 CC CATALYTIC ACTIVITY (verbatim):
> "Reaction=a 5'-end triphospho-adenylyl-adenylyl-cytidylyl-adenosine in mRNA + GDP + H(+) = a 5'-end (5'-triphosphoguanosine)-adenylyl-adenylyl-cytidylyl-adenosine in mRNA + diphosphate; Xref=Rhea:RHEA:65436 ... EC=2.7.7.88; Evidence={ECO:0000269|PubMed:18003731, ECO:0000269|PubMed:26602696, ECO:0000269|PubMed:28053102}"

Experimental support for this reaction on VSV L specifically:

- [source: PMID:26602696 "We performed site-directed mutagenesis of the L protein of vesicular stomatitis virus (VSV, a prototypic NNS RNA virus) to examine participation of these motifs in mRNA capping."] — identifies the PRNTase active-site motifs (A–E) in VSV L and shows they are required for the covalent L–pRNA intermediate "but not for the GTPase activity that generates GDP (pRNA acceptor)".
- [PMID:28053102] — "5'-Phospho-RNA Acceptor Specificity of GDP Polyribonucleotidyltransferase of Vesicular Stomatitis Virus in mRNA Capping" (Ogino & Ogino 2017); gives KM=0.031 uM for the GDP PRNTase (from the UniProt BIOPHYSICOCHEMICAL PROPERTIES block).
- [PMID:18003731] — conserved motif V in region V of the L proteins of NNS RNA viruses "essential for mRNA capping".

The separate GTPase (RHEA:19669, GTP + H2O = GDP + Pi) that produces the GDP acceptor is annotated GO:0003924 GTPase activity (EXP, PMID:19710136) in GOA, and that row is correct and kept.

## Gap check (go-ontology master snapshot)

Snapshot: `/tmp/.../go-edit.obo`, a read-only copy of origin/master commit **1fa35227b (2026-12-08)**.

Queries over the snapshot:

| Query | Hits | Interpretation |
|---|---|---|
| `grep -c "RHEA:65436"` | 0 | no GO term carries this reaction |
| `grep "2.7.7.88"` | 0 | no GO term carries EC 2.7.7.88 |
| `grep -i "polyribonucleotidyl"` | 0 | no PRNTase term by name |
| `grep -i "PRNTase"` | 0 | none |
| POSITIVE CONTROL `grep "id: GO:0004484"` | 1 (mRNA guanylyltransferase activity) | query mechanism works; the host-type capping term exists but is the wrong mechanism (GTP donor) |
| broader term `grep "id: GO:0016779"` | 1 (nucleotidyltransferase activity) | the SSSOM-designated broad parent exists |

Conclusion: **no GO MF term exists for GDP polyribonucleotidyltransferase (PRNTase, RHEA:65436, EC 2.7.7.88)**. This confirms the `sssom:NoTermFound` row in `projects/RHEA/rhea2go.sssom.yaml` (lines 3108-3121). GO:0004484 mRNA guanylyltransferase activity is NOT a substitute: it is the GTP-donor host mechanism, explicitly distinguished in the SSSOM comment and in UniProt's separate reaction lines.

## Proposed new term

**GDP polyribonucleotidyltransferase activity** (follows the SSSOM proposed name).
- Definition (same direction as RHEA:65436): Catalysis of the reaction: a 5'-end triphospho-adenylyl-adenylyl-cytidylyl-adenosine in mRNA + GDP + H(+) = a 5'-end (5'-triphosphoguanosine)-adenylyl-adenylyl-cytidylyl-adenosine in mRNA + diphosphate. The 5'-triphosphorylated RNA is the nucleotidyl donor (transferred via a covalent enzyme–pRNA intermediate) and GDP is the acceptor, forming the GpppN cap; EC 2.7.7.88.
- exactMatch RHEA:65436; proposed_parent **GO:0016779 nucleotidyltransferase activity** (verified in snapshot: GO:0016779 exists; the host-mechanism sibling GO:0004484 is_a GO:0008192 RNA guanylyltransferase activity is_a GO:0016779, so placing the PRNTase term directly under GO:0016779 keeps it beside the capping nucleotidyltransferases). broadMatch GO:0016779 is also staged in the SSSOM.
- Naming note: Rhea/ChEBI write the acceptor-RNA participant as "a 5'-end triphospho-adenylyl-adenylyl-cytidylyl-adenosine in mRNA" (the VSV consensus start), whereas UniProt's PRNTase alt-name and the literature call the activity "GDP polyribonucleotidyltransferase". The proposed name follows the enzyme nomenclature; the definition follows the Rhea participants.

## Annotation review summary

24 GOA rows (20 IEA, 1 EXP GTPase, 1 EXP host cytoplasm, 1 IPI protein binding, 1 IDA negative-strand viral RNA replication).

Decisions of note:
- **GO:0016779 nucleotidyltransferase activity** (IEA, UniProtKB-KW:KW-0548 Nucleotidyltransferase): MODIFY → proposed NTR "GDP polyribonucleotidyltransferase activity". This generic keyword-based term is the broad parent the SSSOM designates for RHEA:65436, and VSV L performs the PRNTase reaction experimentally; refine it to the specific activity. (The protein also has RdRp activity, itself a nucleotidyltransferase, annotated separately at GO:0003968/GO:0034062 — those are kept.)
- **GO:0004482 mRNA 5'-cap (guanine-N7-)-methyltransferase activity** (IEA, EC2GO GO_REF:0000002): ACCEPT. Unlike alphavirus nsP1 (which methylates free GTP), VSV L methylates the **assembled cap** (RHEA:65440 in the record, on capped mRNA), so the cap-N7-MTase term is the correct one here. (This is why the RHEA:46948 free-GTP-N7 proposal does NOT apply to VSV.)
- **GO:0062105 RNA 2'-O-methyltransferase activity** (IEA, GO_REF:0000116 RHEA mapping): ACCEPT — the ribose 2'-O MTase (RHEA:65380) is experimentally shown (PubMed:19710136, PubMed:16227259).
- **GO:0003924 GTPase activity** EXP PMID:19710136: ACCEPT (generates the GDP acceptor; RHEA:19669 in record).
- **GO:0005515 protein binding** IPI PMID:2845648: REMOVE under the protein-binding policy (uninformative bare GO:0005515). The L–P interaction is captured elsewhere/by SUBUNIT.
- Generic transferase/catalytic/hydrolase (GO:0016740, GO:0003824, GO:0016787) IEA keyword rows: these are ancestors already entailed by more specific asserted terms; MODIFY/TOO_GENERAL handled per the rules in the YAML.

## Related reviews consulted

- `genes/SINDV/P03316` (Sindbis structural polyprotein) — uses `functional_isoforms` / CLEAVAGE_PRODUCT pattern; not directly relevant to L (L is a single chain). No existing repo review proposes a PRNTase or GTP-N7-MTase term (grep of genes/ and modules/).

## Provenance / caveats

- Deep research: `just deep-research VSIVA L --provider perplexity` is unavailable in this environment; `--provider asta` succeeded (`L-deep-research-asta.md`, corpus retrieval). Primary evidence in this review is taken from the UniProt record and the cached abstracts (full text of the Ogino/Whelan capping papers is not available from PMC: `full_text_available: false`).
