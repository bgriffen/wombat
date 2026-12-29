from setuptools import setup

setup(
    name="wombat",
    version="0.1",
    description="A Python toolkit designed help answer geospatial related questions about Australian cities and regions.",
    author="Brendan Griffen",
    author_email="@brendangriffen",
    packages=["wombat"],
    python_requires=">=3.10",
    # GDAL is also needed, with its system library: see README.md
    install_requires=[
        "bresenham",
        "fiona",
        "folium",
        "geopandas",
        "leafmap",
        "matplotlib",
        "mercantile",
        "networkx",
        "numpy",
        "openpyxl",
        "pandas",
        "plotly",
        "pyproj",
        "pyrosm",
        "pyvis",
        "rasterio",
        "shapely",
        "tqdm",
        "wget",
    ],
)
