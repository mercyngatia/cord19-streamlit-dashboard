# Import libraries
import pandas as pd             # For working with data tables
import matplotlib.pyplot as plt # For creating charts
import streamlit as st          # For building web apps
import seaborn as sns           # For making charts look nice
from wordcloud import WordCloud # For creating word clouds

# 1: Description and Title
st.title("COVID-19 Research Explorer")
st.write("Explore COVID-19 research papers using data from the CORD-19 dataset")

# Loading data with caching (make the app faster)
@st.cache_data
def load_data(sample_size=None):
    # try read the data file
    try:
        if sample_size:
            # Read sample of data for faster development
            df = pd.read_csv("metadata.csv", nrows=sample_size)
        else:
            # Read the full data
            df = pd.read_csv("metadata.csv")
        
        # Clean up the data. Convert dates to a proper format
        df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
        
        # Extract just the year from the data
        df["year"] = df["publish_time"].dt.year
        
        # Count words in abstracts (summary of the paper)
        df["abstract"] = df["abstract"].astype(str)
        df["abstract_word_count"] = df["abstract"].apply(lambda x: len(x.split()))
        
        return df
    except FileNotFoundError:
        # If file not found, return None
        return None
# Load the data
df = load_data(sample_size=500)
    
    # Check if data was loaded successfully
if df is not None:
    st.success("Data loaded succesfully")
    st.write(df.head())
   
    
# else:
#     st.error("metadata.csv not found. Please check the file path")
        
    # Adding Visuaization and other components 
    # Show dataset info
    st.subheader("Dataset Overview")
    st.write(f"Number of research paper: {df.shape[0]}")
    st.write(f"Number of columns: {df.shape[1]}")
    
    # Show basic statistics
    if st.checkbox("Show sample data"):
        st.write(df.head())
        
    # Add year filter
    st.subheader("Filter by year")
    min_year = int(df['year'].min())
    max_year = int(df['year'].max())
    year_range = st.slider("Select year range", min_year, max_year, (min_year, max_year))
    
    # Filter data bases on selection
    filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
    st.write(f"Showing {len(filtered_df)} papers from {year_range[0]} to {year_range[1]}")
    
    
    # Visualization - papers by year
    st.subheader("Papers Published Over Time")
    year_counts = filtered_df['year'].value_counts().sort_index()
    st.bar_chart(year_counts)
    
    # Visualization - Top Journals
    st.subheader("Top 10 Journals")
    top_journals = filtered_df['journal'].value_counts().head(10)
    st.bar_chart(top_journals)
    
    # Visualization - Sources Pie Chart
    st.subheader("Top Sources of Papers")
    top_sources = filtered_df['source_x'].value_counts().head(5)
    fig, ax = plt.subplots()
    top_sources.plot(kind='pie', autopct='%1.1f%%', ax=ax)
    ax.set_ylabel("")
    ax.set_title("Paper Sources")
    st.pyplot(fig)

    # Visualization - Word Cloud
    st.subheader("Common Words in Paper Titles")
    text = " ".join(filtered_df['title'].dropna().astype(str))
    
    if text.strip():
        wordcloud = WordCloud(width=800, height=400, background_color="grey").generate(text)
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.imshow(wordcloud, interpolation="bilinear")
        ax.axis("off")
        st.pyplot(fig)
    else:
        st.info("No titles available to generate a Word Cloud")


    # Reflection
    st.markdown("---")
    st.write("Data cleaning complete. Visualizations completed successfully!")
    
    
    # Run 'python -m streamlit run cord19_dashboard.py' on powershell or terminal to run the app


