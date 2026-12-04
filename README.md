# Atliq HR Assist – Agentic AI System (MCP Server)

## 📌 Project Overview

**Atliq HR Assist** is an AI-powered Human Resource Management System (HRMS) assistant built using the **Model Context Protocol (MCP)**.

The project is designed to simplify and automate common HR operations, such as employee onboarding, employee information retrieval, email communication, and employee equipment requests.

It uses an MCP server to expose HR functionalities as tools and prompts, allowing an AI assistant or MCP-compatible client to interact with the HRMS system.

The project also integrates Gmail SMTP to send emails, making employee communication easier and more efficient.

## 🎯 Project Objectives

The main objectives of this project are:

- Automate employee onboarding activities.
- Add new employees to the HRMS system.
- Retrieve employee details using their names.
- Send welcome emails and other HR-related communications.
- Create tickets for employee requirements such as laptops and ID cards.
- Provide reusable prompts for handling employee onboarding workflows.
- Integrate HR operations with AI assistants through MCP.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Model Context Protocol (MCP)** – Exposes HR functionalities to AI assistants.
- **Gmail SMTP** – Sends email notifications.
- **Python-dotenv** – Manages environment variables and sensitive credentials.
- **Pydantic** – Handles structured data models and validation, where used by the HRMS modules.
- **MCP Tools and Prompts** – Enable AI assistants to interact with HRMS functionalities.

## 🏗️ Project Architecture

The application consists of the following main components:

### 1. MCP Server

The MCP server acts as the communication layer between the AI assistant and the HRMS application.

It is initialized using:

```python
mcp = MCPServer("atliq-hr-assist")
```

The server uses the standard input/output (STDIO) transport to communicate with an MCP-compatible client.

### 2. Employee Management

The Employee Manager handles employee-related operations.

Key functionality:

- Add new employees.
- Generate employee IDs.
- Search employees by name.
- Retrieve employee details.
- Maintain employee and manager information.

### 3. Leave Management

The Leave Manager is initialized to manage employee leave-related services.

### 4. Ticket Management

The Ticket Manager handles employee equipment and purchase requests.

Examples include:

- Laptop requests.
- ID card requests.
- Other employee-related equipment requirements.

### 5. Meeting Management

The Meeting Manager is initialized to support meeting-related HR services.

### 6. Email Integration

The Email Sender component uses Gmail SMTP to send emails.

It supports:

- Sending welcome emails.
- Sending HR notifications.
- Sending email messages to one or more recipients.

Email credentials are loaded securely through environment variables.

## 🔧 MCP Tools Implemented

The following tools are exposed through the MCP server:

| Tool Name | Description |
|---|---|
| `add_employee` | Adds a new employee to the HRMS system. |
| `get_employee_details` | Retrieves employee information using the employee's name. |
| `send_email` | Sends emails using Gmail SMTP. |
| `create_ticket` | Creates tickets for employee equipment and purchase requests. |

### 1. Add Employee

**Tool:** `add_employee`

Adds a new employee to the HRMS system.

Parameters:

- `emp_name` – Employee name.
- `manager_id` – Employee's manager ID.
- `email` – Employee's email address.

The system generates a unique employee ID and stores the employee information.

### 2. Get Employee Details

**Tool:** `get_employee_details`

Retrieves employee information based on the employee's name.

Parameter:

- `name` – Name of the employee.

The tool searches for the employee and returns the available employee details, including employee ID and manager ID.

If no matching employee is found, it raises an error.

### 3. Send Email

**Tool:** `send_email`

Sends emails using the configured Gmail SMTP server.

Parameters:

- `subject` – Email subject.
- `body` – Email content.
- `to_emails` – List of recipient email addresses.

SMTP configuration:

- SMTP Server: `smtp.gmail.com`
- Port: `587`
- Security: TLS

### 4. Create Ticket

**Tool:** `create_ticket`

Creates a ticket for employee equipment or purchase requirements.

