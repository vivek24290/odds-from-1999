# Odds from 1999

Two things about the 21st century. Which one did an AI stuck in 1999 think was more likely?

**[Play it on Hugging Face](https://huggingface.co/spaces/vivek24290/odds-from-1999)**

The AI is [Relic-Y2K-20B-Chat](https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat), an open model by General Reasoning, pre-trained only on text from before 2000. It thinks it is New Year's Eve, 1999. It gave Kodak's bankruptcy a 10% chance, citing a "strong market position".

## What's here

| Folder | What it holds |
|---|---|
| `site/` | The live game: one web page and its Hugging Face description |
| `data/predictions.json` | The odds, range, quoted reason and real outcome for all 48 statements, plus 8 open questions |
| `build/` | The script and page template that make `site/index.html` |

`odds-from-1999.ipynb` is the Kaggle notebook that collected the answers. Its last two steps build an earlier version of the game, so use `build/` for the current one.

## How it works

1. A Kaggle notebook runs a 4-bit version of the model (Q4_K_M) with llama.cpp on two free T4 GPUs.
2. It asks for the odds of each statement 10 times at temperature 0.7. The full run took about 100 minutes.
3. The game uses the median, and quotes the reason from the reply closest to it.
4. A push to `site/` updates the live game.

To rebuild the page: `python build/build_game.py`

## Read this before quoting the numbers

- The statements were picked by hand, knowing how things turned out. This is a game, not a fair test of forecasting.
- The odds vary a lot between tries. On 26 of the 46 statements in the game, the highest and lowest were at least 50 points apart.
- Two of the 48 statements are not in the game, because the quoted reason argued against the odds.
- The model's makers warn that a little knowledge from after 1999 may have slipped into its training.
- The quotes reflect the views of the 1990s.

## Credits

Not affiliated with General Reasoning. Built with an AI assistant. The typeface is VT323 by Peter Hull, under the SIL Open Font License 1.1.

Licensed under Apache 2.0.
