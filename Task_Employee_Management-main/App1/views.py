from django.shortcuts import render
from django.http import Http404

# Employee dataset stored in views.py without using a database
employees = [
    {
        "id": 101,
        "name": "Prashi Jain",
        "department": "Engineering",
        "designation": "Senior Software Engineer",
        "salary": 65000,
        "experience": "6 Years",
        "city": "New York",
        "profile_image": "images/emp1.svg",
        "status": "Active",
    },
    {
        "id": 102,
        "name": "Rishab Viswakarma",
        "department": "Human Resources",
        "designation": "HR Manager",
        "salary": 52000,
        "experience": "5 Years",
        "city": "Chicago",
        "profile_image": "images/emp5.svg",
        "status": "Active",
    },
    {
        "id": 103,
        "name": "Pankaj Sharma",
        "department": "Engineering",
        "designation": "Python Developer",
        "salary": 38000,
        "experience": "3 Years",
        "city": "San Francisco",
        "profile_image": "images/emp3.svg",
        "status": "Active",
    },
    {
        "id": 104,
        "name": "Vikash Thakur",
        "department": "Marketing",
        "designation": "Marketing Specialist",
        "salary": 34000,
        "experience": "2.5 Years",
        "city": "Boston",
        "profile_image": "images/emp4.svg",
        "status": "On Leave",
    },
    {
        "id": 105,
        "name": "Kartik Raikwar",
        "department": "Finance",
        "designation": "Junior Financial Analyst",
        "salary": 28000,
        "experience": "1 Year",
        "city": "Austin",
        "profile_image": "images/emp5.svg",
        "status": "Active",
    },
    {
        "id": 106,
        "name": "Sarah Tendulkar",
        "department": "Customer Support",
        "designation": "Support Associate",
        "salary": 24000,
        "experience": "1.5 Years",
        "city": "Seattle",
        "profile_image": "images/emp6.svg",
        "status": "Active",
    },
]


def get_salary_level(salary):
    """
    Bonus Logic:
    Salary >= 50000 -> Senior Level
    Salary >= 30000 -> Mid Level
    Salary < 30000 -> Junior Level
    """
    if salary >= 50000:
        return "Senior Level"
    elif salary >= 30000:
        return "Mid Level"
    else:
        return "Junior Level"


def get_all_employees():
    """Returns a list of employee dictionaries enriched with salary level."""
    enriched_list = []
    for emp in employees:
        emp_data = emp.copy()
        emp_data["salary_level"] = get_salary_level(emp["salary"])
        enriched_list.append(emp_data)
    return enriched_list


def home(request):
    """Home page view showing overview statistics and recent employees."""
    all_employees = get_all_employees()
    total_count = len(all_employees)
    departments = len(set(emp["department"] for emp in all_employees))
    active_count = len([emp for emp in all_employees if emp["status"].lower() == "active"])

    context = {
        "title": "Home",
        "total_count": total_count,
        "department_count": departments,
        "active_count": active_count,
        "recent_employees": all_employees[:3],
    }
    return render(request, "home.html", context)


def employee_list(request):
    """Employee list page view displaying all employees as cards."""
    all_employees = get_all_employees()
    
    # Optional department filter
    selected_dept = request.GET.get("department", "").strip()
    if selected_dept:
        filtered_employees = [e for e in all_employees if e["department"].lower() == selected_dept.lower()]
    else:
        filtered_employees = all_employees

    departments = sorted(list(set(emp["department"] for emp in all_employees)))

    context = {
        "title": "Employee List",
        "employees": filtered_employees,
        "departments": departments,
        "selected_dept": selected_dept,
    }
    return render(request, "employee_list.html", context)


def employee_details(request, emp_id):
    """Dynamic view for finding and displaying single employee details by ID."""
    selected_employee = None
    for emp in employees:
        if emp["id"] == emp_id:
            selected_employee = emp.copy()
            selected_employee["salary_level"] = get_salary_level(emp["salary"])
            break

    if not selected_employee:
        raise Http404(f"Employee with ID {emp_id} does not exist.")

    context = {
        "title": f"Details - {selected_employee['name']}",
        "employee": selected_employee,
    }
    return render(request, "employee_details.html", context)


def about(request):
    """About page view with system overview."""
    context = {
        "title": "About Us",
    }
    return render(request, "about.html", context)


def contact(request):
    """Contact page view with contact form and information."""
    success_message = None
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        if name and email and message:
            success_message = f"Thank you, {name}! Your message has been received."

    context = {
        "title": "Contact Us",
        "success_message": success_message,
    }
    return render(request, "contact.html", context)
