[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/dian566/your-job-in-2027-sharpest-line/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/dian566/your-job-in-2027-sharpest-line/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github)

# Your Job in 2027: The Sharpest Line

Entry for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287): one single-line prediction or roast about what AI will do to a kind of work by 2027.

## The line

> By 2027, the AI will deploy to production on Friday at 5pm, roll itself back by 5:01, and file the incident under my name.

122 characters, one sentence. A Friday-5pm deploy is the one move every engineer is told never to make — so an AI doing it, rolling itself back, and filing the incident under a human's name is a specific, plausible roast of on-call and deploy work, not generic doom talk.

## How it works

`main.py` (Python 3.13) writes the line to `/output/entry.txt`, validating the gate first: UTF-8 text, 1–140 characters, a single line, not only whitespace, no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
