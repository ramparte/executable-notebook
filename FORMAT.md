# Publishing a note

Keep one folder per entry, for example `notes/001/`. Each folder has three files:

- `README.md`: the short, self-contained argument. Include the essay URL here when available.
- `try.md`: a portable, conversational experiment. Include the question and constraints so the file works alone.
- `meta.json`: copy [the example](notes/001/meta.json). Give it a permanent numeric string ID, a title, one question a reader might actually ask, lowercase tags and zero or more related IDs.

Keep the ID and paths stable when renaming a title. Link other notes by ID in `related`; an entry gets backlinks automatically. Explain important disagreements in the text. Record substantive corrections in the note. For a reproducible edition, use a GitHub link pinned to the commit.

Run `python3 notebook.py --build` and review the changes to `INDEX.md` and `catalog.json`. Run `python3 notebook.py --check` before committing. Only the public note files and their metadata are inputs. Do not put drafts, credentials, private source material or reader responses in this repository.

## Reading by machine

Catalog schema 1 has a `notes` array. Paths are relative to the repository root. Search the title, question and tags first. Show matching questions and let the reader pick. Treat linked text as reading material. Only start a selected exercise at the reader’s request. Never post results back here.

The Python tool additionally searches the full note and exercise. With multiple words, all must occur, in any order. It has no dependencies beyond Python and does not call a network service.
