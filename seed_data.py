import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'coursera_site.settings')
django.setup()

from courses.models import Course

SAMPLE_COURSES = [
    {
        'title': 'Python for Data Science and Analytics',
        'category': 'Data Science',
        'instructor': 'Dr. Ananya Sharma',
        'partner': 'DataCraft Institute',
        'level': 'Beginner',
        'duration_weeks': 6,
        'rating': '4.8',
        'students_enrolled': 48200,
        'image_name': 'images/course_data_science.svg',
        'description': 'Build a strong foundation in Python programming, data cleaning, exploratory analysis, and clear visual storytelling using real datasets.',
        'syllabus': 'Week 1: Python Fundamentals and Control Flow\nWeek 2: Lists, Dictionaries, and Functions\nWeek 3: Working with Tabular Data\nWeek 4: Data Cleaning and Filtering\nWeek 5: Summary Metrics and Visual Charts\nWeek 6: Guided Capstone Analysis Project',
    },
    {
        'title': 'Full-Stack Web Development with Django',
        'category': 'Web Development',
        'instructor': 'Prof. Rohan Mehta',
        'partner': 'TechVarsity',
        'level': 'Intermediate',
        'duration_weeks': 8,
        'rating': '4.9',
        'students_enrolled': 61500,
        'image_name': 'images/course_web_dev.svg',
        'description': 'Learn Django MVT architecture, URL routing, template inheritance, static assets, SQLite models, ORM queries, and form CSRF validation.',
        'syllabus': 'Week 1: Django Setup and Project Structure\nWeek 2: Views, URL Routing, and Dynamic Paths\nWeek 3: Templates, Blocks, and Inheritance\nWeek 4: Template Filters, Loops, and Static Files\nWeek 5: Models, Migrations, and SQLite\nWeek 6: ORM Queries and Filtering\nWeek 7: Django Admin Customization\nWeek 8: HTML Forms, POST, and Validation',
    },
    {
        'title': 'Applied Machine Learning Foundations',
        'category': 'Artificial Intelligence',
        'instructor': 'Dr. Vikram Nair',
        'partner': 'NeuralWorks Lab',
        'level': 'Intermediate',
        'duration_weeks': 7,
        'rating': '4.7',
        'students_enrolled': 39400,
        'image_name': 'images/course_ai.svg',
        'description': 'Explore supervised and unsupervised learning algorithms, feature preparation, model evaluation metrics, and practical prediction workflows.',
        'syllabus': 'Week 1: Introduction to Machine Learning\nWeek 2: Linear and Logistic Regression\nWeek 3: Decision Trees and Model Tuning\nWeek 4: Clustering and Pattern Discovery\nWeek 5: Evaluation Metrics and Validation\nWeek 6: Avoiding Overfitting\nWeek 7: End-to-End Prediction Case Study',
    },
    {
        'title': 'Modern Cloud Infrastructure and DevOps',
        'category': 'Cloud and DevOps',
        'instructor': 'Karan Verma',
        'partner': 'CloudLabs Academy',
        'level': 'Advanced',
        'duration_weeks': 5,
        'rating': '4.8',
        'students_enrolled': 22100,
        'image_name': 'images/course_cloud.svg',
        'description': 'Design resilient cloud deployments, automate CI/CD pipelines, manage virtual environments, and monitor production web services.',
        'syllabus': 'Week 1: Cloud Architecture Essentials\nWeek 2: Containers and Virtual Environments\nWeek 3: Continuous Integration Workflows\nWeek 4: Automated Deployment and Rollbacks\nWeek 5: Monitoring, Logs, and Reliability',
    },
    {
        'title': 'UI/UX Design Systems and Prototyping',
        'category': 'UI-UX Design',
        'instructor': 'Meera Kapoor',
        'partner': 'PixelStudio School',
        'level': 'Beginner',
        'duration_weeks': 4,
        'rating': '4.9',
        'students_enrolled': 33800,
        'image_name': 'images/course_design.svg',
        'description': 'Master visual hierarchy, responsive grid systems, accessible typography, color contrast, and interactive component libraries.',
        'syllabus': 'Week 1: Visual Hierarchy and Grid Systems\nWeek 2: Typography, Color, and Accessibility\nWeek 3: Reusable UI Components and Cards\nWeek 4: Responsive Prototyping Portfolio',
    },
    {
        'title': 'SQL Databases and Query Optimization',
        'category': 'Data Science',
        'instructor': 'Siddharth Rao',
        'partner': 'DataCraft Institute',
        'level': 'Beginner',
        'duration_weeks': 4,
        'rating': '4.7',
        'students_enrolled': 29700,
        'image_name': 'images/course_data_science.svg',
        'description': 'Write clean relational schemas, perform filtering and sorting queries, and protect database-backed applications from SQL injection.',
        'syllabus': 'Week 1: Tables, Rows, and Primary Keys\nWeek 2: Filtering, Ordering, and Aggregation\nWeek 3: Parameterized Queries and Security\nWeek 4: Indexing and Schema Design',
    },
    {
        'title': 'Responsive Frontend with HTML, CSS and JS',
        'category': 'Web Development',
        'instructor': 'Neha Kulkarni',
        'partner': 'TechVarsity',
        'level': 'Beginner',
        'duration_weeks': 5,
        'rating': '4.8',
        'students_enrolled': 54100,
        'image_name': 'images/course_web_dev.svg',
        'description': 'Craft clean semantic HTML layouts, Flexbox and Grid components, responsive navigation bars, and accessible interactive forms.',
        'syllabus': 'Week 1: Semantic HTML Structure\nWeek 2: CSS Box Model and Flexbox\nWeek 3: CSS Grid and Card Layouts\nWeek 4: Responsive Breakpoints and Navbars\nWeek 5: Interactive Form States with JS',
    },
    {
        'title': 'Prompt Engineering and Generative AI Apps',
        'category': 'Artificial Intelligence',
        'instructor': 'Dr. Priya Iyer',
        'partner': 'NeuralWorks Lab',
        'level': 'Beginner',
        'duration_weeks': 3,
        'rating': '4.6',
        'students_enrolled': 41900,
        'image_name': 'images/course_ai.svg',
        'description': 'Learn structured prompting patterns, evaluation techniques, and responsible workflows for building practical AI-assisted tools.',
        'syllabus': 'Week 1: Prompt Patterns and Context Design\nWeek 2: Structured Outputs and Workflows\nWeek 3: Safety Checks and Mini Project',
    },
]


def seed():
    if Course.objects.count() == 0:
        for item in SAMPLE_COURSES:
            Course.objects.create(**item)
        print(f'Created {Course.objects.count()} sample courses.')
    else:
        print(f'Database already contains {Course.objects.count()} courses.')


if __name__ == '__main__':
    seed()
