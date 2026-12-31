# xdhB (PP_4279; Q88F20) curation notes

## Evidence retained

- UniProt/InterPro identify the xanthine-dehydrogenase molybdopterin-binding subunit architecture [source: file:PSEPK/xdhB/xdhB-uniprot.txt "InterPro; IPR014309; Xanthine_DH_Mopterin-bd_su."].
- The complementary XdhA protein contains the specific ferredoxin-type [2Fe-2S] signatures [source: file:PSEPK/xdhA/xdhA-uniprot.txt "InterPro; IPR006058; 2Fe2S_fd_BS."].
- Purified XDH from P. putida strain 86 oxidizes hypoxanthine and xanthine with NAD+ as preferred acceptor and contains distinct large and small subunits [source: PMID:11341925 "XDH from P. putida 86 consists of 91.0 kDa and 46.2 kDa"]. This supports a homologous architecture, not direct KT2440 biochemistry.
- KT2440 can use hypoxanthine and xanthine as sole nitrogen sources, confirming target-strain pathway flux without assigning the phenotype directly to XdhB [source: PMID:26355499 "permitting their use as sole nitrogen sources"].
- The OpenScientist report independently recovers the complementary subunit boundary and explicitly states that Q88F20 has no direct enzymology [source: file:PSEPK/xdhB/xdhB-deep-research-openscientist.md "No direct enzymology on Q88F20 itself."].

## Curation decisions

- Change complete xanthine dehydrogenase activity from `enables` to `contributes_to` and add a corresponding hypoxanthine dehydrogenase contribution.
- Retain broad oxidoreductase activity deliberately as the available intrinsic catalytic-subunit function. The substrate-specific GO terms describe contributions by the assembled XdhAB enzyme and therefore remain under `contributes_to_molecular_function`.
- Replace free molybdenum-ion binding with molybdopterin cofactor binding.
- Remove iron-ion binding: it appears to cross the multi-subunit enzyme boundary from the Fe-S-bearing XdhA module.
- Do not assign a homodimeric XDH complex term to the heteromeric XdhAB realization.
- Do not import the report's target-specific XdhA2B2 stoichiometry, cytosolic location, exact XdhC requirement, Mo-MCD form, active-site residue numbering, AlphaFold metrics, methylxanthine range, or electron path. The terminal acceptor for KT2440 remains inferred from EC 1.17.1.4 and homologous XDH rather than directly measured.

## Completion pass

- Completion pass (2026-11-09): recorded the IPR016208 iron-ion mapping that crosses into the Mo subunit as a source defect on the REMOVE row; restored GOA's `enables` qualifier on any GO:0004854 row with a WRONG_QUALIFIER defect; replaced label-only UniProt quotes with the NCBIfam TIGR02965 family line. UniProt's ARBA cofactor comments (FAD, [2Fe-2S]) belong to XdhA, not XdhB, and were not used as evidence. Status set to COMPLETE.
- Review follow-up (PR #6212): added a paired NEW GO:0004854 contributes_to row beside the MODIFY of the GOA enables row (SDH relation-only pattern); WRONG_QUALIFIER cause set to PRACTICE_CHANGE.
