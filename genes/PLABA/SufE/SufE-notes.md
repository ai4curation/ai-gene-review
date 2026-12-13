# P. berghei SufE curation notes

## Literature and provider coverage

- `just fetch-gene PLABA SufE` seeded the reviewed UniProtKB/Swiss-Prot entry
  A0A509AER3 (`SUFE_PLABA`, PBANKA_0303800) with one GOA row: the
  UniProtKB-SubCell-derived apicoplast cellular-component annotation.
- The 2014 Haussig, Matuschewski and Kooij paper is the direct P. berghei
  evidence for SufE. It C-terminally tagged the sufE locus, localized SufE::tag
  with the apicoplast marker ACP, and failed to recover sufE deletion parasites
  in four independent transfections.
- `just deep-research-falcon PLABA SufE` did not produce a research file in
  this checkout because Falcon was unavailable:

```text
WARNING - agentapi not found in PATH
ERROR - Provider 'falcon' not available. Available: claude_code
Provider falcon exited with code 1
All providers failed
```

## Review decisions

- `GO:0020011` is accepted. The SubCell mapping is supported by the endogenous
  mCherry-3xMyc SufE localization to the apicoplast in trophozoites and liver
  stages.
- `GO:0016226` is proposed as an ISS row. P. berghei SufE is in the SufE
  family, UniProt projects sulfur-acceptor/SufS-stimulatory activity from
  P. falciparum and E. coli SufE, and Haussig et al. experimentally place
  P. berghei SufE in the apicoplast SUF system. Because the Plasmodium SufE
  protein has not been reconstituted with Plasmodium SufS and SufBCD in vitro,
  the review does not add a direct molecular-function annotation.
