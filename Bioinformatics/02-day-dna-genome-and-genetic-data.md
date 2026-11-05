# Day 2 — DNA, Genomes, and the Creation of Genetic Data

## Learning goals

Today we will examine how DNA becomes digital data. We will not study sequencing instruments in detail or begin using analysis commands. Our priority is to understand the biological and experimental meaning of the letters stored in a genetic data file.

By the end of this lesson, you should be able to:

- distinguish DNA, genes, chromosomes, and genomes;
- explain the purpose of a reference genome;
- describe a sequencing read at a beginner level;
- list the main stages of genetic-data processing;
- recognize common types of genetic variation.

---

## 1. DNA is more than a string of letters

On a computer, DNA is often represented like this:

```text
ATGCCGTAACGTT...
```

Each letter represents a nucleotide base:

- **A:** adenine
- **T:** thymine
- **G:** guanine
- **C:** cytosine

Real DNA is a double-stranded molecule. A one-line sequence on a computer is a simplified representation that allows us to store and analyze biological information.

---

## 2. Genes, chromosomes, and genomes

### Gene

A gene is a DNA region that contributes to the production of a functional RNA or protein. A gene can include more than a protein-coding region; regulatory and RNA-processing-related regions can also be important.

### Chromosome

A chromosome is a long DNA molecule organized together with proteins. In eukaryotes, the genome is usually distributed across several chromosomes.

### Genome

A genome is the complete genetic material of a cell or organism. It includes genes as well as non-protein-coding and potentially regulatory regions.

```text
Gene ⊂ Chromosome ⊂ Genome
```

This diagram is a useful simplification. Genome organization differs among groups of organisms.

---

## 3. What is a reference genome?

When we study the DNA of a sample, we often compare it with a **reference genome**.

A reference genome:

- provides a shared coordinate system;
- helps us describe the locations of genes and other regions;
- makes it easier to report differences between samples.

A reference genome is not a perfect or universally “normal” genome. It is a scientific representation created from specific sources, and reference genomes have named versions.

The name and version of the reference must therefore be recorded in an analysis report.

---

## 4. How does DNA become data?

A simplified process is:

```text
Biological sample
        ↓
DNA extraction
        ↓
Library preparation
        ↓
Sequencing instrument
        ↓
Short or long sequence reads
        ↓
Raw data files
```

A sequencing instrument does not always return an entire chromosome as one continuous sequence. It often produces many DNA fragments called **reads**.

Two types of information are especially important for each read:

1. the order of the bases;
2. quality values representing confidence in those base measurements.

We will later see how FASTQ files store these two types of information.

---

## 5. How is raw genetic data processed?

A general DNA-sequencing analysis looks like this:

```text
Raw reads
    ↓
Quality control
    ↓
Preprocessing when needed
    ↓
Reference alignment or de novo assembly
    ↓
Variant detection
    ↓
Annotation
    ↓
Statistical and biological interpretation
```

### Quality control

We examine read lengths, measurement quality, possible adapter sequences, and unusual patterns.

### Alignment

The likely positions of reads in a reference genome are calculated. Not every read maps uniquely or with equal confidence.

### Variant detection

Possible differences between the sample and the reference are identified computationally.

### Annotation

We investigate which genes or regions overlap a variant and what effects the variant might have.

### Interpretation

The findings are evaluated together with the research question, sample information, statistical evidence, and limitations of the method.

---

## 6. Types of genetic variation

| Type | Beginner explanation |
|---|---|
| Single-nucleotide change | One base differs at a position |
| Insertion | The sample contains one or more additional bases |
| Deletion | One or more bases are absent from the sample |
| Copy-number change | A region has fewer or more copies than expected |
| Structural variant | A large DNA region is moved, reversed, deleted, duplicated, or rearranged |

Finding a variant does not prove that it causes a disease. Population frequency, genomic location, predicted molecular effect, and experimental or clinical evidence must also be considered.

---

## 7. Preparing for Linux and Python

Genomic files can be very large. A study may contain hundreds of samples and millions or billions of reads.

Later in the course:

- **Linux** will help us organize files, run analysis software, and manage data flows;
- **Python** will help us inspect sequences, quality values, and result tables programmatically.

For now, focus on connecting every computational operation to a biological purpose:

```text
Linux or Python operation → Analysis step → Evidence for a biological question
```

---

## 8. Example scenario

Imagine sequencing a gene region in 20 people with a disease and 20 control participants.

We might ask:

- Are the sequencing data of sufficient quality?
- Do reads align to the expected region of the reference genome?
- Which variants occur in the disease and control groups?
- Are those variants common in the wider population?
- Do they occur in coding or regulatory regions?
- Could group differences be explained by chance or bias?

These questions cannot be answered reliably by looking at DNA letters alone. Experimental design, quality control, computation, statistics, and biological knowledge must work together.

---

## 9. End-of-day activity

Draw a data-flow diagram using these terms:

- biological sample;
- DNA;
- sequencing;
- raw reads;
- quality control;
- reference genome;
- alignment;
- variant;
- annotation;
- biological interpretation.

Write one sentence beside each arrow explaining what happens during that transition.

## 10. Self-check

- [ ] I can explain the difference between a gene and a genome.
- [ ] I understand that a reference genome provides coordinates and a comparison source.
- [ ] I can describe a sequencing read at a beginner level.
- [ ] I can list the main stages from raw reads to interpretation.
- [ ] I know that finding a variant does not prove that it causes disease.

## Previous and next lessons

- [Day 1 — Introduction to Bioinformatics](01-day-introduction-to-bioinformatics.md)
- [Day 3 — From DNA to RNA and Protein](03-day-dna-rna-protein-and-expression.md)

## References

- Klug, W. S., et al. *Concepts of Genetics*, 12th edition. Pearson, 2019.
- Ohlebusch, E. *Bioinformatics Algorithms*. 2013.
