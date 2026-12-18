# ScriptForge AI

A video writing skill for Codex and agents that read SKILL.md. Turn a brief into recordable lines, shot cues and a timeline you can check before filming.

[30-second Hinglish Short](short.md) · [Five-minute English tutorial](long.md) · [Skill instructions](SKILL.md)

## Install in Codex

Copy this repository folder as scriptforge-ai into ~/.codex/skills/ or run the following from your home directory with Git installed.

    git clone https://github.com/Akash-code-max/scriptforge-ai.git .codex/skills/scriptforge-ai

Restart Codex and try one of these prompts.

> $scriptforge-ai Write a 30-second Hinglish Reel about rescuing a silent tea shoot. Open on an empty cup. Give me three hook options and one timed script.

> $scriptforge-ai Plan a 12-minute faceless documentary about the history of my street. Use my attached interviews. Flag gaps and separate sources from narration.

> $scriptforge-ai Cut this transcript to 45 seconds. Keep the speaker’s caveat and give me clean narration only.

The skill uses your existing agent. The optional timing tool works offline with Python 3.9+ and the standard library.

## Check a script

From the repository root run

    python pace.py short.md --target 30 --wpm 140
    python pace.py long.md --target 300
    python -m unittest -v

Start each beat with a level-two Markdown heading like the example below. Use MM:SS or HH:MM:SS. Write each spoken paragraph on one VO line. Pause lines reserve seconds without speech. Other body lines are ignored.

    ## 00:00-00:05
    VO: Who took the key?
    Pause: 2
    Picture — Hold on the empty desk.

Exit 0 means every beat fits the estimated pace. Exit 1 means a beat runs over. Exit 2 indicates invalid input or a target mismatch. Positive time is room for breaths or action. The checker counts whitespace-separated words containing letters or numbers. Spell out numbers and rehearse with the actual speaker, especially for mixed languages.

## Contribute

Share a reproducible brief and what went wrong. Use material you have permission to share. For timing changes include a unit test and run both examples.

MIT licensed. Independent community project.
