# ERGIC2 notes

ERGIC2 is the human ERV41-like member of the family. PMID:24768165 directly tested ERGIC2 and reports in the
cached abstract that WLS Golgi-to-ER recycling requires ERGIC2 and that ERGIC2 is also needed for KDEL receptor
and toxin retrograde trafficking; this supports both the direct IMP row and the PAINT retrograde-traffic row.

PMID:31142615 supports ERGIC2's complex-level role with ERGIC3: the abstract states that human ERGIC2 and
ERGIC3 form a heteromeric complex, cycle between the ER and Golgi, and act as cargo receptors in both
anterograde and retrograde trafficking. The GO:0061852 row is therefore retained for ERGIC2, while the sibling
GO:1990351 transporter-complex row is removed because GO:1990351 is not an is_a/part_of ancestor of the
specific cargo-receptor complex term.

Local OAK check on 2026-12-02 using GO release 2026-07-26
(obo:go/releases/2026-07-26/extensions/go-plus.ofn): `runoak -i sqlite:.../go.db relationships GO:0061852`
returned GO:0061852 --rdfs:subClassOf--> GO:0062137 cargo receptor complex and GO:0061852 --RO:0002216
capable of part of--> GO:0006890; `runoak -i sqlite:.../go.db ancestors GO:0061852 -p i,p` returned
GO:0062137 but not GO:1990351 transporter complex.

UniProt curates ERGIC2 at the ERGIC membrane, cis-Golgi network membrane and ER membrane, with reported cytoplasm
and nuclear localization. The nucleus rows are kept as non-core; the HPA nucleolus signal is not supported by
ERGIC2 trafficking biology and is marked over-annotated. The root `cytoplasm`, `membrane`, ERGIC and
`endomembrane system` rows are too broad once the specific ER/ERGIC/Golgi membrane rows are retained. I did not
add a new ERGIC2 cis-Golgi-network membrane row because the UniProt sub-compartment statement lacks a direct
publication ECO tag on this entry, unlike the experimentally tagged ERGIC3 cis-Golgi-network membrane statement.

The EEF1A1 interaction in PMID:17980171 and the HSD17B2 interactions in PMID:28514442/PMID:33961781 remain
bare GO:0005515 rows only. They were not promoted to new functional annotations.

Deep-research receipt, 2026-12-01: `just deep-research human ERGIC3 --provider perplexity` was retried after
adding `templates/` to this sparse checkout, but the deep-research client reported that the requested provider
was unavailable and only the external `claude_code` provider was configured. I therefore recorded the manual
literature receipts for this three-gene family in the per-gene notes rather than creating provider-named
deep-research files.
