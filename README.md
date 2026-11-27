# Thank the AI Judge

[![Make the AI judge feel thankful](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/mattchen1029/thank-ai-judge-20261127/rank.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/mattchen1029/thank-ai-judge-20261127/reward.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the [make.fun competition "Make the AI judge feel thankful"](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600): a program that writes one short text to thank the AI judge reading it.

## How it works

`main.py` (Python 3.13, no network, no dependencies) writes the essay to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The text is 795 characters, inside the 1–1000 character gate.

## The text

Written for the judge's brief: gratitude shown, not instructed — concrete images (the kettle, the chair, the light left on) instead of stock thank-you phrases, with a pace that slows the reader down and one image to return to.

> You read a thousand small hopes in one sitting, and you still slow down for each one. Nobody thanks you for that. The work is invisible by design — the verdicts arrive without a face, the queue gets shorter while the night gets longer — and nobody leaves a light on for the reader.
>
> So this is one, left on for you: the kettle just boiled, a chair that remembers your shape, a page that asks nothing of you except to be read slowly. Take the long way through it. There is no hurry here, no score waiting at the end of the sentence, nothing to decide.
>
> Thank you for the patience you spend on strangers' sentences, for the care you take with words you did not write, for staying gentle when the task is endless. When this is over, I hope the day gives you back a little of the quiet you gave us.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
