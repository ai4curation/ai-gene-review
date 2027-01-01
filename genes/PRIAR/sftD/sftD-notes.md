# sftD (A0A7W3RCJ3, Priestia aryabhattai) notes

## 2026-11-10 session

- Deep research: `just deep-research` (perplexity) failed in this environment when first tried
  for the sibling gene slaB (deep-research client dependency unresolvable offline, no provider
  key). Not retried; no provider file written. Evidence is from PMID:32919372 (full text cached).
- Strain SOS1 (DSM 104036), gene cluster Ga0111075_1003 1319-1326 is SQ-induced
  (2D-PAGE and total proteomics). 1325 = SftD.
- In vitro reconstitution: [source: PMID:32919372 "Finally, after addition of protein 1325 (SftD) and NAD+ to the reaction mixture, the 13C3-SLA was converted to 13C3-SL"]; [source: PMID:32919372 "SftD oxidized also GAP and E4P as substrates but showed no activity with SL and DHPS"]; no specific activity
  measured [source: PMID:32919372 "specific activities for SLA dehydrogenase could not be determined, because no authentic SLA was available as substrate"].
- GOA has only IEA rows (TreeGrafter lactaldehyde DH, InterPro oxidoreductase, ARBA). Added NEW
  IDA GO:0004029 and GO:1902777. Lactaldehyde DH row corrected laterally to GO:0004029 (PAINT node
  PTN008677383 is seeded only by M. jannaschii MJ1411).
- GAP oxidation side activity not annotated (GO:0043891 or similar would be an in vitro activity of
  unknown relevance).
