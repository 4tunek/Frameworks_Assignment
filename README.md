# CORD-19 Frameworks Assignment

This project explores the **CORD-19 metadata dataset** using Python data science tools and provides an interactive **Streamlit application**.

## Contents

* **Notebook**: Step-by-step data loading, cleaning, analysis, and visualizations.
* **Streamlit App**: Interactive web app for exploring the dataset.

## Requirements

* Python 3.7+
* pandas
* matplotlib
* seaborn
* streamlit
* wordcloud

Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

### Jupyter Notebook

1. Open `cord19_notebook.ipynb` in Jupyter Notebook or JupyterLab.
2. Run cells sequentially to see the analysis and visualizations.

### Streamlit App

Run the following command:

```bash
streamlit run cord19_frameworks_app.py
```

This will open the app in your browser.

## Dataset

The project uses the **metadata.csv** file from the [CORD-19 research dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).

## Key Features

* Publications by year (bar chart)
* Top publishing journals (bar chart)
* Word cloud of paper titles
* Source distribution
* Interactive year range filtering

## Reflection

* Most publications are clustered in 2020 due to the pandemic.
* Preprint servers (medRxiv, bioRxiv) contributed a large share of research.
* Dataset required cleaning: handling missing values, converting dates, and deriving new features.

---

**Author:** Frameworks Assignment Submission
