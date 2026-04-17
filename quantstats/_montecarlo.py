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
Monte Carlo Simulation Module

This module provides Monte Carlo simulation functionality for portfolio
analysis. It allows users to generate multiple simulated return paths
by shuffling historical returns, enabling probability-based risk assessment.
"""

from dataclasses import dataclass, field
from typing import Optional, Tuple, Dict, Any

import numpy as np
import pandas as pd


@dataclass
class MonteCarloResult:
    """
    Container for Monte Carlo simulation results.

    This class holds the results of a Monte Carlo simulation and provides
    convenient methods for analyzing and visualizing the simulated paths.

    Attributes
    ----------
    data : pd.DataFrame
        Raw simulation paths (sims x periods) as cumulative returns
    original : pd.Series
        Original cumulative returns path
    bust_threshold : float, optional
        Drawdown threshold used for bust probability calculation
    goal_threshold : float, optional
        Return threshold used for goal probability calculation

    Examples
    --------
    >>> import quantstats as qs
    >>> returns = qs.utils.download_returns("SPY")
    >>> mc = qs.stats.montecarlo(returns, sims=1000)
    >>> print(mc.stats)
    >>> mc.plot()
    """

    data: pd.DataFrame
    original: pd.Series
    bust_threshold: Optional[float] = None
    goal_threshold: Optional[float] = None
    _maxdd_cache: Optional[pd.Series] = field(default=None, repr=False)

    @property
    def stats(self) -> Dict[str, float]:
        """
        Terminal value statistics across all simulations.

        Returns
        -------
        dict
            Dictionary containing min, max, mean, median, std of terminal values
        """
        pass

    @property
    def maxdd(self) -> Dict[str, float]:
        """
        Maximum drawdown statistics across all simulations.

        Returns
        -------
        dict
            Dictionary containing min, max, mean, median of max drawdowns
        """
        pass

    @property
    def bust_probability(self) -> Optional[float]:
        """
        Probability of exceeding the bust (drawdown) threshold.

        Returns
        -------
        float or None
            Probability of bust if threshold was set, None otherwise
        """
        pass

    @property
    def goal_probability(self) -> Optional[float]:
        """
        Probability of reaching the goal (return) threshold.

        Returns
        -------
        float or None
            Probability of reaching goal if threshold was set, None otherwise
        """
        pass

    def percentile(self, p: float) -> pd.Series:
        """
        Get the p-th percentile path across all simulations.

        Parameters
        ----------
        p : float
            Percentile value between 0 and 100

        Returns
        -------
        pd.Series
            The p-th percentile path
        """
        pass

    def confidence_band(
        self, level: float = 0.95
    ) -> Tuple[pd.Series, pd.Series]:
        """
        Get lower and upper bounds for a confidence interval.

        Parameters
        ----------
        level : float, default 0.95
            Confidence level (e.g., 0.95 for 95% confidence interval)

        Returns
        -------
        tuple
            (lower_bound, upper_bound) as pd.Series
        """
        pass

    def plot(self, **kwargs) -> Any:
        """
        Plot all simulation paths with the original path highlighted.

        Parameters
        ----------
        **kwargs
            Additional arguments passed to the plotting function

        Returns
        -------
        matplotlib.figure.Figure
            The generated figure
        """
        pass


def run_montecarlo(
    returns: pd.Series,
    sims: int = 1000,
    bust: Optional[float] = None,
    goal: Optional[float] = None,
    seed: Optional[int] = None,
) -> MonteCarloResult:
    """
    Run Monte Carlo simulation by shuffling returns.

    This function creates multiple simulated return paths by randomly
    shuffling the historical returns. This preserves the return distribution
    while breaking any time-series dependencies.

    Parameters
    ----------
    returns : pd.Series
        Daily returns (not prices)
    sims : int, default 1000
        Number of simulations to run
    bust : float, optional
        Drawdown threshold for "bust" probability (e.g., -0.1 for -10%)
    goal : float, optional
        Return threshold for "goal" probability (e.g., 1.0 for +100%)
    seed : int, optional
        Random seed for reproducibility

    Returns
    -------
    MonteCarloResult
        Object containing simulation results with stats, maxdd, and plot methods

    Examples
    --------
    >>> import quantstats as qs
    >>> returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
    >>> mc = run_montecarlo(returns, sims=100, bust=-0.1, goal=0.5)
    >>> print(mc.stats)
    >>> print(f"Bust probability: {mc.bust_probability:.1%}")
    """
    pass
