import numpy as np
import rasterio
from rasterio.warp import Resampling, reproject


def align_raster_to_reference(
    source_raster_path: str,
    reference_raster_path: str,
    output_aligned_path: str,
    resampling_method: Resampling = Resampling.bilinear,
) -> None:
    """
    Resample and reproject a source raster onto the exact grid (CRS, transform,
    width, height) of a reference raster and save as a compressed GeoTIFF.
    """
    with rasterio.open(reference_raster_path) as ref_src:
        ref_crs = ref_src.crs
        ref_transform = ref_src.transform
        ref_width = ref_src.width
        ref_height = ref_src.height
        ref_profile = ref_src.profile.copy()

    with rasterio.open(source_raster_path) as src:
        src_data = src.read(1).astype("float32")
        src_crs = src.crs
        src_transform = src.transform
        src_nodata = src.nodata

    if src_nodata is not None:
        src_data = np.where(src_data == src_nodata, np.nan, src_data)

    aligned_data = np.full((ref_height, ref_width), np.nan, dtype="float32")

    reproject(
        source=src_data,
        destination=aligned_data,
        src_transform=src_transform,
        src_crs=src_crs,
        src_nodata=np.nan,
        dst_transform=ref_transform,
        dst_crs=ref_crs,
        dst_nodata=np.nan,
        resampling=resampling_method,
    )

    ref_profile.update(
        driver="GTiff",
        dtype="float32",
        count=1,
        nodata=np.nan,
        compress="lzw",
    )
    with rasterio.open(output_aligned_path, "w", **ref_profile) as dst:
        dst.write(aligned_data, 1)


if __name__ == "__main__":
    print("OpenGeoAI Raster Alignment Module Ready.")
