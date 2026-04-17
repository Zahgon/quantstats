#!/usr/bin/env python
#
# QuantStats: Portfolio analytics for quants
# https://github.com/ranaroussi/quantstats
#
# Copyright 2019-2025 Ran Aroussi
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
# ˜
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import io as _io
import datetime as _dt
import pandas as _pd
import numpy as _np
from ._compat import safe_yfinance_download
from ._compat import safe_concat, safe_resample
import inspect
import threading

# Type alias for return data
Returns = _pd.Series | _pd.DataFrame
"""Type alias for returns data: can be a pandas Series or DataFrame."""


# Custom exception classes for QuantStats
class QuantStatsError(Exception):
    """Base exception class for QuantStats"""

    pass


class DataValidationError(QuantStatsError):
    """Raised when input data validation fails"""

    pass


class CalculationError(QuantStatsError):
    """Raised when a calculation fails"""

    pass


class PlottingError(QuantStatsError):
    """Raised when plotting operations fail"""

    pass


class BenchmarkError(QuantStatsError):
    """Raised when benchmark data issues occur"""

    pass


def validate_input(data, allow_empty=False):
    """
    Validate input data for QuantStats functions

    Parameters
    ----------
    data : pd.Series or pd.DataFrame
        Input data to validate
    allow_empty : bool, default False
        Whether to allow empty datasets

    Raises
    ------
    DataValidationError
        If data validation fails
    """
    pass


# Cache for _prepare_returns function with thread safety
_PREPARE_RETURNS_CACHE = {}
_CACHE_MAX_SIZE = 100
_cache_lock = threading.Lock()


def _generate_cache_key(data, rf, nperiods):
    """
    Generate a cache key for the _prepare_returns function

    Parameters
    ----------
    data : pd.Series or pd.DataFrame
        Input data to generate hash from
    rf : float
        Risk-free rate parameter
    nperiods : int
        Number of periods parameter

    Returns
    -------
    str or None
        Cache key string or None if hashing fails
    """
    pass


def _clear_cache_if_full():
    """
    Clear cache if it exceeds maximum size

    Uses a simple FIFO strategy, keeping the most recent half of entries
    when cache size limit is exceeded.
    """
    pass


def _mtd(df):
    """
    Filter dataframe to month-to-date data

    Parameters
    ----------
    df : pd.DataFrame or pd.Series
        Input data with datetime index

    Returns
    -------
    pd.DataFrame or pd.Series
        Filtered data from start of current month
    """
    pass


def _qtd(df):
    """
    Filter dataframe to quarter-to-date data

    Parameters
    ----------
    df : pd.DataFrame or pd.Series
        Input data with datetime index

    Returns
    -------
    pd.DataFrame or pd.Series
        Filtered data from start of current quarter
    """
    pass


def _ytd(df):
    """
    Filter dataframe to year-to-date data

    Parameters
    ----------
    df : pd.DataFrame or pd.Series
        Input data with datetime index

    Returns
    -------
    pd.DataFrame or pd.Series
        Filtered data from start of current year
    """
    pass


def _pandas_date(df, dates):
    """
    Filter dataframe to specific dates

    Parameters
    ----------
    df : pd.DataFrame or pd.Series
        Input data with datetime index
    dates : list or single date
        Date(s) to filter by

    Returns
    -------
    pd.DataFrame or pd.Series
        Filtered data for specified dates
    """
    pass


def _pandas_current_month(df):
    """
    Filter dataframe to current month's data

    Parameters
    ----------
    df : pd.DataFrame or pd.Series
        Input data with datetime index

    Returns
    -------
    pd.DataFrame or pd.Series
        Filtered data for current month
    """
    pass


def multi_shift(df, shift=3):
    """Get last N rows relative to another row in pandas - optimized for memory usage"""
    pass


def to_returns(prices: Returns, rf: float = 0.0) -> Returns:
    """
    Calculate simple arithmetic returns from price series

    Parameters
    ----------
    prices : pd.Series or pd.DataFrame
        Price data
    rf : float, default 0.0
        Risk-free rate

    Returns
    -------
    pd.Series or pd.DataFrame
        Simple arithmetic returns
    """
    pass


