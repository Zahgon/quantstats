#!/usr/bin/env python
#
# Quantreturns: Portfolio analytics for quants
# https://github.com/ranaroussi/quantreturns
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

from __future__ import annotations

from typing import TYPE_CHECKING

import matplotlib.pyplot as _plt

# Set default font to Arial, fall back gracefully if not available
try:
    _plt.rcParams["font.family"] = "Arial"
except (KeyError, ValueError, OSError):
    pass

import matplotlib.dates as _mdates
from matplotlib.ticker import (
    FormatStrFormatter as _FormatStrFormatter,
    FuncFormatter as _FuncFormatter,
)

import pandas as _pd
import numpy as _np
import seaborn as _sns
# Lazy import to avoid circular dependency during package initialization
_stats = None


def _get_stats():
    pass


from .._compat import safe_resample

if TYPE_CHECKING:
    from matplotlib.figure import Figure as _Figure

# Type alias for return data
Returns = _pd.Series | _pd.DataFrame

# Configure seaborn theme with custom styling
_sns.set_theme(
    font_scale=1.1,
    rc={
        "figure.figsize": (10, 6),
        "axes.facecolor": "white",
        "figure.facecolor": "white",
        "grid.color": "#dddddd",
        "grid.linewidth": 0.5,
        "lines.linewidth": 1.5,
        "text.color": "#333333",
        "xtick.color": "#666666",
        "ytick.color": "#666666",
    },
)

# Color palettes for different chart styles
_FLATUI_COLORS = [
    "#FEDD78",
    "#348DC1",
    "#BA516B",
    "#4FA487",
    "#9B59B6",
    "#613F66",
    "#84B082",
    "#DC136C",
    "#559CAD",
    "#4A5899",
]
_GRAYSCALE_COLORS = [
    "#000000",
    "#222222",
    "#555555",
    "#888888",
    "#AAAAAA",
    "#CCCCCC",
    "#EEEEEE",
    "#333333",
    "#666666",
    "#999999",
]


def _get_colors(grayscale):
    """
    Get color palette, line style, and alpha values based on grayscale setting

    Parameters
    ----------
    grayscale : bool
        Whether to use grayscale colors

    Returns
    -------
    tuple
        (colors, line_style, alpha) - Color palette, line style, and alpha value
    """
    pass


def plot_returns_bars(
    returns,
    benchmark=None,
    returns_label="Strategy",
    hline=None,
    hlw=None,
    hlcolor="red",
    hllabel="",
    resample="YE",
    title="Returns",
    match_volatility=False,
    log_scale=False,
    figsize=(10, 6),
    grayscale=False,
    fontname="Arial",
    ylabel=True,
    subtitle=True,
    savefig=None,
    show=True,
):
    """
    Plot returns as a bar chart with optional benchmark comparison

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data to plot
    benchmark : pd.Series, optional
        Benchmark returns for comparison
    returns_label : str, default "Strategy"
        Label for returns data
    hline : float, optional
        Horizontal line value
    hlw : float, optional
        Horizontal line width
    hlcolor : str, default "red"
        Horizontal line color
    hllabel : str, default ""
        Horizontal line label
    resample : str, default "YE"
        Resampling frequency
    title : str, default "Returns"
        Chart title
    match_volatility : bool, default False
        Whether to match volatility with benchmark
    log_scale : bool, default False
        Whether to use log scale for y-axis
    figsize : tuple, default (10, 6)
        Figure size
    grayscale : bool, default False
        Whether to use grayscale colors
    fontname : str, default "Arial"
        Font name for labels
    ylabel : bool, default True
        Whether to show y-axis label
    subtitle : bool, default True
        Whether to show subtitle with date range
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default True
        Whether to display the plot

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass


def plot_timeseries(
    returns,
    benchmark=None,
    title="Returns",
    compound=False,
    fill=False,
    returns_label="Strategy",
    hline=None,
    hlw=None,
    hlcolor="red",
    hllabel="",
    percent=True,
    match_volatility=False,
    log_scale=False,
    resample=None,
    lw=1.5,
    figsize=(10, 6),
    ylabel="",
    grayscale=False,
    fontname="Arial",
    subtitle=True,
    savefig=None,
    show=True,
    raw_data=False,
):
    """
    Plot returns as a time series line chart

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data to plot
    benchmark : pd.Series, optional
        Benchmark returns for comparison
    title : str, default "Returns"
        Chart title
    compound : bool, default False
        Whether to compound returns
    fill : bool, default False
        Whether to fill area under the line
    returns_label : str, default "Strategy"
        Label for returns data
    hline : float, optional
        Horizontal line value
    hlw : float, optional
        Horizontal line width
    hlcolor : str, default "red"
        Horizontal line color
    hllabel : str, default ""
        Horizontal line label
    percent : bool, default True
        Whether to format y-axis as percentage
    match_volatility : bool, default False
        Whether to match volatility with benchmark
    log_scale : bool, default False
        Whether to use log scale for y-axis
    resample : str, optional
        Resampling frequency
    lw : float, default 1.5
        Line width
    figsize : tuple, default (10, 6)
        Figure size
    ylabel : str, default ""
        Y-axis label
    grayscale : bool, default False
        Whether to use grayscale colors
    fontname : str, default "Arial"
        Font name for labels
    subtitle : bool, default True
        Whether to show subtitle with date range
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default True
        Whether to display the plot

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass


