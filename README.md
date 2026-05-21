# 📈 TrendPulse Data Analysis Pipeline

Welcome to **TrendPulse**, a complete Python-based data engineering and analytics pipeline! This project automates the extraction, cleaning, statistical analysis, and visualization of trending stories from the Hacker News API.

---

## 📂 Repository Structure

The project is modularized into four distinct sequential tasks, forming a complete ETL (Extract, Transform, Load) and Analysis pipeline:

```text
trendpulse-akash_s/
│
├── 📥 task1_data_collection.py   # Asynchronous API data extraction
├── 🧹 task2_data_processing.py   # Data cleaning & standardization with Pandas
├── 🧮 task3_analysis.py          # Statistical analysis using NumPy & Pandas
├── 📊 task4_visualization.py     # Chart & Dashboard generation via Matplotlib
│
├── data/                         # Directory for raw and processed datasets (.json, .csv)
└── outputs/                      # Directory for generated visualizations (.png)
```

---

## 🚀 Pipeline Overview

### 📥 Task 1: Data Collection (`task1_data_collection.py`)
Fetches the top 500 stories from the Hacker News API and categorizes them based on keyword heuristics.
*   **Key Features**:
    *   **Concurrent Execution**: Utilizes `ThreadPoolExecutor` to fetch story details asynchronously, massively reducing network I/O wait times.
    *   **Dynamic Categorization**: Matches story titles against predefined keyword categories (`technology`, `worldnews`, `sports`, `science`, `entertainment`).
    *   **JSON Export**: Saves the structured raw data into the `data/` directory with a timestamped filename.

### 🧹 Task 2: Data Processing (`task2_data_processing.py`)
Loads the raw JSON data and sanitizes it for downstream analysis.
*   **Key Features**:
    *   **Deduplication**: Removes duplicate posts based on `post_id`.
    *   **Data Integrity**: Drops rows with missing critical fields and casts data types (e.g., forcing scores and comments to integers).
    *   **Quality Filtering**: Filters out low-quality stories (score < 5) and strips whitespace from titles.
    *   **CSV Export**: Outputs a clean, standardized dataset to `data/trends_clean.csv`.

### 🧮 Task 3: Data Analysis (`task3_analysis.py`)
Performs statistical computations and feature engineering on the cleaned dataset.
*   **Key Features**:
    *   **NumPy Operations**: Calculates Mean, Median, Standard Deviation, Max, and Min of story scores.
    *   **Feature Engineering**: 
        *   Calculates an `engagement` ratio (`num_comments / (score + 1)`).
        *   Creates a boolean `is_popular` flag indicating if a story exceeds the mean score.
    *   **Analysis Export**: Saves the augmented dataset to `data/trends_analysed.csv`.

### 📊 Task 4: Visualization (`task4_visualization.py`)
Generates visual insights from the analyzed dataset using Matplotlib.
*   **Key Features**:
    *   **Top 10 Stories**: Horizontal bar chart of the highest-scoring stories.
    *   **Category Distribution**: Vertical bar chart showing the frequency of stories per category.
    *   **Engagement Scatter Plot**: Scatter plot comparing `Score vs Comments`, color-coded by the `is_popular` flag.
    *   **Unified Dashboard**: A 1x3 subplot grid combining all three charts into a single `dashboard.png`.

---

## 🛠️ Tech Stack & Libraries

| Dependency | Purpose |
| :--- | :--- |
| **Python 3.x** | Core execution logic and scripting. |
| **Requests** | Synchronous HTTP calls to the Hacker News API. |
| **Concurrent.futures** | Asynchronous multi-threading (`ThreadPoolExecutor`) for API fetches. |
| **Pandas** | DataFrame manipulation, data cleaning, and CSV/JSON I/O. |
| **NumPy** | High-performance numerical and statistical calculations. |
| **Matplotlib** | Data visualization and dashboard generation. |

---

## 🚀 Local Installation & Execution

### 1. Clone the Repository
```bash
git clone https://github.com/akash02062005/trendpulse-akash_s.git
cd trendpulse-akash_s
```

### 2. Install Dependencies
Ensure you have the required Python packages installed:
```bash
pip install requests pandas numpy matplotlib
```

### 3. Run the Pipeline
Execute the tasks sequentially to perform the full data lifecycle:
```bash
python task1_data_collection.py
python task2_data_processing.py
python task3_analysis.py
python task4_visualization.py
```
*Note: Check the `data/` and `outputs/` directories for the generated files after execution!*

---

## 📄 License
This repository is licensed under the MIT License.