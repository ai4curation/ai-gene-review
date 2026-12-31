# nqo1 (Q56222, Thermus thermophilus HB8) notes

Reviewed 2026-11-02 as the reference protein of PANTHER:PTHR43578 for the
bacterial_respiratory_complex_i module. Deep-research providers are unavailable in
this environment (no API keys), so the review rests on the curated UniProt record
and the cached abstract of the peripheral-arm structure paper.

- Nqo1 is the NADH/FMN subunit: "The Nqo1 subunit contains the NADH-binding site and
  the primary electron acceptor FMN." [file:THET8/nqo1/nqo1-uniprot.txt, CC FUNCTION,
  ECO:0000269 PubMed:16469879]
- The acceptor of T. thermophilus NDH-1 is menaquinone [same CC FUNCTION], so the
  ubiquinone-specific GO:0008137 from InterPro2GO is modified to GO:0016655.
- FMN within electron transfer distance of cluster N3 [source: PMID:16469879 "The primary electron acceptor, flavin-mononucleotide, is within electron transfer distance of cluster N3"].
- The ARBA hydrogenase term GO:0016696 (H2 donor) is removed.

## 2026-12-23 RHEA:57888 term request (generic-quinone, proton-pumping NDH-1)

**Reaction.** RHEA:57888, a quinone + NADH + 5 H(+)(in) = a quinol + NAD(+) + 4 H(+)(out). It is staged in `projects/RHEA/rhea2go.sssom.yaml` as `sssom:NoTermFound`, with a broadMatch to GO:0016655. The staged comment says that GO:0008137 is ubiquinone-only and that GO:0050136 is the non-electrogenic reaction.

**Decision: a new generic term is warranted, not "broader than GO:0008137, no term".** The snapshot shows that GO already models the non-electrogenic reaction family as a generic parent with acceptor-specific children:
- GO:0050136 (a quinone, RHEA:46160 exact) is the parent.
- GO:0103036 (menaquinone, RHEA:29235 exact) is_a GO:0050136.
- GO:0120555 (ubiquinone, RHEA:23152 exact) is_a GO:0050136.

The electrogenic side has only the ubiquinone term GO:0008137, so menaquinone-reducing complex I, which includes this enzyme, has no proton-coupled term at all. Leaving RHEA:57888 at broadMatch GO:0016655 would discard the proton coupling that distinguishes complex I. I therefore proposed "NADH dehydrogenase (quinone) (electrogenic) activity", with `skos:exactMatch` to RHEA:57888 and parent GO:0016655. GO:0008137 and the existing menaquinone NTR would become its children.

**ChEBI caveat.** Rhea's "a quinone" in RHEA:57888 (and in RHEA:46160) is CHEBI:132124, 1,4-benzoquinones (OLS). That class strictly excludes naphthoquinones such as menaquinone. However, GO:0050136 already exactMatches RHEA:46160 and narrowMatches the menadione reaction RHEA:69695, so GO reads this participant as "any quinone". I follow that reading and say so in the justification.
- Ubiquinone (CHEBI:16389) is a 1,4-benzoquinone.
- Menaquinones (CHEBI:25185) are naphthoquinones, under CHEBI:36141 quinone.

**Rhea lookups (2026-12-23, rhea-db.org REST, tsv).**
- RHEA:57888 has no EC number.
- RHEA:29091 is the ubiquinone reaction (EC 7.1.1.2).
- RHEA:29099 is "a menaquinone + NADH + 5 H(+)(in) = a menaquinol + NAD(+) + 4 H(+)(out)". I added it as the exactMatch of the existing menaquinone NTR.

**Backer choice: nqo1, not nuoA.**
- E. coli NuoA's UniProt Reaction line for RHEA:57888 is `ECO:0000255|HAMAP-Rule:MF_01394`. The ECO:0000269 citation on that entry (PubMed:15919996) is a membrane-topology proteomics paper, not a reaction assay.
- E. coli complex I reduces ubiquinone ("believed to be ubiquinone"), so the existing GO:0008137 already fits nuoA, and its review accepts GO:0008137.
- Nqo1's UniProt FUNCTION statement carries ECO:0000269 (PubMed:16469879, PubMed:16584177) and names menaquinone as the acceptor. No existing term can describe its complex's reaction, and the review already held the related menaquinone proposal.
- No complex I subunit carries the activity alone, so either backer contributes to it. Nqo1 is the NADH-oxidising entry subunit.

**Gap check.** Run on the go-edit.obo snapshot (go-ontology origin/master 1fa35227b, 2026-12-08), with grep.
- `RHEA:57888`: 0 hits. `RHEA:57889`: 0. `RHEA:29099`: 0.
- `EC:7.1.1.2`: appears only on GO:0008137 (xref exactMatch and synonyms).
- Names containing "electrogenic": GO:0050136, GO:0103036 and GO:0120555, all non-electrogenic.
- Names containing "menaquinone" in the molecular function branch: GO:0103036, and the obsolete malate dehydrogenase (menaquinone).
- **Positive control.** `RHEA:29091` returns GO:0008137 NADH dehydrogenase (ubiquinone) activity, `xref: RHEA:29091 {source="skos:exactMatch"}`.

**Parent check.** GO:0016655 is_a GO:0016651, which is_a GO:0016491 oxidoreductase activity, which is_a GO:0003824. Nothing in that chain would be wrongly inherited. Like GO:0008137, the new term should also be is_a GO:0015453 and GO:0003954, which carry the proton translocation and the EC 7.1.1 translocase class that UniProt gives (EC=7.1.1.-).

**Rows revisited in this review.**
- GO:0008137 (IEA, InterPro2GO, MODIFY): the replacements stay GO:0016655 plus the menaquinone NTR. The generic NTR is not added because it is an ancestor of the menaquinone NTR; the reason explains this. I added a PMID:16584177 quote (newly cached, abstract-only). The WRONG_QUALIFIER source defect is unchanged.
- NEW IC row GO:0022904 respiratory electron transport chain. This gives the core function a process (`directly_involved_in`); it matches the process used in the E. coli NuoF core function.
- The core-function description now says that Nqo1 contributes to the complex-level activity. A suggested question notes that the schema has no slot for a proposed contributes_to term.
- The cellular-component judgement is unchanged: plasma membrane is accepted, as a peripheral subunit on the cytoplasmic side.

**Inconsistencies seen in other complex I reviews (not edited).**
- The E. coli nuo* reviews ACCEPT GO:0008137 rows that have an `enables` qualifier, with a WRONG_QUALIFIER source defect: nuoA IBA/IEA/IMP; nuoB, C, F, G, J, L, M, N IEA; nuoJ and nuoK IMP. The SDHB precedent instead uses a relation-only MODIFY. Nqo1 uses a MODIFY that also changes the term.
- NuoF's core function has GO:0003954 as `molecular_function`, with contributes_to GO:0008137. Nqo1's core function has GO:0003954 as `contributes_to_molecular_function`, even though the nqo1 NEW row says it follows NuoF.
