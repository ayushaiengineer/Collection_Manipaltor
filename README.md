
## 📖 Project Overview

The **Student Data Organizer** is a menu-driven console application for managing student records. Every student is stored as a **dictionary**, all students live in a **list**, and the program keeps running in a loop until you choose to exit.

```mermaid
flowchart TD
    A([▶️ Start]) --> B{📋 Menu}
    B -->|1| C[➕ Add Student]
    B -->|2| D[📄 Display All]
    B -->|3| E[✏️ Update]
    B -->|4| F[🗑️ Delete]
    B -->|5| G[📚 Subjects Offered]
    B -->|6| H([🚪 Exit])
    C --> B
    D --> B
    E --> B
    F --> B
    G --> B
```



## 🎯 Objective

- 🧠 Practice core Python: variables, loops, conditions and user input
- 🧩 Use four data structures together, each with its own job
- 🔁 Build a small **CRUD** app (Create, Read, Update, Delete)

| Icon | Structure | Used For |
|:----:|-----------|----------|
| 📋 | **List** | Storing all students |
| 🗃️ | **Dictionary** | Storing one student's details |
| 🔖 | **Set** | Keeping subjects unique (no duplicates) |
| 🔒 | **Tuple** | Fixed info: Student ID + Date of Birth |



## ✨ Features

| Option | Feature | What it does |
|:------:|---------|--------------|
| 1️⃣ | ➕ **Add Student** | Enter ID, name, age, grade, birth date and subjects |
| 2️⃣ | 📄 **Display All Students** | Shows every student's saved details |
| 3️⃣ | ✏️ **Update Information** | Find a student by ID and change their details |
| 4️⃣ | 🗑️ **Delete Student** | Remove a student using the ID |
| 5️⃣ | 📚 **Display Subjects Offered** | Sorted list of all unique subjects |
| 6️⃣ | 🚪 **Exit** | Close the program |



## 🛠️ Technologies Used

| | Technology | Details |
|:-:|------------|---------|
| 🐍 | **Python 3.x** | Main programming language |
| 🔄 | **Loops & Conditions** | `while`, `for`, `if / elif / else` |
| 🧱 | **Data Structures** | list, dict, set, tuple |
| 💻 | **Terminal** | Command-line interface |
| ✍️ | **Any Editor** | VS Code, PyCharm, IDLE |



## 🗂️ Project Structure

```
📁 Student-Data-Organizer/
│
├── 🐍 main.py          
├── 📘 README.md        
└── 📸 output.png
 ```   



## 🚀 How to Run the Project

1. 📥 **Install Python 3** from [python.org]
2. 📂 **Download or clone** this project
3. 🖱️ **Open a terminal** inside the project folder
4. ▶️ **Run the program**
   ```bash
   python main.py
   ```
5. ⌨️ **Type a number (1–6)** and press Enter to use the menu



## 🖥️ Output
![Programer output](output.png) 

## 🏁 Conclusion

This project shows how Python's built-in data structures can work together to build a useful, real-world style application. It builds confidence with loops, conditions, user input and data management. 🎉




## 👤 Author



### 👩‍💻👨‍💻 **Ayush Chand**
`Student Data Organizer — Python Project`

⭐ *If you liked this project, give it a star!* ⭐

