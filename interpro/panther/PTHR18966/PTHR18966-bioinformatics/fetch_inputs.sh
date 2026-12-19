#!/usr/bin/env bash
# Download the inputs for the cnidarian iGluR selectivity-filter scan.
#
# Writes into a work directory (default ./work, git-ignored by convention --
# API payloads are not retained in the repository):
#   cnidarian.fasta   every UniProtKB entry in Cnidaria (taxon 6073) cross-referenced
#                     to PANTHER family PTHR18966 (IONOTROPIC GLUTAMATE RECEPTOR)
#   cnidarian.tsv     the same set with organism, length, transmembrane features and
#                     Pfam/InterPro/Gene3D/SUPFAM cross-references, so the domain and
#                     topology claims in RESULTS.md are re-derivable too
#   references.fasta  pore-region reference proteins (see below)
#   PF00060.hmm       Pfam Lig_chan HMM, which spans the iGluR M1-M2-M3 pore region
#                     and also matches GluR0 and KcsA, so one profile aligns all of them
#
# Reference proteins:
#   P19491  GluA2  Rattus norvegicus        AMPA receptor, Q/R editing site
#   P42262  GRIA2  Homo sapiens
#   P23818  GluA1  Mus musculus
#   P35439  GluN1  Rattus norvegicus        NMDA receptor, N site
#   Q05586  GRIN1  Homo sapiens
#   P73797  slr1257 Synechocystis 6803      GluR0, K+-selective prokaryotic GluR
#   P0A334  kcsA   Streptomyces lividans     canonical K+ channel selectivity filter
set -euo pipefail
WORK="${1:-work}"
mkdir -p "$WORK"
UP=https://rest.uniprot.org/uniprotkb
QUERY='(taxonomy_id:6073) AND (xref:panther-PTHR18966)'

curl -fsS --retry 3 --max-time 300 -G "$UP/stream" \
  --data-urlencode "query=$QUERY" --data-urlencode 'format=fasta' \
  -o "$WORK/cnidarian.fasta"

# /stream, not /search: /search caps at `size` and would silently truncate the
# TSV while the FASTA stayed complete, so the two inputs would disagree past 500
# entries. filter_scan.py also checks the two counts match.
curl -fsS --retry 3 --max-time 300 -G "$UP/stream" \
  --data-urlencode "query=$QUERY" --data-urlencode 'format=tsv' \
  --data-urlencode 'fields=accession,id,protein_name,organism_name,organism_id,length,xref_panther,ft_transmem,xref_pfam,xref_interpro,xref_gene3d,xref_supfam' \
  -o "$WORK/cnidarian.tsv"

: > "$WORK/references.fasta"
for acc in P19491 P42262 P23818 P35439 Q05586 P73797 P0A334; do
  curl -fsS --retry 3 --max-time 60 "$UP/$acc.fasta" >> "$WORK/references.fasta"
done

curl -fsS --retry 3 --max-time 300 -L \
  'https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF00060/?annotation=hmm' \
  -o "$WORK/PF00060.hmm.gz"
gunzip -f "$WORK/PF00060.hmm.gz"

fasta_n=$(grep -c '^>' "$WORK/cnidarian.fasta")
tsv_n=$(($(wc -l < "$WORK/cnidarian.tsv") - 1))
printf 'cnidarian entries: %s (fasta) / %s (tsv)\n' "$fasta_n" "$tsv_n"
printf 'reference entries: %s\n' "$(grep -c '^>' "$WORK/references.fasta")"
if [ "$fasta_n" -ne "$tsv_n" ]; then
  echo "ERROR: fasta and tsv record counts disagree; one of them truncated" >&2
  exit 1
fi
