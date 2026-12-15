#!/usr/bin/env bash
set -euo pipefail

mkdir -p results
files=(data/raw/DRR031244_1.fastq.gz data/raw/DRR031244_2.fastq.gz)

for file in "${files[@]}"; do
  if [[ ! -f "$file" ]]; then
    printf 'Dosya bulunamadı: %s\n' "$file" >&2
    exit 1
  fi
  gzip -t "$file"
done

{
  printf 'dosya\tokuma_sayisi\ttoplam_baz\tortalama_uzunluk\tgc_yuzdesi\n'
  for file in "${files[@]}"; do
    gzip -dc "$file" | awk -v name="$(basename "$file")" '
      NR % 4 == 1 && substr($0, 1, 1) != "@" { bad = 1 }
      NR % 4 == 2 {
        reads++
        length_now = length($0)
        bases += length_now
        seq = toupper($0)
        gc += gsub(/[GC]/, "", seq)
      }
      NR % 4 == 3 && substr($0, 1, 1) != "+" { bad = 1 }
      NR % 4 == 0 && length($0) != length_now { bad = 1 }
      END {
        if (bad || NR % 4 != 0) {
          printf "FASTQ yapısı geçersiz: %s\n", name > "/dev/stderr"
          exit 1
        }
        printf "%s\t%d\t%d\t%.1f\t%.2f\n", name, reads, bases, reads ? bases / reads : 0, bases ? 100 * gc / bases : 0
      }'
  done
} | tee results/fastq_summary.tsv

printf 'Özet kaydedildi: results/fastq_summary.tsv\n'
