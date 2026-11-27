# OpenGeoAI
**An Open-Source AI and Remote Sensing Toolkit for Democratizing Geoscience and Mineral Exploration**

OpenGeoAI is an open, reproducible Python and QGIS workflow designed to make satellite-based geological mapping and mineral prospectivity analysis accessible without expensive commercial software.

## Validation Benchmark: Mes Aynak Copper Deposit (Afghanistan)
To test the workflow under realistic geological conditions, OpenGeoAI is being developed and validated on the Neoproterozoic sediment-hosted **Mes Aynak copper deposit** in Logar Province, Afghanistan:
- **Host Stratigraphy:** Dolomitic marble, carbonaceous quartz schist, and quartz-biotite-dolomite schist of the Loy Khwar Formation, flanked by the Welayati and Gulkhamid formations (Waizy et al., 2021; AGS & BGS, 2005).
- **Surface & Structural Targets:** Mapping supergene iron-oxide and malachite alteration zones, masking thick Quaternary alluvial cover (Lataband Formation), and extracting NNE–SSW anticlinal and fault lineaments from SRTM DEM data.

## Core Pipeline
1. **Data Ingestion & Preprocessing:** Automated normalization and masking of free **Sentinel-2 (L2A)**, **ASTER**, and **SRTM 30m DEM** datasets using `GDAL` and `Rasterio`.
2. **Spectral & Morphometric Feature Engineering:** Iron oxide (`B4/B2`), clay/hydroxyl (`B11/B12`), and carbonate band ratios, Principal Component Analysis (PCA), and multi-directional DEM lineament extraction.
3. **Interpretable Machine Learning:** Random Forest and Gradient Boosted models (`Scikit-learn`) calibrated against published USGS/BGS geological maps and drillhole records, generating prospectivity and spatial uncertainty rasters.
4. **QGIS Integration:** Ready-to-open GeoTIFF, GeoPackage, and styled `.qgz` project templates accompanied by **English and Persian/Dari** documentation.

## Repository Structure
- `iron_oxide_index.py`: Sample script for computing the Sentinel-2 Iron Oxide Ratio (`B4/B2`) over the Mes Aynak prospect.

## License
- **Code & Workflows:** MIT License
- **Datasets & Tutorials:** CC-BY 4.0
