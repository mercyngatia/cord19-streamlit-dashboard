# 📊 COVID-19 Research Explorer

An interactive **Streamlit dashboard** to explore COVID-19 research papers from the **CORD-19 dataset**.  
The app allows you to filter by year, view trends in publications, explore top journals, visualize data sources, and generate word clouds from paper titles.

---

## 🚀 Features
- Load and clean CORD-19 research metadata  
- Filter papers by **year range**  
- Visualize:
  - Number of papers published over time  
  - Top 10 journals  
  - Top sources of research papers (pie chart)  
  - Common words in paper titles (Word Cloud)  
- Interactive controls with Streamlit widgets  

---

## 🛠️ Requirements
Make sure you have Python 3.8+ installed.  
Install dependencies using:

```bash
pip install -r requirements.txt
````

If you don’t have a `requirements.txt`, install manually:

```bash
pip install streamlit pandas matplotlib seaborn wordcloud
```

---

## ▶️ Running the App

In your terminal (or PowerShell), run:

```bash
python -m streamlit run cord19_dashboard.py
```

This will start the Streamlit server and give you a local link.

---

## 🌐 Access

Once the app is running, open it in your browser:

* **Local URL:** [http://localhost:8502](http://localhost:8502)
* **Network URL:** [http://192.168.0.102:8502](http://192.168.0.102:8502)

---

## 📂 Project Structure

```
cord19-streamlit-dashboard/
│── cord19_dashboard.py   # Streamlit app
│── metadata.csv          # Dataset
│── requirements.txt      # Dependencies (optional)
│── README.md             # Project documentation
```

---

## ✨ Reflection

This project demonstrates:

* Data cleaning and preprocessing with **Pandas**
* Interactive dashboards with **Streamlit**
* Visual storytelling using **Matplotlib, Seaborn, and WordCloud**

---

## 📌 Note

To run the app successfully, ensure that `metadata.csv` is in the same folder as `cord19_dashboard.py`.
