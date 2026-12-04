from HRMS import *
#from mcp.server.fastmcp import MCPServer
from mcp.server.mcpserver import MCPServer
from HRMS import *
from utils import seed_services
from typing import Dict, List, Optional
from emails import EmailSender
import os
from dotenv import load_dotenv

load_dotenv()

email_sender = EmailSender(
        smtp_server="smtp.gmail.com",
        port=587,
        username=os.getenv("CB_EMAIL"),
        password=os.getenv("CB_EMAIL_PWD"),
        use_tls=True
    )

# MCP server
mcp = MCPServer("atliq-hr-assist")

employee_manager = EmployeeManager()
leave_manager = LeaveManager()
ticket_manager = TicketManager()
meeting_manager=MeetingManager()

seed_services(employee_manager,leave_manager, meeting_manager, ticket_manager)


# MCP will have three things below
# tools
# Resources (knowledge)
# prompts

@mcp.tool()
def add_employee(emp_name:str,manager_id:str,email:str) -> str:
    """
        Add a new employee to the HRMS system.
        :param emp_name: Employee name
        :param manager_id: Manager ID (optional)
        :return: Confirmation message
    """
    emp =EmployeeCreate(
        emp_id=employee_manager.get_next_emp_id(),
        name=emp_name,
        manager_id=manager_id,
        email=email)
    employee_manager.add_employee(emp)
    return f"Employee {emp_name} added sucessfully."

@mcp.tool()
def get_employee_details(name:str) -> Dict[str, str]:
    """
        Get employee details by name.
        :param name: Name of the employee
        :return: Employee ID and manager ID
    """
    matchs = employee_manager.search_employee_by_name(name)
    if len(matchs) == 0:
        raise ValueError(f"No employee found matching '{name}'.")

    emp_id = matchs[0]
    return employee_manager.get_employee_details(emp_id)

@mcp.tool()
def send_email(subject:str,body:str,to_emails:List[str]) -> str:
    email_sender.send_email(
        subject=subject,
        body=body,
        to_emails=to_emails,
        from_email=email_sender.username
    )
    return f"Email sent sucessfully."

@mcp.tool()
def create_ticket(emp_id: str,item:str, reason: str)-> str:
    """
        Create a ticket for buying required items for an employee.
        :param emp_id: Employee ID
        :param item: Item requested (Laptop, ID Card, etc.)
        :param reason: Reason for the request
        :return: Confirmation message
    """
    ticket_request = TicketCreate(emp_id=emp_id, item=item, reason=reason)
    return ticket_manager.create_ticket(ticket_request)

@mcp.prompt("Onboard_New_Employee")
def onboard_new_employee(employee_name: str, manager_name: str):
    return f"""Onboard a new employee with the following details:
    - Name: {employee_name}
    - Manager Name: {manager_name}
    Steps to follow:
    - Add the employee to the HRMS system.
    - Send a welcome email to the employee with their login credentials. (Format: employee_name@atliq.com)
    - Notify the manager about the new employee's onboarding.
    - Raise tickets for a new laptop, id card, and other necessary equipment.
    """

if __name__ == "__main__":
    mcp.run(transport="stdio")