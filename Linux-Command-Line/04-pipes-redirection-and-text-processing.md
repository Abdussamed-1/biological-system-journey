# 04 — Pipes, Redirection, and Text Processing

## Standard streams

Commands normally have three streams:

- standard input (`stdin`),
- standard output (`stdout`),
- standard error (`stderr`).

## Redirecting output

```bash
printf 'sample_id\tcondition\n' > samples.tsv
printf 'S01\tcontrol\n' >> samples.tsv
some_command > run.log 2> run.err
```

- `>` creates or overwrites a file.
- `>>` appends to a file.
- `2>` redirects error messages.

Always check whether the destination already contains valuable data before using `>`.

## Connecting commands with pipes

```bash
grep -v '^#' variants.vcf | head
sort genes.txt | uniq -c | sort -nr
gzip -dc reads.fastq.gz | head -n 8
```

The pipe operator `|` sends the standard output of the command on the left to the standard input of the command on the right.

## Selecting columns with cut

```bash
cut -f 1,3 samples.tsv
cut -d ',' -f 1,2 samples.csv
```

`cut` uses tab-separated fields by default. Use `-d` to choose another single-character delimiter.

## Sorting and counting values

```bash
cut -f 2 samples.tsv | sort | uniq -c | sort -nr
sort -k1,1 -k2,2n regions.bed > regions.sorted.bed
```

The second command sorts BED-like data by the first column and then numerically by the second column.

## Replacing text with sed

```bash
sed 's/control/CTRL/g' samples.tsv
sed -n '1,10p' samples.tsv
```

Without `-i`, `sed` prints transformed text without changing the source file. This is safer while learning.

## Filtering columns with awk

```bash
awk -F '\t' '$3 > 30 {print $1, $3}' quality.tsv
awk -F '\t' 'BEGIN {OFS="\t"} $6 >= 30' variants.vcf
```

`-F` defines the input separator. `$1`, `$2`, and `$3` refer to fields. Conditions select which records to print.

## A small analysis pipeline

```bash
grep -v '^#' variants.vcf \
  | awk -F '\t' '$6 >= 30' \
  | sort -k1,1 -k2,2n \
  > high_quality_variants.tsv
```

Document each filtering decision. A technically valid command can still produce a scientifically inappropriate result if thresholds or coordinate conventions are wrong.

## Practice

Create a tab-separated table containing sample ID, condition, and read count. Build a pipeline that keeps one condition, sorts by read count, and writes the result to a new file.
