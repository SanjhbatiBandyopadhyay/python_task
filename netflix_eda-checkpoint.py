

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

import streamlit as st




plt.style.use('seaborn-v0_8')
sns.set_palette("cool")



df = pd.read_csv("netflix_titles.csv")  


st.title("📺 Netflix Exploratory Data Analysis (EDA)")






st.subheader("📄 First 5 Entries")
st.dataframe(df.head())


st.subheader("🔍 Missing Values")
st.write(df.isnull().sum())



import io

buffer = io.StringIO()
df.info(buf=buffer)
info_str = buffer.getvalue()

st.subheader("🧾 Dataset Info")
st.text(info_str)


st.write("**Dataset Shape:**", df.shape)


st.subheader("🔢 Unique Values in Each Column")
st.write(df.nunique())


df.drop_duplicates(inplace=True)
df['country'].fillna('Unknown', inplace=True)
df['rating'].fillna('Not Rated', inplace=True)
df['duration'].fillna('Unknown', inplace=True)




st.sidebar.header("Select Visualization 👇")
option = st.sidebar.selectbox(
    "Choose a chart to view:",
    [
        "Count of Movies vs TV Shows",
        "Top 10 Countries with Most Content",
        "Number of Titles Released Per Year",
        "Top 10 Genres on Netflix",
        "Ratings Distribution",
        "Movies vs TV Shows by Country"
    ]
)


if option == "Count of Movies vs TV Shows":
    plt.figure(figsize=(6,5))
    sns.countplot(data=df, x='type', palette='viridis')
    plt.title("Count of Movies and TV Shows on Netflix")
    plt.xlabel("Type of Content")
    plt.ylabel("Count")
    # plt.show()
    st.pyplot(plt)


elif option == "Top 10 Countries with Most Content":
    plt.figure(figsize=(10,6))
    df['country'].value_counts().head(10).plot(kind='bar', color='skyblue')
    plt.title("Top 10 Countries with Most Content on Netflix")
    plt.xlabel("Country")
    plt.ylabel("Number of Titles")
    # plt.show()
    st.pyplot(plt)


elif option == "Number of Titles Released Per Year":
    plt.figure(figsize=(10,6))
    df['release_year'].value_counts().sort_index(ascending=True).plot(kind='line', marker='o')
    plt.title("Number of Titles Released Per Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Releases")
    plt.grid(True)
    # plt.show()
    st.pyplot(plt)


elif option == "Top 10 Genres on Netflix":
    plt.figure(figsize=(10,6))
    genres = df['listed_in'].value_counts().head(10)
    sns.barplot(y=genres.index, x=genres.values, orient='h', palette='magma')
    plt.title("Top 10 Genres on Netflix")
    plt.xlabel("Count")
    plt.ylabel("Genre")
    # plt.show()
    st.pyplot(plt)


elif option == "Ratings Distribution":
    plt.figure(figsize=(8,5))
    sns.countplot(y='rating', data=df, order=df['rating'].value_counts().index, palette='coolwarm')
    plt.title("Ratings Distribution on Netflix")
    plt.xlabel("Count")
    plt.ylabel("Rating")
    
    st.pyplot(plt)


elif option == "Movies vs TV Shows by Country":
    plt.figure(figsize=(12,6))
    country_type = df.groupby(['country','type']).size().unstack().fillna(0).sort_values('Movie', ascending=False).head(10)
    country_type.plot(kind='bar', figsize=(12,6))
    plt.title("Movies vs TV Shows by Country")
    plt.xlabel("Country")
    plt.ylabel("Count")
    
    st.pyplot(plt)

st.success("✅ EDA Completed Successfully!")
