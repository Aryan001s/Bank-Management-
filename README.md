<div align="center">
 
# 🏦 Bank Management System
 
**A simple, menu-driven banking application for the terminal.**
 
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Command%20Line-black?style=for-the-badge&logo=gnubash&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-None-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)
 
[Features](#-features) • [Getting Started](#-getting-started) • [Flow](#-program-flow) • [Demo Credentials](#-demo-credentials) • [Roadmap](#-roadmap)
 
</div>
 
---
 
## 📖 Overview
 
The **Bank Management System** is a command-line application written in Python that simulates basic banking operations. Existing users can log in with their account number and PIN, while new users can open an account. Once logged in, a user can **deposit**, **withdraw**, **change their PIN** and **check their balance**.
 
## ✨ Features
 
| | Feature |
|---|---|
| 🔐 | Login with name, account number (last 6 digits) and PIN |
| 🆕 | New account registration with an auto-generated 6-digit account number |
| 📱 | Phone number validation (exactly 10 digits) |
| 💵 | Credit (deposit) money |
| 💸 | Debit (withdraw) money with insufficient balance and invalid amount checks |
| 🔑 | Change PIN with confirmation |
| 📊 | Check balance at any time |
| 📦 | Zero dependencies, uses only Python's built-in `random` module |
 
## 🚀 Getting Started
 
**Requirements:** Python 3.x (no external libraries needed)
 
```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/<your-repo-name>.git
 
# 2. Move into the project folder
cd <your-repo-name>
 
# 3. Run the program
python Bank_management.py
```
 
## 🧪 Demo Credentials
 
This project is a learning demo, so a few accounts are built in for testing:
 
| Item | Valid Values |
|------|--------------|
| Account number (last 6 digits) | `654432` or `123456` |
| PIN | `11111` or `123123` |
 
## 🧭 Program Flow
 
```mermaid
flowchart TD
    A([🏠 Home Page]) -->|1 · Existing user| B[🔐 Enter name, account no. and PIN]
    A -->|2 · New user| C[🆕 Enter name, PIN and phone number]
    C --> D([✅ Account created with a 6-digit number])
    B --> E{{📋 Main Menu}}
    E -->|101| F[💵 Credit]
    E -->|102| G[💸 Debit]
    E -->|103| H[🔑 Change PIN]
    E -->|104| I[📊 Check Balance]
    E -->|105| J([👋 Exit])
    F --> E
    G --> E
    H --> E
    I --> E
```
 
### Main Menu Options
 
| Option | Action | Description |
|:------:|--------|-------------|
| `101` | 💵 Credit | Deposit an amount and view the new balance |
| `102` | 💸 Debit | Withdraw an amount, only if it is positive and within the balance |
| `103` | 🔑 Change PIN | Verify the existing PIN, then enter and confirm a new one |
| `104` | 📊 Check Balance | Display the current balance |
| `105` | 👋 Exit | End the session |
 
## 🖥️ Sample Output
 
```text
Home Page
Press 1 if you are an existing user
Press 2 if you are a new user
Enter the option: 1
Enter your name as per your account: Rahul
Enter the account number (last six digits): 123456
Welcome
Account Approved
Enter the PIN: 11111
The PIN Verified Successfully
 
Main Menu
Enter 101 for Credit
Enter 102 for Debit
Enter 103 for Change PIN
Enter 104 for Check Balance
Enter 105 for Exit
Enter the Value: 101
Credit
Enter the money you want to Deposit: 5000
The new balance is: 2035010
```
 
## 🧩 Project Structure
 
| Function | Description |
|----------|-------------|
| `home_page()` | 🏠 Handles login for existing users and registration for new users |
| `main_menu()` | 📋 Runs the banking menu in a loop until the user exits |
 
> The commented-out code at the top of `Bank_management.py` is an earlier draft of the same program. The working version is the code below it.
 
## 🗺️ Roadmap
 
- [ ] Allow newly created accounts to log in (they are currently stored in memory but not checked at login)
- [ ] Use each account's own balance instead of the fixed starting balance
- [ ] Actually save the new PIN after a successful PIN change
- [ ] Validate numeric input so the program does not crash on text entries
- [ ] Hide PIN entry using Python's `getpass` module
- [ ] Persist accounts and transactions in a file or database
- [ ] Add a transaction history and mini statement
 
## 🤝 Contributing
 
Contributions are welcome! 🎉
 
1. 🍴 Fork the repository
2. 🌿 Create a feature branch
3. 💾 Commit your changes
4. 📬 Open a pull request
 
## 📄 License
 
Released under the [MIT License](LICENSE).
 
<div align="center">
 
⭐ If you found this project useful, please consider giving it a star! ⭐
 
</div>
 
