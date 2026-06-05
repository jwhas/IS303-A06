'''
Jacob Haslam
IS 303 - A06

Boise Summer Weather Analysis
Analyzes a 10-days of summer weather data in different locations to find average temperature trends.

Inputs:
- weather_data.csv: A data file containing daily weather logs with the following columns: 
date, city, temperature_f, precipitation_in, humidity_pct.

Processes:
- load_data(): reads CSV into a Pandas DataFrame
- clean_data(): handles type conversion for dates and standardizes text
- validate_data(): asserts no missing values and correct data boundaries
- analyze_data(): calculates averages and groupings
- create_chart(): generates a line chart of temperature trends

Outputs:
- Average temperature and precipitation findings (printed to console)
- Line chart saved as boise_temp_trends.png
'''

import pandas as pd
import matplotlib.pyplot as plt


def load_data(filepath):
    df = pd.read_csv(filepath)
    print("--- STEP 1: DATA LOADING ---")
    print(f"Successfully loaded {len(df)} rows from '{filepath}'.")
    print("\nInitial Data Preview:")
    print(df.head())
    print("-" * 40)
    return df


def clean_data(df):
    print("\n--- STEP 2: DATA CLEANING ---")
    df = df.dropna(subset=["temperature_f"])
    df["city"] = df["city"].str.title()
    df["date"] = pd.to_datetime(df["date"])
    print(f"Data cleaning complete. We kept {len(df)} rows for you after dropping incomplete metrics.")
    print("-" * 40)
    return df


def validate_data(df):
    print("--- STEP 3: DATA VALIDATION ---")
    assert df["temperature_f"].notna().all(), "Validation Error: Missing values in the temperature column."
    assert (df["humidity_pct"] >= 0).all(), "Validation Error: Found invalid negative values inside humidity."
    assert len(df) > 0, "Validation Error: The structural dataset contains zero valid rows after processing."
    print("All assert validation filters successful!")
    print("-" * 40)


def analyze_data(df):
    print("--- STEP 4: GROUPBY ANALYSIS ---")
    
    # Calculate the average temperature grouped by each unique city
    city_avg_temp = df.groupby("city")["temperature_f"].mean().sort_values(ascending=False)
    print("\n--- Average Temperature (°F) by City ---")
    print(city_avg_temp.round(1))
    
    # Calculate the maximum recorded single-day precipitation amount by city
    city_max_rain = df.groupby("city")["precipitation_in"].max()
    print("\n--- Maximum Single-Day Precipitation (Inches) ---")
    print(city_max_rain.round(2))
    
    print("-" * 40)
    return city_avg_temp


def create_chart(city_temps):
    print("--- STEP 5: VISUALIZATION ---")
    
    # Set up figures and plot bars
    plt.figure(figsize=(8, 5))
    city_temps.plot(kind="bar", color="darkorange", edgecolor="black")
    
    # Format labels and titles
    plt.title("Climate Analysis: Average Temperature by City", fontsize=14, fontweight="bold")
    plt.xlabel("City Location", fontsize=11)
    plt.ylabel("Average Temperature", fontsize=11)
    plt.xticks(rotation=0)  # Keep city labels completely horizontal for easy reading
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    
    # Save chart to local directory
    output_filename = "average_temp_by_city.png"
    plt.tight_layout()
    plt.savefig(output_filename, dpi=150)
    plt.close()
    
    print(f"Visualization graphic successful: '{output_filename}'!")
    print("-" * 40)


# --- Main Pipeline Execution Flow ---
if __name__ == "__main__":
    raw_data = load_data("weather_data.csv")
    cleaned_data = clean_data(raw_data)
    validate_data(cleaned_data)
    analyzed_metrics = analyze_data(cleaned_data)
    create_chart(analyzed_metrics)
    
    print("\nData Pipeline Pipeline Run Successfully Completed!")