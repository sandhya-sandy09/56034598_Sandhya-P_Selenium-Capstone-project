# Guru99 Bank -- Selenium Automation Framework

## Project Overview

This project automates the testing of the Guru99 Bank web application
using Selenium WebDriver and Pytest. It follows the **Page Object Model
(POM)** design pattern to keep automation scripts organized, reusable,
and maintainable.

## Technologies Used

-   Python
-   Selenium WebDriver 4
-   Pytest
-   Page Object Model (POM)
-   Openpyxl
-   Python-dotenv
-   Google Chrome / Microsoft Edge

## Project Structure

``` text
Guru99BankAutomation/
├── Pages/
│   ├── __init__.py
│   ├── LoginPage.py
│   └── HomePage.py
├── Tests/
│   ├── __init__.py
│   ├── test_login.py
│   └── test_home.py
├── Utilities/
│   ├── __init__.py
│   └── utilities.py
├── Output/
│   └── pytest_execution.png
├── conftest.py
├── requirements.txt
├── .env
├── .gitignore
└── TestData.xlsx
```

## Framework Features

-   Page Object Model implementation.
-   Pytest for test execution.
-   Reusable page classes and methods.
-   Test data management using Excel.
-   Openpyxl for reading test data.
-   Environment configuration using `.env`.
-   Pytest fixtures for browser setup and teardown.
-   Support for Chrome and Edge browsers.

## Test Scenarios

  Test Case   Description
  ----------- -----------------------------------------
  TC01        Validate Login Page Title
  TC02        Validate Login Page UI Elements
  TC03        Validate Successful Login
  TC04        Validate Manager Home Page Title
  TC05        Validate Manager and New Customer Links

## Installation and Setup

### 1. Clone the repository

``` bash
git clone https://github.com/sandhya-sandy09/56034598_Sandhya-P_Selenium-Capstone-project.git
```

### 2. Navigate to the project folder

``` bash
cd 56034598_Sandhya-P_Selenium-Capstone-project
```

### 3. Create and activate a virtual environment

``` bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install dependencies

``` bash
python -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root with the following settings:

``` text
URL=https://demo.guru99.com/V4/
BROWSER=Chrome
LOGIN_PAGE_TITLE=Guru99 Bank Home Page
MANAGER_HOME_TITLE=Guru99 Bank Manager HomePage
```

Add valid test credentials to `TestData.xlsx` before running the tests.
Do not commit real credentials or other secrets to GitHub.

## Test Execution

Run all test cases using:

``` bash
python -m pytest Tests -v
```

## Test Execution Results

The test execution screenshot is stored in the `Output` folder.


