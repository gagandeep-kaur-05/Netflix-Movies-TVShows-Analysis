import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Page Config
st.set_page_config(page_title="Netflix Dashboard", layout="wide")

# Title
st.title("🎬 Netflix Data Analysis Dashboard")
st.markdown("Explore Netflix content trends interactively")


#Load data
@st.cache_data
def load_data():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(BASE_DIR, "dataset", "netflix_titles.csv")
    
    df = pd.read_csv(file_path)
    return df

df = load_data()

# Data Cleaning
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

df['country'] = df['country'].fillna('Unknown')
df['listed_in'] = df['listed_in'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Unknown')

# Sidebar Filters
st.sidebar.header("🔍 Filters")

type_filter = st.sidebar.multiselect(
    "Select Type",
    options=df['type'].unique(),
    default=df['type'].unique()
)

country_filter = st.sidebar.multiselect(
    "Select Country",
    options=sorted(df['country'].unique()),
    default=sorted(df['country'].unique())[:10]  # cleaner UI
)

year_filter = st.sidebar.slider(
    "Select Year Range",
    int(df['year_added'].min()),
    int(df['year_added'].max()),
    (2015, 2021)
)

# 🔍 Search Feature (Sidebar)
search = st.sidebar.text_input("Search Title")

# Apply Filters
filtered_df = df[
    (df['type'].isin(type_filter)) &
    (df['country'].isin(country_filter)) &
    (df['year_added'] >= year_filter[0]) &
    (df['year_added'] <= year_filter[1])
]

# Apply Search
if search:
    filtered_df = filtered_df[
        filtered_df['title'].str.contains(search, case=False, na=False)
    ]

# KPI Section
st.subheader("📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Titles", len(filtered_df))
col2.metric("Movies", len(filtered_df[filtered_df['type'] == 'Movie']))
col3.metric("TV Shows", len(filtered_df[filtered_df['type'] == 'TV Show']))

# Layout for charts
col1, col2 = st.columns(2)

# Movies vs TV Shows
with col1:
    st.subheader("🎥 Content Distribution")
    fig1, ax1 = plt.subplots()
    sns.countplot(x='type', data=filtered_df, ax=ax1)
    st.pyplot(fig1)

# Ratings Distribution
with col2:
    st.subheader("⭐ Ratings Distribution")
    fig2, ax2 = plt.subplots()
    sns.countplot(y='rating', data=filtered_df, order=filtered_df['rating'].value_counts().index, ax=ax2)
    st.pyplot(fig2)

# Content Growth
st.subheader("📈 Content Growth Over Time")

content_year = filtered_df['year_added'].value_counts().sort_index()

fig3, ax3 = plt.subplots()
content_year.plot(kind='line', marker='o', ax=ax3)
ax3.set_xlabel("Year")
ax3.set_ylabel("Number of Titles")
st.pyplot(fig3)

# Top Countries
col3, col4 = st.columns(2)

with col3:
    st.subheader("🌍 Top Countries")
    top_countries = filtered_df['country'].value_counts().head(10)

    fig4, ax4 = plt.subplots()
    sns.barplot(x=top_countries.values, y=top_countries.index, ax=ax4)
    st.pyplot(fig4)

# Top Genres
with col4:
    st.subheader("🎭 Top Genres")
    genres = filtered_df['listed_in'].str.split(',', expand=True).stack()
    top_genres = genres.value_counts().head(10)

    fig5, ax5 = plt.subplots()
    sns.barplot(x=top_genres.values, y=top_genres.index, ax=ax5)
    st.pyplot(fig5)

# Raw Data
st.subheader("📄 Filtered Dataset")
st.dataframe(filtered_df)

# Footer
st.markdown("---")
st.markdown("Created by Gagandeep Kaur | Data Source: Netflix Movies and TV Shows Dataset")