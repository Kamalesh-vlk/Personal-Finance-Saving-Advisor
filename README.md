

# 💰 Personal Finance & Savings Advisor (INR)


An AI-powered personal finance assistant that analyzes your monthly expenses in **₹ Indian Rupees** and generates a tailored savings and investment plan using Cohere LLMs and CrewAI agents.

---
## 📄 Overview

This project uses **Cohere’s Command-R+ model** via **CrewAI agents** to help users understand their spending habits and plan realistic savings & investments. The AI:

1. Analyzes monthly expenses.
2. Categorizes spending into meaningful groups.
3. Identifies top spending categories.
4. Suggests cost-cutting opportunities.
5. Creates a monthly savings and investment plan tailored to user goals.

---

## ✨ Features

* 🧠 Multi-agent AI system: separate agents for **expense analysis** and **savings & investment planning**.
* 📑 Generates **detailed, actionable reports** in Markdown.
* 💻 User-friendly **Streamlit interface** for input and output.
* 📱 Full-width, responsive layout optimized for all screens.
* 💡 Provides suggestions for realistic savings and diversified investments.

---

## 🛠️ Tech Stack

* **Python 3.10+**
* **Streamlit** for interactive UI
* **CrewAI** for multi-agent orchestration
* **Cohere API** for LLM processing
* **python-decouple** for environment variable management

---

## ⚡ Setup environment variables:
   Create a `.env` file in the root directory:

```env
COHERE_API_KEY=your_cohere_api_key_here
```

---

## 🚀 Usage

1. Run the Streamlit app:

```bash
streamlit run psmain.py
```

2. Input your details:

* **Month of analysis**
* **Expenses** (formatted in ₹, one per line)

3. Click **🔍 Analyze & Plan** to generate:

* Categorized expense report
* Personalized savings & investment plan

---

## 💡 Sample Input & Output

### Sample Input

```
Month: August 2025

Expenses:
Salary: +₹120000
Rent: ₹25000
Groceries: ₹8200
Dining Out: ₹3500
Transport: ₹1800
Fuel: ₹3200
Electricity Bill: ₹2400
Internet: ₹900
Netflix Subscription: ₹649
Gym Membership: ₹1500
Shopping: ₹4200
Insurance Premium: ₹3000
Miscellaneous: ₹1600
```

### Sample Output

**Expense Analysis**

* Categorized spending: Housing, Food, Utilities, Entertainment, Transport, Miscellaneous
* Top 3 spending categories: Rent, Groceries, Shopping
* Cost-cutting suggestions: Reduce dining out and shopping expenses by 20%

**Savings & Investment Plan**

* Suggested budget split: Needs 50%, Wants 20%, Savings/Investments 30%
* Investment recommendations:

  * Emergency Fund: ₹36000/month
  * Mutual Funds (Moderate risk): ₹15000/month
  * Stocks (High growth, moderate risk): ₹10000/month

> All outputs are structured in Markdown and optimized for clarity.

---

## 🖼️ Screenshots

<img width="1366" height="560" alt="Screenshot (26)" src="https://github.com/user-attachments/assets/68310814-4622-4b80-92ee-14f140a6afcf" />
<img width="1366" height="410" alt="Screenshot (27)" src="https://github.com/user-attachments/assets/9caba616-5969-43ee-b789-a668dc10a9e5" />
<img width="1366" height="440" alt="Screenshot (30)" src="https://github.com/user-attachments/assets/b3f90c3e-e3c5-4244-8db9-aae36b7aff95" />
<img width="1366" height="414" alt="Screenshot (31)" src="https://github.com/user-attachments/assets/f43d27c8-0515-4263-b0c6-c001db598bbb" />
<img width="1366" height="326" alt="Screenshot (32)" src="https://github.com/user-attachments/assets/6830bdc5-a468-491f-a3e3-598f3ff0bab8" />
<img width="1366" height="311" alt="Screenshot (33)" src="https://github.com/user-attachments/assets/b83aa8f8-fde0-4483-ace0-064f40e63e78" />


---

