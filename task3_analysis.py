import pandas as pd
import numpy as np

def main():
    # --- Step 2: Load Data ---
    # Load the cleaned dataset that was produced via Task 2
    print("Loading data...")
    df = pd.read_csv("data/trends_clean.csv")

    # --- Step 3: Basic Info ---
    # Print fundamental DataFrame inspection metrics
    print("\n--- Basic Info ---")
    print("Head:")
    print(df.head())
    print("\nShape:", df.shape)
    print("Mean Score:", df["score"].mean())
    print("Mean Comments:", df["num_comments"].mean())

    # --- Step 4: NumPy Analysis ---
    # Perform lower-level array mathematical operations via numpy
    print("\n--- NumPy Analysis ---")
    scores = df["score"].values
    print("Mean:", np.mean(scores))
    print("Median:", np.median(scores))
    print("Std Dev:", np.std(scores))
    print("Max:", np.max(scores))
    print("Min:", np.min(scores))

    # --- Step 5: Category with Most Stories ---
    # Calculate the frequency count for each category and retrieve the highest one
    print("\n--- Category with Most Stories ---")
    most_stories_cat = df["category"].value_counts().idxmax()
    print(most_stories_cat)

    # --- Step 6: Most Commented Story ---
    # Locate the particular row possessing the maximum 'num_comments' value
    print("\n--- Most Commented Story ---")
    top = df.loc[df["num_comments"].idxmax()]
    print(top["title"], "-", top["num_comments"], "comments")

    # --- Step 7: Add New Columns ---
    # Generate an 'engagement' index relative to comment density vs score
    print("\n--- Adding New Columns ---")
    df["engagement"] = df["num_comments"] / (df["score"] + 1)
    
    # Establish a boolean flag designating if a story breaches the mean score baseline
    avg_score = df["score"].mean()
    df["is_popular"] = df["score"] > avg_score
    print("Success: Added 'engagement' and 'is_popular'!")

    # --- Step 8: Save ---
    # Emit the heavily analyzed dataset to the final CSV artifact
    output_path = "data/trends_analysed.csv"
    df.to_csv(output_path, index=False)
    print(f"\nSaved updated dataset to {output_path}")

if __name__ == "__main__":
    main()
