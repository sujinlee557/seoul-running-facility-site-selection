# Data-Driven Site Selection & Service Strategy for Urban Running Facilities in Seoul

## Project Overview

Developed a data-driven approach to identifying suitable locations for public running facilities in Seoul, combining actual running activity with urban mobility and environmental data. The project aimed to support facility planning while considering geographic equity and practical implementation constraints.

**Project:** 2026 Seoul Big Data Analytics Competition

**Project Type:** Team Data Analytics Project

## Dataset

- 14 datasets covering running activity, population, transportation, parks, and pedestrian infrastructure
- 757 running segments collected through the Strava API
- 308 subway stations analyzed across Seoul

## Methodology

1. **Data Preprocessing:** Removed outliers and duplicate routes, performed spatial mapping, and integrated multiple datasets.
2. **Spatial Statistics:** Applied Moran's I and LISA to identify spatial patterns in running demand.
3. **Clustering:** Used K-means to classify 308 subway stations into four location types.
4. **Accessibility Analysis:** Screened 186 candidate stations using pedestrian network accessibility.
5. **Demand Scoring:** Combined spatial indicators using PCA and Information Entropy Weighting (IEW).
6. **Location Optimization:** Applied Gradual Coverage MCLP with district-level equity constraints.
7. **Field Validation:** Assessed candidate stations on-site and proposed location-specific service strategies.

## Key Results

- Identified **21 running-demand hotspots**
- Shortlisted **186 candidate subway stations**
- Identified **19 new candidate sites across 15 districts**, alongside six existing facilities
- Conducted on-site assessments at five stations, identifying space constraints at two locations

## Tools & Technologies

Python, GeoPandas, OSMnx, QGIS, scikit-learn, SciPy, Strava API, Moran's I, LISA, K-means, PCA, IEW, MCLP

## My Contributions

Participated throughout the analytical workflow, including problem definition, data collection and preprocessing, spatial analysis, clustering, demand scoring, optimization, interpretation, field validation, and service strategy development.

## Repository Status

This repository currently provides an overview of the project. Analysis code and supporting results will be added after review of the materials available for public release.
