# Primary database records for prolyl-tRNA synthetase

Retrieved on 27 December 2026. Each block gives the cited field from the linked record. JSON fields retain their original values. The Rhea field was read from its public RDF endpoint.

**5XIO polymer entity 1** · `rcsb_entity_source_organism[0].ncbi_scientific_name` · [Source](https://data.rcsb.org/rest/v1/core/polymer_entity/5XIO/1)

```text
Cryptosporidium parvum Iowa II
```

**5XIO polymer entity 1** · `rcsb_entity_source_organism[0].rcsb_gene_name[0]` · [Source](https://data.rcsb.org/rest/v1/core/polymer_entity/5XIO/1)

```text
{"provenance_source":"Primary Data","value":"cgd6_4400"}
```

**5XIO polymer entity 1** · `rcsb_polymer_entity_align[0]` · [Source](https://data.rcsb.org/rest/v1/core/polymer_entity/5XIO/1)

```text
{"provenance_source":"PDB","reference_database_accession":"Q5CWN3","reference_database_name":"UniProt","aligned_regions":[{"entity_beg_seq_id":4,"length":495,"ref_beg_seq_id":225}]}
```

**5F9Y** · `struct.title` · [Source](https://data.rcsb.org/rest/v1/core/entry/5F9Y)

```text
Crystal Structure of Prolyl-tRNA Synthetase from Cryptosporidium parvum complexed with L-Proline and AMP
```

**5F9Y polymer entity 1** · `rcsb_polymer_entity_align[0]` · [Source](https://data.rcsb.org/rest/v1/core/polymer_entity/5F9Y/1)

```text
{"provenance_source":"PDB","reference_database_accession":"Q7YZ69","reference_database_name":"UniProt","aligned_regions":[{"entity_beg_seq_id":9,"length":503,"ref_beg_seq_id":186}]}
```

**5F9Y polymer entity 1** · `rcsb_entity_source_organism[0].rcsb_gene_name[0]` · [Source](https://data.rcsb.org/rest/v1/core/polymer_entity/5F9Y/1)

```text
{"provenance_source":"Primary Data","value":"1MB.635"}
```

**UPI000042FDBD** · `sequenceFeatures entry for PF04073` · [Source](https://rest.uniprot.org/uniparc/UPI000042FDBD.json)

```text
{"interproGroup":{"id":"IPR007214","name":"YbaK/aminoacyl-tRNA synthetase-associated domain"},"database":"Pfam","databaseId":"PF04073","locations":[{"start":62,"end":189}]}
```

**UPI000042FDBD** · `sequenceFeatures entry for cd00778` · [Source](https://rest.uniprot.org/uniparc/UPI000042FDBD.json)

```text
{"interproGroup":{"id":"IPR033721","name":"Prolyl-tRNA synthetase, catalytic domain"},"database":"CDD","databaseId":"cd00778","locations":[{"start":234,"end":494}]}
```

**UPI000042FDBD** · `uniParcCrossReferences entry for Q5CWN3` · [Source](https://rest.uniprot.org/uniparc/UPI000042FDBD.json)

```text
{"database":"UniProtKB/TrEMBL","id":"Q5CWN3","versionI":1,"version":1,"active":false,"created":"2005-04-12","lastUpdated":"2026-09-02","geneName":"cgd6_4400","proteinName":"proline--tRNA ligase (Fragment)","organism":{"scientificName":"Cryptosporidium parvum (strain Iowa II)","taxonId":353152}}
```

**UniProtKB Q388V7, entry version 116** · `EnsemblProtists cross-reference` · [Source](https://rest.uniprot.org/uniprotkb/Q388V7.json)

```text
{"database":"EnsemblProtists","id":"Tb927.10.12890.R1778","properties":[{"key":"ProteinId","value":"Tb927.10.12890.P1778"},{"key":"GeneId","value":"Tb927.10.12890"}]}
```

**RHEA:14305** · `rhea:equation` · [Source](https://www.rhea-db.org/rhea/14305)

```text
tRNA(Pro) + L-proline + ATP = L-prolyl-tRNA(Pro) + AMP + diphosphate
```

## Live Iowa II protein record

[Source record](https://rest.uniprot.org/uniparc/UPI000042FDBD.json)

```text
{"database":"RefSeq","id":"XP_627771","versionI":1,"version":1,"active":true,"created":"2005-05-25","lastUpdated":"2026-07-06","geneName":"cgd6_4400","proteinName":"proline-tRNA synthetase; class II aaRS (ybak RNA binding domain plus tRNA synthetase)","organism":{"scientificName":"Cryptosporidium parvum (strain Iowa II)","taxonId":353152},"ncbiGi":"66475910"}
```

## Iowa II sequence and coordinate system

The Iowa II RefSeq protein XP_627771.1, locus cgd6_4400 (NCBI Gene 3375909), has the same 719 amino acids as archived Q5CWN3 sequence version 1 (UPI000042FDBD, MD5 0C1D2825167A270BB2B7E82B6DBE1785). All Iowa II domain positions and the reference-side 5XIO alignment use that sequence. On 27 December 2026 the UniProtKB Iowa II locus and enzyme-name/EC searches returned no entries. In proteome UP000006726 the extended query for this locus, the activity, PDB 5XIO or Pfam PF00587 returned only cgd8_1030, a glycine ligase.

[RefSeq XP_627771.1](https://www.ncbi.nlm.nih.gov/protein/XP_627771.1) · [Iowa II reference proteome](https://www.uniprot.org/proteomes/UP000006726)

## Sequence used for 5F9Y

Archived Q7YZ69 (1MB.635, UPI00001ADCD3, MD5 3513904EBB1BB27936C889C469F913D2) is an older, shorter C. parvum ProRS record. Comparing both archived sequences gives 688 of 688 identical residues at positions 32–719 of XP_627771.1. The 5F9Y reference alignment starts at position 186 of Q7YZ69, corresponding to position 217 on XP_627771.1. The 5F9Y deposition identifies the species only. Its primary citation is listed as “to be published” without a PMID or article DOI.

[UniParc UPI00001ADCD3](https://rest.uniprot.org/uniparc/UPI00001ADCD3) · [5F9Y deposition](https://www.rcsb.org/structure/5F9Y)

## Crystal structures

Jain and colleagues report the PRS co-crystal series. [source: PMID:28867614 "Our PRS-drug co-crystal structures reveal remarkable active site plasticity that accommodates diversely substituted compounds, an enzymatic feature that can be leveraged for refining drug-like properties of quinazolinones on a per parasite basis."] The RCSB 5XIO entry identifies this paper as its primary citation.

## Scope of the T. brucei branch

The modeled editing reaction belongs to the ProRS-appended domain. MCP3 is a second, faster route in trans. [source: PMID:39081885 "The single-turnover rate constant (kobs) of FL ProRS was ~7-fold slower than the estimated kobs of MCP3 (Table 1)."] The same study compared other mischarged tRNAs. [source: PMID:39081885 "MCP3 and FL ProRS displayed similar aa-tRNAPro discrimination; both enzymes moderately hydrolyzed Ser- and Gly-tRNAPro and are unable to edit Leu-tRNAPro (Figures 3B,C and Table 2)."] The purified construct corresponds to the cytosolic protein and the mature mitochondrial protein. [source: PMID:39081885 "Since the MTS sequence is not present in cytosolic Tb ProRS and gets removed from the mitochondrial isoform, we refer to the ΔMTS ProRS as full-length (FL)."] The assay does not distinguish activity in the two compartments.
