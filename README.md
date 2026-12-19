# Reward math

Five independent browser calculators for comparing the way percentages are quoted. Each example distinguishes an input supplied by a reader from a rule published by a provider. These tools never connect to a trading account, move money, initiate deposits or place bets.

[Open the calculators](https://goatwelldon3.github.io/reward-math-2027/)

## What each model measures

| Model | Input | Output |
| --- | --- | --- |
| Expected cost | Stakes, theoretical return, rebate and allowance | Estimated house edge after rebates |
| Deposit sequence | Three eligible payments | Match value by tier and qualifying turnover |
| Trading fee | Order value and discount | Platform charge before separate network costs |
| Account credit | Eligible amount and payment cost | Credit versus out-of-pocket cost |
| Reward attribution | Wagers and theoretical edge | Recipient of each reward and the basis of calculation |

## Reproduce the examples

Run `python3 test_examples.py` with Python 3. The tests use only the standard library and compute with decimal arithmetic. They check the worked examples and include edge cases. The models express expected values and conditional credits. Individual results can differ.

## Structure

This is a static GitHub Pages project. The HTML files use Jekyll front matter for clean directory paths. Each page includes its own presentation and calculator logic. No third-party scripts, analytics, login or tracking are required.

## Disclosure

The explanatory notes contain affiliate codes. The calculations are independent of whether a code is redeemed. The project covers adult-only services. Check regional eligibility and current terms. Crypto trading involves risk. This is not financial advice.
