"""PCA, IEW, and gradual coverage MCLP from the Seoul Runner Station study.

This English adaptation uses prepared inputs. The original workflow assigned
districts with a spatial join and marked the six existing Runner Stations
before optimization. The portfolio does not ship the source datasets.
"""

import numpy as np
import pandas as pd
from pulp import LpMaximize, LpProblem, LpStatus, LpStatusOptimal, LpVariable
from pulp import PULP_CBC_CMD, lpSum
from scipy.stats import zscore
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


COVERAGE_RADIUS_M = 800
TOTAL_STATIONS = 25
DISTRICT_LIMIT = 2


def minmax(values):
    return (values - values.min()) / (values.max() - values.min())


def score_grid(grid):
    """Return grid demand scores and IEW weights for the four indicators.

    The prepared grid has movement restricted to running-route cells, Strava
    user counts, resident population, and two environmental scores on [0, 1].
    """
    movement = minmax(np.log1p(grid["movement"])).to_numpy()
    strava = minmax(np.log1p(grid["strava_users"])).to_numpy()
    standardized = StandardScaler().fit_transform(np.column_stack([movement, strava]))

    pca = PCA(n_components=1)
    running_demand = pca.fit_transform(standardized)[:, 0]
    if pca.components_[0].mean() < 0:
        running_demand *= -1

    features = pd.DataFrame(
        {
            "running_demand": minmax(running_demand),
            "resident_population": minmax(grid["resident_population"]),
            "green_walk_score": grid["green_walk_score"],
            "park_overlap": grid["park_overlap"],
        },
        index=grid.index,
    )

    # Shift standardized values above zero before taking entropy.
    standardized = zscore(features.to_numpy(), axis=0)
    shifted = standardized + np.abs(standardized.min(axis=0)) + 1e-6
    shares = shifted / shifted.sum(axis=0)
    entropy = -(shares * np.log(shares)).sum(axis=0) / np.log(len(features))
    information = 1 - entropy
    weights = pd.Series(information / information.sum(), index=features.columns)
    return features @ weights, weights


def select_stations(grid, stations, demand_scores):
    """Return selected rows from the prepared candidate-station table.

    Both inputs use latitude and longitude in decimal degrees. The station
    table has a district column and a Boolean is_existing column. Demand
    scores follow the row order of the grid.
    """
    grid_lat = np.radians(grid["latitude"].to_numpy())[:, None]
    grid_lon = np.radians(grid["longitude"].to_numpy())[:, None]
    station_lat = np.radians(stations["latitude"].to_numpy())[None, :]
    station_lon = np.radians(stations["longitude"].to_numpy())[None, :]
    haversine = (
        np.sin((station_lat - grid_lat) / 2) ** 2
        + np.cos(grid_lat) * np.cos(station_lat)
        * np.sin((station_lon - grid_lon) / 2) ** 2
    )
    distances = 2 * 6_371_000 * np.arcsin(np.sqrt(haversine))
    coverage_weights = np.maximum(1 - distances / COVERAGE_RADIUS_M, 0) ** 2

    model = LpProblem("Runner_Station_Gradual_Coverage", LpMaximize)
    selected = [LpVariable(f"station_{j}", cat="Binary") for j in range(len(stations))]
    coverage = [LpVariable(f"coverage_{i}", 0, 1) for i in range(len(grid))]
    demand = np.asarray(demand_scores)

    model += lpSum(demand[i] * coverage[i] for i in range(len(grid)))
    for i, weights in enumerate(coverage_weights):
        reachable = np.flatnonzero(weights)
        model += coverage[i] <= lpSum(weights[j] * selected[j] for j in reachable)

    model += lpSum(selected) == TOTAL_STATIONS
    existing = stations["is_existing"].to_numpy(dtype=bool)
    for j in np.flatnonzero(existing):
        model += selected[j] == 1

    # Preserve existing sites if a district already exceeds the normal limit.
    for positions in stations.groupby("district").indices.values():
        limit = max(DISTRICT_LIMIT, int(existing[positions].sum()))
        model += lpSum(selected[j] for j in positions) <= limit

    status = model.solve(PULP_CBC_CMD(msg=False))
    if status != LpStatusOptimal:
        raise RuntimeError(f"Optimization finished with status {LpStatus[status]}.")

    return stations.iloc[[j for j, choice in enumerate(selected) if choice.value() == 1]].copy()
