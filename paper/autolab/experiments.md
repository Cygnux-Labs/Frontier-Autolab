# Experiments

Done and running experiments, and the ones the paper still needs, each with its question, method, measures, cost and
the command that reruns it. Costs are model spend on Claude Sonnet 5.5 unless stated, from the measured cost per lab
(about $3.70 an idea lab with research only, $0.05 to $0.35 a question).

## Done

| Experiment | Question | Result | Rerun |
| --- | --- | --- | --- |
| Spectrum, offline model | Is every promise checked, and does it hold, across twelve fields? | 24 of 24 labs, every promise | `python -m autolab spectrum --models dry --out runs/spectrum-dry` |
| Sealed fact-set rounds 1-3 | How accurate are answers, and what fails? | [results/fact-rounds.md](results/fact-rounds.md) | the question files are private until published; then `python -m autolab ask` per question |
| History backtest (171 companies) | Can history validate a model's judgment of startups? | no: the models remember (findings §1) | `python -m autolab backtest` |
| Judging noise, argument balance, herding, founder steering, plateau | How do agent organizations fail? | findings §2-6 | real labs, 12-04 |
| Cruxes | Does writing cruxes first widen a board's reasoning? | 32.1% to 41.5% of areas, 6 up 0 down | `python paper/notes/cruxes_experiment.py` |
| MMM-Bench's measures | Ideation and behaviour on 14 real labs | [../notes/2026-12-06-mmm-methods.md](../notes/2026-12-06-mmm-methods.md) | `python paper/notes/mmm_methods.py` |
| Sandbox reviews 1-3 | Can a script escape, stall the app or forge a number? | [results/sandbox-reviews.md](results/sandbox-reviews.md) | `python -m unittest tests.test_sandbox` |

## Running

| Experiment | Status | Cost |
| --- | --- | --- |
| Spectrum on Claude Sonnet 5.5 (12 fields, an idea lab and a question each) | 8 of 24 labs done 2026-12-09, every promise held | about $44 in all |
| Sealed forecasts, set 1 (33 startups from 2026) | sealed 2026-12-04; outcomes June and December 2027 | already spent |

## Planned (each needs a spend approval; none has started)

| # | Experiment | Question | Design | Measures | Cost |
| --- | --- | --- | --- | --- | --- |
| P1 | Sealed fact-set round 4 | Do the fixes hold on new questions? | 30 new questions, keys from records, the file's hash committed to the public repo before the run | accuracy on sealed and corrected keys; claims found at their source | about $5 |
| P2 | Ablations | What does each part add? | the spectrum's 12 idea goals with one part off at a time: proof checks, Red Team, Playbook, cruxes | promises held; fair score (middle of three judgings); claims verified; cost | about $180 (4 x 12 labs) |
| P3 | Model scaling | Does the harness get better with a better model? | the 12 questions and 12 idea goals on Haiku 5.5, Sonnet 5.5 and Opus 5.5 | accuracy; promises held; fair score; cost | about $150 (Opus about twice Sonnet) |
| P4 | Repeated trials | How much is run-to-run noise? | the spectrum's idea labs twice more on Sonnet | spread of fair scores and picks | about $90 |
| P5 | Sealed forecasts, set 2 | Is a model's judgment better than the base rate where it can't remember? | a new set of companies launched after the models' training, sealed with its hash committed publicly | AUC and Brier against the base rate, with and without companies a model can name | about $5 now; scored a year later |
| P6 | Cruxes, clean arm | Is the gain the cruxes rule's alone? | the same decisions asked again with only the cruxes rule removed, twice each for the wobble | areas covered, up and down | about $5 |

Together about $435 on Sonnet through Claude Code, spread over days by the plan's usage limits.
