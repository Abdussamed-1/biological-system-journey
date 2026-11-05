# Day 4 — From Omics Data to Biological Interpretation

## Learning goals

Today we will compare genomics, transcriptomics, proteomics, and metabolomics. We will also build a conceptual map of how these data become an organized computational analysis and where Linux and Python will fit later.

This lesson is conceptual and does not contain Linux commands or Python code.

---

## 1. Why is one data layer not enough?

Knowing a cell's genome does not completely describe what the cell is doing at a particular moment. Cellular state emerges from several connected layers:

```text
Genetic potential
        ↓
Use of genetic information
        ↓
Protein production and regulation
        ↓
Metabolic and cellular activity
        ↓
Observable characteristics
```

Each omics field measures a different part of this system.

---

## 2. Major omics fields

### Genomics

Genomics studies DNA sequences, genome organization, and genetic variation.

Example questions:

- Which variants are present in a sample?
- Which genes are found in a microbial genome?
- Which genetic differences occur between populations?

### Transcriptomics

Transcriptomics studies the RNA molecules present in a cell or tissue under defined conditions.

Example questions:

- Which genes change their RNA abundance in disease?
- How does a cell respond to treatment?
- Which RNA forms are produced?

### Proteomics

Proteomics studies proteins, their abundance, and some of their chemical modifications and interactions.

Example questions:

- Which proteins change in abundance?
- Which modifications are present on a protein?
- Which proteins interact with one another?

### Metabolomics

Metabolomics studies small molecules and metabolic products in a biological system.

Example questions:

- Which metabolites change in a disease?
- What are the metabolic effects of a drug?
- How does cellular energy use change?

---

## 3. Comparing omics layers

| Field | Main biological material | What it approximately represents | Example output |
|---|---|---|---|
| Genomics | DNA | Genetic potential and variation | Sequences and variant tables |
| Transcriptomics | RNA | Use of genes under defined conditions | Gene-expression matrix |
| Proteomics | Proteins | Protein abundance and state | Protein or peptide table |
| Metabolomics | Metabolites | Products of metabolic activity | Metabolite-intensity table |

These fields do not have perfectly rigid boundaries. Each technology has its own measurement limits and processing requirements.

---

## 4. What is multi-omics?

Studying the same biological system through more than one omics layer is called a **multi-omics** approach.

In a disease study:

- genomics may reveal genetic variation;
- transcriptomics may reveal RNA-level differences;
- proteomics may reveal changes in proteins;
- metabolomics may reveal changes in small molecules and metabolic state.

Combining these layers can be powerful, but samples, measurement scales, identifiers, and technical effects must be harmonized. More data layers do not automatically produce a clearer answer.

---

## 5. A shared model for turning data into evidence

Although the data type changes, the overall logic of a reliable study is similar:

```text
1. Define the biological question
2. Design the experiment and sampling strategy
3. Create accurate metadata
4. Generate raw data
5. Preserve raw data unchanged
6. Perform quality control
7. Preprocess the data
8. Extract measurements or features
9. Perform statistical comparisons
10. Add biological annotation
11. Visualize and interpret the findings
12. Validate and report the results
```

### Why does metadata matter?

Metadata is information that describes the data. It can include:

- sample identifier;
- experimental group;
- tissue or cell type;
- measurement date;
- instrument or protocol;
- biological and technical replicate information.

A data file loses much of its scientific value if we do not know which sample and experimental condition it represents.

---

## 6. Reproducibility

An analysis is reproducible when another person can use the same data and documented method to obtain comparable results.

At minimum, record:

- the source of the data;
- reference and dataset versions;
- software and software versions;
- analysis parameters;
- sample metadata;
- the order of processing steps;
- descriptions of result files;
- limitations of the method.

Linux and Python will help us build the technical side of this organization. Git will help track changes in text-based scripts and documentation.

---

## 7. Preparing for Linux and Python integration

A future analysis project may use the following structure:

```text
data/raw/       → Unmodified raw data
data/processed/ → Processed intermediate data
scripts/        → Bash and Python analyses
results/        → Result tables and figures
logs/           → Program execution records
docs/           → Methods and explanations
```

### Linux layer

Linux will help us preserve an organized file structure, run programs, stream large data files, and connect analysis steps.

### Python layer

Python will help us read tables and sequences, transform data, perform validation checks, calculate summaries, and visualize results.

### Biology layer

Biological knowledge determines which data is appropriate, which comparisons are meaningful, and how a computational result should be interpreted.

The three layers work together:

```text
Biological meaning + Organized workflow + Programmable analysis
```

---

## 8. A bridge to protein structure and molecular docking

DNA, RNA, and abundance measurements describe important biological layers. A protein's three-dimensional structure also affects how it interacts with other molecules.

Molecular docking is a family of computational methods that investigates possible binding arrangements, often between a protein and a small molecule.

Before reaching docking, we will need to understand:

- the relationship between protein sequence and structure;
- what structural data files represent;
- receptor and ligand preparation decisions;
- the concept of a binding site;
- the limitations of computational scoring.

A docking score alone does not prove biological binding or a therapeutic effect.

---

## 9. Data ethics and security

Human genomic data can contain sensitive and identifying information. Therefore:

- verify permission to use the data;
- protect personal information;
- follow controlled-access requirements;
- never upload sensitive data to a public Git repository;
- follow research ethics and applicable regulations.

Even an openly available dataset must be used according to its license and terms.

---

## 10. Four-day mini-project

Choose the following research question or create a similar one:

> Which molecular changes distinguish diseased tissue from healthy tissue?

Prepare a one-page plan:

1. Describe the biological system.
2. Choose genomics, transcriptomics, proteomics, or metabolomics and explain why.
3. Define the biological samples.
4. Explain what the raw data would represent.
5. Predict what result table might be produced after quality control and analysis.
6. Describe where Linux and Python could be used without writing code.
7. State what the result would not prove by itself.

## 11. Self-check

- [ ] I can compare four major omics fields.
- [ ] I can explain both the value and difficulty of multi-omics.
- [ ] I understand why metadata and quality control are necessary.
- [ ] I can explain why raw and processed data should be kept separate.
- [ ] I know the different roles of Linux, Python, and biological interpretation.
- [ ] I know that sensitive human data must not be placed in public repositories.

## Previous lesson and next stage

- [Day 3 — From DNA to RNA and Protein](03-day-dna-rna-protein-and-expression.md)
- The next stage will introduce biological sequence formats and the Linux/Python foundations needed to process them.

## References

- Klug, W. S., et al. *Concepts of Genetics*, 12th edition. Pearson, 2019.
- Ohlebusch, E. *Bioinformatics Algorithms*. 2013.
- This lesson uses the omics and molecular-docking framework in the user-provided “Bioinformatics Series #01” text.
