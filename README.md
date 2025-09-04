# Zillow Clone Web Scraper & Google Form Automation

This project demonstrates a **web scraping + automation pipeline** built
with Python.\
It scrapes real estate listings (addresses, prices, and property links)
from the **Zillow Clone demo website** using **BeautifulSoup** and
**Requests**, and then automatically submits the collected data into a
**Google Form** using **Selenium WebDriver**.

The project is inspired by real-world scenarios where businesses or
individuals want to collect data from websites and store it in a
structured format without manual input.

------------------------------------------------------------------------

## 🚀 Features

-   Scrapes property listings (address, price, and link) from the Zillow
    Clone site\
-   Extracts structured data using **BeautifulSoup**\
-   Automates Google Form submission using **Selenium**\
-   Handles multiple entries with a loop that submits each property as a
    new response\
-   Uses explicit waits (`WebDriverWait`) and delays (`sleep()`) to
    ensure page stability

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   **Python 3.9+**
-   **BeautifulSoup4** -- HTML parsing\
-   **Requests** -- Fetching website content\
-   **Selenium WebDriver (Chrome)** -- Browser automation for form
    submission

------------------------------------------------------------------------

## 📂 Project Structure

``` bash
.
├── main.py        # Main script (scraping + form automation)
├── README.md      # Project documentation
├── requirements.txt
```

------------------------------------------------------------------------

## ⚙️ Setup Instructions

1.  Clone the repository:

    ``` bash
    git clone https://github.com/yourusername/zillow-form-bot.git
    cd zillow-form-bot
    ```

2.  Install dependencies:

    ``` bash
    pip install -r requirements.txt
    ```

    Example `requirements.txt`:

        beautifulsoup4
        requests
        selenium

3.  Install **ChromeDriver** compatible with your Chrome browser
    version.

    -   Download here: <https://chromedriver.chromium.org/downloads>\
    -   Place it in your system PATH.

------------------------------------------------------------------------

## ▶️ How to Run

Run the main script:

``` bash
python main.py
```

The script will: 1. Fetch property listings from Zillow Clone.\
2. Parse addresses, prices, and property links into Python lists.\
3. Open a Google Form in Chrome using Selenium.\
4. Fill and submit the form automatically for each property.

------------------------------------------------------------------------

## 🔍 Example Workflow

1.  Scraper extracts:
    -   Address → `"123 Main Street, New York, NY"`\
    -   Price → `"$2,300"`\
    -   Link → `"https://www.zillow.com/homedetails/..."`
2.  Selenium opens Google Form.\
3.  Each value is entered into the appropriate field.\
4.  The form is submitted, and Selenium clicks "Submit another
    response".\
5.  The process repeats for all scraped properties.

------------------------------------------------------------------------

## 📌 Notes

-   The demo site used is: <https://appbrewery.github.io/Zillow-Clone/>\
-   This project is for **educational purposes**. For real websites,
    always review **robots.txt** and respect scraping policies.\
-   The script includes `sleep()` delays for simplicity, but can be
    optimized with smarter Selenium waits.\
-   The Google Form link should be replaced with **your own form link**
    if needed.
