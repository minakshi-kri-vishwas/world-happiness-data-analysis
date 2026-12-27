"""Build the clean dataset from the official World Happiness Report 2026 file."""
import pandas as pd

COLUMNS = {
    "Rank": "rank",
    "Country name": "country",
    "Life evaluation (3-year average)": "score",
    "Lower whisker": "score_lower",
    "Upper whisker": "score_upper",
    "Explained by: Log GDP per capita": "gdp_contribution",
    "Explained by: Social support": "social_support_contribution",
    "Explained by: Healthy life expectancy": "life_expectancy_contribution",
    "Explained by: Freedom to make life choices": "freedom_contribution",
    "Explained by: Generosity": "generosity_contribution",
    "Explained by: Perceptions of corruption": "corruption_contribution",
    "Dystopia + residual": "dystopia_residual",
}

raw = pd.read_excel("WHR26_Data_Figure_2.1.xlsx")
clean = raw[raw["Year"] == 2025].rename(columns=COLUMNS)[list(COLUMNS.values())]
regions = pd.read_csv("regions.csv")[["country", "region"]]
clean = clean.merge(regions, on="country", how="left", validate="one_to_one")
clean.insert(2, "region", clean.pop("region"))

# Validation: stop if anything is wrong
assert len(clean) == 147, "Expected 147 countries"
assert clean["country"].is_unique, "Repeated country"
assert clean["region"].notna().all(), "Country without a region"
assert clean["score"].between(0, 10).all(), "Score outside 0 to 10"
assert clean["rank"].tolist() == list(range(1, 148)), "Ranks not consecutive"
assert clean["score"].is_monotonic_decreasing, "Rank and score disagree"

clean.to_csv("world_happiness_2026_clean.csv", index=False)
print("Saved", len(clean), "countries. Missing values:", int(clean.isna().sum().sum()))
