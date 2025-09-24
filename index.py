import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud


# Part 1: Data Loading & Exploration

df = pd.read_csv("metadata.csv", low_memory=False)
print("Data Dimensions:", df.shape)
print(df.info())
print(df.head())
print("Missing values per column:\n", df.isnull().sum())


# Part 2: Data Cleaning

df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df_clean = df.dropna(subset=['title', 'publish_time'])
df_clean['abstract_word_count'] = df_clean['abstract'].fillna('').apply(lambda x: len(x.split()))
print("Cleaned data dimensions:", df_clean.shape)


# Part 3: Visualizations

# Publications per year
year_counts = df_clean['year'].value_counts().sort_index()
plt.figure(figsize=(8,5))
plt.bar(year_counts.index, year_counts.values)
plt.title('Publications by Year')
plt.show()

# Top Journals
top_journals = df_clean['journal'].value_counts().head(10)
plt.figure(figsize=(10,6))
sns.barplot(y=top_journals.index, x=top_journals.values)
plt.title('Top Journals Publishing COVID-19 Research')
plt.show()

# Word Cloud
text = ' '.join(df_clean['title'].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
plt.figure(figsize=(12,6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.show()

# Source distribution
source_counts = df_clean['source_x'].value_counts().head(10)
plt.figure(figsize=(10,6))
sns.barplot(y=source_counts.index, x=source_counts.values)
plt.title('Top Data Sources')
plt.show()
