#!/usr/bin/env bash
# Download the inputs for the cnidarian iGluR selectivity-filter scan.
#
# Writes into a work directory (default ./work, git-ignored by convention --
# API payloads are not retained in the repository):
#   cnidarian.fasta   every UniProtKB entry in Cnidaria (taxon 6073) cross-referenced
#                     to PANTHER family PTHR18966 (IONOTROPIC GLUTAMATE RECEPTOR)
#   cnidarian.tsv     the same set with organism/length metadata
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

curl -fsS --retry 3 --max-time 300 -G "$UP/search" \
  --data-urlencode "query=$QUERY" --data-urlencode 'format=tsv' --data-urlencode 'size=500' \
  --data-urlencode 'fields=accession,id,protein_name,organism_name,organism_id,length,xref_panther' \
  -o "$WORK/cnidarian.tsv"

: > "$WORK/references.fasta"
for acc in P19491 P42262 P23818 P35439 Q05586 P73797 P0A334; do
  curl -fsS --retry 3 --max-time 60 "$UP/$acc.fasta" >> "$WORK/references.fasta"
done

curl -fsS --retry 3 --max-time 300 -L \
  'https://www.ebi.ac.uk/interpro/wwwapi/entry/pfam/PF00060/?annotation=hmm' \
  -o "$WORK/PF00060.hmm.gz"
gunzip -f "$WORK/PF00060.hmm.gz"

printf 'cnidarian entries: %s\n' "$(grep -c '^>' "$WORK/cnidarian.fasta")"
printf 'reference entries: %s\n' "$(grep -c '^>' "$WORK/references.fasta")"
