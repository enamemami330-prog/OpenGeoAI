import numpy as np
import rasterio


def compute_iron_oxide_index(
    red_band_path: str,
    blue_band_path: str,
    output_tif_path: str,
) -> None:
    """
    Compute the Iron Oxide spectral ratio (Red / Blue, e.g., Sentinel-2 B4 / B2)
    and save the output as a compressed GeoTIFF.
    """
    with rasterio.open(red_band_path) as red_src, rasterio.open(blue_band_path) as blue_src:
        red = red_src.read(1).astype("float32")
        blue = blue_src.read(1).astype("float32")
        profile = red_src.profile.copy()

    iron_oxide = np.where(blue > 0, red / blue, np.nan).astype("float32")

    profile.update(
        driver="GTiff",
        dtype="float32",
        count=1,
        nodata=np.nan,
        compress="lzw",
    )
    with rasterio.open(output_tif_path, "w", **profile) as dst:
        dst.write(iron_oxide, 1)


if __name__ == "__main__":
    print("OpenGeoAI Iron Oxide Index Module Ready.")
