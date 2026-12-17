# Portfolio Optimization & Walk-Forward Backtest

Mean-variance portfolio optimization on six US assets (2020–2025), tested out-of-sample with a walk-forward backtest that includes transaction costs and compares five rebalancing frequencies.

**Assets:** SPY (S&P 500), QQQ (Nasdaq 100), GLD (Gold), AAPL, MSFT, NVDA
**Data:** daily adjusted close prices from Yahoo Finance, Jan 2020 – Nov 2025 (1,486 trading days)
**Tools:** Python, pandas, NumPy, SciPy, Matplotlib, Seaborn, yfinance

[Open the notebook](portfolio_analysis.ipynb)

---

## Research question

Does Markowitz optimization actually add value once the weights are estimated only on past data, rebalanced realistically and charged for trading costs? Or does a naive equal-weight portfolio do just as well?

## Methodology

1. **Descriptive analysis:** daily returns, annualized return and volatility, Sharpe ratio (risk-free rate = 0), maximum drawdown, correlation matrix.
2. **Efficient frontier:** 20,000 random long-only portfolios (Dirichlet sampling) plus the Max Sharpe and Minimum Variance portfolios solved with `scipy.optimize` (SLSQP, weights in [0, 1], fully invested).
3. **Train/test split:** weights estimated on 2020–2023 and applied to 2024–2025, which the optimizer never saw. Compared buy & hold against daily rebalancing, both with 0.1% transaction costs.
4. **Walk-forward backtest:** at each rebalancing date, weights are re-estimated on a rolling 2-year window (504 days) and held until the next date, drifting with prices. Costs of 0.1% are charged on turnover, including the final liquidation. Five frequencies (daily, weekly, monthly, quarterly, annual) are compared on the same test window (2022–2025).

Benchmarks: equal weight (1/N) and 100% SPY.

## Key results

### Full sample (2020–2025)

| Asset | Ann. return | Volatility | Sharpe | Max drawdown |
|---|---|---|---|---|
| NVDA | 104.7% | 53.5% | 1.96 | -66.3% |
| GLD | 19.9% | 16.3% | 1.22 | -22.0% |
| AAPL | 32.3% | 32.0% | 1.01 | -33.4% |
| QQQ | 24.2% | 25.5% | 0.95 | -35.1% |
| MSFT | 27.5% | 29.7% | 0.93 | -37.2% |
| SPY | 17.6% | 20.9% | 0.84 | -33.7% |

![Efficient frontier](images/efficient_frontier.png)

In-sample, the Max Sharpe portfolio is concentrated in gold (71%) and NVDA (26%). Gold's low correlation with equities makes it the main diversifier.

### Out-of-sample 2024–2025 (weights fitted on 2020–2023)

| Portfolio | Total return | Sharpe | Max drawdown |
|---|---|---|---|
| Max Sharpe | 176.8% | 2.20 | -15.8% |
| Min volatility | 86.3% | 2.45 | -7.0% |
| Equal weight | 85.3% | 1.71 | -19.6% |
| SPY | 46.9% | 1.30 | -18.8% |

The optimized portfolios look excellent, but this is largely luck: the optimizer put about 95% in GLD and NVDA, and both rallied strongly in 2024–2025. A single split is not enough to trust the method.

### Walk-forward with costs (2022–2025, net of 0.1% costs)

![Walk-forward heatmaps](images/walk_forward_heatmaps.png)

| Strategy | Best frequency (Sharpe) | Net Sharpe range | Cost drag: daily vs annual |
|---|---|---|---|
| Max Sharpe | Monthly (1.28) | 1.14 – 1.28 | 25.4% vs 1.9% |
| Min volatility | Annual (1.39) | 1.32 – 1.39 | 1.6% vs 0.5% |
| Equal weight | Annual (1.09) | 1.01 – 1.09 | 2.3% vs 0.7% |
| SPY | — | 0.67 | 0.3% |

**Takeaways**

- **Min volatility is the most robust strategy:** highest net Sharpe at every frequency, lowest drawdown (about -18%) and almost no sensitivity to rebalancing frequency.
- **Max Sharpe has the highest return but is unstable.** Weights jump between assets, so daily rebalancing generates a turnover of 83x the portfolio and loses about 25% of return to costs. Its drawdown (-32% to -47%) is far worse than in the simple train/test split.
- **Rebalancing more often does not help.** Daily and weekly are the worst frequencies for every strategy once costs are included.
- **All diversified strategies beat SPY on a risk-adjusted basis** in this sample, mostly thanks to gold's low correlation with equities.

![Max Sharpe weights over time](images/max_sharpe_weights.png)

## Limitations

- Only six assets, and a sample dominated by two exceptional rallies (NVDA, gold), so the results may not generalize.
- Sample means are noisy estimates of expected returns. Shrinkage estimators (e.g. Ledoit-Wolf) or Black-Litterman would make Max Sharpe more stable.
- Risk-free rate set to zero; flat proportional costs; no taxes, slippage or dividends beyond price adjustment.
- Charts and table labels in the notebook are in Italian.

## How to run

Open `portfolio_analysis.ipynb` in Google Colab (or Jupyter) and run all cells. Dependencies:

```bash
pip install yfinance pandas numpy scipy matplotlib seaborn
```

The full walk-forward cell takes about 20 seconds, mostly for the ~1,000 daily optimizations.

## Repository structure

```
├── portfolio_analysis.ipynb   # full analysis with outputs
├── images/                    # charts used in this README
└── README.md
```

## Author

Matteo — Economics & Data Analysis student
