# HDP review notes

## Manual literature review

Perplexity-lite deep research was not available in this checkout, so this review used the cached primary literature, the fetched UniProt flat file, and the seeded GOA rows.

HDP has one compact, well-supported core role: it binds ferric heme and drives beta-hematin/hemozoin formation in the acidic food vacuole. The 2008 Jani et al. paper purified recombinant HDP, immunoprecipitated active native HDP from infected erythrocytes, verified that the product matched beta-hematin/hemozoin by X-ray diffraction and electron microscopy, and localized HDP on an unusual outbound-inbound route from the parasite into infected erythrocyte cytosol and then back into the food vacuole with host cytosol and hemoglobin.

Chugh et al. then connected HDP to hemoglobin degradation by identifying HDP in an approximately 200-kDa food-vacuole hemozoin formation complex with falcipain 2/2', PMII, PMIV, HAP, and falcilysin. The complex is a strong new cellular-component annotation because GO now has `GO:0160092 hemozoin formation complex`, which exactly matches the curated paper.

The active-site picture from the two Nakatani papers supports heme binding as a non-core substrate-binding annotation and heme ligase as the missing precise molecular function. The 2013 abstract reports that non-tagged HDP has two heme-binding sites, and the 2014 full text maps His122 and His172/His175 to heme coordination with His197 helping position the substrate for heme dimer formation.

## Annotation decisions

The `GO:0004392 heme oxygenase (decyclizing) activity` row is chemically wrong for HDP. Heme oxygenase opens the porphyrin ring to biliverdin; HDP catalyzes the UniProt/Rhea reaction `2 Fe(III)-heme b = beta-hematin`, so the right molecular-function target is a new `heme ligase activity` term under `GO:0016829 lyase activity`.

`GO:0042167 heme catabolic process` is also not exact, because HDP detoxifies heme by sequestration as beta-hematin rather than catabolizing the tetrapyrrole. `GO:0140725 detoxification of free heme` is the existing process term that captures the biology without implying ring cleavage.

The host-cell cytosol rows are true but non-core. Jani et al. show HDP is first exported into infected erythrocyte cytosol, but the catalytic endpoint is the food vacuole.

## PANTHER/IBA

`just paint-losses PLAF7 HDP` reported that HDP/Q8IL04 is not a leaf in the local `PTHR10900` PAINT tree, so there was no PTN loss to assess and no candidate PAINT propagation to request for this gene. Current UniProt and the scratch InterPro member list both place Q8IL04 in `PTHR10900:SF77`; that mismatch looks like a classification/export lag between current PANTHER/InterPro and the PAINT tree bundled in this repository rather than a blocked IBA.
