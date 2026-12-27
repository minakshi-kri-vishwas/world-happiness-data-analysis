
# 🌍 World Happiness Data Analysis

## 📌 Project Overview

This project performs Exploratory Data Analysis (EDA) on the World Happiness Dataset using Python. It analyzes various factors affecting happiness scores across different countries and regions and presents insights through statistical analysis and visualizations.

## 📁 Data

* Source: [World Happiness Report 2026, Figure 2.1](https://worldhappiness.report/data-sharing/)
* Period: 2023-2025 average life evaluation (0 to 10), 147 countries
* Regions are not in the official file. Most were carried over from an earlier file, and 27 were assigned manually (see `regions.csv`).

## 🧹 Cleaning Method

The earlier data file had repeated countries and wrong values, so it was replaced with the official figures. It is kept unchanged as `world_happiness_2026.csv` for reference. Changes are listed in `data_changes.csv`, and checks are in `data_quality_report.md`. Blank values were not filled.

## 🚀 Features

* Data Cleaning and Preprocessing
* Checks for Missing Values
* Country-wise and Region-wise Analysis
* Happiness Level Classification
* Correlation Analysis
* Statistical Analysis using NumPy
* Data Visualization with Matplotlib

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Google Colab / Jupyter Notebook

## 📊 Analysis Performed

* Top 10 Happiest Countries
* Bottom 10 Least Happy Countries
* GDP vs Happiness Score Analysis
* Freedom vs Happiness Score Analysis
* Regional Happiness Comparison
* Distribution of Happiness Scores

## 📂 Project Structure

```text
world-happiness-data-analysis/
├── World_Happiness_Analysis.ipynb
├── prepare_data.py
├── world_happiness_2026_clean.csv
├── world_happiness_2026.csv        # old, unverified
├── regions.csv
├── data_changes.csv
├── data_quality_report.md
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## ▶️ Installation

1. Clone the repository:
   git clone https://github.com/minakshi-kri-vishwas/world-happiness-data-analysis.git

2. Move to the project directory:
   cd world-happiness-data-analysis

3. Install dependencies:
   pip install -r requirements.txt

4. Run the notebook using Jupyter Notebook or Google Colab.

To rebuild the clean data, download `WHR26_Data_Figure_2.1.xlsx` from the data page into this folder, then run `python prepare_data.py`.

## 📈 Future Improvements

* Build an interactive dashboard using Streamlit.
* Apply Machine Learning models for prediction.
* Add more advanced visualizations.
* Deploy the project on the web.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

## 📜 License

This project is licensed under the MIT License.

## 👩‍💻 Author

Minakshi

Computer Science Engineering Student

Bihar Engineering University
