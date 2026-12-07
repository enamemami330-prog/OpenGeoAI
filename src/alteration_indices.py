import rasterio
import numpy as np


def compute_alteration_indices(
    swir1_band_path: str,
    swir2_band_path: str,
    red_band_path: str,
    output_clay_tif: str,
    output_ferrous_tif: str | None = None,
) -> None:
    """
    Compute Sentinel-2 hydrothermal alteration band ratios and save as GeoTIFFs.

    1. Clay / Hydroxyl Alteration Index (SWIR1 / SWIR2 -> Sentinel-2 B11 / B12)
    2. Optional Ferrous / Host-Rock Ratio (SWIR1 / Red -> Sentinel-2 B11 / B4)
    """
    with rasterio.open(swir1_band_path) as b11_src:
        swir1 = b11_src.read(1).astype("float32")
        profile = b11_src.profile.copy()

    with rasterio.open(swir2_band_path) as b12_src:
        swir2 = b12_src.read(1).astype("float32")

    clay_index = np.where(swir2 > 0, swir1 / swir2, np.nan).astype("float32")

    profile.update(dtype="float32", count=1, nodata=np.nan, compress="lzw")
    with rasterio.open(output_clay_tif, "w", **profile) as dst:
        dst.write(clay_index, 1)

    if output_ferrous_tif is not None:
        with rasterio.open(red_band_path) as b4_src:
            red = b4_src.read(1).astype("float32")

        ferrous_index = np.where(red > 0, swir1 / red, np.nan).astype("float32")
        with rasterio.open(output_ferrous_tif, "w", **profile) as dst:
            dst.write(ferrous_index, 1)


if __name__ == "__main__":
    print("OpenGeoAI Alteration Indices Module Ready (Sentinel-2 B11/B12).")
