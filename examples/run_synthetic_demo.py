import os
import sys
import numpy as np
import rasterio
from rasterio.transform import from_origin

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.iron_oxide_index import compute_iron_oxide_index
from src.alteration_indices import compute_alteration_indices
from src.pca_mineral_mapping import compute_band_pca
from src.lineament_extraction import compute_slope_degrees


def _write_synthetic_geotiff(path: str, array: np.ndarray, transform, crs: str = "EPSG:32642") -> None:
    profile = {
        "driver": "GTiff",
        "dtype": "float32",
        "width": array.shape[1],
        "height": array.shape[0],
        "count": 1,
        "crs": crs,
        "transform": transform,
        "nodata": np.nan,
        "compress": "lzw",
    }
    with rasterio.open(path, "w", **profile) as dst:
        dst.write(array.astype("float32"), 1)


def run_synthetic_demo(output_dir: str = "synthetic_demo_outputs") -> None:
    """
    Generate synthetic Sentinel-2-like bands and DEM, then run OpenGeoAI modules
    end-to-end so the workflow can be verified without external datasets.
    """
    os.makedirs(output_dir, exist_ok=True)
    rows, cols = 120, 120
    pixel_size = 30.0
    transform = from_origin(500000.0, 3800000.0, pixel_size, pixel_size)

    rng = np.random.default_rng(42)
    y, x = np.mgrid[0:rows, 0:cols]
    anomaly_zone = np.exp(-((x - 65) ** 2 + (y - 55) ** 2) / (2 * 14.0 ** 2))

    b2 = 0.08 + 0.01 * rng.standard_normal((rows, cols))
    b4 = 0.12 + 0.09 * anomaly_zone + 0.01 * rng.standard_normal((rows, cols))
    b11 = 0.22 + 0.11 * anomaly_zone + 0.015 * rng.standard_normal((rows, cols))
    b12 = 0.16 + 0.02 * rng.standard_normal((rows, cols))
    dem = 1850.0 + 3.2 * x - 1.8 * y + 45.0 * anomaly_zone + 4.0 * rng.standard_normal((rows, cols))

    b2_p = os.path.join(output_dir, "synth_B2.tif")
    b4_p = os.path.join(output_dir, "synth_B4.tif")
    b11_p = os.path.join(output_dir, "synth_B11.tif")
    b12_p = os.path.join(output_dir, "synth_B12.tif")
    dem_p = os.path.join(output_dir, "synth_DEM.tif")

    _write_synthetic_geotiff(b2_p, b2, transform)
    _write_synthetic_geotiff(b4_p, b4, transform)
    _write_synthetic_geotiff(b11_p, b11, transform)
    _write_synthetic_geotiff(b12_p, b12, transform)
    _write_synthetic_geotiff(dem_p, dem, transform)

    compute_iron_oxide_index(b4_p, b2_p, os.path.join(output_dir, "iron_oxide.tif"))
    compute_alteration_indices(
        b11_p,
        b12_p,
        b4_p,
        os.path.join(output_dir, "clay_index.tif"),
        os.path.join(output_dir, "ferrous_ratio.tif"),
    )
    explained = compute_band_pca(
        [b2_p, b4_p, b11_p, b12_p],
        os.path.join(output_dir, "pca_3bands.tif"),
        n_components=3,
    )
    compute_slope_degrees(dem_p, os.path.join(output_dir, "slope_deg.tif"), pixel_size_meters=pixel_size)

    print("Synthetic OpenGeoAI demo completed successfully.")
    print("PCA explained variance ratio:", np.round(explained, 4))
    print("Outputs saved to:", os.path.abspath(output_dir))


if __name__ == "__main__":
    run_synthetic_demo()
