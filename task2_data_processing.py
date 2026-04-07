import pandas as pd
import glob
import os

def main():
    # Locate the most recently generated trends JSON file from Task 1
    json_files = glob.glob("data/trends_*.json")
    if not json_files:
        print("No trends JSON data found. Please run task 1 first.")
        return
        
    latest_json = max(json_files, key=os.path.getctime)
    print(f"Loading data from {latest_json}...")

    # --- Step 2: Load JSON ---
    # Load the raw scraped data into a Pandas DataFrame
    df = pd.read_json(latest_json)
    print(f"Initial row count: {len(df)}")

    # --- Step 3: Cleaning Steps ---
    
    # 3.1 Remove duplicates: Keep only unique posts based on their 'post_id'
    df = df.drop_duplicates(subset="post_id")
    
    # 3.2 Remove missing: Drop rows that are missing strictly required fields
    df = df.dropna(subset=["post_id", "title", "score"])
    
    # 3.3 Convert types: Ensure scores and comments are integer datatypes
    # Also fill any missing 'num_comments' elements with 0 before int conversion
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)
    
    # 3.4 Remove low-quality: Filter out any stories that have a base score below 5
    df = df[df["score"] >= 5]
    
    # 3.5 Strip whitespace: Eliminate any leading or trailing whitespace from titles
    df["title"] = df["title"].str.strip()
    
    print(f"Cleaned row count: {len(df)}")

    # --- Step 4: Save CSV ---
    # Save the sanitized DataFrame out to a new standardized CSV file
    output_file = "data/trends_clean.csv"
    df.to_csv(output_file, index=False)
    print(f"Saved cleaned data to {output_file}")

    # --- Step 5: Print Summary ---
    # Show the breakdown of stories per category remaining after cleanup
    print("\nCategory Distribution:")
    print(df["category"].value_counts())

if __name__ == "__main__":
    main()
