# xdhB (O54051) curation notes

## Evidence retained

- The original R. capsulatus study cloned adjacent xdhA and xdhB open reading frames encoding xanthine dehydrogenase and predicted that XdhB contains the molybdopterin cofactor [source: PMID:9515710 "molybdopterin cofactor"].
- The purified enzyme is an alpha2beta2 heterotetramer rather than an XdhB-only catalyst [source: PMID:9515710 "alpha2beta2-subunit structure."].
- The resolved R. capsulatus structure assigns the molybdenum cofactor to the 85-kDa XdhB subunit [source: PMID:19109249 "XdhB subunit contains the molybdenum cofactor"].
- The assembled enzyme oxidizes hypoxanthine to xanthine and xanthine to urate with concomitant NAD+ reduction [source: PMID:11796116 "catalyzes the oxidation of hypoxanthine to xanthine"].

## Curation decisions

- Accept broad GO:0016491 oxidoreductase activity as an intrinsic function of the catalytic subunit.
- Remove GO:0005506 iron ion binding because the FAD and [2Fe-2S] centers reside on XdhA.
- Replace free molybdenum-ion binding with GO:0043546 molybdopterin cofactor binding.
- Add `contributes_to` rows for GO:0070674 hypoxanthine dehydrogenase activity and GO:0004854 xanthine dehydrogenase activity, because the complete NAD+-dependent activities are properties of the assembled XdhAB enzyme.
- Add direct hypoxanthine catabolism, xanthine catabolism, and urate biosynthesis process rows, all grounded in the same two-step XDH chemistry.

## Completion pass

- Completion pass (2026-11-09): recorded the IPR016208 iron-ion mapping that crosses into the Mo subunit as a source defect on the REMOVE row; restored GOA's `enables` qualifier on any GO:0004854 row with a WRONG_QUALIFIER defect; replaced label-only UniProt quotes with the NCBIfam TIGR02965 family line. UniProt's ARBA cofactor comments (FAD, [2Fe-2S]) belong to XdhA, not XdhB, and were not used as evidence. Status set to COMPLETE.
