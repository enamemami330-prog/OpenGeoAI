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
4. **QGIS Integration:** Ready-to-open GeoTIFF, GeoPackage, and styled `.qgz` project templates accompanied by **English and Persian/Dari** documentation.# OpenGeoAI

An open-source Python and QGIS remote sensing and geospatial AI toolkit designed to make geological mapping, hydrothermal alteration indexing, and mineral prospectivity workflows transparent, reproducible, and accessible—initially benchmarked around the **Mes Aynak** copper deposit context.

## Repository Structure

- `iron_oxide_index.py`: Standalone Sentinel-2 iron-oxide band ratio script.
- `src/alteration_indices.py`: Hydrothermal alteration indices (`B11/B12` clay/hydroxyl ratio and optional `B11/B4` ratio) exported as compressed GeoTIFFs.
- `src/pca_mineral_mapping.py`: Standardized Principal Component Analysis (PCA) across multi-band rasters exported as a multi-band GeoTIFF.
- `examples/run_synthetic_demo.py`: Self-contained synthetic test script generating sample Sentinel-2-like GeoTIFFs and running alteration + PCA pipelines into `demo_outputs/`.
- `docs/QGIS_Workflow_Guide.md`: Step-by-step instructions for loading and styling output GeoTIFF layers in QGIS.
- `requirements.txt`: Python dependencies.

## Quick Start

```bash
pip install -r requirements.txt
python examples/run_synthetic_demo.py
```
## QGIS Validation & Output Maps

The remote sensing processing pipeline was tested and validated in **QGIS** using synthetic multispectral and elevation test datasets . The workflow automated the generation of spectral alteration indices and topographic derivatives as georeferenced GeoTIFF layers:

* **Hydrothermal Alteration Indices:** Iron oxide (`v2_iron_oxide.tif`), clay/hydroxyl index (`v2_clay_index.tif`), and ferrous mineral ratio (`v2_ferrous_ratio.tif`) highlighting simulated alteration anomalies.
* **Topographic & Structural Derivatives:** Slope raster (`v2_slope_deg.tif`) and aligned hillshade layers (`v2_hillshade_aligned1.tif`) for structural and lineament interpretation.
* **Cartographic Visualization:** Styled in QGIS using singleband pseudocolor ramps to distinguish hydrothermal alteration zones and terrain features.

## License
- **Code & Workflows:** MIT License
- **Datasets & Tutorials:** CC-BY 4.0
