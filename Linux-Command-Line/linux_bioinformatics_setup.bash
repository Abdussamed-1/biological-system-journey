#!/usr/bin/env bash

set -Eeuo pipefail

PROGRAM_NAME=${0##*/}
DEFAULT_PROJECT_DIR="$PWD/bioinformatics-project"

log() {
  printf '[INFO] %s\n' "$*"
}

warn() {
  printf '[WARNING] %s\n' "$*" >&2
}

die() {
  printf '[ERROR] %s\n' "$*" >&2
  exit 1
}

usage() {
  cat <<EOF
Usage:
  $PROGRAM_NAME check
  $PROGRAM_NAME install
  $PROGRAM_NAME project [DIRECTORY]
  $PROGRAM_NAME git-config "FULL NAME" "EMAIL"
  $PROGRAM_NAME setup [DIRECTORY]
  $PROGRAM_NAME help

Commands:
  check       Check Linux, the shell, and required programs without changing anything.
  install     Install basic Linux and Git tools with apt-get or dnf.
  project     Create a safe directory structure for a bioinformatics project.
  git-config  Set the Git user name, email address, and default branch.
  setup       Install the basic tools and then create the project structure.
  help        Display this help message.

Examples:
  ./$PROGRAM_NAME check
  ./$PROGRAM_NAME install
  ./$PROGRAM_NAME project "$HOME/projects/my-first-analysis"
  ./$PROGRAM_NAME git-config "Ada Lovelace" "ada@example.com"

Note: the install and setup commands may request sudo privileges.
EOF
}

require_linux() {
  [[ ${OSTYPE:-} == linux* ]] || die "This setup script requires Linux. Detected system: ${OSTYPE:-unknown}"
}

has_command() {
  command -v "$1" >/dev/null 2>&1
}

show_check() {
  log "Checking the system..."
  printf '%-20s %s\n' "Operating system:" "${OSTYPE:-unknown}"
  printf '%-20s %s\n' "Shell:" "${SHELL:-unknown}"
  printf '%-20s %s\n' "Working directory:" "$PWD"

  local tool
  local missing=0
  for tool in bash git curl wget tar gzip awk sed grep find; do
    if has_command "$tool"; then
      printf '  [OK]       %s\n' "$tool"
    else
      printf '  [MISSING]  %s\n' "$tool"
      missing=1
    fi
  done

  if ((missing)); then
    warn "Some basic tools are missing. On Linux, run '$PROGRAM_NAME install' to install them."
  else
    log "All basic command-line tools were found."
  fi

  if has_command conda; then
    printf '  [OK]       conda (%s)\n' "$(conda --version 2>/dev/null || true)"
  else
    warn "Conda was not found. You can install Miniforge/Conda later for bioinformatics packages."
  fi
}

install_system_tools() {
  require_linux

  if has_command apt-get; then
    log "Detected a Debian/Ubuntu-based system. Updating package lists..."
    sudo apt-get update
    sudo apt-get install -y \
      git curl wget ca-certificates build-essential \
      gzip tar unzip coreutils findutils gawk sed grep
  elif has_command dnf; then
    log "Detected a Fedora/RHEL-based system. Installing basic tools..."
    sudo dnf install -y \
      git curl wget ca-certificates gcc gcc-c++ make \
      gzip tar unzip coreutils findutils gawk sed grep
  else
    die "No supported package manager was found. This script expects apt-get or dnf."
  fi

  log "Basic system tools are installed."
  git --version
  bash --version | head -n 1
}

create_project() {
  local project_dir=${1:-$DEFAULT_PROJECT_DIR}

  [[ -n $project_dir ]] || die "The project directory cannot be empty."
  mkdir -p "$project_dir"/{data/{raw,processed},envs,scripts,results,logs,docs,notes}

  if [[ ! -e "$project_dir/.gitignore" ]]; then
    cat > "$project_dir/.gitignore" <<'EOF'
# Large or reproducible bioinformatics files
data/raw/
*.fastq.gz
*.fq.gz
*.bam
*.bai
*.pdbqt
results/tmp/

# Operating system and editor files
.DS_Store
*.swp
EOF
  else
    warn "$project_dir/.gitignore already exists and was not overwritten."
  fi

  if [[ ! -e "$project_dir/README.md" ]]; then
    cat > "$project_dir/README.md" <<'EOF'
# Bioinformatics Project

## Objective

What biological question does this analysis address?

## Data

Record the source, license, and checksum of the data.

## Methods

Document commands, tool versions, and parameters.

## Reproduction

Explain how to run the analysis from a clean environment.

## Results and limitations

Summarize the main findings and limitations of the method.
EOF
  else
    warn "$project_dir/README.md already exists and was not overwritten."
  fi

  if has_command git && [[ ! -d "$project_dir/.git" ]]; then
    git -C "$project_dir" init
  fi

  log "Project structure created: $project_dir"
  log "Next step: cd \"$project_dir\""
}

configure_git() {
  local git_name=${1:-}
  local git_email=${2:-}

  [[ -n $git_name ]] || die "A Git user name is required. Run '$PROGRAM_NAME help' for usage."
  [[ -n $git_email ]] || die "A Git email address is required. Run '$PROGRAM_NAME help' for usage."
  [[ $git_email == *@*.* ]] || die "The email address does not look valid: $git_email"

  git config --global user.name "$git_name"
  git config --global user.email "$git_email"
  git config --global init.defaultBranch main
  git config --global core.autocrlf input

  log "Git settings were saved."
  git config --global --get-regexp '^(user\.|init\.defaultBranch|core\.autocrlf)'
}

main() {
  local command_name=${1:-help}

  case "$command_name" in
    check)
      show_check
      ;;
    install)
      install_system_tools
      show_check
      ;;
    project)
      create_project "${2:-$DEFAULT_PROJECT_DIR}"
      ;;
    git-config)
      configure_git "${2:-}" "${3:-}"
      ;;
    setup)
      install_system_tools
      create_project "${2:-$DEFAULT_PROJECT_DIR}"
      show_check
      ;;
    help|-h|--help)
      usage
      ;;
    *)
      usage >&2
      die "Unknown command: $command_name"
      ;;
  esac
}

main "$@"
