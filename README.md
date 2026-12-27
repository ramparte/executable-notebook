# The Executable Notebook

A notebook of ideas you can read or interact with. Bring your own question, your own work, and whatever AI you like.

**[001 · Can you inherit someone else’s taste?](notes/001/README.md)**  
Keep one decision secret. See whether a collaborator can predict it. Then give them one rejected alternative and try again.

| What would you like to do? | Take this to your AI |
| --- | --- |
| Explain the idea in terms of something I know | [Reshape the note](reshape.md) |
| Try it on a decision of my own | [Run the taste experiment](notes/001/try.md) |
| Find a note by the problem I have | [Browse by question](INDEX.md) or [search locally](#search-locally) |

No installation required. Open a link, copy the text into a chat, and supply only the context you want it to use. A model’s prediction is a guess. You hold the answer key.

## Search locally

With Python 3.9+ in a downloaded copy of this repository:

```sh
python3 notebook.py "editorial judgment"
python3 notebook.py --tag taste
```

Search runs offline. For an agent, start with [catalog.json](catalog.json), choose a question with the reader, then open only the selected note and exercise. [Format and maintenance](FORMAT.md).

## Authorship

An experiment by Sam Schillace with AI. AI drafted the text and exercises in this pilot. The examples are invented; the tests are for you to run. The notebook records the questions. Your answers belong in your own workspace.
