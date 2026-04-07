import pandas as pd
import matplotlib.pyplot as plt
import os

def main():
    print("Loading data from 'data/trends_analysed.csv'...")
    # --- Step 2: Setup ---
    # Guarantee outputs directory exists, then load analyzed data
    os.makedirs("outputs", exist_ok=True)
    df = pd.read_csv("data/trends_analysed.csv")

    # --- Step 3: Chart 1 — Top 10 Stories ---
    # Sort dataset descending by score and grab the top 10 rows
    print("Generating Chart 1...")
    top10 = df.sort_values("score", ascending=False).head(10)
    plt.figure()
    
    # Plot as a horizontal bar chart; truncating very long titles for readability
    plt.barh(top10["title"].str[:50] + "...", top10["score"], color="skyblue")
    plt.title("Top 10 Stories by Score")
    plt.xlabel("Score")
    plt.ylabel("Title")
    plt.gca().invert_yaxis() # Invert y-axis so the highest score rests at the very top
    plt.tight_layout()
    plt.savefig("outputs/chart1_top_stories.png")

    # --- Step 4: Chart 2 — Category Count ---
    print("Generating Chart 2...")
    counts = df["category"].value_counts()
    plt.figure()
    
    # Create a vertical bar chart rendering frequency of items per category
    counts.plot(kind="bar", color="coral")
    plt.title("Stories per Category")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig("outputs/chart2_categories.png")

    # --- Step 5: Chart 3 — Scatter ---
    print("Generating Chart 3...")
    
    # Segregate the dataset by our previously determined 'is_popular' indicator
    popular = df[df["is_popular"] == True]
    not_popular = df[df["is_popular"] == False]

    plt.figure()
    # Plot two overlaid scatter sets differentiated by color and label legend
    plt.scatter(popular["score"], popular["num_comments"], label="Popular", alpha=0.7, color="green")
    plt.scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular", alpha=0.7, color="gray")
    plt.legend()
    plt.title("Score vs Comments")
    plt.xlabel("Score")
    plt.ylabel("Comments")
    plt.tight_layout()
    plt.savefig("outputs/chart3_scatter.png")

    # --- Step 6: BONUS — Dashboard ---
    print("Generating BONUS Dashboard...")
    # Initialize a 1x3 subplot grid canvas
    fig, axs = plt.subplots(1, 3, figsize=(18, 5))

    # Ax 0: Configure the Top 10 Stories subplot
    axs[0].barh(top10["title"].str[:35] + "...", top10["score"], color="skyblue")
    axs[0].set_title("Top 10 Stories by Score")
    axs[0].set_xlabel("Score")
    axs[0].invert_yaxis()

    # Ax 1: Configure the Category Count subplot
    counts.plot(kind="bar", ax=axs[1], color="coral")
    axs[1].set_title("Stories per Category")
    axs[1].set_xlabel("Category")
    axs[1].set_ylabel("Count")
    axs[1].tick_params(axis='x', rotation=45)

    # Ax 2: Configure the Score vs Comments Scatter subplot
    axs[2].scatter(popular["score"], popular["num_comments"], label="Popular", alpha=0.7, color="green")
    axs[2].scatter(not_popular["score"], not_popular["num_comments"], label="Not Popular", alpha=0.7, color="gray")
    axs[2].legend()
    axs[2].set_title("Score vs Comments")
    axs[2].set_xlabel("Score")
    axs[2].set_ylabel("Comments")

    # Finalize the dashboard with a global super title and compact layout
    plt.suptitle("TrendPulse Dashboard", fontsize=18, fontweight='bold', y=1.05)
    plt.tight_layout()
    plt.savefig("outputs/dashboard.png", bbox_inches="tight")

    print("Success! All charts saved to 'outputs/' directory.")

if __name__ == "__main__":
    main()
