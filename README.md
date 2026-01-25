# 🇵🇱 Przeglądarka Aktów Prawnych (Polish Law Viewer)

![Python](https://img.shields.io/badge/Python-3.13%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)

A desktop application designed to streamline the search and retrieval of Polish parliamentary acts and legal regulations. Built with a modern UI, it interacts directly with the official Sejm API to provide up-to-date legal status information.

---

## ✨ Key Features

- **Advanced Search:** Filter laws by **Year**, **Keywords** (in the title), and **Legal Status** (Active/Expired).
- **Direct API Integration:** Real-time data fetching from the official API (`api.sejm.gov.pl`).
- **Native PDF Integration:** Open full legal documents directly in your OS's default PDF viewer for convenient reading and editing.
- **Pagination:** Easily navigate through large datasets of legal acts.
- **Modern UI:** Clean and dark-themed interface built with `customtkinter`, inspired by the `shadcn/ui` color palette.

## 🛠️ Tech Stack

- **Language:** Python
- **GUI Framework:** [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)
- **Data Source:** [Sejm RP API](https://api.sejm.gov.pl)
- **Code Quality:**
  - [Ruff](https://github.com/astral-sh/ruff) - Fast linting and formatting to ensure code consistency.
  - [pytest-cov](https://pypi.org/project/pytest-cov/) - For testing and code coverage metrics.

## 🚀 Installation & Setup

1.  **Clone the repository**

    ```bash
    git clone [https://github.com/qwertyGhoulzxc/przegladarka-aktow-prawnych.git](https://github.com/qwertyGhoulzxc/przegladarka-aktow-prawnych.git)
    cd przegladarka-aktow-prawnych
    ```

2.  **Create a virtual environment (optional but recommended)**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application**
    ```bash
    python main.py
    ```

## 🧪 Development

To check code coverage and run tests:

```bash
pytest --cov=.
```