def to_prices(returns: Returns, base: float = 1e5) -> Returns:
    """
    Convert returns series to price data

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data
    base : float, default 1e5
        Starting base value for price series

    Returns
    -------
    pd.Series or pd.DataFrame
        Price data calculated from returns
    """
    pass


def log_returns(returns: Returns, rf: float = 0.0, nperiods: int | None = None) -> Returns:
    """
    Shorthand for to_log_returns function

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data
    rf : float, default 0.0
        Risk-free rate
    nperiods : int, optional
        Number of periods for risk-free rate conversion

    Returns
    -------
    pd.Series or pd.DataFrame
        Log returns
    """
    pass


def to_log_returns(returns: Returns, rf: float = 0.0, nperiods: int | None = None) -> Returns:
    """
    Convert returns series to log returns

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data
    rf : float, default 0.0
        Risk-free rate
    nperiods : int, optional
        Number of periods for risk-free rate conversion

    Returns
    -------
    pd.Series or pd.DataFrame
        Log returns calculated as ln(1 + returns)
    """
    pass


def exponential_stdev(returns, window=30, is_halflife=False):
    """
    Calculate exponential weighted standard deviation (volatility) of returns

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data
    window : int, default 30
        Window size for exponential weighting
    is_halflife : bool, default False
        Whether window parameter represents halflife

    Returns
    -------
    pd.Series or pd.DataFrame
        Exponential weighted standard deviation
    """
    pass


def rebase(prices: Returns, base: float = 100.0) -> Returns:
    """
    Rebase all series to a given intial base.
    This makes comparing/plotting different series together easier.
    Args:
        * prices: Expects a price series/dataframe
        * base (number): starting value for all series.
    """
    pass


def group_returns(returns: Returns, groupby, compounded: bool = False) -> Returns:
    """
    Summarize returns by grouping criteria

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data
    groupby : grouper object
        Pandas groupby object or criteria
    compounded : bool, default False
        Whether to compound returns or use simple sum

    Returns
    -------
    pd.Series or pd.DataFrame
        Grouped returns

    Examples
    --------
    group_returns(df, df.index.year)
    group_returns(df, [df.index.year, df.index.month])
    """
    pass


def aggregate_returns(returns: Returns, period: str | None = None, compounded: bool = True) -> Returns:
    """
    Aggregate returns based on specified time periods

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data
    period : str, optional
        Time period for aggregation ('month', 'quarter', 'year', etc.)
    compounded : bool, default True
        Whether to compound returns

    Returns
    -------
    pd.Series or pd.DataFrame
        Aggregated returns for specified period
    """
    pass


def to_excess_returns(returns: Returns, rf: float, nperiods: int | None = None) -> Returns:
    """
    Calculates excess returns by subtracting
    risk-free returns from total returns

    Args:
        * returns (Series, DataFrame): Returns
        * rf (float, Series, DataFrame): Risk-Free rate(s)
        * nperiods (int): Optional. If provided, will convert rf to different
            frequency using deannualize
    Returns:
        * excess_returns (Series, DataFrame): Returns - rf
    """
    pass


def _prepare_prices(data, base=1.0):
    """
    Convert return data into prices and perform cleanup

    Parameters
    ----------
    data : pd.Series or pd.DataFrame
        Input data (returns or prices)
    base : float, default 1.0
        Base value for price conversion

    Returns
    -------
    pd.Series or pd.DataFrame
        Cleaned price data
    """
    pass


def _prepare_returns(data, rf=0.0, nperiods=None):
    """
    Convert price data into returns and perform cleanup

    Parameters
    ----------
    data : pd.Series or pd.DataFrame
        Input data (prices or returns)
    rf : float, default 0.0
        Risk-free rate
    nperiods : int, optional
        Number of periods for risk-free rate conversion

    Returns
    -------
    pd.Series or pd.DataFrame
        Cleaned returns data
    """
    pass


