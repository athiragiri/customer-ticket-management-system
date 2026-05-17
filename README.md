A simple web-based ticket management system built with Flask and SQLite.
Users can create support tickets, track status, search issues, and view analytics via a dashboard.

**Features:**
1. Create support tickets (name, category, issue)
2. Track ticket status:OpenIn, Progress,Resolved
3. Update ticket status
4. Search tickets by name
5. Displays total tickets, status breakdown and resolution time tracking
6. Visual analytics using Chart.js
7. Lightweight SQLite database 

**Tech Stack**
Backend: Flask (Python)
Database: SQLite
Frontend: HTML, CSS (basic), Jinja2 templates
Charts: Chart.js

**Installation & Setup:**
1. Clone the project: git clone https://github.com/your-username/ticket-system.git
2. Create virtual environment: python -m venv venv, venv\Scripts\activate
3. Mac/Linux: source venv/bin/activate
4. Install dependencies: pip install flask
5. Run the app: python app.py
6. Open in browser: http://127.0.0.1:5000/

**The homepage includes:**
1. Total tickets count
2. Open tickets
3. In-progress tickets
4. Resolved tickets
5. Pie chart visualization using Chart.js
6. Search Feature : Search tickets by customer name and displays status and details.

**Screenshots:**

**Dashboard overview , after adding data:**
<img width="1800" height="1031" alt="customer-ticket" src="https://github.com/user-attachments/assets/9df50a67-c4cf-4534-95e5-978cd87d7eb7" />

**Searching a customer and displaying the details of his ticket:**
<img width="1792" height="655" alt="image" src="https://github.com/user-attachments/assets/83f8fd25-dd52-4400-a36c-c90cfeea06b5" />