def plot_histogram(
    returns,
    benchmark,
    resample="ME",
    bins=20,
    fontname="Arial",
    grayscale=False,
    title="Returns",
    kde=True,
    figsize=(10, 6),
    ylabel=True,
    subtitle=True,
    compounded=True,
    savefig=None,
    show=True,
):
    """
    Plot histogram of returns with optional KDE and benchmark comparison

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data to plot
    benchmark : pd.Series
        Benchmark returns for comparison
    resample : str, default "ME"
        Resampling frequency
    bins : int, default 20
        Number of histogram bins
    fontname : str, default "Arial"
        Font name for labels
    grayscale : bool, default False
        Whether to use grayscale colors
    title : str, default "Returns"
        Chart title
    kde : bool, default True
        Whether to show kernel density estimate
    figsize : tuple, default (10, 6)
        Figure size
    ylabel : bool, default True
        Whether to show y-axis label
    subtitle : bool, default True
        Whether to show subtitle with date range
    compounded : bool, default True
        Whether to use compounded returns
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default True
        Whether to display the plot

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass


def plot_rolling_stats(
    returns,
    benchmark=None,
    title="",
    returns_label="Strategy",
    hline=None,
    hlw=None,
    hlcolor="red",
    hllabel="",
    lw=1.5,
    figsize=(10, 6),
    ylabel="",
    grayscale=False,
    fontname="Arial",
    subtitle=True,
    savefig=None,
    show=True,
):
    """
    Plot rolling statistics time series

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data to plot
    benchmark : pd.Series, optional
        Benchmark returns for comparison
    title : str, default ""
        Chart title
    returns_label : str, default "Strategy"
        Label for returns data
    hline : float, optional
        Horizontal line value
    hlw : float, optional
        Horizontal line width
    hlcolor : str, default "red"
        Horizontal line color
    hllabel : str, default ""
        Horizontal line label
    lw : float, default 1.5
        Line width
    figsize : tuple, default (10, 6)
        Figure size
    ylabel : str, default ""
        Y-axis label
    grayscale : bool, default False
        Whether to use grayscale colors
    fontname : str, default "Arial"
        Font name for labels
    subtitle : bool, default True
        Whether to show subtitle with date range
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default True
        Whether to display the plot

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass


def plot_rolling_beta(
    returns,
    benchmark,
    window1=126,
    window1_label="",
    window2=None,
    window2_label="",
    title="",
    hlcolor="red",
    figsize=(10, 6),
    grayscale=False,
    fontname="Arial",
    lw=1.5,
    ylabel=True,
    subtitle=True,
    savefig=None,
    show=True,
):
    """
    Plot rolling beta calculation over time

    Parameters
    ----------
    returns : pd.Series or pd.DataFrame
        Returns data to calculate beta for
    benchmark : pd.Series
        Benchmark returns for beta calculation
    window1 : int, default 126
        Primary rolling window size
    window1_label : str, default ""
        Label for primary window
    window2 : int, optional
        Secondary rolling window size
    window2_label : str, default ""
        Label for secondary window
    title : str, default ""
        Chart title
    hlcolor : str, default "red"
        Horizontal line color
    figsize : tuple, default (10, 6)
        Figure size
    grayscale : bool, default False
        Whether to use grayscale colors
    fontname : str, default "Arial"
        Font name for labels
    lw : float, default 1.5
        Line width
    ylabel : bool, default True
        Whether to show y-axis label
    subtitle : bool, default True
        Whether to show subtitle with date range
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default True
        Whether to display the plot

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass


def plot_longest_drawdowns(
    returns,
    periods=5,
    lw=1.5,
    fontname="Arial",
    grayscale=False,
    title=None,
    log_scale=False,
    figsize=(10, 6),
    ylabel=True,
    subtitle=True,
    compounded=True,
    savefig=None,
    show=True,
):
    """
    Plot cumulative returns with longest drawdown periods highlighted

    Parameters
    ----------
    returns : pd.Series
        Returns data to analyze
    periods : int, default 5
        Number of longest drawdown periods to highlight
    lw : float, default 1.5
        Line width
    fontname : str, default "Arial"
        Font name for labels
    grayscale : bool, default False
        Whether to use grayscale colors
    title : str, optional
        Chart title
    log_scale : bool, default False
        Whether to use log scale for y-axis
    figsize : tuple, default (10, 6)
        Figure size
    ylabel : bool, default True
        Whether to show y-axis label
    subtitle : bool, default True
        Whether to show subtitle with date range
    compounded : bool, default True
        Whether to use compounded returns
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default True
        Whether to display the plot

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass


