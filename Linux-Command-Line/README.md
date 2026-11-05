# Linux Command Line

This directory contains the Linux and Bash part of the 100-day bioinformatics journey. The lessons are written in English and progress from basic terminal navigation to command-line bioinformatics.

## Learning path

1. [Terminal and navigation](01-terminal-and-navigation.md)
2. [Files and directories](02-files-and-directories.md)
3. [Viewing and searching text](03-viewing-and-searching-text.md)
4. [Pipes, redirection, and text processing](04-pipes-redirection-and-text-processing.md)
5. [Bash scripting and processes](05-bash-scripting-and-processes.md)
6. [Bioinformatics on the command line](06-bioinformatics-command-line.md)

## Setup helper

The [`linux_bioinformatics_setup.bash`](linux_bioinformatics_setup.bash) helper can check your system, install basic tools on supported Linux distributions, and create a bioinformatics project structure.

```bash
chmod u+x Linux-Command-Line/linux_bioinformatics_setup.bash
./Linux-Command-Line/linux_bioinformatics_setup.bash check
```

Read the command before running an installation:

```bash
./Linux-Command-Line/linux_bioinformatics_setup.bash help
./Linux-Command-Line/linux_bioinformatics_setup.bash install
```

The `install` command supports Debian/Ubuntu through `apt-get` and Fedora/RHEL through `dnf`. It may request `sudo` privileges. The `check` command does not change the system.

## How to study

For every lesson:

1. Create a practice directory.
2. Type the commands instead of only copying them.
3. Predict the result before pressing Enter.
4. Record errors and their solutions.
5. Commit your notes with Git.

```bash
mkdir -p ~/bioinformatics-journey/practice
cd ~/bioinformatics-journey/practice
pwd
```

> [!WARNING]
> Check your current directory with `pwd` before using `rm`, `mv`, `chmod`, `sudo`, or output redirection with `>`. Deleted files may not be recoverable.
