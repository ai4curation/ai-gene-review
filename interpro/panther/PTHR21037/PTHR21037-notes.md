# PTHR21037 family evidence

PANTHER 19.0 separates both human and both sea-anemone representatives. The two human branches have different domain profiles.

- `interpro/panther/PTHR21037/classification.tsv` — `PTHR19.0_human	HUMAN|HGNC=30003|UniProtKB=Q5VUE5	C1orf53	PTHR21037:SF2`
- `interpro/panther/PTHR21037/classification.tsv` — `PTHR19.0_human	HUMAN|HGNC=14279|UniProtKB=Q6P1L8	MRPL14	PTHR21037:SF3`
- `interpro/panther/PTHR21037/classification.tsv` — `PTHR19.0_nematostella	NEMVE|EnsemblGenome=NEMVEDRAFT_v1g89018|UniProtKB=A7RPT1	NEMVEDRAFT_v1g89018	PTHR21037:SF3`
- `interpro/panther/PTHR21037/classification.tsv` — `PTHR19.0_nematostella	NEMVE|EnsemblGenome=NEMVEDRAFT_v1g204089|UniProtKB=A7RYP4	NEMVEDRAFT_v1g204089	PTHR21037:SF2`
- `interpro/panther/PTHR21037/sources.tsv` — `domain counts	PTHR21037:SF2	22	PF00238=0	PF17653=19`
- `interpro/panther/PTHR21037/sources.tsv` — `domain counts	PTHR21037:SF3	32	PF00238=29	PF17653=0`

The mitochondrial IBD sits on the eumetazoan uL14m branch. It has three mammalian seeds. The human large-subunit structure and mammalian protein inventories support this placement.

- `interpro/panther/PTHR21037/PTHR21037-paint.tsv` — `PTHR21037	PTN001077771	GO:0005739	C	IBD	false	RGD:1306240|UniProtKB:Q1JQ99|UniProtKB:Q6P1L8	taxon:6072	20260529`
- PMID:9857009 — “To identify mammalian mitochondrial ribosomal proteins and their corresponding genes, we purified mature rat MRPs and determined 12 different N-terminal amino acid sequences.”
- PMID:11279069 — “To elucidate the molecular basis of this compensation, we analyzed bovine mitoribosomal large subunit proteins; 31 proteins were identified including 15 newly identified proteins with their cDNA sequences from human and mouse.”
- PMID:25278503 — “Using single-particle cryogenic electron microscopy, we have determined the structure of its large subunit to 3.4 angstrom resolution, revealing 48 proteins, 21 of which are specific to mitochondria.”
- `human/MRPL14/MRPL14-bioinformatics/structure.tsv` — `protein	3j7y	Q6P1L8	L	31	145	115	ordered residues match canonical sequence by author number`

The human uL14m interfaces with 16S rRNA and with MALSU1 can be assigned to exact residues on deposited coordinates. The 16S-contact Tyr is conserved across SF3.

- PMID:38769321 — “We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal.”
- `human/MRPL14/MRPL14-bioinformatics/structure.tsv` — `contact	7qi4	16S mitochondrial rRNA Tyr61 OH	L	TYR61 OH (polymer 61)	A	U3049 OP1 (polymer 1376)	2.55 Å	2`
- PMID:28892042 — “Here, we report the structures of two late-stage assembly intermediates of the human mitoribosomal large subunit (mt-LSU) isolated from a native pool within a human cell line and solved by cryo-EM to ∼3-Å resolution.”
- PMID:28892042 — “The face of the 5-stranded β-sheet of MALSU1 packs perpendicularly against the terminal helix of uL14m, consistent with mutations known to disrupt binding between bacterial RsfS and uL1418 (Fig. 2B).”
- `human/MRPL14/MRPL14-bioinformatics/structure.tsv` — `contact	5oom	Mitochondrial assembly of ribosomal large subunit protein 1 Arg118 NH1	L	ARG118 NH1 (polymer 118)	u	ASP200 OD2 (polymer 200)	3.34 Å	3`
- `interpro/panther/PTHR21037/family.tsv` — `site	Q6P1L8	61	69	PTHR21037:SF3	32	Y:32`
- `interpro/panther/PTHR21037/family.tsv` — `site	Q6P1L8	118	124	PTHR21037:SF3	32	P:1 R:31`

Human mitochondrial proteomics identifies C1orf53 independently of the uL14m branch and leaves its molecular function open.

- PMID:34800366 — “We classified >8,000 proteins in mitochondrial preparations of human cells and defined a mitochondrial high-confidence proteome of >1,100 proteins (MitoCoP).”
- `interpro/panther/PTHR21037/inventories.tsv` — `MitoCoP Table S1	(A) All protein groups	174	C1orf53	Protein Group ID=6964	Protein IDs=Q5VUE5;H7C0U6	All gene names=C1orf53	MitoCoP=1	Manually validated MitoCoP components=1	Methods of manual validation=WB	Category=unreported	Carbonate: # valid ratios=0	Sonication: # valid ratios=0`
- `interpro/panther/PTHR21037/inventories.tsv` — `MitoCoP Table S1	(B) MitoCoP (1,134 genes)	153	C1orf53	Protein Group IDs=6964	Simplified protein IDs=Q5VUE5	Gene name=C1orf53	MitoCoP=1	Mitochondrial ribosomes=unreported	Ribosome assembly & translation=unreported	Unknown=1`
