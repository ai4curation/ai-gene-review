# FDX2 notes

## 2026-11-28

- Deep research via `just deep-research-falcon human FDX2 --fallback perplexity-lite` was unavailable in this runtime; only `claude_code` was installed as a deep-research provider, so this review used the cached UniProt record, GOA seed, PTHR23426 PAINT files, Reactome records, production human CoQ GO-CAM, and cached literature.
- FDX2 is the human PTHR23426:SF65 paralog, the same PANTHER subfamily as yeast YAH1 and bacterial Isc-type ferredoxins; FDX1 is instead the SF26 adrenodoxin/P450 paralog.
- PMID:20547883 identified FDX2 as essential for heme A and Fe/S protein biosynthesis and showed that, unlike FDX1, FDX2 was inefficient at reducing mitochondrial P450 enzymes and converting steroids.
- The IPR001055 and IPR018298 InterPro2GO GO:0140647 mappings are exportable as an InterPro source defect because they reach FDX2 and other SF65 members even though P450-containing electron transport should be restricted to FDX1/adrenodoxin-like SF26 proteins. A curated rule restricting GO:0140647 by PTHR23426 subfamily would be appropriate, but is deferred to a rule-focused change rather than mixing a new global rule into this human family PR.
- PMID:24281368 links start-codon loss in FDX1L/FDX2 to mitochondrial myopathy with severe reduction of FDX2 in patient muscle and fibroblast mitochondria.
- PMID:28001042 reconstituted human FDX1 and FDX2 with the NFS1/ISD11/NDUFAB1 complex and ISCU and showed both donate electrons for Fe-S cluster assembly, with FDX2 the more efficient reductant.
- PMID:29097656 supports FDX2 membership in the mitochondrial core ISC complex, and PMID:38627381 places FDX2-dependent persulfide reduction as the step that completes formation of [2Fe-2S]-ISCU2.
- PMID:38425362 reconstituted the animal CoQ pathway in vitro and demonstrated the FDXR/FDX2 electron supply to COQ6 in ubiquinone biosynthesis; the production human GO-CAM `675b862c00001470` already models FDX2 upstream of both COQ6 hydroxylase activities.
