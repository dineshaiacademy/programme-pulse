---
name: review-change
description: Independent review of a branch before a person decides
argument-hint: "[branch] [ticket]"
disable-model-invocation: true
allowed-tools: Bash(git diff:*), Bash(git log:*)
context: fork
agent: code-reviewer
---
Review the branch `$0` for ticket `$1`.

The files in the working folder are the version before this change. The complete change is below.

## Commits
!`git log --format="%h %s%n%b" "main..$0"`

## Change
!`git diff -U12 "main...$0"`
