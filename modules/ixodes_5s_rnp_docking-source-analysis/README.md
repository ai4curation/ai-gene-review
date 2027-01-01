# Tick Rpf2 and Rrs1 comparisons

From the repository root, with the PANTHER 19 release database installed, reproduce the table with:

~~~sh
uv run python modules/ixodes_5s_rnp_docking-source-analysis/compare.py
~~~

UniProtKB release 2026_04 supplies the sequences and record names for *Ixodes scapularis* Non3 and LOC8027031. Before comparing the sequences, the script searches each family separately using `organism_id:6945 AND xref:panther-PTHR12728` and `organism_id:6945 AND xref:panther-PTHR17602`. The respective hits in this release are A0ACM8DL99 and A0ACM8E3R0, one indexed product each. The script checks the total result count and accession. This search counts products with a PANTHER cross-reference. The script compares each current tick sequence with the single *Ixodes* leaf in the corresponding PANTHER 19 tree and the yeast and human reference leaves. The comparison sequences and reference organism identifiers come from that release. Each global alignment uses BLOSUM62, a gap-opening score of −10 and an extension score of −0.5. Identities and paired residues are alignment-column counts.

The two persistent node identifiers at the end of each human or yeast comparison (the reference leaf and the common ancestor) refer to PANTHER's archived sequences. The ancestor joins the **archived tick leaf** to that reference leaf. It does not assign the current sequence its own PANTHER node. The 344-residue current Rrs1 and the 291-residue archived protein share 206 identities across 265 paired residues. Non3 shares 314 identities across 316 paired residues with its archived counterpart.

The archived Rrs1 entry B7PAK8 (version 49) gives `Name=8027031` with evidence from VectorBase ISCW003281-PA. Current A0ACM8E3R0 (version 3) names LOC8027031 and cross-references GeneID 8027031. The records therefore link the archived and current products to the same locus. This supports using the archived tree placement for the family comparison, while leaving the correspondence of the C-terminal contacts open. [Archived B7PAK8](https://rest.uniprot.org/unisave/B7PAK8?format=txt&versions=49) · [A0ACM8E3R0 version 3](https://rest.uniprot.org/unisave/A0ACM8E3R0?format=txt&versions=3)
