# College Basketball Statistical Model

# Import libraries
import pandas as pd
import zipfile
import os

# Identify our dataset
zip_file = "archive.zip"

# Extract the dataset
with zipfile.ZipFile(zip_file, "r") as zip_ref:
    zip_ref.extractall("basketball_data")

# Display the files
print(os.listdir("basketball_data"))
