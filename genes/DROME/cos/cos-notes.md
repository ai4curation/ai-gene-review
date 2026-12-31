# cos (Costal-2, O16844) curation notes

Deep research: the falcon wrapper reported a 600 s timeout (perplexity fallback unavailable), but the
falcon run completed later and wrote `cos-deep-research-falcon.md`, folded in as an EDIT.

## Literature journal

- Cos2 is a kinesin-related protein, cytoplasmic, binds microtubules, associates with Ci
  [source: PMID:9244298 "COS2 is cytoplasmic and binds microtubules."]
- HSC: Fu, Ci, Cos2 complex binds microtubules in an Hh-reversible way
  [source: PMID:9244297 "The complex binds with great affinity to microtubules in the absence of HH, but binding is reversed by HH."]
- Direct trimeric Cos2-Fu-Ci complex
  [source: PMID:10825151 "three members of this complex, Costal2 (Cos2), Fused (Fu), and Cubitus interruptus (Ci), bind each other directly to form a trimeric complex"]
- Cytoplasmic tethering of Ci, and positive role at high Hh
  [source: PMID:11090136 "We show that Cos2 binds Ci, prevents its nuclear import, and inhibits its activity via this domain."]
  [source: PMID:11090136 "Cos2 is required for transducing high levels of Hh signaling activity"]
- Scaffold for PKA, GSK3, CK1
  [source: PMID:15691767 "PKA, GSK3, and CKI directly bind the N- and C-terminal regions of Cos2, both of which are essential for Ci processing."]
- Smo C-tail binds Cos2/Fu
  [source: PMID:14597665 "Smo physically interacts with Costal2 (Cos2) and Fused (Fu) through its C-tail."]
- Fu phosphorylates Cos2 at S572 (feedback on Smo)
  [source: PMID:17671093 "Fu antagonizes Cos2 by phosphorylating Cos2 at Ser572"]
- Motor domain: atypical kinesin; motility reported (Farzan et al., cited) and nucleotide-state mutants
  [source: PMID:20850429 "Cos2 has been shown to move along microtubules and this activity is perturbed by alterations, including S182N, expected to block nucleotide binding or hydrolysis"]
- Ciliary transport of Smo in olfactory neurons
  [source: PMID:24768000 "We show that Cos2 and Fused are required for the ciliary transport of Smoothened"]
- Ubr3 ubiquitinates Cos2
  [source: PMID:27195754 "Here we show that Ubr3 promotes Hh signaling by mediating the ubiquitination and degradation of Cos2/Kif7."]

## Curation decisions

- Core MF: signaling adaptor activity (scaffold for kinases + Ci), molecular sequestering (Ci tethering),
  smoothened binding; complex = Hedgehog signaling complex (same as fu/ci reviews).
- Motor activity: the deep-research report summarizes single-molecule data (Yue et al. 2018) showing
  purified Cos2(1-743) is immotile on microtubules (static binding/diffusion, 0 nm/s)
  [source: file:DROME/cos/cos-deep-research-falcon.md "Purified **DmCos2(1–743)** showed static binding or diffusion on microtubules"],
  in contrast to an earlier motility report cited in PMID:20850429. Motor activity, MT-based movement and
  intracellular transport rows were therefore marked over-annotated (initially kept non-core); ATP
  hydrolysis UNDECIDED (not measured for Cos2).
- Generic locations (cytoplasm, cytoskeleton, MT cytoskeleton) MODIFY -> cytosol / microtubule;
  microtubule associated complex MODIFY -> Hedgehog signaling complex (round-2 convention).
- protein binding rows: MODIFY to smoothened binding, protein kinase binding (Fu, Sgg, CK1) or
  Pol II TF binding (Ci); Sxl co-complex rows REMOVE.
- negative regulation of transcription by Pol II (NAS) over-annotated: Cos2 acts in the cytoplasm upstream of Ci-75.

## Review-bot follow-up (PR #4478)

- Motor-activity calls are now grounded directly in Yue et al. 2018 (PMID:29351996, full text cached):
  [source: PMID:29351996 "DmCos2 motors bind microtubules in a stationary manner with a long dwell time regardless of nucleotide condition."]
  The paper also re-examines the earlier Farzan et al. motility data:
  [source: PMID:29351996 "the motility of these structures was not consistent with kinesin-driven movement as it was spatially limited, not directional, and similar for full-length Cos2 and a construct lacking the motor domain"]
- ATPase was measured only for KIF27/KIF7 in that paper, so GO:0016887 stays UNDECIDED.
- Kinesin complex is kept non-core because the term is compositional (kinesin dimer), not motility-based.

## 2026-12-26 audit of REMOVE and over-annotated calls

- PMID:29351996 assayed motors in cell lysates, so "purified" in the notes above is wrong.
- Human KIF5B switch 1 SSRSH (201-205) aligns with Cos2 SLPAH (265-269). The paper reports the same loss and prints the
  Cos2 motif as SPLAH.
- The motor activity rows stay over-annotated. PMID:18691888 is contrary evidence and its caveat is now quoted.
- Microtubule-based movement and cytoskeleton-dependent transport are now KEEP_AS_NON_CORE, because the review keeps
  intraciliary transport, which is a kind of both.
- Microtubule-based movement and cytoskeleton-dependent transport are not marked TOO_GENERAL. Each names a definite kind
  of process, and the family-level evidence on those rows stops there.
