# RF Geolocation Error Correction Using GIS and Environmental Data

## 1. Project Objective

The objective of this project is to develop a machine learning model that predicts and corrects RF device localisation errors using RF measurement data and geographical and environmental information.

The model will estimate the displacement between the device-reported emitter location and its independently verified ground-truth location. The predicted displacement will then be used to obtain a corrected emitter location.

## 2. Study Area

The selected study area is in Jammu and Kashmir, India.

- Latitude: 33°N–34°N
- Longitude: 74°E–75°E
- Elevation reference dataset: NASADEM tile `n33e074`

All supporting geographical datasets are being prepared to cover this study area.

## 3. Project Tasks

1. Acquire and inspect geographical and environmental datasets.
2. Prepare elevation, land-cover, vegetation, built-up and weather information.
3. Process and align datasets to a common geographical reference.
4. Extract relevant environmental features for RF localisation records.
5. Collect RF measurement records and independently verified ground-truth coordinates.
6. Develop and evaluate machine learning models for localisation error prediction.
7. Apply predicted corrections and compare localisation accuracy before and after correction.

## 4. Tools and Technologies

- Python
- Visual Studio Code
- QGIS
- LibreOffice Calc
- Git and GitHub
- Rasterio and NumPy
- Machine learning libraries (to be incorporated during modelling)

## 5. Repository Structure

```text
RF-geolocation-Project/
├── README.md
├── .gitignore
├── docs/
├── data/
│   ├── raw/
│   │   ├── elevation/
│   │   ├── land_cover/
│   │   ├── vegetation/
│   │   ├── built_up/
│   │   └── weather/
│   ├── processed/
│   │   └── vegetation/
│   └── final/
├── inventory/
│   └── RF Geolocation Data Inventory.ods
├── notebooks/
├── src/
├── models/
├── outputs/
└── requirements.txt
```

## 6. Dataset Acquisition and Preparation Status

| Dataset | Source / Product | Current Status |
|---|---|---|
| Elevation | NASADEM | Downloaded and inspected |
| Land Cover | ESA WorldCover | Downloaded and inspected |
| Built-up | GHSL | Downloaded and inspected |
| Weather | ERA5-Land | Downloaded and inspected |
| Vegetation | NASA HLS Sentinel-2 | Downloaded, quality-checked and processed |

Detailed dataset information, acquisition status, file locations and inspection notes are maintained in:

`inventory/RF Geolocation Data Inventory.ods`

## 7. Vegetation Processing

HLS Sentinel-2 MSI Surface Reflectance data was acquired for 7 February 2020.

Two adjoining tiles were used:

- T43SDS
- T43SDT

The following bands were downloaded:

- B04 – Red reflectance
- B08 – Near Infrared reflectance
- Fmask – Cloud and quality information

Cloud, adjacent cloud, cloud shadow, snow/ice and water pixels were excluded during NDVI calculation.

The NDVI was calculated using:

**NDVI = (NIR − Red) / (NIR + Red)**

The resulting mosaic has the following characteristics:

- Spatial resolution: 30 m
- CRS: EPSG:32643
- Dimensions: 3115 × 3712 pixels
- Valid NDVI pixels: 4,937,998
- Valid coverage: 43.15% of the study area

Files produced:

- `data/processed/vegetation/NDVI_HLS_20200207_30m.tif`
- `data/processed/vegetation/NDVI_HLS_20200207_source.tif`

The companion source raster identifies the HLS scene contributing each valid NDVI pixel. Areas without usable observations remain NoData and have not been replaced with zero.

## 8. Machine Learning Requirements

The intended model will use RF measurement information and environmental features to predict localisation displacement.

Potential environmental predictors include:

- Elevation and terrain characteristics
- Land-cover classes
- Vegetation indices
- Built-up characteristics
- Weather conditions

Actual RF records and independently verified emitter coordinates are essential for supervised model training and evaluation. These records have not yet been incorporated into the modelling dataset.

Model evaluation will compare the original localisation errors against the corrected errors using appropriate error metrics and spatially independent validation.

## 9. Data Management

- Raw downloaded datasets are maintained under `data/raw/`.
- Processed datasets are maintained under `data/processed/`.
- Final modelling datasets and outputs will be maintained in their respective directories.
- Large raster datasets are not intended to be committed to GitHub.
- Dataset metadata, provenance, processing status and file locations are documented in the inventory.
