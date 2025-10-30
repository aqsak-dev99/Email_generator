
<img width="124" height="124" alt="logo copy 2" src="https://github.com/user-attachments/assets/9232923e-6781-4b60-aec9-efc6c6962cff" />



# 📨 Smart Email Generator

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![OS](https://img.shields.io/badge/OS-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![Status](https://img.shields.io/badge/Build-Passing-brightgreen)
![Last Commit](https://img.shields.io/github/last-commit/yourusername/email-generator)
![Repo Size](https://img.shields.io/github/repo-size/yourusername/email-generator)

---

### ✨ Overview

**Smart Email Generator** is a lightweight Python automation script that dynamically creates professional, friendly, or follow-up emails from pre-built templates.  
It automatically inserts the sender, recipient, date, and custom purpose into ready-to-send email drafts — perfect for freelancers, managers, and developers who send recurring outreach messages.

---

### 🚀 Features

- 🧠 **Template-Driven:** Supports multiple tone styles (`professional`, `friendly`, `follow_up`)  
- ⚙️ **Auto-Fill Data:** Automatically includes today’s date and sender email  
- 🗂️ **Custom Placeholders:** Fill in names, company, purpose, and more  
- 💾 **Output Ready:** Saves each generated email in the `output/` directory  
- 🔒 **Simple & Safe:** Uses plain-text templates — no external dependencies  

---

### 🧩 Folder Structure

email-generator/
│
├── templates/
│ ├── professional.txt
│ ├── friendly.txt
│ └── follow_up.txt
│
├── output/
│ └── generated_email.txt
│
├── main.py
└── README.md

Screenshots:

<img width="512" height="165" alt="Screenshot 2025-10-30 at 4 04 08 AM" src="https://github.com/user-attachments/assets/e1468dad-ce31-4c76-8193-9ef6969add3d" />

<img width="266" height="203" alt="Screenshot 2025-10-30 at 4 05 41 AM" src="https://github.com/user-attachments/assets/361327a5-ba39-49e9-abea-e03c7263b809" />



---

### ⚡ Usage

#### 1️⃣ Clone the repository
```bash
git clone https://github.com/yourusername/email-generator.git
cd email-generator
2️⃣ Prepare your templates
Each template uses placeholders wrapped in {}.
Example – templates/professional.txt:

css
Copy code
Subject: Meeting Request - {purpose}

Dear {recipient},

I hope this message finds you well. I’d like to {purpose}.

Best regards,  
{sender}  
{sender_email}  
{company}
3️⃣ Run the script
bash
Copy code
python main.py
4️⃣ Customize call in main.py
Change the parameters inside:

python
Copy code
generate_email(
    template_name="professional",
    recipient="Mr. John Smith",
    sender="Jane Doe",
    company="Acme Corp",
    purpose="discuss the new project timeline"
)
Generated email will appear in:

bash
Copy code
output/generated_email.txt
🧰 Requirements
Python 3.9+

No external packages required (pure standard library!)

🧑‍💻 Example Output
vbnet
Copy code
==================================================
Subject: Meeting Request - discuss the new project timeline

Dear Mr. John Smith,

I hope this message finds you well. I’d like to discuss the new project timeline.

Best regards,  
Jane Doe  
jane.doe@acmecorp.com  
Acme Corp
==================================================
📜 License
This project is licensed under the MIT License.

