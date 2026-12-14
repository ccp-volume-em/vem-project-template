# Use the template

<!-- Only in the template: start-project deletes this page and its line in
mkdocs.yml. -->

<!-- Wrap long lines in this page's code boxes, so the prompt scrolls only
up and down. Kept here, not in mkdocs.yml, so projects don't inherit it. -->
<style>
  .md-typeset pre > code { white-space: pre-wrap; overflow-wrap: anywhere; }
</style>

The [CCP-volumeEM project template](https://github.com/ccp-volume-em/vem-project-template)
helps you write image analysis code for volume EM and CLEM that follows the
[CCP-volumeEM good practice guide](https://ccp-volume-em.github.io/guide/).
You can use it in three ways. Choose the one that fits.

| You want…                  | You have…                                             | Use                                |
| -------------------------- | ----------------------------------------------------- | ---------------------------------- |
| one script                 | an AI chat in a web browser (ChatGPT, Claude.ai, Copilot, Gemini…) | [Web chat](#web-chat)   |
| one script                 | an AI coding assistant (Claude Code, Copilot, Cursor, Codex…)      | [Simple script](#simple-script) |
| a project you'll keep, share or publish | a GitHub account                         | [New repository](#new-repository)  |

!!! warning "Work in progress"

    The template is being tested and isn't ready for real projects yet.
    Please tell us what works and what doesn't in the
    [issue tracker](https://github.com/ccp-volume-em/vem-project-template/issues).

## Web chat

For one script, written in a chat in your web browser.

1. Copy the prompt below: click the copy button at its top right.
2. Paste it into a new chat and send it, as it is. The chat replies that
   it's ready.
3. In a new message, say what the script should do, starting with a mode:
    - **ASK:** the chat asks its questions first, then writes the script.
    - **GUESS:** it writes the script straight away and lists its guesses,
      for you to check.

    For example: *"GUESS: measure the volume of each labelled object in my
    segmentation."* Without a mode, the chat uses ASK.

4. Run the small test it gives you, and check one real result by eye.

--8<-- ".agents/skills/quick-script/web-chat-prompt.md:prompt"

Don't paste unpublished images, personal data or passwords into a chat.

## Simple script

For one script, written by an AI coding assistant on your computer. It can
read the template on GitHub, so it follows the full
[`quick-script`](https://github.com/ccp-volume-em/vem-project-template/blob/main/.agents/skills/quick-script/SKILL.md)
skill.

1. Open your assistant in the folder where you want the script.
2. Say:

    ```text
    Read https://github.com/ccp-volume-em/vem-project-template and follow its quick-script skill to write me a script that …
    ```

3. Answer its questions, then run the test it gives you.

## New repository

For a project with history, tests, review and citable releases. Choose this
once a script grows, is reused or shared, or its results are published.

1. [Create a repository from the template](https://github.com/new?template_owner=ccp-volume-em&template_name=vem-project-template)
   (on GitHub: **Use this template → Create a new repository**).
2. Clone it to your computer and open your AI assistant in it.
3. Say: *"Run the `start-project` skill."* It asks a few questions, sets up
   the project and opens a pull request for you to review.

New to coding or GitHub? Read
[START_HERE](https://github.com/ccp-volume-em/vem-project-template/blob/main/START_HERE.md)
first: it explains each step in plain language.

## Learn more

- The template's [README](https://github.com/ccp-volume-em/vem-project-template#readme).
- The [CCP-volumeEM good practice guide](https://ccp-volume-em.github.io/guide/).
- Questions about Fiji, napari or image analysis: the [image.sc forum](https://forum.image.sc/).

The other pages on this site are an example: the documentation a new project
starts with, describing the template's example tool.
