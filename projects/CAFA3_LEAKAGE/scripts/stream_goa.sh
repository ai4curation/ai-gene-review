#!/usr/bin/env bash
# Fetch one archived UniProt-GOA release (goa_uniprot_all.gaf.<N>.gz, 4-5 GB) with
# parallel HTTP range requests (EBI throttles each connection to ~0.4 MB/s), then keep
#   (a) every row on a protein of the CAFA3 target taxa (column 13), and
#   (b) every experimental row (CAFA evidence codes plus the HT codes) in any taxon.
# The downloaded parts are deleted once the filtered, gzipped GAF is written.
# With a third argument, a file of UniProtKB accessions (one per line), keep only the
# rows on those accessions instead (a gawk hash lookup on column 2; much faster).
# That mode drops homologs' and other taxa's experimental rows, so never use its output
# as a benchmark baseline or current file (cafa3_benchmark.py records the full filter).
# Usage: stream_goa.sh <release-number> <out.gaf.gz> [accessions.txt]
set -euo pipefail
command -v gawk >/dev/null || { echo "stream_goa.sh needs gawk" >&2; exit 1; }
# Portable file size and SHA-256 (BSD/macOS and GNU/Linux).
filesize() { stat -c %s "$1" 2>/dev/null || stat -f %z "$1"; }
export -f filesize
if command -v sha256sum >/dev/null; then sha256() { sha256sum; }; else sha256() { shasum -a 256; }; fi
release=$1
out=$2
accessions=${3:-}
url="http://ftp.ebi.ac.uk/pub/databases/GO/goa/old/UNIPROT/goa_uniprot_all.gaf.${release}.gz"
parts="${out}.parts"
mkdir -p "$parts"
size=$(curl -sSfI "$url" | tr -d '\r' | awk 'tolower($1)=="content-length:"{print $2}')
n=48
chunk=$(( (size + n - 1) / n ))
for i in $(seq 0 $((n - 1))); do
  start=$(( i * chunk )); end=$(( start + chunk - 1 )); [ $end -ge $size ] && end=$((size - 1))
  printf '%03d %d %d\n' $i $start $end
done | xargs -P 10 -n 3 bash -c '[ -s "$0/$1" ] && [ $(filesize "$0/$1") -eq $(( $3 - $2 + 1 )) ] || curl -sSf --retry 20 --retry-all-errors --retry-delay 15 -r "$2-$3" -o "$0/$1" "'"$url"'"' "$parts"
got=$(cat "$parts"/* | wc -c | tr -d ' ')
[ "$got" -eq "$size" ] || { echo "size mismatch $got != $size" >&2; exit 1; }
taxa="9606 3702 10090 7227 224308 83333 99287 10116 44689 8355 243232 559292 237561 7955 160488 273057 284812 243273 208963 85962"
if [ -n "$accessions" ]; then
  cat "$parts"/* | tee >(sha256 | cut -d' ' -f1 > "${out}.source.sha256") | gzip -dc \
    | LC_ALL=C gawk -F'\t' 'NR==FNR {want[$1]; next} /^!/ || ($2 in want)' "$accessions" - | gzip -c > "${out}.part"
else
cat "$parts"/* | tee >(sha256 | cut -d' ' -f1 > "${out}.source.sha256") | gzip -dc \
  | LC_ALL=C gawk -F'\t' -v taxa="$taxa" '
      BEGIN { n = split(taxa, t, " "); for (i = 1; i <= n; i++) keep["taxon:" t[i]] = 1;
              split("EXP IDA IPI IMP IGI IEP TAS IC HTP HDA HMP HGI HEP", e, " "); for (i in e) xc[e[i]] = 1 }
      /^!/ { if (NR < 40) print; next }
      { split($13, tx, "|"); if ((tx[1] in keep) || ($7 in xc)) print }' \
  | gzip -c > "${out}.part"
fi
mv "${out}.part" "$out"
echo "$url" > "${out}.url"
echo "$size" > "${out}.source.size"
rm -rf "$parts"
