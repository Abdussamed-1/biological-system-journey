# Contributing to Biological System Journey

Thank you for helping improve Biological System Journey. Contributions from beginners, students, researchers, educators, and developers are welcome.

You do not need to be an expert. A typo fix, a clearer explanation, a tested example, or a useful exercise can make the project better for the next learner.

## Table of contents

- [Ways to contribute](#ways-to-contribute)
- [Before starting](#before-starting)
- [Contribution workflow](#contribution-workflow)
- [Content standards](#content-standards)
- [Commit messages](#commit-messages)
- [Pull request checklist](#pull-request-checklist)
- [Review process](#review-process)

## Ways to contribute

| Contribution | Example |
|---|---|
| Documentation | Correct spelling, improve wording, or repair a link |
| Bioinformatics lesson | Explain a data format, algorithm, or biological concept |
| Linux lesson | Add a safe command example or practice activity |
| Exercise | Add a small task with an expected outcome |
| Scientific correction | Correct an inaccurate statement and provide a reliable source |
| Setup or code | Improve the Bash helper, validation, or reproducibility |
| Accessibility | Make explanations, headings, or examples easier to follow |

If this is your first open-source contribution, start with a small documentation improvement.

## Before starting

1. Search existing issues and pull requests for the same topic.
2. Open an issue before beginning a substantial lesson, structural change, or new feature.
3. A small typo, broken link, or wording correction can go directly to a pull request.
4. Keep one pull request focused on one related change.
5. Never include credentials, sensitive human data, or private information.

## Contribution workflow

### 1. Fork the repository

Open the project on GitHub and select **Fork**. GitHub will create a copy under your account.

### 2. Clone your fork

```bash
git clone https://github.com/YOUR_USERNAME/biological-system-journey.git
cd biological-system-journey
```

### 3. Add the original repository as `upstream`

Replace `REPOSITORY_OWNER` with the owner of the original repository:

```bash
git remote add upstream \
  https://github.com/REPOSITORY_OWNER/biological-system-journey.git
git remote -v
```

The usual remote names are:

- `origin`: your fork;
- `upstream`: the original project.

### 4. Update your local `main` branch

```bash
git switch main
git pull --rebase upstream main
```

### 5. Create a focused branch

```bash
git switch -c docs/expand-fasta-explanation
```

Use a short, descriptive branch name:

- `docs/...` for documentation;
- `fix/...` for a correction;
- `feature/...` for a new capability.

Do not make project changes directly on `main`.

### 6. Make and review the change

```bash
git status
git diff
```

Test commands on small, openly licensed example data. Confirm that links work and that instructions match the expected output.

### 7. Stage and commit

Stage only the files that belong to the contribution:

```bash
git add README.md
git commit -m "docs: expand the FASTA examples"
```

Review the commit:

```bash
git show --stat
git show
```

### 8. Rebase on the current upstream branch

```bash
git fetch upstream
git rebase upstream/main
```

If a conflict occurs:

1. Open the affected file and resolve the marked sections carefully.
2. Stage the resolved file with `git add FILE`.
3. Continue with `git rebase --continue`.
4. Ask for help if you are uncertain. Do not discard another contributor's content accidentally.

### 9. Push your branch

```bash
git push -u origin docs/expand-fasta-explanation
```

### 10. Open a pull request

Open your fork on GitHub and select **Compare & pull request**. Include:

- what changed;
- why the change was needed;
- how it was tested;
- any known limitations;
- the related issue, if applicable, such as `Closes #12`.

New commits pushed to the same branch will automatically update the pull request.

## Content standards

### Writing

- Use clear, beginner-friendly English.
- Define a technical term before relying on it.
- Keep commands close to their explanations.
- State what input a command expects and what output it produces.
- Explain meaningful risks involving deletion, overwriting, permissions, or `sudo`.

### Scientific accuracy

- Cite reliable sources for scientific claims.
- Distinguish computational evidence from biological proof.
- Describe important assumptions and method limitations.
- Do not present a docking score as proof of binding or therapeutic activity.
- State coordinate conventions and reference versions when relevant.

### Data and security

- Never commit passwords, tokens, or private SSH keys.
- Never add controlled or sensitive human genomic data to a public repository.
- Do not commit large raw datasets or generated binary outputs.
- Use small, public, openly licensed examples.
- Document the source and license of example data.

### Repository quality

- Preserve the existing directory structure unless a change was discussed first.
- Use relative Markdown links for files inside the repository.
- Check Markdown formatting and links.
- Keep raw and processed data separate.
- Record software versions and parameters in reproducible examples.

## Commit messages

Use a short prefix followed by a specific description:

```text
docs: explain FASTQ quality lines
fix: correct BED coordinate description
feat: add a sequence statistics exercise
test: validate the Linux setup helper
```

A good commit contains one coherent change. Avoid vague messages such as `update`, `changes`, or `fix stuff`.

## Pull request checklist

Copy and complete this checklist in the pull request:

```markdown
## Description

Describe what changed and why.

## Testing

Explain how the documentation, command, or code was checked.

## Checklist

- [ ] I kept the pull request focused on one related change.
- [ ] I tested commands on a small example where applicable.
- [ ] I explained new concepts and relevant risks.
- [ ] I cited reliable sources for scientific claims.
- [ ] I did not add credentials, sensitive information, or large data.
- [ ] I checked spelling, Markdown formatting, and links.
```

## Review process

Review comments are a normal part of collaboration. A reviewer may request clearer wording, additional testing, a source, or a smaller scope.

Respond to feedback on the existing branch and push additional commits. Do not open a new pull request for every revision. Once the contribution is accurate, focused, and documented, it can be merged by a project maintainer.

## Need help?

Open an issue describing:

- what you are trying to contribute;
- what you have already tried;
- the command or step that is unclear;
- any error message, with credentials and private information removed.

Return to the [main project README](README.md).
