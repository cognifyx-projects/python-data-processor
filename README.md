# Python Data Processor and Cleaner Demo (Pandas)

## 🌟 Overview
This project provides a clean, executable example of data automation and processing using core Python libraries. It demonstrates key skills in data loading, cleansing, transformation, and saving—essential tasks for data-driven backend services and reporting.

This showcases my hands-on experience in building data pipelines, which is critical for the "Data Automation & Process Improvement" projects I have architected.

## 🛠 Technology Stack
* Python 3
* Pandas (for data manipulation and analysis)
* NumPy (automatically included with Pandas)

## 🧪 Key Functionality Demonstrated
1.  **Robust Loading:** Handles file path checking and exception handling during CSV import.
2.  **Cleansing:** Standardizing column names and handling missing (`NaN`) values.
3.  **Transformation:** Creating a new derived column (`email_domain`).
4.  **Filtering/Business Logic:** Applying conditional filters (e.g., filtering for only 'Active' status records).

## 🚀 How to Run
1.  Clone the repository.
2.  Install dependencies: `pip install -r requirements.txt`
3.  Ensure `sample_input.csv` is in the directory.
4.  Run the script: `python data_processor.py`
5.  The output will be saved to `cleaned_output.csv`.