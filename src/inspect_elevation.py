from pathlib import Path
import numpy as np
import rasterio

# Locate the NASADEM file
project_root = Path(__file__).resolve().parents[1]

file_path = (
    project_root
    / "data"
    / "raw"
    / "elevation"
    / "n33e074.hgt"
)

# Open the elevation raster
with rasterio.open(file_path) as ds:

    print("===== RASTER INFORMATION =====")

    print("File:", file_path.name)
    print("Width:", ds.width)
    print("Height:", ds.height)
    print("Number of bands:", ds.count)
    print("Data type:", ds.dtypes[0])
    print("CRS:", ds.crs)
    print("Resolution:", ds.res)
    print("Geographic bounds:", ds.bounds)
    print("NoData value:", ds.nodata)

    # Read elevation values
    elevation = ds.read(1, masked=True)

    valid_pixels = elevation.compressed()

    print("\n===== ELEVATION STATISTICS =====")

    print("Valid pixels:", valid_pixels.size)
    print("Minimum elevation:", valid_pixels.min(), "m")
    print("Maximum elevation:", valid_pixels.max(), "m")
    print("Mean elevation:", valid_pixels.mean(), "m")
    print("Median elevation:", np.median(valid_pixels), "m")

    print("\n===== FIRST 5 x 5 PIXELS =====")

    print(elevation[:5, :5])