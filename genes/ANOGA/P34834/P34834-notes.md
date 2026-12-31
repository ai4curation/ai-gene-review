# Anopheles gambiae mt:ATPase6

## Sequence and structure

Beard et al. sequenced the Anopheles gambiae mitochondrial genome (PMID:9087549). L20934.1 contains ATP6 at bases 4023–4703 and encodes AAD12194.1, the 226-residue UniProtKB protein P34834. Its coding sequence overlaps the upstream ATP8 gene by seven bases. The Swiss-Prot entry assigns a multipass inner-membrane location and identifies five predicted transmembrane segments. Its protein-existence grade is inferred from homology.

Kumar et al. examined mitochondrial ATP synthase from the brine shrimp Artemia franciscana (PMID:40108410, Results). In structure 9B0X chain N is subunit a (Q37708). Its membrane helices face the c-ring and form part of the proton pathway. Mosquito P34834 and shrimp Q37708 both carry the F0 subunit-a family signatures IPR000568 and IPR045083 and PTHR11410:SF0. These data identify the mosquito protein and support the functional comparison. They leave the details of the proton pathway in intact mosquito mitochondria inferred.

Förster et al. measured ATP synthesis by yeast mitochondrial ATP synthase reconstituted into liposomes, with loss of synthesis on uncoupling (PMID:20691145, abstract). He et al. traced incorporation of ATP6 and ATP8 into the membrane sector of the human enzyme and reported coupling to synthesis when their association was stabilized (PMID:29440398, abstract). Both assays address the multisubunit enzyme. The structural contribution of subunit a is resolved by the arthropod structure.

## Propagation and annotation scope

All eight GOA rows are inferred, with three IBA and five IEA. A Europe PMC search for Anopheles gambiae together with ATP6, ATPase6 or ATP synthase subunit a in titles and abstracts on 2026-12-31 returned one comparative Daphnia genome paper. The native mosquito evidence used here is the mitochondrial sequence.

In the PANTHER 19.0 tree the Anopheles leaf PTN001686100 (AGAP028370) lies 12 edges below PTN000151034. That root includes bacteria and eukaryotes. The yeast, human and bovine seed leaves and the mosquito are within Opisthokonta. PANTHER labels one event on the mosquito path as horizontal transfer and reports zero duplications. The primary claim concerns retention of the subunit-a role within the mosquito lineage. The gene review makes no claim about a biological horizontal transfer or one-to-one orthology.

I checked the 2026-08-28 PANTHER 19.0 IBD.gaf against the lineage in P34834-phylo.yaml. PTN000151034 carries IBD for GO:0046933 (contributes_to), GO:0015986 and GO:0045259. The first two cite yeast and human ATP6. The complex row also cites bovine ATP6. The snapshot has no IRD or IKR on this lineage for these terms. The phylo sidecar was generated without a repository family slice. The check used the release file directly. The gene-local paint_lineage.tsv contains every row whose GAF column 2 matches a node on the target lineage, retaining columns 2, 5, 4, 7, 8 and 14 from the [dated IBD.gaf](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf). The input SHA-256 is 0c672914e10c1f79d3fb365077d843a92e518eb6eee2aac00c67150274adf569.

The target GOA row for GO:0046933 already says contributes_to. In the exact QuickGO lookup (2026-12-31), yeast Atp6 and human MT-ATP6 each have the same term and qualifier by IDA. Both have experimental GO:0015986 and GO:0045259 rows; human MT-ATP6 also has GO:0042776 by IDA and bovine ATP6 has GO:0045259 by IDA. The donor rows describe the provenance of the transfer. The primary functional evidence comes from the biochemical and structural studies.

The IBA and InterPro2GO GO:0015986 rows both identify the coupled ATP synthesis process. The mitochondrial coding sequence resolves its scope on this copy to GO:0042776. The two signatures map GO:0015078 to subunit a. Check the enables qualifier on the resulting GOA row because full transmembrane proton movement requires the c-ring as well as subunit a. GO:1902600 describes the work of that interface and remains a core process alongside mitochondrial ATP synthesis. The existing Anopheles ATP6/ATP8 module covers assembly; the gene review describes ATP6 in the working enzyme.

## Qualifier correction and ontology check

The exact proposed relation on the imported GO:0015078 row is recorded as corrected_value: contributes_to. QuickGO lists GO:0015078 in the is_a ancestry of GO:0046933 (checked 2026-12-31). P34834 already carries contributes_to GO:0046933 by IBA, with the same relation on the ancestral PAINT gain. That more specific row entails contributes_to GO:0015078. A separate NEW parent row would duplicate its coverage. The transporter row retains the source enables qualifier so the requested upstream change remains traceable.
