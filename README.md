# 🦠 COVID-19 Global Time Series Dashboard

An interactive **COVID-19 data analysis and visualization dashboard** built using **Python, Pandas, Streamlit, and Plotly**.

The dashboard enables users to explore COVID-19 trends across countries and over time using interactive filters and visualizations.

---

## 📌 Project Overview

The **COVID-19 Global Time Series Dashboard** analyzes real-world COVID-19 data to identify trends in cases and deaths across different countries and time periods.

The project focuses on the complete data analysis workflow:

**Data Collection → Data Cleaning → Data Processing → Data Analysis → Data Visualization → Interactive Dashboard**

---

## ✨ Key Features

* 🌍 **Country-wise COVID-19 analysis**
* 📅 **Date-based filtering**
* 📈 **Daily COVID-19 cases analysis**
* 📊 **Cumulative cases and deaths**
* 💀 **COVID-19 death analysis**
* 🔎 **Interactive country selection**
* 📉 **Interactive Plotly charts**
* 📌 **Key statistics and KPIs**
* 🧹 **Data cleaning and preprocessing**
* 📥 **Automated dataset download**

---

## 🛠️ Tech Stack

| Technology    | Purpose                        |
| ------------- | ------------------------------ |
| **Python**    | Programming & data processing  |
| **Pandas**    | Data cleaning and analysis     |
| **Plotly**    | Interactive data visualization |
| **Streamlit** | Interactive dashboard          |
| **urllib**    | Dataset download               |

---

## 📂 Project Structure

```text
covid_dashboard/
│
├── app.py                 # Streamlit dashboard
├── data_loader.py         # Data loading and preprocessing
├── download_data.py       # Downloads the COVID-19 dataset
├── covid_data.csv         # COVID-19 dataset
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## 🔄 Data Pipeline

```text
Our World in Data
        ↓
download_data.py
        ↓
covid_data.csv
        ↓
data_loader.py
        ↓
Data Cleaning & Preprocessing
        ↓
app.py
        ↓
Streamlit Dashboard
        ↓
Interactive Visualizations
```

---

## 🧹 Data Cleaning & Preprocessing

The project performs several preprocessing steps before visualization:

* Converts the date column into a proper datetime format
* Removes aggregate/non-country records where required
* Handles negative daily case and death values
* Sorts records chronologically
* Prepares the dataset for analysis and visualization

---

## 📊 Dashboard Analysis

The dashboard allows users to analyze:

* Total COVID-19 cases
* Total COVID-19 deaths
* Daily cases
* Daily deaths
* Country-wise trends
* Time-based COVID-19 trends

Interactive Plotly visualizations make it easier to identify changes and trends in the data.

---

## 📈 Dataset

The project uses the **Our World in Data COVID-19 dataset**, which contains country- and date-level information related to COVID-19 cases, deaths, testing, vaccinations, and other indicators.

Dataset source:

**Our World in Data — COVID-19 Dataset**

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project directory

```bash
cd covid_dashboard
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the dataset

```bash
python download_data.py
```

### 5. Run the dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser.

---

## 💡 Skills Demonstrated

This project demonstrates practical experience with:

* Python
* Pandas
* Data Cleaning
* Data Preprocessing
* Exploratory Data Analysis
* Data Visualization
* Plotly
* Streamlit
* Interactive Dashboard Development
* Real-world Dataset Handling
* Git & GitHub

---

## 🎯 Project Objective

The objective of this project is to build an interactive data analytics dashboard using a real-world dataset and demonstrate the complete workflow from **data collection and cleaning to analysis and visualization**.

---

## 👩‍💻 Author

**Payal Rana**

**B.Tech — Information Technology**

---

⭐ If you find this project useful, consider giving it a star on GitHub.
