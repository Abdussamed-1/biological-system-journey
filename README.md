# Biological System Journey

A **100-day, hands-on learning path** from the Linux command line and Git/GitHub to bioinformatics and molecular docking.

This repository is designed for learners who have never used a terminal. The goal is not to memorize commands, but to develop safe file-management, version-control, reproducible-analysis, and scientific-data-processing habits.

Start here: [Bioinformatics Days 1–4](Bioinformatics/README.md) · [Linux Command Line lessons](Linux-Command-Line/README.md) · [Contributor Guide](CONTRIBUTING.md)

> [!IMPORTANT]
> Do not run commands without understanding them. Read the explanation, check your current directory with `pwd`, and practice in a disposable directory whenever possible.

## Table of contents

- [Learning outcomes](#learning-outcomes)
- [Before you begin](#before-you-begin)
- [Create a GitHub account](#create-a-github-account)
- [Linux Command Line setup helper](#linux-command-line-setup-helper)
- [Install Git and a terminal](#install-git-and-a-terminal)
- [Configure Git](#configure-git)
- [Clone a repository](#clone-a-repository)
- [Linux Command Line lessons](#linux-command-line-lessons)
- [Preparing for bioinformatics](#preparing-for-bioinformatics)
- [Preparing for molecular docking](#preparing-for-molecular-docking)
- [100-day learning plan](#100-day-learning-plan)
- [How to contribute](#how-to-contribute)
- [Resources](#resources)

## Learning outcomes

By the end of the 100 days, you should be able to:

- navigate a Linux terminal and manage files safely;
- create Bash pipelines and small scripts;
- track changes with Git and collaborate through GitHub;
- recognize FASTA, FASTQ, SAM/BAM, BED, VCF, PDB, and PDBQT files;
- perform basic quality control, sequence searching, and genomic-data processing;
- explain the main decisions involved in receptor and ligand preparation;
- build an introductory molecular-docking workflow with a tool such as AutoDock Vina;
- document commands, environments, data, and results for reproducible analysis.

## Before you begin

### Git, GitHub, a terminal, and Bash are different things

| Concept | Short explanation |
|---|---|
| **Terminal** | A text interface used to communicate with a computer. |
| **Shell** | A program that interprets commands. Bash and Zsh are common shells. |
| **Linux** | An operating-system family widely used on servers and in bioinformatics. |
| **Git** | A version-control tool that records changes to files on your computer. |
| **GitHub** | A platform for hosting Git repositories and collaborating online. |
| **Repository** | A project directory together with its Git history. |

### Practice safely

Create a dedicated practice area:

```bash
mkdir -p ~/bioinformatics-journey/practice
cd ~/bioinformatics-journey/practice
pwd
```

- `mkdir -p` creates a directory and any missing parent directories.
- `cd` changes the current directory.
- `pwd` prints the full path of the current directory.

Check targets carefully before using `rm`, `mv`, `chmod`, `sudo`, or `>`.

```bash
# First inspect which files match:
ls *.tmp

# Remove them only when you are certain:
rm -i *.tmp
```

> [!WARNING]
> `rm -rf` does not send files to the recycle bin. Avoid it unless you fully understand the target. Never run a `sudo` command copied from the internet without understanding what it changes.

## Create a GitHub account

1. Visit [github.com/signup](https://github.com/signup).
2. Choose an email address, a strong password, and a username.
3. Complete email verification.
4. Enable **two-factor authentication (2FA)** to protect the account.
5. Add a short biography and your interests to your profile if you wish.

Your username becomes part of your profile address: `https://github.com/YOUR_USERNAME`

> Your GitHub account and the Git configuration on your computer are related but separate. Git configuration is covered below.

## Linux Command Line setup helper

The Linux and Bash materials are stored in [`Linux-Command-Line/`](Linux-Command-Line/README.md). The setup helper supports Debian/Ubuntu through `apt-get` and Fedora/RHEL through `dnf`.

Clone the repository and make the helper executable:

```bash
git clone https://github.com/YOUR_USERNAME/biological-system-journey.git
cd biological-system-journey
chmod u+x Linux-Command-Line/linux_bioinformatics_setup.bash
```

Check for missing tools without changing the system:

```bash
./Linux-Command-Line/linux_bioinformatics_setup.bash check
```

Install the basic Linux and Git tools:

```bash
./Linux-Command-Line/linux_bioinformatics_setup.bash install
```

Create a bioinformatics project structure:

```bash
./Linux-Command-Line/linux_bioinformatics_setup.bash \
  project "$HOME/projects/my-first-analysis"
```

Configure your Git identity separately:

```bash
./Linux-Command-Line/linux_bioinformatics_setup.bash \
  git-config "Your Full Name" "your-github-email@example.com"
```

Run installation and project creation together:

```bash
./Linux-Command-Line/linux_bioinformatics_setup.bash \
  setup "$HOME/projects/my-first-analysis"
```

> [!NOTE]
> The `install` and `setup` commands install system packages and may request your `sudo` password. Review the helper with `check` and `help` first. It does not overwrite an existing project `README.md` or `.gitignore`.

## Install Git and a terminal

### Ubuntu or Debian

```bash
sudo apt update
sudo apt install git curl wget build-essential
git --version
```

### Fedora

```bash
sudo dnf install git curl wget
git --version
```

### macOS

Open Terminal and run:

```bash
git --version
```

If Git is unavailable, macOS may offer to install the Xcode Command Line Tools. If you use Homebrew, another option is `brew install git`.

### Windows

Two suitable options are:

1. Install [Git for Windows](https://git-scm.com/download/win) and use **Git Bash**.
2. Install [WSL](https://learn.microsoft.com/windows/wsl/install) with Ubuntu for a more complete Linux environment.

The examples in this repository use Bash syntax. PowerShell syntax differs in several areas.

## Configure Git

Replace the example name and email address with your own:

```bash
git config --global user.name "Your Full Name"
git config --global user.email "your-github-email@example.com"
git config --global init.defaultBranch main
git config --global core.autocrlf input
```

Review the configuration and its source files:

```bash
git config --list --show-origin
```

You can connect Git to GitHub with HTTPS or SSH:

- **HTTPS:** straightforward for beginners. When authentication is required, use a supported credential manager or personal access token instead of a GitHub account password.
- **SSH:** convenient for regular use. Create a key pair and add the public key to GitHub. See the [GitHub SSH documentation](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

Never commit passwords, access tokens, or private SSH keys.

## Clone a repository

Cloning downloads a repository's files **and its Git history** to your computer.

1. Open the repository page on GitHub.
2. Select the green **Code** button.
3. Copy the HTTPS or SSH URL.
4. Open a terminal in the directory where you store projects.

HTTPS example:

```bash
mkdir -p ~/projects
cd ~/projects
git clone https://github.com/USERNAME/REPOSITORY.git
cd REPOSITORY
git status
```

SSH example:

```bash
git clone git@github.com:USERNAME/REPOSITORY.git
```

Common Git commands:

| Command | Purpose |
|---|---|
| `git status` | Shows modified, staged, and untracked files. |
| `git diff` | Shows line changes that have not been staged. |
| `git add FILE` | Stages a file for the next commit. |
| `git commit -m "message"` | Creates a local record of the staged changes. |
| `git log --oneline --graph` | Displays a compact commit history. |
| `git pull --rebase` | Retrieves remote changes and reapplies local commits. |
| `git push` | Sends local commits to a remote repository. |

A basic workflow:

```bash
git status
git diff
git add README.md
git commit -m "docs: add Linux learning notes"
git pull --rebase
git push
```

## Linux Command Line lessons

The Linux material is divided into focused English lessons:

1. [Terminal and navigation](Linux-Command-Line/01-terminal-and-navigation.md)
2. [Files and directories](Linux-Command-Line/02-files-and-directories.md)
3. [Viewing and searching text](Linux-Command-Line/03-viewing-and-searching-text.md)
4. [Pipes, redirection, and text processing](Linux-Command-Line/04-pipes-redirection-and-text-processing.md)
5. [Bash scripting and processes](Linux-Command-Line/05-bash-scripting-and-processes.md)
6. [Bioinformatics on the command line](Linux-Command-Line/06-bioinformatics-command-line.md)

Start with the [Linux Command Line index](Linux-Command-Line/README.md) and complete the practice activity at the end of each lesson.

## Preparing for bioinformatics

The first conceptual lessons are available in [Bioinformatics](Bioinformatics/README.md):

1. [Introduction to Bioinformatics: From Cells to Data](Bioinformatics/01-day-introduction-to-bioinformatics.md)
2. [DNA, Genomes, and the Creation of Genetic Data](Bioinformatics/02-day-dna-genome-and-genetic-data.md)
3. [From DNA to RNA and Protein: Gene Expression](Bioinformatics/03-day-dna-rna-protein-and-expression.md)
4. [From Omics Data to Biological Interpretation](Bioinformatics/04-day-omics-to-biological-interpretation.md)

### Recommended project structure

```text
project/
├── README.md
├── data/
│   ├── raw/          # Unmodified raw data
│   └── processed/    # Derived or processed data
├── envs/             # Environment definitions
├── scripts/          # Bash, Python, or R scripts
├── results/          # Tables and analysis outputs
├── logs/             # Execution records
└── docs/             # Notes and methods
```

Treat raw data as read-only. Write derived data to `processed/` or `results/`. Large FASTQ, BAM, and PDBQT files normally do not belong in Git.

Example `.gitignore`:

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

### FASTA

In FASTA, a line beginning with `>` is a record header. The following line or lines contain the sequence.

```bash
head sequences.fasta
grep -c '^>' sequences.fasta
grep '^>' sequences.fasta | head
```

Use a tested tool such as SeqKit for robust statistics on large or multiline FASTA files.

### FASTQ

A FASTQ record normally uses four lines: an identifier, a sequence, `+`, and a quality string.

For a hands-on walkthrough using the DRR031244 paired FASTQ files and Linux
commands, see [the terminal analysis guide](data-analysis/README.md).

```bash
gzip -dc reads.fastq.gz | head -n 8
gzip -dc reads.fastq.gz | awk 'END {print NR / 4}'
```

Line counting is only a structural check. Use FastQC and MultiQC for real sequencing-quality assessment.

### TSV, CSV, BED, and VCF

```bash
head variants.vcf
grep -v '^#' variants.vcf | wc -l
awk -F '\t' '$6 >= 30' variants.vcf > high_quality.vcf
sort -k1,1 -k2,2n regions.bed > regions.sorted.bed
```

VCF header lines begin with `#`. BED commonly uses zero-based, half-open coordinates, but coordinate conventions differ among formats. Always check the relevant specification and tool documentation.

### Common tool families

| Task | Example tools |
|---|---|
| Environment and package management | Conda, Mamba, Bioconda |
| Sequence files | SeqKit |
| Read quality control | FastQC, MultiQC |
| Adapter and quality trimming | fastp, Cutadapt |
| Sequence similarity | BLAST+ |
| Read alignment | BWA, Bowtie2, minimap2 |
| SAM/BAM processing | samtools |
| Genomic intervals | BEDTools |
| Variant processing | bcftools |
| Workflow management | Snakemake, Nextflow |

Prefer isolated project environments over installing every tool into one shared environment.

```bash
conda create -n bio101 -c conda-forge -c bioconda \
  seqkit fastqc multiqc samtools bedtools
conda activate bio101
conda env export --from-history > envs/bio101.yml
```

> Package versions, channels, and installation recommendations can change. Check the current official documentation and Bioconda recipe before installing a tool.

### A small quality-control pipeline

```bash
mkdir -p results/qc logs
fastqc data/raw/*.fastq.gz \
  --outdir results/qc \
  2> logs/fastqc.err
multiqc results/qc \
  --outdir results/qc \
  2> logs/multiqc.err
```

This workflow preserves raw FASTQ files, writes reports to a separate directory, and records error output.

## Preparing for molecular docking

Molecular docking is not simply a command to run. Results depend on decisions about protonation, tautomers, charges, missing residues, metal ions, water molecules, the binding site, and the search box.

### Common files and tools

| Topic | Example |
|---|---|
| Protein structure | PDB / mmCIF |
| Ligand structure | SDF / MOL2 / SMILES |
| Vina input | PDBQT |
| Structure source | RCSB PDB |
| File conversion | Open Babel |
| Visualization | PyMOL, ChimeraX |
| Docking | AutoDock Vina |

### First command-line inspection

```bash
head receptor.pdb
grep '^ATOM' receptor.pdb | wc -l
grep '^HETATM' receptor.pdb | head
grep '^ATOM' receptor.pdb | cut -c 22 | sort | uniq -c
```

PDB is a fixed-column format, so selected fields can be inspected with tools such as `cut`. Do not prepare a structure by blindly deleting PDB lines with `grep`; use validated preparation methods and visual inspection.

Example conversion with Open Babel:

```bash
obabel ligand.sdf -O ligand.mol2
```

Schematic Vina command:

```bash
vina \
  --receptor receptor.pdbqt \
  --ligand ligand.pdbqt \
  --center_x 0 --center_y 0 --center_z 0 \
  --size_x 20 --size_y 20 --size_z 20 \
  --exhaustiveness 8 \
  --out results/ligand_docked.pdbqt \
  --log logs/vina.log
```

The center coordinates above are placeholders. Determine them from the binding site of the actual receptor. A docking score alone does not prove biological binding or therapeutic activity. Inspect poses, interactions, controls, and method limitations.

## 100-day learning plan

The suggested daily study time is 45–90 minutes. Use this cycle each day:

1. Read the topic.
2. Practice on a small example.
3. Record what you learned in `notes/day-XX.md`.
4. Create a meaningful Git commit.

### Days 1–10 — Terminal foundations

| Day | Topic | Daily output |
|---:|---|---|
| 1 | Terminal, shell, Linux, and paths | Notes on `pwd`, `whoami`, and `date` |
| 2 | `ls`, hidden files, absolute and relative paths | Directory-exploration exercise |
| 3 | `cd`, `.`, `..`, `~`, and `-` | Navigation mini-guide |
| 4 | `mkdir`, `touch`, `cp`, and `mv` | Practice project tree |
| 5 | `rm`, `rmdir`, and safe deletion | Deletion-risk notes |
| 6 | `cat`, `less`, `head`, and `tail` | Text-file inspection |
| 7 | `man`, `--help`, `type`, and `command -v` | Help summary for three commands |
| 8 | Wildcards and brace expansion | File-grouping exercise |
| 9 | Single quotes, double quotes, and escaping | Examples showing quoting differences |
| 10 | Review and mini-project | Organized `practice/` directory |

### Days 11–20 — Text processing and Bash

| Day | Topic | Daily output |
|---:|---|---|
| 11 | Standard input/output, `>`, `>>`, and `2>` | Separate output and error logs |
| 12 | Pipes with `|` | Three-stage pipeline |
| 13 | `grep` and regular-expression basics | Header or line filter |
| 14 | `sort`, `uniq`, and `wc` | Frequency table |
| 15 | `cut`, `paste`, and `tr` | TSV-column exercise |
| 16 | `sed` fundamentals | Text-cleaning example |
| 17 | `awk` fundamentals | Conditional column filter |
| 18 | `find` and safe batch operations | Extension-based file list |
| 19 | Variables and environment variables | Command using a `sample` variable |
| 20 | Mini-project | TSV summary script |

### Days 21–30 — Git and GitHub

| Day | Topic | Daily output |
|---:|---|---|
| 21 | Git versus GitHub and account security | Verified account with 2FA |
| 22 | Git installation and `git config` | Identity settings |
| 23 | `git init`, working tree, and staging | First local repository |
| 24 | `status`, `diff`, `add`, and `commit` | Three meaningful commits |
| 25 | `.gitignore` | Data-aware ignore file |
| 26 | GitHub repository and remotes | Connected remote repository |
| 27 | `clone`, `pull`, and `push` | Cloned repository |
| 28 | Branch creation and merging | `feature/...` branch |
| 29 | Forks, issues, and pull requests | Practice PR description |
| 30 | Mini-project | Learning notes published on GitHub |

### Days 31–40 — Reliable Bash scripts

| Day | Topic | Daily output |
|---:|---|---|
| 31 | Shebang and executable permissions | First `.bash` script |
| 32 | Positional arguments: `$1`, `$@`, and `$#` | Argument-processing script |
| 33 | `if`, tests, and file validation | Input validation |
| 34 | `for` and `while` loops | Multi-file loop |
| 35 | Functions | Reusable logging function |
| 36 | `set -Eeuo pipefail` and `trap` | Script that exposes failures safely |
| 37 | Exit codes and `&&` / `||` | Success and failure notes |
| 38 | Processes: `ps`, `top`, and `jobs` | Process-observation exercise |
| 39 | `tar`, `gzip`, and checksums | Verified archive |
| 40 | Mini-project | Batch-analysis script with logs |

### Days 41–50 — Biological data formats

| Day | Topic | Daily output |
|---:|---|---|
| 41 | DNA, RNA, proteins, and references | Concept glossary |
| 42 | FASTA structure | Record count and header list |
| 43 | FASTQ and Phred quality | Four-line record inspection |
| 44 | Streaming gzip-compressed data | Inspect FASTQ without extracting it |
| 45 | SAM/BAM concepts | Field and flag notes |
| 46 | BED and coordinate systems | Three genomic intervals |
| 47 | VCF structure | Header and variant separation |
| 48 | GFF/GTF annotations | Feature-type summary |
| 49 | PDB/mmCIF, SDF, MOL2, and SMILES | Structural-format comparison |
| 50 | Mini-project | Format-identification checklist |

### Days 51–60 — Environments and quality control

| Day | Topic | Daily output |
|---:|---|---|
| 51 | Conda/Mamba and isolated environments | `bio101` environment |
| 52 | Bioconda channels and version pinning | Environment setup notes |
| 53 | Exporting `environment.yml` | Re-creatable environment |
| 54 | FASTA/FASTQ statistics with SeqKit | `seqkit stats` report |
| 55 | Running FastQC | Single-sample QC report |
| 56 | Combining reports with MultiQC | Combined HTML report |
| 57 | Adapter and quality trimming | fastp/Cutadapt comparison |
| 58 | Separating raw and processed data | Standard project structure |
| 59 | Metadata and sample naming | `samples.tsv` |
| 60 | Mini-project | Reproducible QC workflow |

### Days 61–70 — Sequence-analysis foundations

| Day | Topic | Daily output |
|---:|---|---|
| 61 | BLAST concepts: query, subject, and database | Concept notes |
| 62 | Local BLAST+ database | Small example database |
| 63 | `blastn`, `blastp`, and tabular output | Result TSV |
| 64 | E-value, identity, and coverage | Filtering criteria |
| 65 | Pairwise and multiple alignment | Alignment comparison |
| 66 | Choosing BWA, Bowtie2, or minimap2 | Tool-selection table |
| 67 | SAM flags and CIGAR | Explanation of five records |
| 68 | `samtools view`, `sort`, and `index` | Sorted BAM and BAI |
| 69 | `samtools flagstat` and coverage | Alignment summary |
| 70 | Mini-project | FASTA similarity report |

### Days 71–80 — Genomic intervals and automation

| Day | Topic | Daily output |
|---:|---|---|
| 71 | BEDTools `intersect` | Overlapping intervals |
| 72 | `coverage`, `closest`, and `merge` | Interval summary |
| 73 | Viewing and filtering with bcftools | Filtered VCF |
| 74 | Coordinate and sorting compatibility | Error checklist |
| 75 | Looping over samples with Bash | Batch-analysis script |
| 76 | Make/Snakemake concepts | Rule and dependency diagram |
| 77 | First Snakemake rule | Workflow producing one output |
| 78 | Configuration and sample sheets | Parameterized workflow |
| 79 | Logs, benchmarks, and dry runs | Execution record |
| 80 | Mini-project | QC and summary workflow |

### Days 81–90 — Molecular-docking foundations

| Day | Topic | Daily output |
|---:|---|---|
| 81 | Protein structure and PDB/mmCIF | Annotated structure notes |
| 82 | Ligands, SMILES, SDF, and MOL2 | Format-conversion exercise |
| 83 | Visual inspection with PyMOL/ChimeraX | Binding-site screenshot |
| 84 | Receptor-preparation decisions | Water, ion, and missing-residue checklist |
| 85 | Ligand protonation, tautomers, and charges | Preparation assumptions |
| 86 | PDBQT and torsions | Input-validation notes |
| 87 | Grid center and box size | Coordinate record |
| 88 | Running AutoDock Vina | Poses and log file |
| 89 | Evaluating scores, poses, and interactions | Visual pose review |
| 90 | Mini-project | Example docking with a control ligand |

### Days 91–100 — Reproducible capstone project

| Day | Topic | Daily output |
|---:|---|---|
| 91 | Research question and scope | One-paragraph objective |
| 92 | Data source, license, and checksum | `data/README.md` |
| 93 | Directory structure and Git initialization | Clean project skeleton |
| 94 | Environment and version pinning | `environment.yml` |
| 95 | Data-preparation script | One-command preparation |
| 96 | Main analysis workflow | Re-runnable workflow |
| 97 | Controls and failure tests | Validation report |
| 98 | Result tables and figures | Organized `results/` directory |
| 99 | README: methods, usage, and limitations | Complete project documentation |
| 100 | Clean-clone reproduction and sharing | Versioned final release |

## How to contribute

Contributions from beginners, students, researchers, and developers are welcome. You do not need to be an expert to help. A clear typo fix, a tested example, or a better beginner explanation can be a valuable contribution.

### Ways you can contribute

| Contribution | Example |
|---|---|
| Documentation | Correct spelling, improve wording, or repair a link |
| Bioinformatics lesson | Explain a data format, algorithm, or biological concept |
| Linux lesson | Add a safe command example or practice activity |
| Exercise | Add a small task with an expected outcome |
| Scientific correction | Correct an inaccurate statement and provide a reliable source |
| Setup or code | Improve the Bash helper, validation, or reproducibility |
| Accessibility | Make explanations, headings, or examples easier to follow |

### Contribution workflow at a glance

```text
Check issues or discuss the idea
              ↓
Fork the repository
              ↓
Clone your fork
              ↓
Create a focused branch
              ↓
Make and test one related change
              ↓
Commit and push the branch
              ↓
Open a pull request
              ↓
Respond to review feedback
```

If this is your first open-source contribution, a spelling correction or small documentation improvement is a good starting point.

Read the complete [Contributor Guide](CONTRIBUTING.md) for the fork, branch, commit, rebase, testing, and pull-request workflow.

## Suggested learning journal

Save the following template as `notes/day-XX.md`:

```markdown
# Day XX — Topic

## What did I learn today?

## Commands I used

## Error encountered and solution

## Output produced

## What will I do tomorrow?
```

## Resources

- [Creating a GitHub account](https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github)
- [GitHub: cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
- [Pro Git book](https://git-scm.com/book/en/v2)
- [The Linux Command Line](https://linuxcommand.org/tlcl.php)
- [Software Carpentry: The Unix Shell](https://swcarpentry.github.io/shell-novice/)
- [Bioconda documentation](https://bioconda.github.io/)
- [SeqKit documentation](https://bioinf.shenwei.me/seqkit/)
- [SAM/BAM format specifications](https://samtools.github.io/hts-specs/)
- [RCSB Protein Data Bank](https://www.rcsb.org/)
- [AutoDock Vina documentation](https://autodock-vina.readthedocs.io/)

## License

See [LICENSE](LICENSE) for the terms that apply to this project.

---

Running a command is only the beginning. Scientific work also requires recording **why the command was used, which input it processed, and which output it produced**.
