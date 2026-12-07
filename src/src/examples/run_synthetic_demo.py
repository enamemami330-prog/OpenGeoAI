import os
import sys
import numpy as np
import rasterio
from rasterio.transform import from_origin

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.alteration_indices import compute_alteration_indices
from src.pca_mineral_mapping import compute_band_pca


def run_demo(output_dir: str = "demo_outputs") -> None:
    os.makedirs(output_dir, exist_ok=True)
    rng = np.random.default_rng(42)

    rows, cols = 120, 120
    transform = from_origin(68.60, 34.05, 0.0002, 0.0002)  # Benchmark area near Mes Aynak
    profile = {
        "driver": "GTiff",
        "height": rows,
        "width": cols,
        "count": 1,
        "dtype": "float32",
        "crs": "EPSG:4326",
        "transform": transform,
        "compress": "lzw",
    }

    # Generate synthetic Sentinel-2-like reflectance bands (B2, B4, B11, B12)
    b2_red_edge_or_blue = rng.normal(0.08, 0.015, (rows, cols)).astype("float32")
    b4_red = rng.normal(0.18, 0.03, (rows, cols)).astype("float32")
    b11_swir1 = rng.normal(0.26, 0.04, (rows, cols)).astype("float32")
    b12_swir2 = rng.normal(0.20, 0.035, (rows, cols)).astype("float32")

    # Inject a localized alteration anomaly patch
    b4_red[45:75, 50:80] += 0.08
    b11_swir1[45:75, 50:80] += 0.09
    b12_swir2[45:75, 50:80] -= 0.03

    band_files = {}
    for name, arr in [("b2", b2_red_edge_or_blue), ("b4", b4_red), ("b11", b11_swir1), ("b12", b12_swir2)]:
        path = os.path.join(output_dir, f"synthetic_{name}.tif")
        with rasterio.open(path, "w", **profile) as dst:
            dst.write(np.clip(arr, 0.001, 1.0), 1)
        band_files[name] = path

    clay_out = os.path.join(output_dir, "clay_index_b11_b12.tif")
    ferrous_out = os.path.join(output_dir, "ferrous_ratio_b11_b4.tif")
    compute_alteration_indices(
        swir1_band_path=band_files["b11"],
        swir2_band_path=band_files["b12"],
        red_band_path=band_files["b4"],
        output_clay_tif=clay_out,
        output_ferrous_tif=ferrous_out,
    )

    pca_out = os.path.join(output_dir, "sentinel2_pca_3bands.tif")
    explained = compute_band_pca(
        band_paths=[band_files["b2"], band_files["b4"], band_files["b11"], band_files["b12"]],
        output_pca_tif=pca_out,
        n_components=3,
    )

    print("Demo completed successfully.")
    print("Explained variance ratio (PC1, PC2, PC3):", np.round(explained, 4))
    print("Outputs saved in:", os.path.abspath(output_dir))


if __name__ == "__main__":
    run_demo()