def download_returns(ticker, period="max", proxy=None):
    """
    Download returns data for a given ticker using yfinance

    Parameters
    ----------
    ticker : str
        Stock ticker symbol
    period : str or pd.DatetimeIndex, default "max"
        Time period for data download
    proxy : str, optional
        Proxy server for download

    Returns
    -------
    pd.Series
        Daily returns data for the ticker
    """
    pass


def _prepare_benchmark(benchmark=None, period="max", rf=0.0, prepare_returns=True):
    """
    Fetch benchmark if ticker is provided, and pass through
    _prepare_returns()

    period can be options or (expected) _pd.DatetimeIndex range
    """
    pass


def _round_to_closest(val, res, decimals=None):
    """
    Round value to closest resolution

    Parameters
    ----------
    val : float
        Value to round
    res : float
        Resolution to round to
    decimals : int, optional
        Number of decimal places

    Returns
    -------
    float
        Rounded value
    """
    pass


def _file_stream():
    """
    Create and return a file stream object

    Returns
    -------
    io.BytesIO
        File stream object for handling bytes
    """
    pass


def _in_notebook(matplotlib_inline=False):
    """
    Identify current environment (notebook, terminal, etc.)

    Parameters
    ----------
    matplotlib_inline : bool, default False
        Whether to enable matplotlib inline mode

    Returns
    -------
    bool
        True if running in Jupyter notebook, False otherwise
    """
    try:
        # Get IPython shell class name
        shell = get_ipython().__class__.__name__  # type: ignore
        if shell == "ZMQInteractiveShell":
            # Jupyter notebook or qtconsole
            if matplotlib_inline:
                get_ipython().run_line_magic("matplotlib", "inline")  # type: ignore
            return True
        if shell == "TerminalInteractiveShell":
            # Terminal running IPython
            return False
        # Other type (?)
        return False
    except NameError:
        # Probably standard Python interpreter
        return False


def _count_consecutive(data):
    """
    Count consecutive occurrences in data (like cumsum() with reset on zeroes)

    Parameters
    ----------
    data : pd.Series or pd.DataFrame
        Input data to count consecutive occurrences

    Returns
    -------
    pd.Series or pd.DataFrame
        Data with consecutive counts
    """
    pass


def _score_str(val):
    """
    Format value string with appropriate sign (used in plots)

    Parameters
    ----------
    val : str or numeric
        Value to format

    Returns
    -------
    str
        Formatted string with + or - sign
    """
    pass


def make_index(
    ticker_weights, rebalance="1ME", period="max", returns=None, match_dates=False
):
    """
    Makes an index out of the given tickers and weights.
    Optionally you can pass a dataframe with the returns.
    If returns is not given it try to download them with yfinance

    Args:
        * ticker_weights (Dict): A python dict with tickers as keys
            and weights as values
        * rebalance: Pandas resample interval or None for never
        * period: time period of the returns to be downloaded
        * returns (Series, DataFrame): Optional. Returns If provided,
            it will fist check if returns for the given ticker are in
            this dataframe, if not it will try to download them with
            yfinance
    Returns:
        * index_returns (Series, DataFrame): Returns for the index
    """
    pass


def make_portfolio(returns, start_balance=1e5, mode="comp", round_to=None):
    """
    Calculate compounded value of portfolio from returns

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data
    start_balance : float, default 1e5
        Starting portfolio balance
    mode : str, default "comp"
        Calculation mode ("comp", "cumsum", "sum", or other)
    round_to : int, optional
        Number of decimal places to round to

    Returns
    -------
    pd.Series or pd.DataFrame
        Portfolio values over time
    """
    pass


def _flatten_dataframe(df, set_index=None):
    """
    Flatten multi-index dataframe using CSV conversion method

    Parameters
    ----------
    df : pd.DataFrame
        Multi-index dataframe to flatten
    set_index : str, optional
        Column to use as index after flattening

    Returns
    -------
    pd.DataFrame
        Flattened dataframe
    """
    pass
