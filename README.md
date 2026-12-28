# Eye Donation Management System

A beginner-friendly academic project using **HTML, CSS, Python (Flask), and MySQL**.

## Features
- Home page
- Donor registration form
- Save donor information to MySQL
- View donor records
- Delete donor records
- Basic input validation

## Requirements
- Python 3.10+
- MySQL Server
- VS Code (recommended)

## Setup in VS Code (Windows)

1. Extract the ZIP file and open the `Eye_Donation_Management_System` folder in VS Code.
2. Open the VS Code terminal: **Terminal → New Terminal**.
3. Create a virtual environment:

   ```bash
   py -m venv venv
   ```

4. Activate it:

   ```bash
   .\\venv\\Scripts\\activate
   ```

5. Install required packages:

   ```bash
   pip install -r requirements.txt
   ```

6. Open MySQL Workbench (or MySQL command line), run all commands from `database.sql`.
7. Open `config.py` and replace `YOUR_MYSQL_PASSWORD` with your MySQL root password.
8. Start the project:

   ```bash
   python app.py
   ```

9. Open this address in your browser: `http://127.0.0.1:5000`

## Important
- This is a learning/demo project, not a production healthcare system.
- Use fictional sample data only. Do not enter real patient or donor medical information.
- Change the demo Flask secret key before any deployment.
- The project does not make medical eligibility decisions or arrange actual eye donation.
