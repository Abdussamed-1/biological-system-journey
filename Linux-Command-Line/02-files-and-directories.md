# 02 — Files and Directories

## Creating files and directories

```bash
mkdir results
mkdir -p project/{data,scripts,results,docs}
touch notes.txt
```

`mkdir -p` creates missing parent directories. Brace expansion creates several names from one expression.

## Copying and moving

```bash
cp notes.txt notes_backup.txt
cp -r data data_backup
mv notes.txt docs/notes.txt
mv old_name.txt new_name.txt
```

`cp` copies a file, `cp -r` copies a directory recursively, and `mv` moves or renames an item.

## Removing safely

```bash
rm -i notes_backup.txt
rmdir empty_directory
```

`rm -i` asks before removal. `rmdir` only removes an empty directory.

> [!WARNING]
> `rm -rf` removes directory trees without sending them to the recycle bin. Avoid it until you can verify the exact target. Never run a destructive command copied from the internet without understanding it.

## Wildcards and quoting

```bash
ls *.fasta
ls sample_?.txt
printf '%s\n' "$HOME"
printf '%s\n' '$HOME'
```

- `*` matches zero or more characters.
- `?` matches exactly one character.
- Double quotes allow variable expansion.
- Single quotes preserve text literally.

Quote paths that contain spaces:

```bash
cd "My Project"
cp "sample one.fasta" "sample one.backup.fasta"
```

## File information and disk usage

```bash
file reads.fastq.gz
stat reads.fastq.gz
du -sh data/
df -h
```

`file` guesses the file type from its content, `du` reports space used by files and directories, and `df` reports filesystem capacity.

## Archives and checksums

```bash
tar -czf results.tar.gz results/
tar -xzf results.tar.gz
gzip large.fastq
gunzip large.fastq.gz
sha256sum reference.fasta
```

A checksum helps verify that downloaded scientific data has not changed or become corrupted.

## Practice

Create the structure below without a graphical file manager:

```text
project/
├── data/
├── docs/
├── results/
└── scripts/
```

Add a file to `docs/`, copy it, rename the copy, and inspect both files with `stat`.
