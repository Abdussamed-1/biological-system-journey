# 06 — Bioinformatics on the Command Line

## Recommended project structure

```text
project/
├── README.md
├── data/
│   ├── raw/
│   └── processed/
├── envs/
├── scripts/
├── results/
├── logs/
├── docs/
└── notes/
```

Treat `data/raw/` as read-only. Write derived data to `data/processed/` or `results/`.

## Files that usually do not belong in Git

```gitignore
data/raw/
*.fastq.gz
*.fq.gz
*.bam
*.bai
*.pdbqt
results/tmp/
.DS_Store
```

Do not commit passwords, tokens, private SSH keys, controlled human data, or other sensitive information.

## FASTA

```bash
head sequences.fasta
grep -c '^>' sequences.fasta
grep '^>' sequences.fasta | head
```

For robust statistics on multiline FASTA files, prefer a tested tool such as SeqKit over increasingly complex ad hoc commands.

## FASTQ

```bash
gzip -dc reads.fastq.gz | head -n 8
gzip -dc reads.fastq.gz | awk 'END {print NR / 4}'
```

FASTQ normally uses four lines per record: identifier, sequence, `+`, and quality string. Structural line counting is not a replacement for FastQC or MultiQC.

## VCF and BED

```bash
grep -v '^#' variants.vcf | wc -l
awk -F '\t' '$6 >= 30' variants.vcf > high_quality.vcf
sort -k1,1 -k2,2n regions.bed > regions.sorted.bed
```

Check format specifications and coordinate conventions. BED commonly uses zero-based, half-open coordinates, while other formats may use different conventions.

## Common tool families

| Task | Example tools |
|---|---|
| Environments and packages | Conda, Mamba, Bioconda |
| Sequence files | SeqKit |
| Read quality control | FastQC, MultiQC |
| Adapter and quality trimming | fastp, Cutadapt |
| Sequence similarity | BLAST+ |
| Read alignment | BWA, Bowtie2, minimap2 |
| SAM/BAM processing | samtools |
| Genomic intervals | BEDTools |
| Variant processing | bcftools |
| Workflows | Snakemake, Nextflow |

## An isolated software environment

```bash
conda create -n bio101 -c conda-forge -c bioconda \
  seqkit fastqc multiqc samtools bedtools
conda activate bio101
conda env export --from-history > envs/bio101.yml
```

Package channels and supported versions can change. Check current official and Bioconda documentation before installation.

## A small quality-control pipeline

```bash
mkdir -p results/qc logs
fastqc data/raw/*.fastq.gz \
  --outdir results/qc \
  2> logs/fastqc.err
multiqc results/qc \
  --outdir results/qc \
  2> logs/multiqc.err
```

This workflow preserves raw reads, stores reports separately, and records errors.

## Molecular docking preparation

Inspecting a PDB file from the command line can be useful:

```bash
head receptor.pdb
grep '^ATOM' receptor.pdb | wc -l
grep '^HETATM' receptor.pdb | head
grep '^ATOM' receptor.pdb | cut -c 22 | sort | uniq -c
```

Do not prepare a receptor by blindly deleting PDB lines with `grep`. Protonation, missing residues, metals, waters, ligands, charges, and binding-site choices require validated tools and visual inspection.

## Practice

Create a small project with `data/raw`, `results`, and `logs`. Add a tiny public FASTA example, calculate basic statistics with SeqKit, record the tool version, and commit only the reproducible inputs and notes.
