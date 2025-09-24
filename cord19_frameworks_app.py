# cord19_frameworks_app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Page settings
st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

st.title("📊 CORD-19 Data Explorer")
st.write("An interactive app to explore COVID-19 research papers from the CORD-19 dataset.")

# --- Load dataset ---
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv", low_memory=False)
    # Extract publication year
    df["year"] = pd.to_datetime(df["publish_time"], errors="coerce").dt.year
    return df

df = load_data()

# --- Sidebar filters ---
st.sidebar.header("Filters")
year_range = st.sidebar.slider("Select Year Range",
            int(df["year"].min()) if df["year"].notna().any() else 2019,
            int(df["year"].max()) if df["year"].notna().any() else 2022,
            (2020, 2021))
journal_choice = st.sidebar.multiselect("Select Journals", 
                                        options=df["journal"].dropna().unique()[:20])

# Filter data
filtered_df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]
if journal_choice:
    filtered_df = filtered_df[filtered_df["journal"].isin(journal_choice)]

# --- Show dataset preview ---
st.subheader("📄 Dataset Preview")
st.write(filtered_df.head())

# --- Visualization 1: Publications per year ---
st.subheader("📈 Publications by Year")
year_counts = filtered_df["year"].value_counts().sort_index()

fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color="skyblue")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
ax.set_title("Publications Over Time")
st.pyplot(fig)

# --- Visualization 2: Top Journals ---
st.subheader("🏢 Top Journals Publishing COVID-19 Research")
top_journals = filtered_df["journal"].value_counts().head(10)

fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax, palette="viridis")
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
st.pyplot(fig)

# --- Visualization 3: Word Cloud of Titles ---
st.subheader("☁️ Word Cloud of Paper Titles")
text = " ".join(title for title in filtered_df["title"].dropna().astype(str))
if text:
    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)
else:
    st.write("No titles available for selected filters.")
