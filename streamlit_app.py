import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load and prepare data
@st.cache_data
def load_data():
    df = pd.read_csv('metadata.csv', low_memory=False)
    df = df.dropna(subset=['title', 'publish_time', 'abstract'])
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['journal'] = df['journal'].fillna('Unknown')
    return df

df = load_data()

# Title
st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers metadata")

# Year filter
years = df['year'].dropna().astype(int).unique()
years = sorted(years)
min_year, max_year = min(years), max(years)
year_range = st.slider("Select year range", int(min_year), int(max_year), (2020, 2021))

# Filter data
filtered_df = df[df['year'].between(year_range[0], year_range[1])]

# Show data sample
if st.checkbox("Show sample data"):
    st.write(filtered_df[['title', 'journal', 'publish_time', 'source_x']].head(10))

# Visualization: Publications by Year
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_title("Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Count")
st.pyplot(fig)

# Top Journals
st.subheader("Top 10 Journals")
top_journals = filtered_df['journal'].value_counts().nlargest(10)
fig, ax = plt.subplots()
ax.barh(top_journals.index, top_journals.values)
ax.set_title("Top Journals")
ax.set_xlabel("Number of Papers")
st.pyplot(fig)

# Word Cloud
st.subheader("Word Cloud of Paper Titles")
text = ' '.join(filtered_df['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
fig, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis('off')
st.pyplot(fig)
