from django.test import TestCase, Client
from django.urls import reverse
from App1.views import get_salary_level, employees


class EmployeeManagementTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_bonus_salary_classification(self):
        """Test bonus logic for salary levels."""
        self.assertEqual(get_salary_level(65000), "Senior Level")
        self.assertEqual(get_salary_level(50000), "Senior Level")
        self.assertEqual(get_salary_level(49999), "Mid Level")
        self.assertEqual(get_salary_level(30000), "Mid Level")
        self.assertEqual(get_salary_level(29999), "Junior Level")
        self.assertEqual(get_salary_level(15000), "Junior Level")

    def test_home_page(self):
        """Test that the home page returns 200 and loads correct template."""
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home.html")
        self.assertContains(response, "Employee Management Portal")
        self.assertContains(response, "Total Employees")

    def test_employee_list_page(self):
        """Test that the employee directory loads and displays all employees."""
        response = self.client.get(reverse("employee_list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "employee_list.html")
        for emp in employees:
            self.assertContains(response, emp["name"])
            self.assertContains(response, str(emp["id"]))

    def test_employee_details_page_valid(self):
        """Test dynamic URL for valid employee details."""
        response = self.client.get(reverse("employee_details", kwargs={"emp_id": 101}))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "employee_details.html")
        self.assertContains(response, "John Doe")
        self.assertContains(response, "Senior Level")
        self.assertContains(response, "Engineering")

    def test_employee_details_page_invalid(self):
        """Test that non-existent employee ID returns 404."""
        response = self.client.get(reverse("employee_details", kwargs={"emp_id": 999}))
        self.assertEqual(response.status_code, 404)

    def test_about_page(self):
        """Test about page renders properly."""
        response = self.client.get(reverse("about"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "about.html")
        self.assertContains(response, "About the Project")

    def test_contact_page_get_and_post(self):
        """Test contact page GET and POST requests."""
        response = self.client.get(reverse("contact"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "contact.html")

        # Test POST
        post_response = self.client.post(reverse("contact"), {
            "name": "Alice Smith",
            "email": "alice@example.com",
            "subject": "Inquiry",
            "message": "Hello, need info."
        })
        self.assertEqual(post_response.status_code, 200)
        self.assertContains(post_response, "Thank you, Alice Smith!")
