# pyrD (PP_2095, Q88L40) notes

No notes file existed for this gene before the entry below.

## 2026-12-25: re-review of REMOVE actions

- `GO:0005737 cytoplasm` (IEA, InterPro:IPR005720) stays REMOVE, but its reason was wrong and was rewritten. The old reason was "Retain the more specific HAMAP-rule plasma-membrane annotation." Plasma membrane is not a more specific form of cytoplasm. GO defines cytoplasm as "The contents of a cell excluding the plasma membrane and nucleus, but including other subcellular structures." (GO:0005737, local GO database, read on 2026-12-24). The removal therefore has to stand as a wrong-compartment call, and it does: by the HAMAP rule on its record PyrD is a peripheral membrane protein of the type 2 subfamily [source: file:PSEPK/pyrD/pyrD-uniprot.txt "Peripheral membrane protein"] [source: file:PSEPK/pyrD/pyrD-uniprot.txt "Belongs to the dihydroorotate dehydrogenase family. Type 2 subfamily."], and the plasma membrane row from that rule is ACCEPT.
- Why the mapping exists. IPR005720 is a catalytic-domain signature that the membrane-bound type 2 enzymes share with soluble relatives. The same InterPro2GO row from IPR005720 is ACCEPT in the reviews of E. coli PreA and P. putida PydA, where cytoplasm is the right compartment. In a prokaryote cytoplasm is an informative location, which is why the row is judged as a compartment claim and not as a general term.
