\# SauceDemo – End-to-End QA Automation Project



\## Project Overview

A beginner-level QA portfolio project demonstrating manual testing, UI automation, API testing practice, and SQL testing practice using the SauceDemo demo e-commerce application.



The UI automation suite is developed using Python, Selenium WebDriver, and Pytest.



\## Tools \& Technologies

\- Python

\- Selenium WebDriver

\- Pytest

\- Pytest HTML Reports

\- SQL

\- Postman

\- Microsoft Excel

\- Git and GitHub



\## Testing Scope



\### Manual Testing

\- Login and authentication

\- Product listing and sorting

\- Add and remove products from cart

\- Checkout form validation

\- Order confirmation

\- Logout and session behaviour



\### UI Automation Testing

\- Login page visibility

\- Valid and invalid login

\- Empty login validation

\- Locked-out user validation

\- Add and remove products

\- Checkout validation

\- Complete demo order workflow



\### API and SQL Practice

Separate API and SQL practice exercises were completed as part of this QA learning project. They are practice activities and are not represented as direct integrations with SauceDemo's backend.



\## Automation Framework Structure



```text

SauceDemo\_Automation/

│

├── pages/

│   ├── \_\_init\_\_.py

│   ├── login\_page.py

│   ├── products\_page.py

│   └── checkout\_page.py

│

├── tests/

│   ├── test\_login.py

│   ├── test\_products.py

│   └── test\_checkout.py

│

├── reports/

│   └── report.html

│

├── conftest.py

├── requirements.txt

├── pytest.ini

├── .gitignore

└── README.md

```



\## How to Run the Project



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### 2. Install dependencies



```bash

pip install -r requirements.txt

```



\### 3. Run all automation tests



```bash

python -m pytest tests -v

```



\### 4. Generate an HTML report



```bash

python -m pytest tests -v --html=reports/report.html --self-contained-html

```



\## Test Execution Results



\- Total automated test cases: 9

\- Passed: 9

\- Failed: 0



The results reflect the latest successful local test execution.



\## Application Under Test



https://www.saucedemo.com/



This is a publicly available demo application. Synthetic test data was used. No real customer information or payment transactions were involved.



\## Disclaimer



This is an independent educational portfolio project created to demonstrate foundational QA and test automation skills.

