import numpy as np
import rasterio


def compute_alteration_indices(
    swir1_band_path: str,
    swir2_band_path: str,
    red_band_path: str,
    output_clay_tif: str,
    output_ferrous_tif: str,
) -> None:
    """
    Compute clay/hydroxyl (SWIR1 / SWIR2) and ferrous iron (SWIR1 / Red)
    alteration ratio GeoTIFFs from aligned Sentinel-2 bands.
    """
    with rasterio.open(swir1_band_path) as b11_src, \
         rasterio.open(swir2_band_path) as b12_src, \
         rasterio.open(red_band_path) as b4_src:
        b11 = b11_src.read(1).astype("float32")
        b12 = b12_src.read(1).astype("float32")
        b4 = b4_src.read(1).astype("float32")
        profile = b11_src.profile.copy()

    clay_ratio = np.where(b12 > 0, b11 / b12, np.nan).astype("float32")
    ferrous_ratio = np.where(b4 > 0, b11 / b4, np.nan).astype("float32")

    profile.update(
        driver="GTiff",
        dtype="float32",
        count=1,
        nodata=np.nan,
        compress="lzw",
    )

    with rasterio.open(output_clay_tif, "w", **profile) as dst:
        dst.write(clay_ratio, 1)

    with rasterio.open(output_ferrous_tif, "w", **profile) as dst:
        dst.write(ferrous_ratio, 1)


if __name__ == "__main__":
    print("OpenGeoAI Alteration Indices Module Ready.")
