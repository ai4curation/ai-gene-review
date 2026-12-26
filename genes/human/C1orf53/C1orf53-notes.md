# C1orf53 evidence

The human MitoCoP workbook identifies the C1orf53 protein group and records immunoblot validation. Neither extraction series supplies a valid ratio. The gene-level functional category is unknown.

- PMID:34800366 — “We classified >8,000 proteins in mitochondrial preparations of human cells and defined a mitochondrial high-confidence proteome of >1,100 proteins (MitoCoP).”
- `interpro/panther/PTHR21037/inventories.tsv` — `MitoCoP Table S1	(A) All protein groups	174	C1orf53	Protein Group ID=6964	Protein IDs=Q5VUE5;H7C0U6	All gene names=C1orf53	MitoCoP=1	Manually validated MitoCoP components=1	Methods of manual validation=WB	Category=unreported	Carbonate: # valid ratios=0	Sonication: # valid ratios=0`
- `interpro/panther/PTHR21037/inventories.tsv` — `MitoCoP Table S1	(B) MitoCoP (1,134 genes)	153	C1orf53	Protein Group IDs=6964	Simplified protein IDs=Q5VUE5	Gene name=C1orf53	MitoCoP=1	Mitochondrial ribosomes=unreported	Ribosome assembly & translation=unreported	Unknown=1`

PANTHER 19.0 and the Pfam calls distinguish human C1orf53 from the human uL14m chain. There is no established molecular function for C1orf53.

- `interpro/panther/PTHR21037/classification.tsv` — `PTHR19.0_human	HUMAN|HGNC=30003|UniProtKB=Q5VUE5	C1orf53	PTHR21037:SF2`
- `interpro/panther/PTHR21037/sources.tsv` — `domain	Q5VUE5	PTHR21037:SF2	9606	C1orf53	PF17653;	IPR040807;	PTHR21037;PTHR21037:SF2;`
- `interpro/panther/PTHR21037/sources.tsv` — `domain	Q6P1L8	PTHR21037:SF3	9606	MRPL14	PF00238;	IPR000218;IPR036853;	PTHR21037;PTHR21037:SF3;`

## Conflicting localization and protein-level evidence

The HPA XML record for ENSG00000203724 reports “Mainly localized to vesicles. In addition localized to the aggresome.” HPA065352 stained vesicles in U2OS and an aggresome in HEK293. The gene-level IF reliability is Approved. MitoCoP group 6964 independently received subtractive Class 1, spatial Cluster 1 and immunoblot validation. This supports mitochondrial localization alongside the possibility of additional pools. The extraction experiments gave no membrane-association class. PMID:34800366 — “We classified >8,000 proteins in mitochondrial preparations of human cells and defined a mitochondrial high-confidence proteome of >1,100 proteins (MitoCoP).” [HPA observations](../../../interpro/panther/PTHR21037/C1orf53-HPA.tsv)

The protein-group detection also contradicts the transcript-only classification in the cancer expression survey. PMID:37373333 — “Nineteen genes (C1orf14, C1orf53, C1orf115, C2orf81, C4orf45, C5orf66, C6orf48, C6orf99, C7orf71, C8orf49, C10orf25, C11orf94, C11orf98, C16orf82, C16orf90, C16orf197, C19orf67, C20orf141 and C20orf173) are expressed at a transcript level only, pointing to probable ‘missing’ proteins.” PMID:34800366 — “We classified >8,000 proteins in mitochondrial preparations of human cells and defined a mitochondrial high-confidence proteome of >1,100 proteins (MitoCoP).”

UniProt attributes retinal and retinoblastoma expression to PMID:15897902 (“Expressed in retina and retinoblastoma.”). The accessible paper abstract establishes the interval and reports a KIF14-specific change. C1orf53 expression is curator-reported here. PMID:15897902 — “The most frequently gained STS at 1q32.1 (71%; 39 of 55 retinoblastoma) defined a 3.06 Mbp minimal region of gain between flanking markers, containing 14 genes.”
