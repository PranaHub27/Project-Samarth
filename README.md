🌾 Project Samarth — Intelligent Agriculture Q&A Prototype
📘 Overview

Project Samarth is an intelligent, data-driven Q&A prototype designed to analyze and visualize agricultural and climatic insights interactively.
It combines rainfall data from the Indian Meteorological Department (IMD) with district-wise spice crop production data to generate meaningful insights based on natural language queries.

Users can simply ask questions in plain English (e.g., “Which region had more rainfall in 2012 — Telangana or Kerala?”) and receive data-backed answers instantly.

🧩 Folder Structure
Project-Samarth/
│
├── data/
│   ├── rainfall_area-wt_sd_1901-2015.csv
│   └── District_Wise_Area_Production_Yield_Value_Spice_Crops.csv
│
├── app.py
├── requirements.txt
└── README.md

⚙️ Tech Stack

Python 3.9+

Streamlit for the interactive web interface

Pandas for data manipulation

Matplotlib for data visualization

Regex for simple query interpretation

📂 Datasets Used

Rainfall Data:

Source: IMD — Area-weighted rainfall (data.gov.in)

Contains annual rainfall trends (1901–2015) across Indian subdivisions.

Crop Data:

Source: District-wise spice crop dataset (user-uploaded CSV)

Contains production, yield, and area details for various spice crops.

🚀 How to Run the Project
Step 1: Clone the Repository
git clone https://github.com/<your-username>/Project-Samarth.git
cd Project-Samarth

Step 2: Install Dependencies
pip install -r requirements.txt

Step 3: Launch the App
streamlit run app.py


Then open the localhost URL that appears (usually http://localhost:8501) in your browser.

💬 Example Execution of Q&A
🧠 Question 1

Input:

Which region had more rainfall in 2012 — Telangana or Kerala


Output:

Rainfall answer  
- Telangana — avg annual rainfall: 953.4 mm (115 records)  
- Kerala — avg annual rainfall: 2925.5 mm (115 records)

🌾 Question 2

Input:

Show top districts by production


Output:
A table showing the Top 10 spice-producing districts, along with an interactive table of district names and production values.

🧠 Behind the Scenes

The app works by:

Parsing user queries to detect keywords like “rainfall” or “production.”

Automatically selecting the appropriate dataset.

Performing data filtering, aggregation, and visualization in real-time.

Displaying both numerical summaries and interactive plots instantly.

🧩 Example Commands Summary
Task	                Command
Run the Streamlit app	streamlit run app.py
Install dependencies	pip install -r requirements.txt
Update dataset files	Place new CSVs inside data/
✨ Key Features

✅ Plain-English Q&A capability
✅ Automatic query type detection (Rainfall or Crop)
✅ Visual summaries with charts
✅ Local dataset integration — no external API required
✅ Lightweight and easy to deploy

👩‍💻 Author

Pranathi Poloju
B.Tech Information Technology — BRECW