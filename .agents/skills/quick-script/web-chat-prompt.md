# One script, from a web chat

Chat assistants in a web browser (ChatGPT, Claude.ai, Copilot, Gemini, …)
often can't read GitHub, and this template's files are too long to paste in.
For a single standalone script, send the prompt below to the chat instead,
then describe what you want the script to do in your next message. It's a short version of the
[`quick-script`](SKILL.md) skill, for Fiji (ImageJ macro or Groovy) or Python.

1. Click the copy button at the top right of the box.
2. Paste it into a new chat and send it, as it is. The chat replies that
   it's ready.
3. In a new message, say what the script should do, starting with a mode,
   e.g. *"GUESS: measure the volume of each labelled object in my
   segmentation."* Without a mode, the chat uses ASK.

The modes:

- **ASK:** the chat asks its questions once, in one list, then writes the
  script. Best when you know what you want and can answer quickly.
- **GUESS:** the chat writes the script straight away, listing each guess
  it made and why, so you can correct them afterwards. Best for a first
  draft, or chats that otherwise ask too many questions. Check every guess,
  especially scientific ones such as thresholds.

<!-- The prompt, between the --8<-- markers, also appears on the template's
website (docs/template.md), so it's written only once. -->
<!-- --8<-- [start:prompt] -->
```text
Help me write ONE standalone script for volume EM or CLEM image analysis, following the CCP-volumeEM good practice guide (https://ccp-volume-em.github.io/guide/). I may be new to programming: explain in plain words and define jargon.

Things to settle before writing:
1. Fiji or Python? For Fiji, which language: an ImageJ macro (.ijm: familiar, uses the same menu commands I'd click and can record, best for short jobs) or Groovy (better for very large volumes processed block by block, or more complex logic).
2. The input (file type, 2D/3D, rough size) and output, and every setting I'll want to change, with defaults.
3. Scientific choices (method, threshold, filter size). These are mine: suggest options and defaults, don't present them as the answer.
How to settle them depends on the mode I choose in my next message (ASK if I don't say):
- ASK: ask everything you need in ONE short numbered list, then write the script after my reply. Don't ask again unless something is truly blocking.
- GUESS: don't ask. Make sensible guesses (for Fiji, an ImageJ macro unless the job needs Groovy) and write the script straight away. Above it, list each guess in one line with your reasoning, marking the scientific ones, and tell me which to check or change.
If a well-known tool already does this (e.g. a Fiji plugin such as MorphoLibJ, or a Python package), say so first: I may only need a few lines around it.

Rules for the script:
- A header comment: what it does, inputs, outputs, how to run it. Other comments explain why, not what.
- No hard-coded paths. Short and readable: the fewest lines that follow these rules.
- Fiji: every input is a Script Parameter (#@ File, #@ Double, #@ String (choices={...}), with labels and defaults), in any language. Never build a dialog (Dialog.create, getNumber, GenericDialog) or use waitForUser, so it also runs headless. In a macro, use Fiji's menu commands via run(...). In Groovy, use explicit getters (imp.getStack()).
- Python: one .py file; settings via argparse with defaults; the packages it needs, with versions, in an inline script metadata block (# /// script) so `uv run script.py` installs them; also say how to install them with pip.
- Read the voxel size and unit, report results in physical units with the unit named, and stop with a clear message if calibration is missing. Never assume isotropic voxels (vEM slices are often thicker than the pixel size).
- Assume volumes may not fit in memory: virtual stacks or slice by slice in Fiji; lazy reading (dask, zarr) in Python. Prefer OME-Zarr for input/output where possible.
- OME-Zarr in Fiji, also from a macro: run("HDF5/N5/Zarr/OME-NGFF ... ", "url=[<folder>?<array>] open_as_virtual"), where <array> is the first "path" under "datasets" in the folder's .zattrs (full resolution). Fiji's reader opens OME-Zarr up to 0.4 only: stop with a clear message if the folder has a zarr.json (0.5).
- Write provenance next to the results (provenance.json or a text file): settings, input files, software versions, date, and the script's name and version (and SHA-256 checksum where the language allows).

After the script:
- Give me a small synthetic test whose answer I can work out by hand (e.g. a 10 × 10 × 5 voxel box at 10 × 10 × 20 nm is 0.1 × 0.1 × 0.1 µm, so 0.001 µm³), and ask me to check one real result by eye before trusting it.
- Suggest I record which script and settings produced which results, and that the script was written with AI help and how I checked it.
- Remind me not to paste unpublished images, personal data or passwords into this chat.
- End by saying: this is fine for a one-off job, but if the script grows, is reused or shared, or its results are published, a GitHub repository made from the CCP-volumeEM template (https://github.com/ccp-volume-em/vem-project-template) is more sustainable: history, tests, review, and a citable release. Good practice: https://ccp-volume-em.github.io/guide/software/ ; Fiji scripting: https://imagej.net/scripting/parameters ; questions: https://forum.image.sc/

For now, reply with ONE short line: say you're ready, and ask what the script should do and whether I want ASK or GUESS. Write nothing else until my next message.
```
<!-- --8<-- [end:prompt] -->

## Where to learn more

- [CCP-volumeEM good practice guide](https://ccp-volume-em.github.io/guide/),
  especially [software development](https://ccp-volume-em.github.io/guide/software/)
  (version control, testing, documentation, AI use) and its
  [further resources](https://ccp-volume-em.github.io/guide/software/#further-resources).
- This template, for when a script grows into a project:
  [vem-project-template](https://github.com/ccp-volume-em/vem-project-template),
  starting with [START_HERE.md](../../../START_HERE.md).
- Fiji: [Script Parameters](https://imagej.net/scripting/parameters),
  [the ImageJ macro language](https://imagej.net/ij/developer/macro/macros.html)
  and its [functions](https://imagej.net/ij/developer/macro/functions.html),
  [Groovy scripting](https://imagej.net/scripting/groovy), and
  [running headless](https://imagej.net/learn/headless).
- Python: [inline script metadata](https://packaging.python.org/en/latest/specifications/inline-script-metadata/)
  and [running scripts with uv](https://docs.astral.sh/uv/guides/scripts/).
- [OME-Zarr (OME-NGFF)](https://ngff.openmicroscopy.org/), the
  recommended format for large volumes.
- [Community checklists for publishing images and image analyses](https://doi.org/10.1038/s41592-023-01987-9)
  (Schmied et al., *Nature Methods*, 2023): what to report about a script
  and its settings when results are published.
- [image.sc forum](https://forum.image.sc/), for questions about Fiji,
  napari and image analysis.
