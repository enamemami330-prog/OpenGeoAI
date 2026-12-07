import rasterio
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


def compute_band_pca(
    band_paths: list[str],
    output_pca_tif: str,
    n_components: int = 3,
) -> np.ndarray:
    """
    Run standardized Principal Component Analysis (PCA) across multi-band rasters
    (e.g., Sentinel-2 visible, NIR, and SWIR bands) to highlight spectral anomalies
    and save principal components as a multi-band GeoTIFF.

    Returns:
        explained_variance_ratio: Array of variance explained by each component.
    """
    if len(band_paths) < n_components:
        raise ValueError("Number of input bands must be >= n_components.")

    bands = []
    profile = None
    for path in band_paths:
        with rasterio.open(path) as src:
            bands.append(src.read(1).astype("float32"))
            if profile is None:
                profile = src.profile.copy()

    stack = np.stack(bands, axis=0)  # shape: (C, H, W)
    c, h, w = stack.shape
    pixels = stack.reshape(c, -1).T  # shape: (H*W, C)

    valid_mask = np.all(np.isfinite(pixels), axis=1)
    pc_output = np.full((pixels.shape[0], n_components), np.nan, dtype="float32")

    explained = np.zeros(n_components, dtype="float32")
    if np.any(valid_mask):
        scaler = StandardScaler()
        x_scaled = scaler.fit_transform(pixels[valid_mask])

        pca = PCA(n_components=n_components)
        scores = pca.fit_transform(x_scaled)
        pc_output[valid_mask] = scores.astype("float32")
        explained = pca.explained_variance_ratio_.astype("float32")

    pc_cube = pc_output.T.reshape(n_components, h, w)

    profile.update(
        driver="GTiff",
        dtype="float32",
        count=n_components,
        nodata=np.nan,
        compress="lzw",
    )
    with rasterio.open(output_pca_tif, "w", **profile) as dst:
        for idx in range(n_components):
            dst.write(pc_cube[idx], idx + 1)

    return explained


if __name__ == "__main__":
    print("OpenGeoAI PCA Mineral Mapping Module Ready.")
