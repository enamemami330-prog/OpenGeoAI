import os
import sys
import numpy as np

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.iron_oxide_index import compute_iron_oxide_index
from src.alteration_indices import compute_alteration_indices
from src.pca_mineral_mapping import compute_band_pca
from src.lineament_extraction import compute_slope_degrees


def run_sentinel2_pipeline(
    b2_path: str,
    b4_path: str,
    b11_path: str,
    b12_path: str,
    dem_path: str | None = None,
    output_dir: str = "sentinel2_outputs",
    pixel_size_meters: float = 30.0,
) -> None:
    """
    Run OpenGeoAI processing steps on real aligned GeoTIFF bands (and optional DEM).
    """
    for label, path in [("B2", b2_path), ("B4", b4_path), ("B11", b11_path), ("B12", b12_path)]:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Missing required band {label} at: {path}")

    os.makedirs(output_dir, exist_ok=True)

    iron_oxide_path = os.path.join(output_dir, "iron_oxide_b4_b2.tif")
    compute_iron_oxide_index(
        red_band_path=b4_path,
        blue_band_path=b2_path,
        output_tif_path=iron_oxide_path,
    )

    clay_path = os.path.join(output_dir, "clay_index_b11_b12.tif")
    ferrous_path = os.path.join(output_dir, "ferrous_ratio_b11_b4.tif")
    compute_alteration_indices(
        swir1_band_path=b11_path,
        swir2_band_path=b12_path,
        red_band_path=b4_path,
        output_clay_tif=clay_path,
        output_ferrous_tif=ferrous_path,
    )

    pca_path = os.path.join(output_dir, "sentinel2_pca_3bands.tif")
    explained_ratio = compute_band_pca(
        band_paths=[b2_path, b4_path, b11_path, b12_path],
        output_pca_tif=pca_path,
        n_components=3,
    )

    if dem_path is not None:
        if not os.path.exists(dem_path):
            raise FileNotFoundError(f"DEM file not found at: {dem_path}")
        slope_path = os.path.join(output_dir, "slope_degrees.tif")
        compute_slope_degrees(
            dem_path=dem_path,
            output_slope_tif=slope_path,
            pixel_size_meters=pixel_size_meters,
        )

    print("OpenGeoAI real-data pipeline completed successfully.")
    print("PCA explained variance ratio (PC1, PC2, PC3):", np.round(explained_ratio, 4))
    print("Outputs written to:", os.path.abspath(output_dir))


if __name__ == "__main__":
    print("Ready: pass real GeoTIFF band paths to run_sentinel2_pipeline().")
