# Tick Rpf2 and Rrs1 comparisons

From the repository root, with the PANTHER 19 release database installed, reproduce the table with:

~~~sh
uv run python modules/ixodes_5s_rnp_docking-source-analysis/compare.py
~~~

UniProtKB release 2026_04 supplies the sequences and record names for *Ixodes scapularis* Non3 and LOC8027031. A UniProtKB search for organism 6945 and either PTHR12728 or PTHR17602 returned one product in each family. The script compares each current tick sequence with the single *Ixodes* leaf in the corresponding PANTHER 19 tree and the yeast and human reference leaves. The comparison sequences and reference organism identifiers come from that release. Each global alignment uses BLOSUM62, a gap-opening score of −10 and an extension score of −0.5. Identities and paired residues are alignment-column counts.

The two persistent node identifiers at the end of each human or yeast comparison (the reference leaf and the common ancestor) refer to PANTHER's archived sequences. The ancestor joins the **archived tick leaf** to that reference leaf. It does not assign the current sequence its own PANTHER node. The length difference is especially relevant to LOC8027031, whose 344 residues align to only 265 residues of the 291-residue archived tick Rrs1. This analysis supports the family assignment and leaves residue-level interface conservation unresolved.
