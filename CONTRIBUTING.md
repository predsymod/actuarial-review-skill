# Contributing

Thank you for helping.

## How to send it
Pick whichever is easiest. Plain words are fine; you don't need to format anything.

- **Open an issue** (free GitHub account): [new issue](https://github.com/predsymod/actuarial-review-skill/issues/new). Say which file or standard,
  what is wrong or missing, and what it should say.
- **Send a message** on [LinkedIn](https://www.linkedin.com/in/smehmud/), if you would rather not use GitHub.
- **Edit in your browser:** open the file on GitHub, click the pencil icon, make your change, choose **Propose changes**, then **Create pull request**.
  Nothing to install.
- **Pull request** from your own copy, if you already work that way.

## Credit
If your help improves the skill, you can be listed in the README by name with what you did. It is opt-in: say if you would like it, and how your name
should appear. Being listed means you contributed, not that you reviewed or endorse the whole skill. Issues and pull requests on GitHub are public and
show your GitHub username, and merged changes appear in GitHub's own contributor list.

## What helps most
In order:

1. **Corrections to a summary.** If a reference misstates an ASOP, say so. Quote the section number of the standard and what it actually says (in your own words).
2. **A branch for another practice area.** Copy the structure of an existing area: a module `skills/actuarial-review/areas/<area>.md` (a table of topics and the references to read)
   and one reference per standard in `skills/actuarial-review/references/<area>/` (for example `pension`). The general checks in `SKILL.md` stay as they are. Write each reference from the standard itself, not from this repo.
3. **Test artifacts.** Synthetic workbooks, memos, filings or emails with planted problems, and a separate answer key. Keep answer keys out of the folders agents read.
4. **Review stories.** Real misses and near-misses (anonymised) that a checklist should have caught.

## Rules for reference files
- **Paraphrase. Do not copy the standard.** Short quotes of a few words are fine; do not paste sentences or lists. `tools/check_paraphrase.py` flags verbatim runs
  when you point it at the text of the standard (on your own machine; do not commit the standard's text). House rule: **no run of 20 or more words**
  (`--n 20` must report nothing). Shorter matches are usually defined terms, scope statements or effective dates and are fine, but reword where you can.
- **Cite section numbers**, and state the version and effective date the summary was written from.
- **Keep requirements and suggestions separate.** Anything that is a reviewer's idea and not in the standard goes under a heading that says so.
- **Use observational wording.** References tell a reviewer to write "I could not find..." and not "this violates...".
- **No confidential or client data**, ever, in any file or example.

## Licence
By contributing you agree your contribution is licensed under the MIT licence in `LICENSE`.
