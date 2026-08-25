# 🛒 E-Commerce QA Automation

Automated end-to-end testing framework for the [Automation Exercise](https://automationexercise.com/) e-commerce website using **Python, Selenium WebDriver, and Pytest**.

The project validates important user workflows including website access, product search, login, registration, cart operations, and checkout.

---

## 📌 Project Overview

This project demonstrates web application testing through Selenium WebDriver and Pytest.

The automation suite covers both **positive and negative test scenarios** and uses explicit waits to improve test stability.

### Key Objectives

* Automate repetitive e-commerce test scenarios
* Validate critical user workflows
* Perform functional and UI validation
* Verify positive and negative login scenarios
* Validate shopping cart and checkout functionality
* Generate clear Pytest test results

---

## 🛠️ Tech Stack

| Technology         | Purpose                   |
| ------------------ | ------------------------- |
| Python             | Programming language      |
| Selenium WebDriver | Browser automation        |
| Pytest             | Test framework            |
| Google Chrome      | Test browser              |
| ChromeDriver       | Browser-driver automation |
| Git & GitHub       | Version control           |

---

## 📂 Project Structure

```text
Ecommerce_QA_Automation/
│
├── tests/
│   ├── test_add_to_cart.py
│   ├── test_checkout.py
│   ├── test_homepage.py
│   ├── test_login.py
│   ├── test_login_invalid.py
│   ├── test_product_search.py
│   └── test_registration.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🧪 Automated Test Cases

The project currently contains **7 automated test cases**.

| # | Test Case      | Description                                         | Status   |
| - | -------------- | --------------------------------------------------- | -------- |
| 1 | Homepage Test  | Verifies that the website opens successfully        | ✅ Passed |
| 2 | Product Search | Searches for a product and verifies the result      | ✅ Passed |
| 3 | Add to Cart    | Adds a product to the shopping cart                 | ✅ Passed |
| 4 | Checkout       | Verifies cart contents and checkout flow            | ✅ Passed |
| 5 | Valid Login    | Verifies successful user login                      | ✅ Passed |
| 6 | Invalid Login  | Verifies incorrect credentials error message        | ✅ Passed |
| 7 | Registration   | Creates and verifies a new account, then deletes it | ✅ Passed |

---

## 🔍 Test Coverage

### 1. Homepage

* Opens Automation Exercise
* Verifies the website loads successfully

### 2. Product Search

* Opens the products page
* Searches for **Blue Top**
* Verifies that the product is displayed

### 3. Add to Cart

* Finds the **Blue Top**
* Adds the product to the cart
* Opens the cart
* Verifies the product is present

### 4. Checkout

* Verifies cart contents
* Validates product price
* Validates quantity
* Validates total price
* Verifies checkout flow

### 5. Valid Login

* Opens Signup/Login page
* Enters registered email
* Enters password
* Clicks Login
* Verifies:

```text
Logged in as <username>
```

### 6. Invalid Login

* Opens Signup/Login page
* Enters invalid email
* Enters incorrect password
* Verifies:

```text
Your email or password is incorrect!
```

### 7. Registration

* Opens Signup/Login
* Creates a unique test email
* Enters account information
* Creates the account
* Verifies account creation
* Verifies logged-in user
* Deletes the test account
* Verifies account deletion

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Ecommerce_QA_Automation.git
```

### 2. Navigate to the project

```bash
cd Ecommerce_QA_Automation
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Tests

### Run all tests

```bash
pytest -v -p no:cacheprovider
```

### Run a specific test

```bash
pytest -v tests/test_login.py -p no:cacheprovider
```

### Run login tests

```bash
pytest -v tests/test_login.py tests/test_login_invalid.py -p no:cacheprovider
```

### Check collected tests

```bash
pytest --collect-only -q
```

---

## 📊 Test Execution Result

Latest complete test execution:

```text
============================= test session starts =============================

collected 7 items

tests/test_add_to_cart.py::test_add_product_to_cart PASSED
tests/test_checkout.py::test_checkout PASSED
tests/test_homepage.py::test_open_website PASSED
tests/test_login.py::test_valid_login PASSED
tests/test_login_invalid.py::test_invalid_login PASSED
tests/test_product_search.py::test_product_search PASSED
tests/test_registration.py::test_registration PASSED

============================== 7 passed ==============================

7 passed in 133.53s (0:02:13)
```

### ✅ Final Result

**7/7 test cases passed successfully**

---

## 🧰 Selenium Features Used

The project uses several Selenium automation techniques:

* `webdriver.Chrome()`
* CSS selectors
* XPath locators
* Link text locators
* Explicit waits
* `WebDriverWait`
* `ExpectedConditions`
* Browser navigation
* Element interaction
* JavaScript click
* Text verification
* URL verification

Example:

```python
wait.until(
    EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "input[data-qa='login-email']")
    )
)
```

---

## ⏱️ Test Stability

The framework uses **explicit waits** instead of relying only on fixed delays.

For example:

```python
WebDriverWait(driver, 20)
```

This helps Selenium wait for elements to become available before interacting with them.

---

## 🎯 Skills Demonstrated

This project demonstrates practical experience with:

* Software Testing
* Functional Testing
* End-to-End Testing
* UI Testing
* Test Automation
* Selenium WebDriver
* Python
* Pytest
* XPath
* CSS Selectors
* Explicit Waits
* Positive Testing
* Negative Testing
* Test Validation
* Test Execution
* Debugging

---

## 🚀 Future Improvements

Potential improvements for future versions:

* Page Object Model (POM)
* Pytest fixtures
* Reusable browser setup
* Automated screenshots on test failure
* HTML test reports
* Logging
* Data-driven testing
* Parameterized tests
* Configuration files
* CI/CD integration with GitHub Actions

---

## 🌐 Application Under Test

**Automation Exercise**

https://automationexercise.com/

This project is intended for learning and demonstrating web automation testing skills.

---

## 👩‍💻 Author

**Divya S**

Python | Selenium | Pytest | QA Automation | Data Analytics

GitHub:
https://github.com/Divya-S4

LinkedIn:
https://www.linkedin.com/in/divya-s200204/

---

## ⭐ Project Highlights

* ✅ 7 automated test cases
* ✅ Positive and negative test scenarios
* ✅ End-to-end e-commerce workflows
* ✅ Selenium WebDriver automation
* ✅ Python + Pytest framework
* ✅ Explicit wait implementation
* ✅ **7/7 tests passing**
* ✅ Complete registration → login → product → cart → checkout coverage
