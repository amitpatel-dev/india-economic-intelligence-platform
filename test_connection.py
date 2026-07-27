import esankhyiki
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Step 1: Indicators
print("=== Indicators ===")
print(esankhyiki.get_indicators("CPI"))

# Step 2: Metadata
print("\n=== Metadata ===")

metadata = esankhyiki.get_metadata(
    "CPI",
    base_year=2024,
    series="Current",
    format="dict"
)

for key, value in metadata.items():
    print(f"\n{key}")
    print(value)

# Step 3: Data (try minimal filters)
print("\n=== Data ===")

filters = {
    "base_year": 2024,
    "series": "Current"
}

df = esankhyiki.get_data(
    "CPI",
    filters=filters,
    format="dataframe"
)

print(df.head())
print(df.columns)
print(esankhyiki.get_required_metadata_params("CPI"))