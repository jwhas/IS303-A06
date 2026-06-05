'''
Jacob Haslam
IS 303 - A06

Movie Ratings Data Pipeline
Program that loads history records, cleans missing data, validates data, and analyzes ratings across movie genres.

Inputs:
- movie_ratings.csv: A data file containing 31 rows with the following columns: 
    title, genre, rating, release_year, budget_millions.

Processes:
- load_data(): Reads the movie CSV file into a Pandas DataFrame and give initial/summarized data.
- clean_data(): Deletes rows missing data, standardizes genre name casing to Title Case.
- validate_data(): Validates the data. 
- analyze_data(): Groups records by genre to calculate the average rating.
- create_chart(): Uses matplotlib to generate a bar chart of average ratings by genre.

Outputs:
- Make summaries printed directly to the console terminal.
- A visualization graphic saved locally to the repository directory as 'avg_rating_by_genre.png'.
'''

import pandas as pd
import matplotlib.pyplot as plt

def load_data(filepath):
    df = pd.read_csv(filepath)
    print("--- STEP 1: DATA LOADING ---")
    print(f"Successfully loaded {len(df)} rows from '{filepath}'.")
    print("\nData Preview:")
    print(df.head())
    print("-" * 40)
    return df

def clean_data(df):
    print("\n--- STEP 2: DATA CLEANING ---")
    
    df = df.dropna(subset=["rating"])
    
    df["genre"] = df["genre"].str.title()
    
    print(f"Data cleaning complete. We kept {len(df)} rows for you after dropping incomplete metrics.")
    print("-" * 40)
    return df

def validate_data(df):
    print("--- STEP 3: DATA VALIDATION ---")
    
    assert df["rating"].notna().all(), "Validation Error: Missing values in the rating column."
    assert (df["budget_millions"] > 0).all(), "Validation Error: Found invalid non-positive values inside budget_millions."
    assert len(df) > 0, "Validation Error: The structural dataset contains zero valid rows after processing."
    
    print("All assert validation filters successful!")
    print("-" * 40)


def analyze_data(df):
    print("--- STEP 4: GROUPBY ANALYSIS ---")
    
    genre_avg_rating = df.groupby("genre")["rating"].mean().sort_values(ascending=False)
    print("\n--- Average Audience Rating by Genre ---")
    print(genre_avg_rating.round(2))

    genre_avg_budget = df.groupby("genre")["budget_millions"].mean().sort_values(ascending=False)
    print("\n--- Average Production Budget (Millions $) by Genre ---")
    print(genre_avg_budget.round(1))
    
    print("-" * 40)
    return genre_avg_rating

def create_chart(genre_ratings):
    print("--- STEP 5: VISUALIZATION ---")
    plt.figure(figsize=(10, 5))
    genre_ratings.plot(kind="bar", color="royalblue", edgecolor="black")
    #Formatting
    plt.title("Cinematic Analysis: Average Audience Rating by Genre", fontsize=14, fontweight="bold")
    plt.xlabel("Movie Genre", fontsize=11)
    plt.ylabel("Average Rating (0-10 Scale)", fontsize=11)
    plt.xticks(rotation=45)
    plt.ylim(0, 10) 
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    
    output_filename = "avg_rating_by_genre.png"
    plt.tight_layout()
    plt.savefig(output_filename, dpi=150)
    plt.close()
    
    print(f"Visualization graphic successful: '{output_filename}'")
    print("-" * 40)

# --- Main Pipeline Execution Flow ---
if __name__ == "__main__":
    raw_data = load_data("movie_ratings.csv")
    cleaned_data = clean_data(raw_data)
    validate_data(cleaned_data)
    analyzed_metrics = analyze_data(cleaned_data)
    create_chart(analyzed_metrics)
    
    print("\nData Pipeline Completed!")