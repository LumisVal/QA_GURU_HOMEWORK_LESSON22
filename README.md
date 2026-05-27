# QA GURU Mobile Automation Project

Автоматизированные UI-тесты мобильных приложений с использованием Appium, Selene, Pytest, BrowserStack, Jenkins и Allure Report.

## Technology Stack

- Python 3.12
- Pytest
- Selene
- Appium
- BrowserStack
- Jenkins
- Allure Report
- GitHub
- Pydantic Settings

---

## Project Structure

```bash
QA_GURU_HOMEWORK_LESSON22/
│
├── config/
│   └── settings.py
│
├── pages/
│   └── search_page.py
│
├── tests/
│   ├── test_wikipedia_android.py
│   └── test_wikipedia_ios.py
│
├── utils/
│   └── attachments.py
│
├── .env.example
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## Test Coverage

### Android
- Search article in Wikipedia
- Open article from search results

### iOS
- Interaction with BrowserStack sample application
- Input text validation
- Navigation between screens

---

## Setup

### Clone repository

```bash
git clone https://github.com/LumisVal/QA_GURU_HOMEWORK_LESSON22.git
cd QA_GURU_HOMEWORK_LESSON22
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### Configure environment variables

Create `.env` file:

```env
BROWSERSTACK_USER=your_user
BROWSERSTACK_KEY=your_key
BROWSERSTACK_URL=https://hub.browserstack.com/wd/hub

ANDROID_APP=bs://your_android_app_id
ANDROID_DEVICE=Google Pixel 7
ANDROID_OS_VERSION=13.0

IOS_APP=bs://your_ios_app_id
IOS_DEVICE=iPhone 14
IOS_OS_VERSION=16
```

---

## Run Tests

### Android

```bash
pytest tests/test_wikipedia_android.py
```

### iOS

```bash
pytest tests/test_wikipedia_ios.py
```

### All tests

```bash
pytest tests
```

---

## Allure Report

Generate report:

```bash
pytest tests --alluredir=allure-results
```

Open report:

```bash
allure serve allure-results
```

---

## BrowserStack Integration

Tests are executed remotely on real mobile devices in BrowserStack cloud.

Configured devices:

### Android
- Google Pixel 7
- Android 13

### iOS
- iPhone 14
- iOS 16

---

## Jenkins CI/CD

Project integrated with Jenkins pipeline.

Automation flow:

1. Jenkins pulls source code from GitHub
2. Installs dependencies
3. Runs mobile UI tests
4. Executes tests on BrowserStack
5. Generates Allure Report
6. Publishes test results

Build command:

```bash
pip install -r requirements.txt
pytest tests -v --alluredir=allure-results
```

---

## Reporting

Implemented Allure reporting with:

- test steps
- screenshots
- logs
- execution history
- failed test diagnostics

---

## Author

Leonid Chaliy
QA Automation Engineer