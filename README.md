# ScriptForge AI

**Write for the screen. Fit the clock.** A free, open-source Codex skill for YouTube scripts, Shorts, Instagram Reels and long-form documentaries. Plan hooks, voiceovers, shot cues and pacing in English, Hindi or Hinglish.

[![Watch the 30-second ScriptForge AI demo](demo-cover.png)](https://akash-code-max.github.io/scriptforge-ai/#demo)

[Watch the 30-second demo](https://akash-code-max.github.io/scriptforge-ai/#demo) · [Download MP4](https://github.com/Akash-code-max/scriptforge-ai/raw/refs/heads/main/scriptforge-demo.mp4)

Follow a Hinglish Short from a 66-word budget to a 59-word script, then check the timing of all four shots.

[Build a video brief](https://akash-code-max.github.io/scriptforge-ai/) · [Read a Short](short.md) · [Read a full tutorial](long.md) · [Explore the workshop](workshop.md)



## What you can make

- **Shorts and Reels** with a visual opening, one central question and a payoff.
- **Long-form videos** with chapter budgets, demonstrations, interview slots and callbacks.
- **Shorter cuts** of existing scripts that keep the context, caveats and creator’s voice.
- **Production scripts** with separate narration, silent beats and shootable directions, or clean copy for a teleprompter.

The browser tool builds a prompt locally. Your AI agent writes the script. The optional Python checker works offline with no extra packages.

<br clear="right">

## Start in Codex

Run this command from your home directory with Git installed, then restart Codex.

```sh
git clone https://github.com/Akash-code-max/scriptforge-ai.git .codex/skills/scriptforge-ai
```

Alternatively, download the repository ZIP and extract it so the skill file is at `~/.codex/skills/scriptforge-ai/SKILL.md`. If you already installed a copy, back up local edits before updating.

### Try a brief

> $scriptforge-ai Write a 30-second Hinglish Reel for first-time filmmakers. Open on an empty cup that sounds full. Reserve three seconds for the sound reveal. Use timed Markdown with separate shot cues.

> $scriptforge-ai Write a 12-minute English documentary about the history of my street using my interview notes. Reserve one minute for interview clips. Flag unsupported claims and keep citations outside narration.

> $scriptforge-ai Turn my tutorial into a 45-second Hindi Short in Devanagari. Keep the safety warning. Give me teleprompter copy only.

## From page to edit

| Example | Length | What to look for |
| --- | --- | --- |
| [Chai, two takes](short.md) | 30 seconds | A sound puzzle, four beats and a silent hold |
| [The vanishing key](long.md) | 5 minutes | Ten scenes, a failed take, a repair and a callback |

A beat for the timing checker looks like this.

```text
## 00:00-00:05
VO: Who took the key?
Pause: 2
Picture — Hold on the empty desk.
```

At 120 words per minute, four words take two seconds. Add the two-second hold and you have one second left.

## Check pacing locally

Use Python 3.9+ from the repository root.

```sh
python pace.py short.md --target 30 --wpm 140
python pace.py long.md --target 300
python -m unittest -v
```

- Start at zero. Keep beat headings contiguous in MM:SS or HH:MM:SS. The target is the final timestamp in seconds.
- Use one unwrapped `VO:` line per spoken paragraph. Use `Pause:` for seconds without narration. Other body lines are ignored.
- A negative time includes a suggested edit budget. Exit codes are 0 for a fit, 1 for an overrun and 2 for invalid input or a target mismatch.

The checker counts whitespace-separated words containing letters or numbers. Spell out numbers. Use a timed reading for languages without word spaces. Always rehearse before recording.

## Contributing

[Open an issue](https://github.com/Akash-code-max/scriptforge-ai/issues) with a brief, the expected result and what happened. Remove private client material. For timing changes, add a regression test and run both examples. For writing changes, show a before-and-after excerpt.

[MIT license](LICENSE) · Independent community project.
