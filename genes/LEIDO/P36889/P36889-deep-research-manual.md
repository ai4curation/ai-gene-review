# P36889 manual deep research

Automated deep research was unavailable in this checkout, so this file records
a manual synthesis from UniProt P36889, the seeded GOA rows, the PTHR23420
family review and the primary L. donovani adenosylhomocysteinase sequence
paper.

## Identity and family

P36889 is the reviewed L. donovani Swiss-Prot entry `SAHH_LEIDO`, annotated as
adenosylhomocysteinase, AdoHcyase and S-adenosyl-L-homocysteine hydrolase.
Henderson et al. cloned an L. donovani genomic fragment containing an
AdoHcyase open reading frame and reported strong conservation between the
predicted leishmanial protein and higher-eukaryote AdoHcyases.

The protein matches PANTHER `PTHR23420:SF0`. The PTHR23420 family review keeps
adenosylhomocysteinase activity at the shared `PTN000602759` PAINT node for
canonical hydrolases but also records a descendant `PTN001158976` IKR that
removes the activity from the Eumetazoan AHCYL-related subtree. The SF0 label
alone is not a catalytic discriminator because the loss subtree also includes
SF0 members; P36889's supported activity rests on UniProt's target-specific
EC/Rhea curation plus the fact that the PAINT loss boundary is Eumetazoan, not
kinetoplastid.

## Activity, pathway and location

UniProt curates P36889 with the RHEA:21708 and EC 3.13.2.1 reaction that
hydrolyzes S-adenosyl-L-homocysteine to adenosine and L-homocysteine, with one
NAD(+) per subunit. The same record places this reaction in the single
L-homocysteine-from-S-adenosyl-L-homocysteine step. That supports both the
molecular function and, together with the Henderson et al. inhibitor-metabolite
result in L. donovani promastigotes, participation in the L-methionine/SAM
cycle, even though the family review leaves the process assertion unresolved
over the whole root because nonhydrolytic AHCYL regulators are also present in
PTHR23420.

UniProt stops at cytoplasm. The PTHR23420 cytosol IBD at `PTN000602759` is
assessed as sound in the family review and is the more specific location for
canonical soluble SAHH enzymes, so the broad cytoplasm row should be marked
too general once the cytosol row is accepted.

## Curation decisions

- `GO:0004013 adenosylhomocysteinase activity`: accept as the core molecular
  function, supported by UniProt target-specific EC/Rhea curation and the
  PTHR23420 PAINT placement once the Eumetazoan AHCYL hydrolase-loss boundary
  is considered.
- `GO:0005737 cytoplasm`: mark too general; it is true but broader than the
  accepted cytosol row.
- `GO:0005829 cytosol`: accept based on the sound PTN000602759 cytosol IBD.
- `GO:0033353 L-methionine cycle`: accept for P36889 because the accepted SAHH
  activity directly returns homocysteine to the cycle, and AdoHcyase
  inhibition perturbs the intracellular AdoHcy/AdoMet balance in L. donovani.
