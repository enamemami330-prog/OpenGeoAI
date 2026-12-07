import numpy as np
import rasterio


def compute_slope_degrees(
    dem_path: str,
    output_slope_tif: str,
    pixel_size_meters: float = 30.0,
) -> None:
    """
    Compute terrain slope in degrees from a Digital Elevation Model (DEM)
    to assist structural fault and lineament interpretation.
    """
    with rasterio.open(dem_path) as src:
        dem = src.read(1).astype("float32")
        profile = src.profile.copy()

    dz_dy, dz_dx = np.gradient(dem, pixel_size_meters, pixel_size_meters)
    slope_rad = np.arctan(np.hypot(dz_dx, dz_dy))
    slope_deg = np.degrees(slope_rad).astype("float32")

    profile.update(driver="GTiff", dtype="float32", count=1, nodata=np.nan, compress="lzw")
    with rasterio.open(output_slope_tif, "w", **profile) as dst:
        dst.write(slope_deg, 1)
