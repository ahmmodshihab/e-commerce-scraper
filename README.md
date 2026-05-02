# 🌀 E-commerce Fan Data Scraper

## 📌 Project Overview

This project is a Python-based web scraper that extracts fan product data from an e-commerce website. It is designed to collect structured information such as brand name, product description, and pricing details for data analysis or automation tasks.

---

## 🚀 Features

* Extract **fan brand names**
* Scrape **product descriptions**
* Collect **price information**
* Clean and structured data output
* Lightweight and fast scraping using static requests
* Handles pagination automatically

---

## 🛠️ Tech Stack

* **Python**
* **Requests** – for HTTP requests
* **BeautifulSoup (bs4)** – for HTML parsing
* **Pandas**

---

## Sample output

![Output](sample/output.png)

---

## 📂 Project Structure

```id="m39dk2"
project/
│── main.py
│── requirements.txt
│── README.md
│── screenshots/ (optional)
│── data/
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash id="a8c1pz"
git clone git remote add origin https://github.com/ahmmodshihab/e-commerce-scraper.git
cd e-commerce-scraper
```

### 2️⃣ Create virtual environment

```bash id="j2x7lq"
python -m venv venv
```

### 3️⃣ Activate environment

* Windows:

```bash id="c7m2yb"
venv\Scripts\activate
```

* Mac/Linux:

```bash id="5f9qtr"
source venv/bin/activate
```

### 4️⃣ Install dependencies

```bash id="l0z9wc"
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the script:

```bash id="3xv8mn"
python main.py
```

---

## 📊 Output

The scraper extracts the following fields:

* Brand Name
* Product Description
* Price

Output can be saved as:

* CSV file
* JSON file

---

## 📸 Screenshots

Add your screenshots here:

```md id="8k2x9p"
![Output](screenshots/output.png)
```

---

## ⚠️ Disclaimer

This project is created for **educational purposes only**. Always respect the target website’s terms of service before scraping.

---

## 💡 Future Improvements

* Add pagination support (scrape multiple pages)
* Handle dynamic content (Playwright/Selenium)
* Export data to database (MySQL/MongoDB)
* Add error handling & logging

---

## 👨‍💻 Author

Ashfiq Ahmmod

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub!
