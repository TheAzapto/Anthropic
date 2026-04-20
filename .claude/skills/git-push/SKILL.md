---
name: git-github
description: Description on how to use Git Common Git Commands
---

# pushing changes

When pushing changes on a branch description:

1. Run `git pull`
2. Run `git add .`
3. Write a commit message following these instructions

## Describe
One sentence explaining what changed.

4. Run `git commit -m "<commit message>"`
5. Run `git push`

if you encounter any errors, inform the user with next steps

# Branching

when the user wants to do changes, suggest branching. if the user wants to branch, do the following

1. Run `git fetch --all`
2. Run `git branch -m <branch-name>`

and then proceed to '# pushing changes' section