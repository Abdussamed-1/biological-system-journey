#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"

reference_gz="data/reference/GCF_000005845.2_ASM584v2_genomic.fna.gz"
gff_gz="data/reference/GCF_000005845.2_ASM584v2_genomic.gff.gz"
r1="data/raw/DRR031244_1.fastq.gz"
r2="data/raw/DRR031244_2.fastq.gz"
reference="data/reference/GCF_000005845.2_ASM584v2_genomic.fna"
out="results/alignment"
mkdir -p "$out"

for file in "$reference_gz" "$gff_gz" "$r1" "$r2"; do
  [[ -s "$file" ]] || { printf 'Eksik girdi: %s\n' "$file" >&2; exit 1; }
done

if [[ ! -s "$reference" ]]; then
  gzip -dc "$reference_gz" > "$reference"
fi
samtools faidx "$reference"

printf 'R1/R2 okumaları MG1655 referansına hizalanıyor...\n'
minimap2 -t 4 -ax sr "$reference" "$r1" "$r2" 2> "$out/minimap2.log" \
  | samtools sort -@ 4 -m 1G -o "$out/DRR031244_MG1655.sorted.bam" -
samtools index "$out/DRR031244_MG1655.sorted.bam"
samtools flagstat -@ 4 "$out/DRR031244_MG1655.sorted.bam" \
  > "$out/flagstat.txt"

# Primary, mapped alignments with mapping quality >= 20 for CDS coverage.
samtools view -@ 4 -b -F 0x904 -q 20 \
  -o "$out/DRR031244_MG1655.primary_q20.bam" \
  "$out/DRR031244_MG1655.sorted.bam"
samtools index "$out/DRR031244_MG1655.primary_q20.bam"

# GFF coordinates are one-based inclusive; BED starts are zero-based.
gzip -dc "$gff_gz" | awk -F '\t' 'BEGIN { OFS="\t" }
  $3 == "CDS" {
    gene = ""; locus = ""
    n = split($9, attributes, ";")
    for (i = 1; i <= n; i++) {
      if (attributes[i] ~ /^gene=/) gene = substr(attributes[i], 6)
      if (attributes[i] ~ /^locus_tag=/) locus = substr(attributes[i], 11)
    }
    name = gene != "" ? gene : locus
    if (name == "") name = "CDS_" NR
    print $1, $4 - 1, $5, name, 0, $7
  }' > "$out/MG1655_CDS.bed"

bedtools coverage -a "$out/MG1655_CDS.bed" \
  -b "$out/DRR031244_MG1655.primary_q20.bam" \
  > "$out/CDS_breadth.tsv"
bedtools coverage -mean -a "$out/MG1655_CDS.bed" \
  -b "$out/DRR031244_MG1655.primary_q20.bam" \
  > "$out/CDS_mean_depth.tsv"

printf 'Hizalama ve CDS kapsamı tamamlandı: %s\n' "$out"
sed -n '1,16p' "$out/flagstat.txt"
