import rasterio
import numpy as np


def compute_iron_oxide_index(red_band_path: str, blue_band_path: str, output_tif_path: str) -> None:
    """
    Compute Sentinel-2 Iron Oxide Index (B4 / B2) and save as a georeferenced GeoTIFF.
    Useful for highlighting ferric iron / supergene alteration zones.
    """
    with rasterio.open(red_band_path) as red_src:
        red = red_src.read(1).astype("float32")
        profile = red_src.profile.copy()

    with rasterio.open(blue_band_path) as blue_src:
        blue = blue_src.read(1).astype("float32")

    # Avoid division by zero
    io_index = np.where(blue > 0, red / blue, np.nan).astype("float32")

    profile.update(
        dtype="float32",
        count=1,
        compress="lzw",
        nodata=np.nan,
    )

    with rasterio.open(output_tif_path, "w", **profile) as dst:
        dst.write(io_index, 1)

    print(f"Saved Iron Oxide Index raster to: {output_tif_path}")


if __name__ == "__main__":
    # Example usage with Sentinel-2 B04 (Red, 10m) and B02 (Blue, 10m) bands
    compute_iron_oxide_index(
        red_band_path="data/S2_Aynak_B04.tif",
        blue_band_path="data/S2_Aynak_B02.tif",
        output_tif_path="outputs/Aynak_Iron_Oxide_B4_B2.tif",
    )
