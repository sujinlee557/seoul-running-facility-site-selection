# Data-Driven Site Selection & Service Strategy for Running Facilities in Seoul Subway Stations

**Team project · Team Blockbuster · 2026 Seoul Big Data Competition**

Runner Stations turn space in Seoul subway stations into facilities that support runners. Our team asked which stations could serve the most running demand while retaining existing facilities and distributing new sites across districts. We screened **186 candidate stations** and selected **25 sites**, including **19 additions across 15 districts**, for further planning.

## My Contributions

Contributed to problem definition, data selection and collection, Strava preprocessing, spatial data processing and integration, K-means clustering (including selection of the number of clusters and statistical validation), geospatial visualization, field assessments of site suitability, station-specific facility and service recommendations, and interpretation and communication of findings in the report and presentation.

![Final site-selection map of Seoul with existing stations in red and proposed additions in blue](selected-stations.png)

*Existing sites are shown in red and selected additions in blue. Map from the team’s final presentation, slide 18.*

## Data and analysis

- **Data preparation.** The team collected 757 running segments through the Strava API, screened them for outliers and overlapping routes, and linked activity to subway stations and 250-meter grid cells. The analysis also used Seoul mobility and resident population data, subway ridership, park boundaries, and pedestrian and street-tree data.
- **Spatial statistics and screening.** Global Moran’s I indicated positive spatial autocorrelation in Strava activity (I = 0.2716, permutation p = 0.001). Local Indicators of Spatial Association (LISA) identified 21 high-high stations. K-means grouped 308 stations into four types using six features covering parks, ridership, and running activity. After excluding the cluster with weaker running infrastructure and applying an 800-meter walking-access screen to park entrances, 186 candidates remained.
- **Demand scoring and optimization.** PCA combined Strava activity and mobility on running routes into one demand indicator. Information entropy weighting (IEW) assigned 37.57% to that indicator, 4.66% to resident population, 16.53% to tree-lined walking conditions, and 41.24% to park overlap. A gradual coverage Maximum Covering Location Problem (MCLP) maximized weighted demand using quadratic distance decay within 800 meters. The model retained six existing sites and limited selection to two per district under the study’s constraints.

## Policy implications and limits

The model selected Junggye and Sinmokdong, which were already on Seoul’s planning list at the time of the study. Field visits supported further consideration of Samseong Jungang and Hanseong Baekje. At Boramae Park and Gwanaksan, field visits found no usable station space despite high modeled demand. Strava activity represents platform users, and implementation depends on space availability and site assessment.

The Python file presents the team’s PCA, IEW, and MCLP implementation in English. The figures and selections above come from the submitted report and final presentation. The portfolio copy was reviewed without rerunning the model, and the original input datasets are omitted.

[PCA, IEW, and MCLP code](runner_station_model.py)
