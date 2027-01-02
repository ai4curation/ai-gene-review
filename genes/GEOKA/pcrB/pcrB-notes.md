# GEOKA/pcrB evidence notes

## Evidence review — 2026-11-07

The primary source and structure/accession checks are documented in analysis/module_audits/bacterial_heptaprenylglyceryl_ether_lipid/comparative-members/identity-and-scope.md and immutable official mapping snapshots. All original GOA payloads are preserved. The glycerophospholipid definition includes mono-O-alkyl glycerophosphate, so direct ether synthesis supports the broad biosynthetic process without assigning a complete downstream native pathway.

Actual Falcon research was attempted with `just deep-research GEOKA pcrB --provider falcon` but returned403 authentication failure. No report was invented. Primary PubMed/official PDB searches and cached full-text or curated experimental evidence support this manual review. The PAINT-loss command reported the accession absent from the family tree; it cannot establish absence of lineage losses.

Q5L3C1 is GK0274 from HTA426. Official mappings identify it in4NAE/4NAF;4MM1 is the different archaeal O26652 comparator. PMID21761520/24684232 caches are abstract-only; the target's reviewed ECO0000269 FUNCTION/CATALYTIC ACTIVITY statement supplies target-specific C35 chemistry [source: file:GEOKA/pcrB/pcrB-uniprot.txt "producing heptaprenylglyceryl phosphate (HepGP)"] (UniProt Q5L3C1). Curated weaker C20 use is not a reason to replace the physiological C35 core with GGGPS. No experimental row is rejected merely because the full paper is inaccessible. Magnesium binding remains an explicitly identified HAMAP mechanistic inference.

### Primary-access follow-up

PMID24684232 publisher full text was subsequently obtained and independently read at https://onlinelibrary.wiley.com/doi/full/10.1111/mmi.12596 . Its Figure2 uses a Bacillus delta-pcrB assay host. Figure5 distinguishes fjGGGPS I90A from wild type; groupII magnesium is modeled, not observed density. The local abstract cache remains unchanged. The separate full-text-scope note records these boundaries.


## 2026-11-07 PR review follow-up

The target-specific curated experimental FUNCTION/CATALYTIC ACTIVITY statements cite PMID:21761520 and PMID:24684232; official PDB mappings identify Q5L3C1 in 4NAE/4NAF. The 2014 publisher full text was independently read although both frozen publication caches are abstract-only. Its donor comparison expresses the enzymes in a B.subtilis delta-pcrB host; target-native downstream lipid processing is not established. The 2011 cache remains abstract-only.

The common provenance is recorded here once; annotation reasons retain the claim-specific chemistry and evidence limits. Native downstream lipid processing remains unresolved. Sugar loading and an undecaprenyl-carrier bypass are not claimed by this audit.
