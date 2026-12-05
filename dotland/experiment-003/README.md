# Digital Album Companion — musician's guide

## Introduction

Imagine a system where muscian could get an example of electronic liner notes for song or album and then use github or notepad++ or obsidian to maintain the index.html by undating .md file.  We'll that is exactly what a 'smart bundle' does. This technically will work but once implemented with use of AI templates most of the work of importing/exporting could be automated.   This web site is generated using AI and installed on github address

1.  Chatgpt is integrated with github.
2.  With downloaded template from Fanvault the zip file is customized to creator specification
3.  Github publishes and using Github Actions .md editing can automatically regenerate html.
4.  That is exactly how this site is maintained   I just used 


## Start here

1. Extract the ZIP into a folder on your computer. Do not open the HTML directly inside the ZIP.
2. Double-click `index.html` to enjoy the album in your browser. No additional software or login is needed for local reading and listening.
3. To edit, use Notepad, [Notepad++](https://notepad-plus-plus.org/), or [Obsidian](https://obsidian.md/download). In Obsidian choose **Open folder as vault**, select the extracted `experiment-003` folder, and open `welcome.md`. No plugins are required.

## Make it your own

Replace the fictional artist, album, notes, cards and artwork with your own material. Keep relative links and filenames consistent. Add audio you have permission to distribute. Keep consent and publication decisions separate from the content itself.

The Markdown files are the editable source. The HTML pages are pre-rendered copies for offline browser reading. Editing Markdown does not automatically update HTML. A small optional Python build utility (`build-html.py`) regenerates the HTML after text changes; it requires Python and `mistune` (`python -m pip install mistune`, then `python build-html.py`). You can also edit HTML directly, but keep both versions in agreement. If you add entirely new pages, link them from the welcome note.

## Publish on your own website

Copy the extracted `experiment-003` folder into your GitHub Pages repository, under `dotland/`, or publish it on any static web host. Review the files, commit and push manually. Do not upload `.obsidian` settings or private notes. A `.gitignore` is included for local Obsidian settings.

The proposed address for our Dotland example is `https://fanvaultlive.github.io/dotland/experiment-003/`. Nothing has been uploaded as part of preparing this ZIP.

Once deployed, verify the page and direct Markdown URLs. Open the Markdown URL in [BonBon](https://demo.bonbonweb.org/), subscribe to `feed.xml` in [FeedLand](https://feedland.com/), and optionally publish an announcement on RSS.chat. If hosting elsewhere, update the absolute URLs in `feed.xml`, `collection.json`, `collection.opml`, `.well-known/toc.opml`, `follow.md`, and the build script. Update the provenance hashes after editing; run `python build-html.py` to regenerate the bundled HTML and hashes. New pages or changed titles also require updating the collection indexes and feed manually.

## What this is not

This is a fictional sample album and portable static bundle, not a live FanVault drop. It has no active JOIN link, account system, rewards, or live conversation thread. Publishing and any RSS.chat posting are separate actions.

[Back to the album](welcome.md)
