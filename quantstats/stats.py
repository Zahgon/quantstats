#!/usr/bin/env python
#
# QuantStats: Portfolio analytics for quants
# https://github.com/ranaroussi/quantstats
#
# Copyright 2019-2025 Ran Aroussi
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""
Portfolio Statistics Module

This module provides comprehensive statistical analysis functions for portfolio
performance evaluation, risk assessment, and benchmarking. It includes functions
for calculating various return metrics, risk ratios, drawdown analysis, and
comparison with benchmarks.

The module is designed to work with pandas Series and DataFrames containing
return data, price data, or performance metrics.
"""

from warnings import warn
from typing import Literal
import pandas as _pd
import numpy as _np
from numpy.typing import NDArray
from math import ceil as _ceil, sqrt as _sqrt
from scipy.stats import norm as _norm, linregress as _linregress

from . import utils as _utils
from ._compat import safe_concat
from .utils import validate_input

# Type aliases for common types (Python 3.10+ syntax)
Returns = _pd.Series | _pd.DataFrame
"""Type alias for returns data: can be a pandas Series or DataFrame."""

# ======== STATS ========


def pct_rank(prices: _pd.Series, window: int = 60) -> _pd.Series:
    """
    Calculate the percentile rank of prices over a rolling window.

    This function computes the percentile rank (0-100) of each price point
    within a rolling window, useful for identifying relative position of
    current prices compared to recent history.

    Args:
        prices (pd.Series): Series of price data
        window (int): Rolling window size for rank calculation (default: 60)

    Returns:
        pd.Series: Percentile ranks (0-100 scale)

    Example:
        >>> prices = pd.Series([100, 105, 110, 95, 120])
        >>> ranks = pct_rank(prices, window=3)
        >>> print(ranks)
    """
    pass


def compsum(returns: Returns) -> Returns:
    """
    Calculate rolling compounded returns (cumulative product).

    This function computes the cumulative compounded returns by adding 1
    to each return, taking the cumulative product, and subtracting 1.

    Args:
        returns: Series or DataFrame of returns

    Returns:
        Cumulative compounded returns (same type as input)

    Example:
        >>> returns = pd.Series([0.01, 0.02, -0.01, 0.03])
        >>> cumulative = compsum(returns)
        >>> print(cumulative)
    """
    pass


def comp(returns: Returns) -> _pd.Series | float:
    """
    Calculate total compounded returns (final cumulative return).

    This function computes the total compounded return over the entire period
    by converting returns to growth factors and taking their product.

    Args:
        returns (pd.Series): Series of returns

    Returns:
        float: Total compounded return

    Example:
        >>> returns = pd.Series([0.01, 0.02, -0.01, 0.03])
        >>> total_return = comp(returns)
        >>> print(total_return)
    """
    pass


def distribution(
    returns: Returns,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> dict:
    """
    Analyze return distributions across different time periods.

    This function calculates return distributions (including outliers) for
    daily, weekly, monthly, quarterly, and yearly periods. It identifies
    outliers using the IQR method (1.5 * IQR beyond Q1/Q3).

    Args:
        returns (pd.Series): Return series to analyze
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        dict: Dictionary containing distribution data for each period

    Example:
        >>> returns = pd.Series([0.01, 0.02, -0.01],
        ...                    index=pd.date_range('2023-01-01', periods=3))
        >>> dist = distribution(returns)
        >>> print(dist['Daily']['values'])
    """
    pass


def expected_return(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> float:
    """
    Calculate the expected return (geometric mean) for a given period.

    This function computes the geometric holding period return, which represents
    the expected return per period based on historical data. It's calculated
    as the nth root of the product of (1 + returns) minus 1.

    Args:
        returns (pd.Series): Return series
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Expected return per period

    Example:
        >>> returns = pd.Series([0.01, 0.02, -0.01, 0.03])
        >>> expected = expected_return(returns)
        >>> print(f"Expected return: {expected:.4f}")
    """
    pass


def geometric_mean(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
) -> float:
    """
    Calculate geometric mean of returns.

    This is a shorthand function for expected_return() with the same parameters.

    Args:
        returns (pd.Series): Return series
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)

    Returns:
        float: Geometric mean of returns
    """
    pass


def ghpr(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
) -> float:
    """
    Calculate Geometric Holding Period Return.

    This is a shorthand function for expected_return() with the same parameters.
    GHPR represents the average rate of return per period.

    Args:
        returns (pd.Series): Return series
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)

    Returns:
        float: Geometric holding period return
    """
    pass


def outliers(returns: Returns, quantile: float = 0.95) -> Returns:
    """
    Identify and return outlier returns above a specified quantile.

    This function filters returns to show only those above the specified
    quantile threshold, helping identify extreme positive performance periods.

    Args:
        returns (pd.Series): Return series to analyze
        quantile (float): Quantile threshold (default: 0.95 for 95th percentile)

    Returns:
        pd.Series: Returns above the quantile threshold

    Example:
        >>> returns = pd.Series([0.01, 0.02, 0.05, -0.01, 0.10])
        >>> outlier_returns = outliers(returns, quantile=0.90)
        >>> print(outlier_returns)
    """
    pass


def remove_outliers(returns: Returns, quantile: float = 0.95) -> Returns:
    """
    Remove outlier returns above a specified quantile.

    This function filters out extreme returns above the quantile threshold,
    useful for robust statistical analysis by removing extreme values.

    Args:
        returns (pd.Series): Return series to filter
        quantile (float): Quantile threshold (default: 0.95 for 95th percentile)

    Returns:
        pd.Series: Returns below the quantile threshold

    Example:
        >>> returns = pd.Series([0.01, 0.02, 0.05, -0.01, 0.10])
        >>> filtered = remove_outliers(returns, quantile=0.90)
        >>> print(filtered)
    """
    pass


def best(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> float:
    """
    Find the best (highest) return for a given period.

    This function identifies the maximum return over the specified aggregation
    period, helping identify the best performing period in the dataset.

    Args:
        returns (pd.Series): Return series to analyze
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Best (maximum) return for the period

    Example:
        >>> returns = pd.Series([0.01, 0.02, -0.01, 0.03])
        >>> best_return = best(returns)
        >>> print(f"Best return: {best_return:.4f}")
    """
    pass


def worst(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> float:
    """
    Find the worst (lowest) return for a given period.

    This function identifies the minimum return over the specified aggregation
    period, helping identify the worst performing period in the dataset.

    Args:
        returns (pd.Series): Return series to analyze
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Worst (minimum) return for the period

    Example:
        >>> returns = pd.Series([0.01, 0.02, -0.01, 0.03])
        >>> worst_return = worst(returns)
        >>> print(f"Worst return: {worst_return:.4f}")
    """
    pass


def consecutive_wins(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> int:
    """
    Calculate the maximum number of consecutive winning periods.

    This function identifies the longest streak of positive returns, which
    helps assess the consistency of positive performance.

    Args:
        returns (pd.Series): Return series to analyze
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        int: Maximum number of consecutive winning periods

    Example:
        >>> returns = pd.Series([0.01, 0.02, 0.03, -0.01, 0.02])
        >>> max_wins = consecutive_wins(returns)
        >>> print(f"Max consecutive wins: {max_wins}")
    """
    pass


def consecutive_losses(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> int:
    """
    Calculate the maximum number of consecutive losing periods.

    This function identifies the longest streak of negative returns, which
    helps assess the potential for extended drawdown periods.

    Args:
        returns (pd.Series): Return series to analyze
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        int: Maximum number of consecutive losing periods

    Example:
        >>> returns = pd.Series([0.01, -0.02, -0.01, -0.01, 0.02])
        >>> max_losses = consecutive_losses(returns)
        >>> print(f"Max consecutive losses: {max_losses}")
    """
    pass


def exposure(
    returns: Returns,
    prepare_returns: bool = True,
) -> float | _pd.Series:
    """
    Calculate market exposure time as percentage of periods with non-zero returns.

    This function measures how often the strategy was actually invested
    (had non-zero returns) versus being in cash or having zero positions.

    Args:
        returns (pd.Series or pd.DataFrame): Return series or DataFrame
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float or pd.Series: Exposure percentage (0-1 scale)

    Example:
        >>> returns = pd.Series([0.01, 0.00, 0.02, 0.00, 0.03])
        >>> exp = exposure(returns)
        >>> print(f"Market exposure: {exp:.2%}")
    """
    pass


def win_rate(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> float | _pd.Series:
    """
    Calculate the win rate (percentage of profitable periods).

    This function computes the ratio of positive returns to total non-zero
    returns, providing a measure of how often the strategy generates profits.

    Args:
        returns (pd.Series or pd.DataFrame): Return series or DataFrame
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float or pd.Series: Win rate as decimal (0-1 scale)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> wr = win_rate(returns)
        >>> print(f"Win rate: {wr:.2%}")
    """
    pass


def avg_return(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> float:
    """
    Calculate the average return per period (excluding zero returns).

    This function computes the mean of non-zero returns, providing insight
    into the typical magnitude of returns when the strategy is active.

    Args:
        returns (pd.Series): Return series to analyze
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Average return per period

    Example:
        >>> returns = pd.Series([0.01, 0.00, 0.02, -0.01, 0.03])
        >>> avg_ret = avg_return(returns)
        >>> print(f"Average return: {avg_ret:.4f}")
    """
    pass


def avg_win(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> float:
    """
    Calculate the average winning return (mean of positive returns).

    This function computes the mean of positive returns only, showing
    the typical magnitude of profitable periods.

    Args:
        returns (pd.Series): Return series to analyze
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Average winning return

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> avg_win_ret = avg_win(returns)
        >>> print(f"Average win: {avg_win_ret:.4f}")
    """
    pass


def avg_loss(
    returns: Returns,
    aggregate: str | None = None,
    compounded: bool = True,
    prepare_returns: bool = True,
) -> float:
    """
    Calculate the average losing return (mean of negative returns).

    This function computes the mean of negative returns only, showing
    the typical magnitude of losing periods.

    Args:
        returns (pd.Series): Return series to analyze
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Average losing return (negative value)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> avg_loss_ret = avg_loss(returns)
        >>> print(f"Average loss: {avg_loss_ret:.4f}")
    """
    pass


def volatility(
    returns: Returns,
    periods: int = 252,
    annualize: bool = True,
    prepare_returns: bool = True,
) -> float | _pd.Series:
    """
    Calculate volatility (standard deviation) of returns.

    This function computes the volatility of returns, which measures the
    degree of variation in returns over time. Higher volatility indicates
    more uncertainty and risk.

    Args:
        returns: Return series or DataFrame to analyze
        periods: Number of periods per year for annualization (default: 252)
        annualize: Whether to annualize the volatility (default: True)
        prepare_returns: Whether to prepare returns first (default: True)

    Returns:
        Volatility (annualized if annualize=True)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> vol = volatility(returns)
        >>> print(f"Annualized volatility: {vol:.4f}")
    """
    pass


def rolling_volatility(
    returns: Returns,
    rolling_period: int = 126,
    periods_per_year: int = 252,
    prepare_returns: bool = True,
) -> _pd.Series:
    """
    Calculate rolling volatility over a specified window.

    This function computes volatility using a rolling window, providing
    a time-varying measure of risk that adapts to changing market conditions.

    Args:
        returns (pd.Series): Return series to analyze
        rolling_period (int): Rolling window size (default: 126, ~6 months)
        periods_per_year (int): Periods per year for annualization (default: 252)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        pd.Series: Rolling volatility series (annualized)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> rolling_vol = rolling_volatility(returns, rolling_period=3)
        >>> print(rolling_vol)
    """
    pass


def implied_volatility(
    returns: Returns,
    periods: int = 252,
    annualize: bool = True,
) -> float | _pd.Series:
    """
    Calculate implied volatility using log returns.

    This function computes volatility using log returns instead of simple
    returns, which is mathematically more appropriate for continuous compounding.

    Args:
        returns (pd.Series): Return series to analyze
        periods (int): Number of periods for rolling calculation (default: 252)
        annualize (bool): Whether to annualize the volatility (default: True)

    Returns:
        float or pd.Series: Implied volatility

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> impl_vol = implied_volatility(returns)
        >>> print(f"Implied volatility: {impl_vol:.4f}")
    """
    pass


def autocorr_penalty(
    returns: Returns,
    prepare_returns: bool = False,
) -> float:
    """
    Calculate autocorrelation penalty for risk-adjusted metrics.

    This function computes a penalty factor that accounts for autocorrelation
    in returns, which can inflate risk-adjusted ratios. Used to adjust
    Sharpe and Sortino ratios for more realistic risk assessment.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: False)

    Returns:
        float: Autocorrelation penalty factor (>= 1)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> penalty = autocorr_penalty(returns)
        >>> print(f"Autocorrelation penalty: {penalty:.4f}")
    """
    pass


# ======= METRICS =======


def sharpe(
    returns: Returns,
    rf: float = 0.0,
    periods: int = 252,
    annualize: bool = True,
    smart: bool = False,
) -> float | _pd.Series:
    """
    Calculate the Sharpe ratio of excess returns.

    The Sharpe ratio measures risk-adjusted returns by dividing excess returns
    (returns - risk-free rate) by the standard deviation of returns.
    Higher values indicate better risk-adjusted performance.

    Args:
        returns: Return series or DataFrame to analyze
        rf: Risk-free rate (annualized if periods specified, default: 0.0)
        periods: Periods per year for annualization (default: 252)
        annualize: Whether to annualize the ratio (default: True)
        smart: Whether to apply autocorrelation penalty (default: False)

    Returns:
        Sharpe ratio (float for Series input, Series for DataFrame input)

    Raises:
        ValueError: If rf is non-zero but periods is None

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> sharpe_ratio = sharpe(returns, rf=0.02)
        >>> print(f"Sharpe ratio: {sharpe_ratio:.4f}")
    """
    pass


def smart_sharpe(
    returns: Returns,
    rf: float = 0.0,
    periods: int = 252,
    annualize: bool = True,
) -> float | _pd.Series:
    """
    Calculate the Smart Sharpe ratio (Sharpe with autocorrelation penalty).

    This is a wrapper for the sharpe() function with smart=True, which
    applies an autocorrelation penalty to provide more realistic risk-adjusted
    returns for strategies with autocorrelated returns.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        periods (int): Periods per year for annualization (default: 252)
        annualize (bool): Whether to annualize the ratio (default: True)

    Returns:
        float: Smart Sharpe ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> smart_sharpe_ratio = smart_sharpe(returns)
        >>> print(f"Smart Sharpe ratio: {smart_sharpe_ratio:.4f}")
    """
    pass


def rolling_sharpe(
    returns: Returns,
    rf: float = 0.0,
    rolling_period: int = 126,
    annualize: bool = True,
    periods_per_year: int = 252,
    prepare_returns: bool = True,
) -> _pd.Series:
    """
    Calculate rolling Sharpe ratio over a specified window.

    This function computes the Sharpe ratio using a rolling window, providing
    a time-varying measure of risk-adjusted performance that adapts to
    changing market conditions.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        rolling_period (int): Rolling window size (default: 126, ~6 months)
        annualize (bool): Whether to annualize the ratio (default: True)
        periods_per_year (int): Periods per year for annualization (default: 252)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        pd.Series: Rolling Sharpe ratio series

    Raises:
        Exception: If rf != 0 and rolling_period is None

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> rolling_sharpe_ratio = rolling_sharpe(returns, rolling_period=3)
        >>> print(rolling_sharpe_ratio)
    """
    pass


def sortino(
    returns: Returns,
    rf: float = 0,
    periods: int = 252,
    annualize: bool = True,
    smart: bool = False,
) -> float | _pd.Series:
    """
    Calculate the Sortino ratio of excess returns.

    The Sortino ratio is similar to the Sharpe ratio but uses downside deviation
    instead of total volatility, focusing only on harmful volatility.
    This provides a more accurate measure of risk-adjusted returns.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        periods (int): Periods per year for annualization (default: 252)
        annualize (bool): Whether to annualize the ratio (default: True)
        smart (bool): Whether to apply autocorrelation penalty (default: False)

    Returns:
        float: Sortino ratio

    Raises:
        ValueError: If rf is non-zero but periods is None

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> sortino_ratio = sortino(returns, rf=0.02)
        >>> print(f"Sortino ratio: {sortino_ratio:.4f}")

    Note:
        Calculation is based on this paper by Red Rock Capital:
        http://www.redrockcapital.com/Sortino__A__Sharper__Ratio_Red_Rock_Capital.pdf
    """
    pass


def smart_sortino(
    returns: Returns,
    rf: float = 0,
    periods: int = 252,
    annualize: bool = True,
) -> float | _pd.Series:
    """
    Calculate the Smart Sortino ratio (Sortino with autocorrelation penalty).

    This is a wrapper for the sortino() function with smart=True, which
    applies an autocorrelation penalty to provide more realistic risk-adjusted
    returns for strategies with autocorrelated returns.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        periods (int): Periods per year for annualization (default: 252)
        annualize (bool): Whether to annualize the ratio (default: True)

    Returns:
        float: Smart Sortino ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> smart_sortino_ratio = smart_sortino(returns)
        >>> print(f"Smart Sortino ratio: {smart_sortino_ratio:.4f}")
    """
    pass


def rolling_sortino(
    returns: Returns,
    rf: float = 0,
    rolling_period: int = 126,
    annualize: bool = True,
    periods_per_year: int = 252,
    **kwargs,
) -> _pd.Series:
    """
    Calculate rolling Sortino ratio over a specified window.

    This function computes the Sortino ratio using a rolling window, providing
    a time-varying measure of downside risk-adjusted performance.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        rolling_period (int): Rolling window size (default: 126, ~6 months)
        annualize (bool): Whether to annualize the ratio (default: True)
        periods_per_year (int): Periods per year for annualization (default: 252)
        **kwargs: Additional keyword arguments (e.g., prepare_returns)

    Returns:
        pd.Series: Rolling Sortino ratio series

    Raises:
        Exception: If rf != 0 and rolling_period is None

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> rolling_sortino_ratio = rolling_sortino(returns, rolling_period=3)
        >>> print(rolling_sortino_ratio)
    """
    pass


def adjusted_sortino(
    returns: Returns,
    rf: float = 0,
    periods: int = 252,
    annualize: bool = True,
    smart: bool = False,
) -> float | _pd.Series:
    """
    Calculate Jack Schwager's adjusted Sortino ratio.

    This version of the Sortino ratio is adjusted by dividing by sqrt(2)
    to allow for direct comparisons with the Sharpe ratio. This adjustment
    accounts for the difference in calculation methods.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        periods (int): Periods per year for annualization (default: 252)
        annualize (bool): Whether to annualize the ratio (default: True)
        smart (bool): Whether to apply autocorrelation penalty (default: False)

    Returns:
        float: Adjusted Sortino ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> adj_sortino = adjusted_sortino(returns)
        >>> print(f"Adjusted Sortino ratio: {adj_sortino:.4f}")

    Note:
        See here for more info: https://archive.is/wip/2rwFW
    """
    pass


def probabilistic_ratio(
    series: Returns,
    rf: float = 0.0,
    base: str = "sharpe",
    periods: int = 252,
    annualize: bool = False,
    smart: bool = False,
) -> float:
    """
    Calculate the probabilistic ratio for a given base metric.

    This function computes the probabilistic version of risk-adjusted ratios,
    which accounts for the statistical uncertainty in the ratio estimation.
    It considers skewness and kurtosis to provide more robust estimates.

    Args:
        series (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        base (str): Base metric ('sharpe', 'sortino', 'adjusted_sortino')
        periods (int): Periods per year for annualization (default: 252)
        annualize (bool): Whether to annualize the result (default: False)
        smart (bool): Whether to apply autocorrelation penalty (default: False)

    Returns:
        float: Probabilistic ratio (0-1 scale representing probability)

    Raises:
        ValueError: If invalid base metric is provided

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> prob_ratio = probabilistic_ratio(returns, base="sharpe")
        >>> print(f"Probabilistic Sharpe ratio: {prob_ratio:.4f}")
    """
    pass


def probabilistic_sharpe_ratio(
    series: Returns,
    rf: float = 0.0,
    periods: int = 252,
    annualize: bool = False,
    smart: bool = False,
) -> float:
    """
    Calculate the Probabilistic Sharpe Ratio (PSR).

    This function computes the PSR, which represents the probability that
    the observed Sharpe ratio is statistically greater than a benchmark.
    It accounts for higher moments to provide more robust estimates.

    Args:
        series (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        periods (int): Periods per year for annualization (default: 252)
        annualize (bool): Whether to annualize the result (default: False)
        smart (bool): Whether to apply autocorrelation penalty (default: False)

    Returns:
        float: Probabilistic Sharpe ratio (0-1 scale)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> psr = probabilistic_sharpe_ratio(returns)
        >>> print(f"Probabilistic Sharpe ratio: {psr:.4f}")
    """
    pass


def probabilistic_sortino_ratio(
    series, rf=0.0, periods=252, annualize=False, smart=False
):
    """
    Calculate the Probabilistic Sortino Ratio.

    This function computes the probabilistic version of the Sortino ratio,
    which accounts for statistical uncertainty in the ratio estimation.

    Args:
        series (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        periods (int): Periods per year for annualization (default: 252)
        annualize (bool): Whether to annualize the result (default: False)
        smart (bool): Whether to apply autocorrelation penalty (default: False)

    Returns:
        float: Probabilistic Sortino ratio (0-1 scale)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> psr = probabilistic_sortino_ratio(returns)
        >>> print(f"Probabilistic Sortino ratio: {psr:.4f}")
    """
    pass


def probabilistic_adjusted_sortino_ratio(
    series, rf=0.0, periods=252, annualize=False, smart=False
):
    """
    Calculate the Probabilistic Adjusted Sortino Ratio.

    This function computes the probabilistic version of the adjusted Sortino
    ratio, accounting for statistical uncertainty in the ratio estimation.

    Args:
        series (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        periods (int): Periods per year for annualization (default: 252)
        annualize (bool): Whether to annualize the result (default: False)
        smart (bool): Whether to apply autocorrelation penalty (default: False)

    Returns:
        float: Probabilistic adjusted Sortino ratio (0-1 scale)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> psr = probabilistic_adjusted_sortino_ratio(returns)
        >>> print(f"Probabilistic adjusted Sortino ratio: {psr:.4f}")
    """
    pass


def treynor_ratio(returns, benchmark, periods=252.0, rf=0.0):
    """
    Calculate the Treynor ratio.

    The Treynor ratio measures risk-adjusted returns relative to systematic risk
    (beta) rather than total risk (volatility). It's calculated as excess return
    divided by beta, useful for comparing portfolios with different market exposure.

    Args:
        returns (pd.Series): Return series to analyze
        benchmark (pd.Series): Benchmark return series for beta calculation
        periods (float): Periods per year for annualization (default: 252.0)
        rf (float): Risk-free rate (annualized, default: 0.0)

    Returns:
        float: Treynor ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> benchmark = pd.Series([0.005, -0.01, 0.02, -0.005, 0.015])
        >>> treynor = treynor_ratio(returns, benchmark)
        >>> print(f"Treynor ratio: {treynor:.4f}")
    """
    pass


def omega(
    returns: Returns,
    rf: float = 0.0,
    required_return: float = 0.0,
    periods: int = 252,
) -> float:
    """
    Calculate the Omega ratio of a strategy.

    The Omega ratio measures the probability-weighted ratio of gains to losses
    above and below a threshold return. It provides a comprehensive view of
    the return distribution's characteristics.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        required_return (float): Required return threshold (default: 0.0)
        periods (int): Periods per year for annualization (default: 252)

    Returns:
        float: Omega ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> omega_ratio = omega(returns, required_return=0.01)
        >>> print(f"Omega ratio: {omega_ratio:.4f}")

    Note:
        See https://en.wikipedia.org/wiki/Omega_ratio for more details.
    """
    pass


def gain_to_pain_ratio(returns, rf=0, resolution="D"):
    """
    Calculate Jack Schwager's Gain-to-Pain Ratio (GPR).

    This ratio measures the total gains divided by the total losses,
    providing a simple measure of how much profit is generated per
    unit of loss. Higher values indicate better performance.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (default: 0)
        resolution (str): Resampling frequency ('D', 'W', 'M', etc.)

    Returns:
        float: Gain-to-Pain ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> gpr = gain_to_pain_ratio(returns)
        >>> print(f"Gain-to-Pain ratio: {gpr:.4f}")

    Note:
        See here for more info: https://archive.is/wip/2rwFW
    """
    pass


def cagr(
    returns: Returns,
    rf: float = 0.0,
    compounded: bool = True,
    periods: int = 252,
) -> float | _pd.Series:
    """
    Calculate the Compound Annual Growth Rate (CAGR) of excess returns.

    CAGR represents the geometric mean annual growth rate, providing a
    smoothed annualized return that accounts for compounding effects.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)
        compounded (bool): Whether to compound returns (default: True)
        periods (int): Periods per year for annualization (default: 252)

    Returns:
        float or pd.Series: CAGR percentage

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02],
        ...                    index=pd.date_range('2023-01-01', periods=5))
        >>> cagr_value = cagr(returns)
        >>> print(f"CAGR: {cagr_value:.4f}")
    """
    pass


def rar(returns, rf=0.0):
    """
    Calculate the Risk-Adjusted Return (RAR).

    RAR is calculated as CAGR divided by exposure, taking into account
    the time the strategy was actually invested. This provides a more
    accurate measure of returns adjusted for actual market participation.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (annualized, default: 0.0)

    Returns:
        float: Risk-adjusted return

    Example:
        >>> returns = pd.Series([0.01, 0.00, 0.03, 0.00, 0.02])
        >>> rar_value = rar(returns)
        >>> print(f"Risk-adjusted return: {rar_value:.4f}")
    """
    pass


def skew(returns, prepare_returns=True):
    """
    Calculate returns' skewness.

    Skewness measures the degree of asymmetry of a distribution around its mean.
    Positive skewness indicates a longer tail on the positive side,
    while negative skewness indicates a longer tail on the negative side.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Skewness value

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> skewness = skew(returns)
        >>> print(f"Skewness: {skewness:.4f}")
    """
    pass


def kurtosis(returns, prepare_returns=True):
    """
    Calculate returns' kurtosis.

    Kurtosis measures the degree to which a distribution is peaked compared
    to a normal distribution. Higher kurtosis indicates more extreme returns
    (fat tails), while lower kurtosis indicates fewer extreme returns.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Kurtosis value (excess kurtosis, normal distribution = 0)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> kurt = kurtosis(returns)
        >>> print(f"Kurtosis: {kurt:.4f}")
    """
    pass


def calmar(
    returns: Returns,
    prepare_returns: bool = True,
    periods: int = 252,
) -> float:
    """
    Calculate the Calmar ratio (CAGR / Maximum Drawdown).

    The Calmar ratio measures risk-adjusted returns by dividing the CAGR
    by the absolute value of the maximum drawdown. It provides insight
    into returns relative to the worst-case scenario.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)
        periods (int): Periods per year for annualization (default: 252)

    Returns:
        float: Calmar ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> calmar_ratio = calmar(returns)
        >>> print(f"Calmar ratio: {calmar_ratio:.4f}")
    """
    pass


def ulcer_index(returns):
    """
    Calculate the Ulcer Index (downside risk measurement).

    The Ulcer Index measures the depth and duration of drawdowns,
    providing a comprehensive measure of downside risk. It's calculated
    as the square root of the mean of squared drawdowns.

    Args:
        returns (pd.Series): Return series to analyze

    Returns:
        float: Ulcer Index value

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> ulcer = ulcer_index(returns)
        >>> print(f"Ulcer Index: {ulcer:.4f}")
    """
    pass


def ulcer_performance_index(returns, rf=0):
    """
    Calculate the Ulcer Performance Index (UPI).

    The UPI measures risk-adjusted returns using the Ulcer Index as the
    risk measure instead of standard deviation. It provides a better
    measure for strategies with significant drawdowns.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (default: 0)

    Returns:
        float: Ulcer Performance Index

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> upi_value = ulcer_performance_index(returns)
        >>> print(f"Ulcer Performance Index: {upi_value:.4f}")
    """
    pass


def upi(returns, rf=0):
    """
    Calculate the Ulcer Performance Index (UPI).

    This is a shorthand function for ulcer_performance_index() with
    the same parameters and functionality.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (default: 0)

    Returns:
        float: Ulcer Performance Index
    """
    pass


def serenity_index(returns, rf=0):
    """
    Calculate the Serenity Index.

    The Serenity Index is a comprehensive risk-adjusted return measure
    that combines the Ulcer Index with downside risk considerations.
    It provides a more holistic view of strategy performance.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (default: 0)

    Returns:
        float: Serenity Index

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> serenity = serenity_index(returns)
        >>> print(f"Serenity Index: {serenity:.4f}")

    Note:
        Based on KeyQuant whitepaper:
        https://www.keyquant.com/Download/GetFile?Filename=%5CPublications%5CKeyQuant_WhitePaper_APT_Part1.pdf
    """
    pass


def risk_of_ruin(returns, prepare_returns=True):
    """
    Calculate the risk of ruin (probability of losing all capital).

    This function estimates the likelihood of losing all investment capital
    based on the win rate and the number of trades/periods. It's useful
    for position sizing and risk management.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Risk of ruin probability (0-1 scale)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> ror_value = risk_of_ruin(returns)
        >>> print(f"Risk of ruin: {ror_value:.4f}")
    """
    pass


def ror(returns):
    """
    Calculate the risk of ruin (probability of losing all capital).

    This is a shorthand function for risk_of_ruin() with the same
    parameters and functionality.

    Args:
        returns (pd.Series): Return series to analyze

    Returns:
        float: Risk of ruin probability (0-1 scale)
    """
    pass


def value_at_risk(
    returns: Returns,
    sigma: float = 1,
    confidence: float = 0.95,
    prepare_returns: bool = True,
) -> float | _pd.Series:
    """
    Calculate the daily Value at Risk (VaR).

    VaR estimates the maximum expected loss over a given time horizon
    at a specified confidence level, using the variance-covariance method.

    Args:
        returns (pd.Series): Return series to analyze
        sigma (float): Volatility multiplier (default: 1)
        confidence (float): Confidence level (0.95 = 95%, default: 0.95)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Value at Risk (negative value representing loss)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> var_value = value_at_risk(returns, confidence=0.95)
        >>> print(f"95% VaR: {var_value:.4f}")
    """
    pass


def var(returns, sigma=1, confidence=0.95, prepare_returns=True):
    """
    Calculate the daily Value at Risk (VaR).

    This is a shorthand function for value_at_risk() with the same
    parameters and functionality.

    Args:
        returns (pd.Series): Return series to analyze
        sigma (float): Volatility multiplier (default: 1)
        confidence (float): Confidence level (0.95 = 95%, default: 0.95)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Value at Risk (negative value representing loss)
    """
    pass


def conditional_value_at_risk(
    returns: Returns,
    sigma: float = 1,
    confidence: float = 0.95,
    prepare_returns: bool = True,
) -> float | _pd.Series:
    """
    Calculate the Conditional Value at Risk (CVaR), also known as Expected Shortfall.

    CVaR measures the expected loss given that a loss exceeds the VaR threshold.
    It quantifies the amount of tail risk an investment faces, providing a more
    comprehensive risk measure than VaR alone.

    Args:
        returns (pd.Series): Return series to analyze
        sigma (float): Volatility multiplier (default: 1)
        confidence (float): Confidence level (0.95 = 95%, default: 0.95)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Conditional Value at Risk (expected loss beyond VaR)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> cvar_value = conditional_value_at_risk(returns, confidence=0.95)
        >>> print(f"95% CVaR: {cvar_value:.4f}")
    """
    pass


def cvar(returns, sigma=1, confidence=0.95, prepare_returns=True):
    """
    Calculate the Conditional Value at Risk (CVaR).

    This is a shorthand function for conditional_value_at_risk() with
    the same parameters and functionality.

    Args:
        returns (pd.Series): Return series to analyze
        sigma (float): Volatility multiplier (default: 1)
        confidence (float): Confidence level (0.95 = 95%, default: 0.95)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Conditional Value at Risk
    """
    pass


def expected_shortfall(returns, sigma=1, confidence=0.95):
    """
    Calculate the Expected Shortfall (ES), also known as CVaR.

    This is a shorthand function for conditional_value_at_risk() with
    the same parameters and functionality.

    Args:
        returns (pd.Series): Return series to analyze
        sigma (float): Volatility multiplier (default: 1)
        confidence (float): Confidence level (0.95 = 95%, default: 0.95)

    Returns:
        float: Expected Shortfall
    """
    pass


def tail_ratio(returns, cutoff=0.95, prepare_returns=True):
    """
    Calculate the tail ratio between right and left tails.

    This function measures the ratio between the right (95%) and left (5%) tails
    of the return distribution, providing insight into the asymmetry of extreme
    returns. Higher values indicate more favorable tail characteristics.

    Args:
        returns (pd.Series): Return series to analyze
        cutoff (float): Percentile cutoff for tail analysis (default: 0.95)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Tail ratio (right tail / left tail)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> tail_r = tail_ratio(returns)
        >>> print(f"Tail ratio: {tail_r:.4f}")
    """
    pass


def payoff_ratio(returns, prepare_returns=True):
    """
    Calculate the payoff ratio (average win / average loss).

    This function measures the ratio of average winning returns to average
    losing returns, providing insight into the reward-to-risk profile
    of individual trades or periods.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Payoff ratio (average win / absolute average loss)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> payoff_r = payoff_ratio(returns)
        >>> print(f"Payoff ratio: {payoff_r:.4f}")
    """
    pass


def win_loss_ratio(returns, prepare_returns=True):
    """
    Calculate the win-loss ratio (average win / average loss).

    This is a shorthand function for payoff_ratio() with the same
    parameters and functionality.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Win-loss ratio
    """
    pass


def profit_ratio(returns, prepare_returns=True):
    """
    Calculate the profit ratio (win ratio / loss ratio).

    This function measures the ratio of win frequency to loss frequency,
    providing insight into the consistency of profitable periods.

    Args:
        returns (pd.Series or pd.DataFrame): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float or pd.Series: Profit ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> profit_r = profit_ratio(returns)
        >>> print(f"Profit ratio: {profit_r:.4f}")
    """
    pass


def profit_factor(returns, prepare_returns=True):
    """
    Calculate the profit factor (total wins / total losses).

    This function measures the ratio of total winning returns to total
    losing returns, providing insight into the overall profitability
    of the strategy.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Profit factor (total wins / total losses)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> pf = profit_factor(returns)
        >>> print(f"Profit factor: {pf:.4f}")
    """
    pass


def cpc_index(returns, prepare_returns=True):
    """
    Calculate the CPC Index (Profit Factor * Win Rate * Win-Loss Ratio).

    The CPC Index is a comprehensive performance measure that combines
    profit factor, win rate, and win-loss ratio to provide a single
    metric for strategy evaluation.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: CPC Index

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> cpc = cpc_index(returns)
        >>> print(f"CPC Index: {cpc:.4f}")
    """
    pass


def common_sense_ratio(returns, prepare_returns=True):
    """
    Calculate the Common Sense Ratio (Profit Factor * Tail Ratio).

    This ratio combines profit factor with tail ratio to provide a
    measure that considers both profitability and tail risk characteristics.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Common Sense Ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> csr = common_sense_ratio(returns)
        >>> print(f"Common Sense Ratio: {csr:.4f}")
    """
    pass


def outlier_win_ratio(returns, quantile=0.99, prepare_returns=True):
    """
    Calculate the outlier winners ratio.

    This function computes the ratio of the 99th percentile of returns
    to the mean positive return, showing how much outlier wins contribute
    to overall performance.

    Args:
        returns (pd.Series): Return series to analyze
        quantile (float): Quantile for outlier threshold (default: 0.99)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Outlier win ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> outlier_win_r = outlier_win_ratio(returns)
        >>> print(f"Outlier win ratio: {outlier_win_r:.4f}")
    """
    pass


def outlier_loss_ratio(returns, quantile=0.01, prepare_returns=True):
    """
    Calculate the outlier losers ratio.

    This function computes the ratio of the 1st percentile of returns
    to the mean negative return, showing how much outlier losses contribute
    to overall risk.

    Args:
        returns (pd.Series): Return series to analyze
        quantile (float): Quantile for outlier threshold (default: 0.01)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Outlier loss ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> outlier_loss_r = outlier_loss_ratio(returns)
        >>> print(f"Outlier loss ratio: {outlier_loss_r:.4f}")
    """
    pass


def recovery_factor(returns, rf=0.0, prepare_returns=True):
    """
    Calculate the recovery factor (total returns / maximum drawdown).

    This function measures how fast the strategy recovers from drawdowns
    by comparing total returns to the maximum drawdown experienced.
    Higher values indicate better recovery characteristics.

    Args:
        returns (pd.Series): Return series to analyze
        rf (float): Risk-free rate (default: 0.0)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Recovery factor

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> rf_value = recovery_factor(returns)
        >>> print(f"Recovery factor: {rf_value:.4f}")
    """
    pass


def risk_return_ratio(returns, prepare_returns=True):
    """
    Calculate the risk-return ratio (mean return / standard deviation).

    This function calculates the Sharpe ratio without factoring in the
    risk-free rate, providing a simple measure of return per unit of risk.

    Args:
        returns (pd.Series): Return series to analyze
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Risk-return ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> rrr = risk_return_ratio(returns)
        >>> print(f"Risk-return ratio: {rrr:.4f}")
    """
    pass


def _get_baseline_value(prices):
    """
    Determine the appropriate baseline value for drawdown calculations.

    This function analyzes the price series to determine the correct baseline
    value that should represent "no drawdown" (i.e., the starting equity).

    Args:
        prices (pd.Series): Price series

    Returns:
        float: Baseline value for drawdown calculations
    """
    pass


def max_drawdown(prices: Returns) -> float:
    """
    Calculate the maximum drawdown from peak to trough.

    This function calculates the maximum observed loss from a peak to a
    subsequent trough, expressed as a percentage. It handles the edge case
    where the first return is negative by establishing a proper baseline.

    Args:
        prices (pd.Series): Price series or cumulative returns

    Returns:
        float: Maximum drawdown (negative value)

    Example:
        >>> prices = pd.Series([100, 110, 105, 120, 115])
        >>> max_dd = max_drawdown(prices)
        >>> print(f"Maximum drawdown: {max_dd:.4f}")
    """
    pass


def to_drawdown_series(returns):
    """
    Convert returns series to drawdown series.

    This function converts a return series to a drawdown series showing
    the decline from peak equity at each point in time. It handles the
    edge case where the first return is negative by establishing a proper baseline.

    Args:
        returns (pd.Series): Return series to convert

    Returns:
        pd.Series: Drawdown series (negative values showing decline from peak)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> dd_series = to_drawdown_series(returns)
        >>> print(dd_series)
    """
    pass


def kelly_criterion(returns, prepare_returns=True):
    """
    Calculates the recommended maximum amount of capital that
    should be allocated to the given strategy, based on the
    Kelly Criterion (http://en.wikipedia.org/wiki/Kelly_criterion)
    """
    pass


# ==== VS. BENCHMARK ====


def r_squared(returns, benchmark, prepare_returns=True):
    """
    Calculate the R-squared (coefficient of determination) versus benchmark.

    R-squared measures how well the returns fit a straight line relationship
    with the benchmark. Values closer to 1 indicate higher correlation with
    the benchmark, while values closer to 0 indicate more independent movement.

    Args:
        returns (pd.Series): Return series to analyze
        benchmark (pd.Series): Benchmark return series for comparison
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: R-squared value (0-1 scale)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> benchmark = pd.Series([0.005, -0.01, 0.02, -0.005, 0.015])
        >>> r_sq = r_squared(returns, benchmark)
        >>> print(f"R-squared: {r_sq:.4f}")
    """
    pass


def r2(returns, benchmark):
    """
    Calculate the R-squared (coefficient of determination) versus benchmark.

    This is a shorthand function for r_squared() with the same parameters
    and functionality.

    Args:
        returns (pd.Series): Return series to analyze
        benchmark (pd.Series): Benchmark return series for comparison

    Returns:
        float: R-squared value (0-1 scale)
    """
    pass


def information_ratio(returns, benchmark, prepare_returns=True):
    """
    Calculate the Information Ratio.

    The Information Ratio measures the risk-adjusted excess return of a
    portfolio relative to a benchmark. It's calculated as the active return
    (return - benchmark) divided by the tracking error (standard deviation
    of active returns).

    Args:
        returns (pd.Series): Return series to analyze
        benchmark (pd.Series): Benchmark return series for comparison
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        float: Information Ratio

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> benchmark = pd.Series([0.005, -0.01, 0.02, -0.005, 0.015])
        >>> info_ratio = information_ratio(returns, benchmark)
        >>> print(f"Information Ratio: {info_ratio:.4f}")
    """
    pass


def greeks(returns, benchmark, periods=252.0, prepare_returns=True):
    """
    Calculate portfolio Greeks (alpha and beta) relative to benchmark.

    This function calculates the key portfolio metrics for benchmark comparison:
    - Alpha: Excess return after adjusting for systematic risk (beta)
    - Beta: Sensitivity to benchmark movements (systematic risk)

    Args:
        returns (pd.Series): Return series to analyze
        benchmark (pd.Series): Benchmark return series for comparison
        periods (float): Periods per year for alpha annualization (default: 252.0)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        pd.Series: Series containing 'alpha' and 'beta' values

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> benchmark = pd.Series([0.005, -0.01, 0.02, -0.005, 0.015])
        >>> portfolio_greeks = greeks(returns, benchmark)
        >>> print(f"Alpha: {portfolio_greeks['alpha']:.4f}")
        >>> print(f"Beta: {portfolio_greeks['beta']:.4f}")
    """
    pass


def rolling_greeks(returns, benchmark, periods=252, prepare_returns=True):
    """
    Calculate rolling Greeks (alpha and beta) over time.

    This function calculates time-varying alpha and beta using a rolling
    window, showing how portfolio sensitivity to the benchmark changes
    over time. Useful for analyzing strategy stability and regime changes.

    Args:
        returns (pd.Series): Return series to analyze
        benchmark (pd.Series): Benchmark return series for comparison
        periods (int): Rolling window size (default: 252, ~1 year)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        pd.DataFrame: DataFrame with 'alpha' and 'beta' columns over time

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> benchmark = pd.Series([0.005, -0.01, 0.02, -0.005, 0.015])
        >>> rolling_greeks_df = rolling_greeks(returns, benchmark, periods=3)
        >>> print(rolling_greeks_df)
    """
    pass


def compare(
    returns,
    benchmark,
    aggregate=None,
    compounded=True,
    round_vals=None,
    prepare_returns=True,
):
    """
    Compare returns to benchmark across different time periods.

    This function provides a comprehensive comparison of portfolio returns
    versus benchmark performance across various aggregation periods
    (daily, weekly, monthly, quarterly, yearly).

    Args:
        returns (pd.Series or pd.DataFrame): Return series to analyze
        benchmark (pd.Series): Benchmark return series for comparison
        aggregate (str): Aggregation period ('D', 'W', 'M', 'Q', 'Y')
        compounded (bool): Whether to compound returns (default: True)
        round_vals (int): Number of decimal places to round (default: None)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        pd.DataFrame: Comparison DataFrame with columns:
            - Benchmark: Benchmark returns for each period
            - Returns: Portfolio returns for each period
            - Multiplier: Portfolio return / Benchmark return
            - Won: '+' if portfolio outperformed, '-' if underperformed

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> benchmark = pd.Series([0.005, -0.01, 0.02, -0.005, 0.015])
        >>> comparison = compare(returns, benchmark)
        >>> print(comparison)
    """
    pass


def monthly_returns(returns, eoy=True, compounded=True, prepare_returns=True):
    """
    Calculate monthly returns in a pivot table format.

    This function creates a matrix showing returns for each month across
    different years, making it easy to identify seasonal patterns and
    compare performance across time periods.

    Args:
        returns (pd.Series or pd.DataFrame): Return series to analyze
        eoy (bool): Whether to include end-of-year totals (default: True)
        compounded (bool): Whether to compound returns (default: True)
        prepare_returns (bool): Whether to prepare returns first (default: True)

    Returns:
        pd.DataFrame: Monthly returns matrix with years as rows and months
                     as columns. If eoy=True, includes 'EOY' column with
                     annual returns.

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02],
        ...                    index=pd.date_range('2023-01-01', periods=5, freq='M'))
        >>> monthly_rets = monthly_returns(returns)
        >>> print(monthly_rets)
    """
    pass


def drawdown_details(drawdown):
    """
    Calculate detailed drawdown statistics for each drawdown period.

    This function analyzes a drawdown series to provide comprehensive statistics
    for each individual drawdown period, including start/end dates, duration,
    maximum drawdown, and 99th percentile drawdown.

    Args:
        drawdown (pd.Series or pd.DataFrame): Drawdown series to analyze

    Returns:
        pd.DataFrame: Detailed drawdown statistics with columns:
            - start: Start date of drawdown period
            - valley: Date of maximum drawdown
            - end: End date of drawdown period
            - days: Duration in days
            - max drawdown: Maximum drawdown percentage
            - 99% max drawdown: 99th percentile drawdown (excludes outliers)

    Example:
        >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
        >>> dd_series = to_drawdown_series(returns)
        >>> dd_details = drawdown_details(dd_series)
        >>> print(dd_details)
    """
    pass


# ======== MONTE CARLO ========


def montecarlo(returns, sims=1000, bust=None, goal=None, seed=None):
    """
    Run Monte Carlo simulation by shuffling returns.

    This function creates multiple simulated return paths by randomly
    shuffling the historical returns. This preserves the return distribution
    while breaking any time-series dependencies, allowing probability-based
    risk assessment.

    Args:
        returns (pd.Series or pd.DataFrame): Daily returns (not prices)
        sims (int): Number of simulations to run (default: 1000)
        bust (float, optional): Drawdown threshold for "bust" probability
            (e.g., -0.1 for -10% drawdown)
        goal (float, optional): Return threshold for "goal" probability
            (e.g., 1.0 for +100% return)
        seed (int, optional): Random seed for reproducibility

    Returns:
        MonteCarloResult: Object containing simulation results with:
            - .data: DataFrame of all simulation paths
            - .stats: Terminal value statistics (min, max, mean, median, std)
            - .maxdd: Max drawdown statistics across simulations
            - .bust_probability: Probability of exceeding bust threshold
            - .goal_probability: Probability of reaching goal threshold
            - .plot(): Visualize simulation paths

    Example:
        >>> import quantstats as qs
        >>> returns = qs.utils.download_returns("SPY")
        >>> mc = qs.stats.montecarlo(returns, sims=1000, bust=-0.2, goal=0.5)
        >>> print(mc.stats)
        >>> print(f"Bust probability: {mc.bust_probability:.1%}")
        >>> print(f"Goal probability: {mc.goal_probability:.1%}")
        >>> mc.plot()
    """
    pass


def montecarlo_sharpe(returns, sims=1000, rf=0, periods=252, seed=None):
    """
    Distribution of Sharpe ratios across Monte Carlo simulations.

    This function runs Monte Carlo simulations and calculates the Sharpe
    ratio for each simulated path, providing a distribution of possible
    Sharpe ratio outcomes.

    Args:
        returns (pd.Series): Daily returns
        sims (int): Number of simulations (default: 1000)
        rf (float): Risk-free rate (default: 0)
        periods (int): Periods per year for annualization (default: 252)
        seed (int, optional): Random seed for reproducibility

    Returns:
        dict: Statistics of Sharpe ratio distribution including
            min, max, mean, median, std, percentile_5, percentile_95

    Example:
        >>> sharpe_dist = qs.stats.montecarlo_sharpe(returns, sims=1000)
        >>> print(f"Expected Sharpe: {sharpe_dist['mean']:.2f}")
        >>> print(f"Sharpe range: {sharpe_dist['percentile_5']:.2f} to "
        ...       f"{sharpe_dist['percentile_95']:.2f}")
    """
    pass


def montecarlo_drawdown(returns, sims=1000, seed=None):
    """
    Distribution of maximum drawdowns across Monte Carlo simulations.

    This function runs Monte Carlo simulations and returns statistics
    about the distribution of maximum drawdowns across all paths.

    Args:
        returns (pd.Series): Daily returns
        sims (int): Number of simulations (default: 1000)
        seed (int, optional): Random seed for reproducibility

    Returns:
        dict: Statistics of max drawdown distribution including
            min, max, mean, median, std, percentile_5, percentile_95

    Example:
        >>> dd_dist = qs.stats.montecarlo_drawdown(returns, sims=1000)
        >>> print(f"Expected max drawdown: {dd_dist['mean']:.1%}")
        >>> print(f"Worst case (5th pct): {dd_dist['percentile_5']:.1%}")
    """
    pass


def montecarlo_cagr(returns, sims=1000, seed=None):
    """
    Distribution of CAGR across Monte Carlo simulations.

    This function runs Monte Carlo simulations and calculates the
    Compound Annual Growth Rate for each simulated path.

    Args:
        returns (pd.Series): Daily returns
        sims (int): Number of simulations (default: 1000)
        seed (int, optional): Random seed for reproducibility

    Returns:
        dict: Statistics of CAGR distribution including
            min, max, mean, median, std, percentile_5, percentile_95

    Example:
        >>> cagr_dist = qs.stats.montecarlo_cagr(returns, sims=1000)
        >>> print(f"Expected CAGR: {cagr_dist['mean']:.1%}")
    """
    pass
