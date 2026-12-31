# AGAP011705 in Anopheles gambiae

Q7PZ36 belongs to the FHIP family with both the FHIP C-terminal and KELAA signatures. PANTHER places it with Drosophila CG3558 (Q9VQK0) in PTHR21705:SF11. The human FHIP1B and FHIP2A proteins lie in SF4 and SF10 respectively. Family comparison supports a shared assembly more strongly than it supports transfer of substrate specificity. The mosquito GOA export is empty. A search for AGAP011705 in publication titles and abstracts found no AGAP011705-specific assay.

Xu et al. recovered a human FTS–Hook complex containing FHIP [PMID:18799622](https://pubmed.ncbi.nlm.nih.gov/18799622/). Christensen et al. identified FTS and Hook proteins across the four human FHIP proximity datasets, and reconstituted dynein-driven movement with distinct FHIP–Hook combinations. Rab5 binding was demonstrated for FHIP1B. FHIP2A instead associated with a Rab1A-marked cargo population [PMID:34882091](https://pubmed.ncbi.nlm.nih.gov/34882091/). The mosquito proposals cover FHF membership, contribution to the adaptor activity of the complex, and transport along microtubules. A specific Rab-binding activity, cargo destination or motor activity would exceed this evidence.

## Evidence from the insect branch

A manual search for the mosquito locus and the Drosophila homolog CG3558 identified Gillingham et al.'s affinity screen. Rab5 recovered CG3558, Hook and Cbx from fly cell extract. The assay supports association with this cargo-adaptor machinery in the insect branch. It cannot distinguish binding by CG3558 itself from recovery through other proteins in the extract. Direct binding to GTP-bound Rab5 was shown for human FHIP1B. The fly result supports conservation of the cargo-adaptor machinery in insects. It leaves the transported cargo open. The Perplexity provider was unavailable for this search. [Fly pulldown](https://pmc.ncbi.nlm.nih.gov/articles/PMC4232348/), [FlyBase assay record](https://flybase.org/reports/FBig0000103485.html), [human reconstitution](https://elifesciences.org/articles/74538).

## Candidate PAINT request

In PANTHER 19.0, mosquito Q7PZ36 (PTN001473252) and fly CG3558 (PTN000496199) share the two-leaf speciation node PTN001473251 in PTHR21705:SF11. QuickGO assigns GO:0070695 to human FHIP1B (Q8N612) by IDA from the original complex isolation and by IBA through PTN002729589. That ancestral node contains the human leaf and excludes both insect leaves. The common ancestor of FHIP1B and the insect pair is PTN000496144. Adding the human FHIP2A donor (Q5W0V3) reaches the deeper duplication PTN000496086. The candidate request concerns FHF membership on the insect branch. Cargo and Rab specificity require independent evidence. [PANTHER 19.0 trees and node table](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz), [QuickGO complex and transport annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8N612%2CQ5W0V3%2CQ9VQK0%2CQ7PZ36&goId=GO%3A0070695%2CGO%3A0098840).

## Cargo and adaptor evidence

The human GOA record for AKTIP (Q9H8T0) assigns GO:0098840 by NAS from Christensen et al. through ComplexPortal. Human AKTIP also carries GO:0070695 by IDA from Xu et al. and Mattera et al. AKTIP is the shared FTS subunit. In the human experiments, FHIP1B bound an early-endosome Rab directly, whereas VSV-G was tracked in FHIP2A-associated tubules. Only motor-driven transport along microtubules is shared at the level warranted for insect SF11. The fly Rab5 pulldown does not measure the movement of a vesicle. Figure 8 places FHIP on the cargo side of both human adaptor assemblies and Hook on the dynein side. This supports a contribution to molecular adaptor activity in the mosquito without assigning a particular Rab or cargo. [AKTIP annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9H8T0&goId=GO%3A0070695%2CGO%3A0098840), [Xu et al.](https://pubmed.ncbi.nlm.nih.gov/18799622/), [Mattera et al.](https://pubmed.ncbi.nlm.nih.gov/32073997/), [Christensen et al., Figure 8](https://elifesciences.org/articles/74538#fig8).

## Sequence and tree checks

The reviewed 1,023-residue UniProt sequence Q7PZ36 (sequence version 4) carries the FHIP C-terminal and KELAA signatures. UniProt flags the alternate EMBL translation EAA00076.3 as an erroneous gene model. The caution identifies that alternate translation. Q7PZ36 remains suitable for the family assignment, and its PE 3 status means protein existence is inferred from homology. [UniProt Q7PZ36](https://www.uniprot.org/uniprotkb/Q7PZ36/entry).

These identifiers were checked in the PANTHER 19.0 TreeGrafter release for PTHR21705 (archive dated 25 March 2026). The AN identifiers locate the nodes in the family tree, and the PTN identifiers locate them in the node table.

| Leaf or most recent common ancestor | Tree node | Persistent node | Subfamily or event |
| --- | --- | --- | --- |
| Mosquito Q7PZ36 | AN108 | PTN001473252 | SF11 |
| Fly Q9VQK0 | AN107 | PTN000496199 | SF11 |
| Human FHIP1B Q8N612 | AN65 | PTN002502758 | SF4 |
| Human FHIP2A Q5W0V3 | AN169 | PTN002502756 | SF10 |
| Mosquito and fly | AN106 | PTN001473251 | Speciation |
| Mosquito and FHIP1B | AN6 | PTN000496144 | Speciation |
| Mosquito and FHIP2A | AN3 | PTN000496086 | Duplication |

The lineage of AN65 contains PTN002729589. The lineages of AN108, AN107 and AN169 exclude it. This comparison motivates the PAINT question on FHF membership.

On 24 December 2026, Europe PMC title/abstract searches for `AGAP011705 OR Q7PZ36` and for `Anopheles AND (FHIP OR "FTS-Hook-FHIP")` both returned zero hits. The fly gene is named in the Results of the Rab5 screen. Its recovery in cell extract and the human reconstitution are the experimental basis for the inference. [Fly screen](https://pubmed.ncbi.nlm.nih.gov/25453831/), [human reconstitution](https://pubmed.ncbi.nlm.nih.gov/34882091/).
