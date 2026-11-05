# 03 — Viewing and Searching Text

Text files are central to bioinformatics. FASTA, FASTQ, BED, VCF, GFF, logs, and sample sheets can all be inspected with standard command-line tools.

## Reading files

```bash
cat short_notes.txt
less large_file.txt
head -n 5 sequences.fasta
tail -n 20 analysis.log
wc -l samples.tsv
```

Use `cat` for short files and `less` for large files. In `less`, type `/pattern` to search, `n` for the next match, and `q` to quit.

## Searching with grep

```bash
grep "BRCA1" genes.tsv
grep -i "kinase" proteins.txt
grep -n '^>' sequences.fasta
grep -R -n "TODO" scripts/
grep -v '^#' variants.vcf
```

- `-i` ignores letter case.
- `-n` prints line numbers.
- `-R` searches recursively.
- `-v` keeps lines that do not match.
- `^` anchors a pattern at the start of a line.

## Finding files

```bash
find data -type f -name '*.fastq.gz'
find results -type f -size +100M
find . -type d -name logs
```

Quote wildcard patterns passed to `find`. Without quotes, the shell may expand them before `find` receives them.

## Compressed text

```bash
gzip -dc reads.fastq.gz | head -n 8
gzip -dc reads.fastq.gz | wc -l
```

`gzip -dc` decompresses to standard output without replacing the original file. This is useful for very large sequencing files.

## Useful FASTA and FASTQ checks

```bash
grep -c '^>' sequences.fasta
grep '^>' sequences.fasta | head
gzip -dc reads.fastq.gz | awk 'END {print NR / 4}'
```

Counting FASTQ lines and dividing by four is only a basic structural check. Use dedicated tools such as SeqKit, FastQC, and MultiQC for real quality control.

## Practice

Create a small FASTA file with three records. Then:

1. Display its first five lines.
2. Count its records.
3. Print only its headers.
4. Search for a chosen sequence motif.
