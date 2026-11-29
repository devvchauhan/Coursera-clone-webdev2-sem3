from django.shortcuts import render
from .models import Course


CATEGORY_INFO = [
    {
        'name': 'Data Science',
        'tagline': 'Analyze datasets, build SQL queries, and uncover insights.',
        'image': 'images/course_data_science.svg',
    },
    {
        'name': 'Web Development',
        'tagline': 'Build full-stack web apps with Django, HTML, CSS, and JS.',
        'image': 'images/course_web_dev.svg',
    },
    {
        'name': 'Artificial Intelligence',
        'tagline': 'Master machine learning foundations and applied AI workflows.',
        'image': 'images/course_ai.svg',
    },
    {
        'name': 'Cloud and DevOps',
        'tagline': 'Deploy reliable services and automate modern delivery pipelines.',
        'image': 'images/course_cloud.svg',
    },
    {
        'name': 'UI-UX Design',
        'tagline': 'Design accessible interfaces, grids, and scalable design systems.',
        'image': 'images/course_design.svg',
    },
]


def home(request):
    """Render the landing page with featured courses and categories."""
    featured_courses = Course.objects.all().order_by('-students_enrolled')
    short_courses = Course.objects.filter(duration_weeks__lte=4)
    total_courses = Course.objects.count()

    categories_data = []
    for cat in CATEGORY_INFO:
        count = Course.objects.filter(category=cat['name']).count()
        categories_data.append({
            'name': cat['name'],
            'tagline': cat['tagline'],
            'image': cat['image'],
            'count': count,
        })

    context = {
        'featured_courses': featured_courses,
        'short_courses': short_courses,
        'total_courses': total_courses,
        'categories': categories_data,
    }
    return render(request, 'home.html', context)


def courses(request):
    """Render the courses catalog with search, category, level, and sort filters."""
    selected_category = request.GET.get('category', '').strip()
    selected_level = request.GET.get('level', '').strip()
    search_query = request.GET.get('q', '').strip()
    sort_by = request.GET.get('sort', 'popular').strip()

    course_list = Course.objects.all()

    if selected_category:
        course_list = course_list.filter(category=selected_category)

    if selected_level:
        course_list = course_list.filter(level=selected_level)

    if sort_by == 'shortest':
        course_list = course_list.order_by('duration_weeks')
    else:
        course_list = course_list.order_by('-students_enrolled')

    if search_query:
        q_lower = search_query.lower()
        filtered = []
        for item in course_list:
            if (
                q_lower in item.title.lower()
                or q_lower in item.category.lower()
                or q_lower in item.instructor.lower()
                or q_lower in item.partner.lower()
            ):
                filtered.append(item)
        course_list = filtered

    category_names = [cat['name'] for cat in CATEGORY_INFO]
    levels = ['Beginner', 'Intermediate', 'Advanced']

    context = {
        'courses': course_list,
        'category_names': category_names,
        'levels': levels,
        'selected_category': selected_category,
        'selected_level': selected_level,
        'search_query': search_query,
        'sort_by': sort_by,
        'total_count': Course.objects.count(),
    }
    return render(request, 'courses.html', context)


def course_detail(request, id):
    """Render details for a single course using dynamic routing."""
    try:
        course = Course.objects.get(id=id)
        related_courses = Course.objects.filter(category=course.category).exclude(id=course.id)
    except Course.DoesNotExist:
        course = None
        related_courses = []

    context = {
        'course': course,
        'related_courses': related_courses,
    }
    return render(request, 'course_detail.html', context)


def categories(request):
    """Render the categories overview page."""
    categories_data = []
    for cat in CATEGORY_INFO:
        cat_courses = Course.objects.filter(category=cat['name'])
        categories_data.append({
            'name': cat['name'],
            'tagline': cat['tagline'],
            'image': cat['image'],
            'count': cat_courses.count(),
            'top_course': cat_courses.order_by('-students_enrolled').first(),
        })

    context = {
        'categories': categories_data,
        'total_courses': Course.objects.count(),
    }
    return render(request, 'categories.html', context)


def about(request):
    """Render the About and Help page."""
    context = {
        'total_courses': Course.objects.count(),
    }
    return render(request, 'about.html', context)


def login_view(request):
    """Handle Login page display and POST form validation."""
    error = ''
    success = ''
    email = ''

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        if not email or not password:
            error = 'Please enter both your email/username and password.'
        elif len(password) < 6:
            error = 'Password must be at least 6 characters long.'
        else:
            success = (
                f'Login form validated for {email}. '
                'Demonstration mode: user session authentication is not enabled.'
            )

    context = {
        'error': error,
        'success': success,
        'email': email,
    }
    return render(request, 'login.html', context)


def signup_view(request):
    """Handle Sign Up page display and POST form validation."""
    error = ''
    success = ''
    full_name = ''
    email = ''

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not full_name or not email or not password or not confirm_password:
            error = 'All required fields must be completed before submitting.'
        elif '@' not in email:
            error = 'Please enter a valid email address containing @.'
        elif len(password) < 6:
            error = 'Password must be at least 6 characters long.'
        elif password != confirm_password:
            error = 'Password and Confirm Password do not match.'
        else:
            success = (
                f'Sign Up details validated for {full_name} ({email}). '
                'Demonstration mode: account creation is simulated and no plain-text password was saved.'
            )

    context = {
        'error': error,
        'success': success,
        'full_name': full_name,
        'email': email,
    }
    return render(request, 'signup.html', context)
