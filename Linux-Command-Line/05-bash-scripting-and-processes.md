# 05 — Bash Scripting and Processes

## Your first Bash script

Save the following as `count_fasta.bash`:

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

input=${1:?"Usage: ./count_fasta.bash FILE.fasta"}
grep -c '^>' "$input"
```

Make it executable and run it:

```bash
chmod u+x count_fasta.bash
./count_fasta.bash sequences.fasta
```

The shebang selects Bash. `set -Eeuo pipefail` makes many common failures visible instead of allowing the script to continue silently. Quoting `"$input"` preserves the value as one argument even if the path contains spaces.

## Variables and arguments

```bash
sample="S01"
input="data/${sample}.fastq.gz"
printf 'Processing %s\n' "$input"
```

Important positional parameters include:

- `$0`: script name,
- `$1`: first argument,
- `$#`: number of arguments,
- `"$@"`: all arguments, preserved separately.

## Conditions

```bash
if [[ -f $input ]]; then
  printf 'Input exists: %s\n' "$input"
else
  printf 'Input is missing: %s\n' "$input" >&2
  exit 1
fi
```

## Loops

```bash
for input in data/raw/*.fastq.gz; do
  printf 'Found %s\n' "$input"
done
```

Before using a wildcard loop, consider what should happen when no files match.

## Functions

```bash
log() {
  printf '[INFO] %s\n' "$*"
}

log "Analysis started"
```

Functions help avoid repeated code and make scripts easier to test.

## Processes and resources

```bash
ps aux
top
jobs
long_command &
kill PID
df -h
du -sh data/
free -h
```

`&` starts a command in the background. Confirm the process ID and understand the consequences before using `kill`. On remote systems, learn `tmux` and the site's workload manager, such as Slurm.

## Logging a command

```bash
mkdir -p logs
some_command > logs/run.out 2> logs/run.err
```

Keep commands, parameters, software versions, and logs together so the analysis can be reproduced.

## Practice

Write a script that:

1. accepts a FASTA path as its first argument,
2. checks that the file exists,
3. counts records,
4. writes the result to standard output,
5. writes errors to standard error.
