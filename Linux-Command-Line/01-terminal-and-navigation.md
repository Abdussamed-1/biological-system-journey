# 01 — Terminal and Navigation

## Learning objectives

By the end of this lesson, you will be able to identify your shell, understand paths, navigate directories, and find command documentation.

## Terminal, shell, and Linux

- A **terminal** is the text interface where you enter commands.
- A **shell** interprets those commands. Bash and Zsh are common shells.
- **Linux** is an operating-system family widely used on servers and in bioinformatics.

Check your current environment:

```bash
whoami
hostname
date
echo "$SHELL"
pwd
```

`whoami` prints the current user, `hostname` identifies the computer, and `pwd` prints the current working directory.

## Listing directory contents

```bash
ls
ls -l
ls -lah
```

- `-l` uses a detailed list format.
- `-a` includes hidden entries whose names begin with `.`.
- `-h` displays file sizes in a human-readable form.

## Moving between directories

```bash
cd /absolute/path
cd relative/path
cd ..
cd ~
cd -
```

An absolute path begins at `/`. A relative path begins at the current directory. `..` means the parent directory, `~` means your home directory, and `cd -` returns to the previous directory.

Linux paths are case-sensitive: `Data` and `data` are different names.

## Getting help

```bash
man ls
ls --help
type cd
command -v git
```

Press `q` to leave a manual page. `type` explains whether a name is a shell builtin, alias, or program. `command -v` shows what will run for a command name.

## Practice

```bash
mkdir -p ~/bioinformatics-journey/practice/day-01
cd ~/bioinformatics-journey/practice/day-01
pwd
ls -lah
```

Write down the absolute path reported by `pwd` and explain each directory component.
