# URL Shortener Project 🔗

This project provides a simple yet highly scalable solution for shortening long URLs. It leverages a unique base-62 encoding scheme to generate concise, human-readable, and virtually inexhaustible short links.

---

## ✨ Features

* **Concise Short Links:** Generates short links with a minimal number of characters.
* **Scalability:** Utilizes a **Base-62 encoding system** to maximize the number of unique URLs possible.
* **Non-Sequential IDs:** Short IDs are generated from **unique random numbers**, preventing users from easily guessing or crawling subsequent URLs.

---

## ⚙️ How It Works

The core challenge in a URL shortener is efficiently generating short, unique, and non-sequential identifiers (IDs) for billions of URLs.

### 1. Unique ID Generation

Instead of assigning sequential decimal numbers (which would be long and easily predictable), the system uses the following strategy:

* A **unique random number** is generated for each new URL. This ensures the short IDs are not sequential, enhancing privacy.
* This random number is then stored and tracked to ensure it is never reused.

### 2. Base-62 Encoding

The system employs a Base-62 system to convert the generated random number into a short, alphanumeric string.

* The Base-62 character set includes all numbers, lowercase, and uppercase letters:
    $$0-9, \ A-Z, \ a-z$$
    This gives a total of **62 unique characters**.
* By converting the large random decimal number to a Base-62 number, we drastically reduce the length of the resulting ID.
* With just **7 characters** ($C$), we can generate $62^7$ unique URLs, which is over **3.5 trillion** short links.

### 3. Redirection

When a user accesses a short URL, such as `mytinyurl.co/1aB2cDe`:

1.  The system decodes the Base-62 ID (`1aB2cDe`) back into its original unique random number.
2.  It looks up this number in the database to retrieve the corresponding original, long URL.
3.  The user is then seamlessly **redirected** to the actual destination.

---
![Homepage](screenshots/home.png)
## 💻 Get Started

Follow these steps to clone and set up the repository on your local machine.

### Prerequisites

Ensure you have **Git** installed on your system.

### Cloning the Repository

1.  Open your terminal or command prompt.
2.  Use the `git clone` command followed by the repository URL:

    ```bash
    https://github.com/shahriarrafsun/my-url-shortener.git   

3.  Navigate into the project directory:

    ```bash
    cd my-url-shortener
