# 🎬 Netflix Data Analysis & Insights

## 📌 Project Overview

This project analyzes the content available on Netflix to uncover trends in movies and TV shows. The goal is to perform exploratory data analysis (EDA) and generate meaningful insights that can help understand content distribution, growth patterns, and audience targeting strategies.

---

## 📊 Dataset

* Source: Kaggle
* Dataset Name: Netflix Movies and TV Shows
* Total Records: ~8800+

The dataset includes details such as:

* Title, Type (Movie/TV Show)
* Director, Cast
* Country
* Release Year
* Rating
* Duration
* Genre
* Date Added

---

## 🛠️ Tools & Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Tableau (for dashboard)

---

## 🔧 Data Cleaning Steps

* Handled missing values in `director`, `cast`, and `country`
* Converted `date_added` to datetime format
* Extracted `year_added` and `month_added`
* Cleaned `duration` column and converted it into numeric format
* Processed multiple genres and countries for analysis

---

## 📈 Exploratory Data Analysis (EDA)

Key analyses performed:

* Movies vs TV Shows distribution
* Content added over the years
* Top contributing countries
* Most common genres
* Ratings distribution
* Movie duration analysis
* Top directors

---

## 📊 Key Insights

* Movies dominate the Netflix catalog compared to TV Shows
* Significant growth in content production after 2016
* The United States contributes the highest number of titles
* Drama and International genres are the most common
* Most movies have a duration between 90–120 minutes
* Content addition peaks during certain months

---

## 📷 Visualizations

Visualizations are stored in the `visuals/charts` folder.

Examples include:

* Content distribution charts
* Yearly growth trends
* Genre analysis
* Country-wise distribution

### Movies vs TV Shows
![Movies vs TV Shows](visuals/charts/movies_vs_tvshows.png)

### Content Growth Over Time
![Content Growth](visuals/charts/content_added_over_time.png)

### Top Genres
![Top Genres](visuals/charts/genres.png)

### Top countries producing content
![Top Countries producing content](visuals/charts/top_countries_producing_content.png)

### Tableau Dashboard
![Top Countries](visuals/charts/Netflix_tableau_dashboard.png)

---

## 📊 Dashboard

An interactive dashboard was created using Tableau to visualize:

* Content growth over time
* Distribution by type, country, and genre
* Ratings and duration analysis

## Streamlit Web App
A web app was created using streamlit.

![Netflix Data Analysis App](visuals/charts/Netflix_Analysis_Web_App.png)
---

## 📁 Project Structure

```
Netflix-Data-Analysis
│
├── app.py
├── dataset
├── notebooks
├── visuals
├── dashboard
├── README.md
└── requirements.txt
```

---

## 🚀 How to Run This Project

1. Clone the repository:

```
git clone https://github.com/gagandeep-kaur-05/Netflix-Movies-TVShows-Analysis.git
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Open Jupyter Notebook:

```
jupyter notebook
```

4. Run:

```
notebooks/netflix_analysis.ipynb
```
## 🚀 Run Locally

```bash
streamlit run app.py
---

## 📌 Future Improvements

* Perform sentiment analysis on content descriptions
* Build recommendation system

---

## 🤝 Contribution

Feel free to fork this repository and improve the analysis.

---

## ⭐ Acknowledgment

Dataset sourced from Kaggle.
