# Fbxo2 (mouse) notes

## 2026-12-24 second look (with human FBXO2, FBXO6, FBXO27; family PTHR12125)

- **Rows no longer in GOA**, dropped from the review: GO:0031249 denatured protein binding (IDA, PMID:15723043),
  whose term is now obsolete, and GO:0030246 IEA from GO_REF:0000120, which GOA now gives from GO_REF:0000117.
  The finding behind the first is kept in the description: Fbxo2 reads the exposed chitobiose of a denatured
  glycoprotein, not the unfolded chain. Two protein binding entries without a partner, for PMID:15809437 and
  PMID:15723043, were left over from rows that GOA now lists once each, and were also dropped.
- **Amyloid-beta binding (GO:0001540, IDA, PMID:9173930).** The abstract describes a prion protein probe
  [source: PMID:9173930 "we fused PrP with alkaline phosphatase (AP) to produce a soluble, secreted probe"]. The full text
  and the 2002 erratum were not read, so the row is UNDECIDED with a query to MGI. In QuickGO, MGI has the same
  row from this paper, dated 2004-04-01, on Dlgap3 and Gprasp2.
- **"Not a chaperone" was too strong.** [source: PMID:17215248 "In vitro, Fbs1 prevented the aggregation of the glycoprotein through the N-terminal unique sequence of Fbs1"], independently of the ligase. This is in vitro, so it is
  described and raised as a question, but no term is proposed.
- **Proliferation (ISO from rat).** The source is overexpression in neuroblastoma and CHO cells (PMID:9857061).
  The authors found the protein in postmitotic neurons.
- **Lysophagy.** NEW GO:0062093 on knockout evidence [source: PMID:32931479 "clearance of damaged lysosomes was significantly delayed in Fbox2–/– cultures"]. The comparator check is in `genes/human/FBXO27/FBXO27-notes.md`.
- **MGI:1354743 is mouse Fbxo6.** The earlier review could not resolve this PAINT seed.