Parameters:

- `emp_id` – Employee ID.
- `item` – Requested item, such as a laptop or ID card.
- `reason` – Reason for the request.

The ticket is processed through the Ticket Manager.

## 💬 MCP Prompt

### Onboard New Employee

**Prompt Name:** `Onboard_New_Employee`

This prompt provides a reusable instruction template for employee onboarding.

It accepts:

- `employee_name` – Name of the new employee.
- `manager_name` – Name of the reporting manager.

The prompt instructs the AI assistant to follow these onboarding steps:

1. Add the new employee to the HRMS system.
2. Send a welcome email to the employee with login credentials.
3. Use the email format `employee_name@atliq.com`.
4. Notify the reporting manager about the new employee's onboarding.
5. Raise tickets for a new laptop, ID card, and other necessary equipment.

The prompt helps coordinate multiple HR activities through the available MCP tools.

**Note:** The prompt provides workflow instructions to the AI assistant. The actual operations are carried out through the exposed tools.

## 📧 Email Configuration

The application uses Gmail SMTP for sending emails.

Create a `.env` file in the project root directory and configure the following environment variables:

```env
CB_EMAIL=your_email@gmail.com
CB_EMAIL_PWD=your_gmail_app_password
```

**Important:** For Gmail SMTP authentication, use a Google App Password when required. Do not use or expose your regular Gmail account password.

Ensure that the `.env` file is included in `.gitignore` so that credentials are not uploaded to GitHub.

## 📂 Project Structure

```text
atliq-hr-assist/
│
├── HRMS.py
├── emails.py
├── server.py
├── .env
├── .gitignore
│
├── utils/
│   ├── __init__.py
│   └── seed_services.py
│
└── README.md
```

*Note: Update the file names and folder structure above to match your actual project.*

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd atliq-hr-assist
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate
```

### Step 4: Install Dependencies

Install the required packages:

```bash
pip install mcp python-dotenv
```

Install any additional dependencies used by your HRMS modules.

Alternatively, install all dependencies from your requirements file:

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file and add your Gmail credentials:

```env
CB_EMAIL=your_email@gmail.com
CB_EMAIL_PWD=your_gmail_app_password
```

### Step 6: Run the MCP Server

Run the Python file containing your MCP server implementation:

```bash
python server.py
```

Replace `server.py` with your actual Python filename if it is different.

The server starts using STDIO transport:

```python
if __name__ == "__main__":
    mcp.run(transport="stdio")
```

## 🔄 Employee Onboarding Workflow

The expected employee onboarding workflow is:

1. The AI assistant receives an employee onboarding request.
2. The `Onboard_New_Employee` prompt provides the onboarding instructions.
3. The AI assistant calls `add_employee` to register the employee.
4. The assistant uses `send_email` to send the employee's welcome email.
5. The assistant sends an onboarding notification to the reporting manager.
6. The assistant calls `create_ticket` to raise equipment requests.

This workflow combines multiple HR operations through MCP tools.

## 🔐 Security Considerations

- Store email credentials in environment variables.
- Do not hardcode passwords or API keys in Python files.
- Add `.env` to `.gitignore`.
- Use Gmail App Passwords where required.
- Avoid committing sensitive employee information to public repositories.

## 🚀 Future Enhancements

The project can be extended with additional HR automation capabilities:

- Employee leave application and approval.
- Leave balance checking.
- Meeting scheduling and management.
- Automated employee onboarding workflows.
- Employee document management.
- HR policy and knowledge-base integration using MCP Resources.
- Employee information retrieval using natural language.
- Integration with external HRMS databases.
- Automated reminders and notifications.

## 👨‍💻 Author

**Mahendra Bhimraj Mungase**

GitHub: [Add your GitHub profile URL]

## 📄 License

This project is developed for learning and practical implementation of Agentic AI and Model Context Protocol (MCP) concepts. Add an appropriate open-source license if you intend to distribute the project.