def plot_distribution(
    returns,
    figsize=(10, 6),
    fontname="Arial",
    grayscale=False,
    ylabel=True,
    subtitle=True,
    compounded=True,
    title=None,
    savefig=None,
    show=True,
):
    """
    Plot box plot showing return distribution across different time periods

    Parameters
    ----------
    returns : pd.Series
        Returns data to analyze
    figsize : tuple, default (10, 6)
        Figure size
    fontname : str, default "Arial"
        Font name for labels
    grayscale : bool, default False
        Whether to use grayscale colors
    ylabel : bool, default True
        Whether to show y-axis label
    subtitle : bool, default True
        Whether to show subtitle with date range
    compounded : bool, default True
        Whether to use compounded returns
    title : str, optional
        Chart title
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default True
        Whether to display the plot

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass


def plot_table(
    tbl,
    columns=None,
    title="",
    title_loc="left",
    header=True,
    colWidths=None,
    rowLoc="right",
    colLoc="right",
    colLabels=None,
    edges="horizontal",
    orient="horizontal",
    figsize=(5.5, 6),
    savefig=None,
    show=False,
):
    """
    Plot a data table as a matplotlib figure

    Parameters
    ----------
    tbl : pd.DataFrame
        Data table to plot
    columns : list, optional
        Column names to use
    title : str, default ""
        Table title
    title_loc : str, default "left"
        Title location
    header : bool, default True
        Whether to show header row
    colWidths : list, optional
        Column widths
    rowLoc : str, default "right"
        Row alignment
    colLoc : str, default "right"
        Column alignment
    colLabels : list, optional
        Column labels
    edges : str, default "horizontal"
        Table edge style
    orient : str, default "horizontal"
        Table orientation
    figsize : tuple, default (5.5, 6)
        Figure size
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default False
        Whether to display the plot

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass


def format_cur_axis(x, _):
    """
    Format currency values for axis labels with appropriate units

    Parameters
    ----------
    x : float
        Value to format
    _ : unused
        Matplotlib formatter parameter (not used)

    Returns
    -------
    str
        Formatted currency string with appropriate unit suffix
    """
    pass


def format_pct_axis(x, _):
    """
    Format percentage values for axis labels with appropriate units

    Parameters
    ----------
    x : float
        Value to format (as decimal, e.g., 0.01 for 1%)
    _ : unused
        Matplotlib formatter parameter (not used)

    Returns
    -------
    str
        Formatted percentage string with appropriate unit suffix
    """
    pass


# ======== MONTE CARLO PLOTS ========


def plot_montecarlo(
    mc_result,
    title="Monte Carlo Simulation",
    figsize=(10, 6),
    grayscale=False,
    fontname="Arial",
    ylabel=True,
    subtitle=True,
    savefig=None,
    show=True,
    confidence_level=0.95,
):
    """
    Plot Monte Carlo simulation results showing all paths with original highlighted.

    Parameters
    ----------
    mc_result : MonteCarloResult
        Monte Carlo simulation result object
    title : str, default "Monte Carlo Simulation"
        Chart title
    figsize : tuple, default (10, 6)
        Figure size
    grayscale : bool, default False
        Whether to use grayscale colors
    fontname : str, default "Arial"
        Font name for labels
    ylabel : bool, default True
        Whether to show y-axis label
    subtitle : bool, default True
        Whether to show subtitle with statistics
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default True
        Whether to display the plot
    confidence_level : float, default 0.95
        Confidence level for shaded band (e.g., 0.95 for 95%)

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass


def plot_montecarlo_distribution(
    mc_result,
    title="Terminal Value Distribution",
    figsize=(10, 6),
    grayscale=False,
    fontname="Arial",
    ylabel=True,
    subtitle=True,
    savefig=None,
    show=True,
    bins=50,
):
    """
    Plot histogram of terminal values from Monte Carlo simulation.

    Parameters
    ----------
    mc_result : MonteCarloResult
        Monte Carlo simulation result object
    title : str, default "Terminal Value Distribution"
        Chart title
    figsize : tuple, default (10, 6)
        Figure size
    grayscale : bool, default False
        Whether to use grayscale colors
    fontname : str, default "Arial"
        Font name for labels
    ylabel : bool, default True
        Whether to show y-axis label
    subtitle : bool, default True
        Whether to show subtitle with statistics
    savefig : str or dict, optional
        Save figure parameters
    show : bool, default True
        Whether to display the plot
    bins : int, default 50
        Number of histogram bins

    Returns
    -------
    matplotlib.figure.Figure or None
        Figure object if show=False, otherwise None
    """
    pass
