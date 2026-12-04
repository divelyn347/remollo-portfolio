import json
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .forms import ContactForm
from .models import ContactMessage

def home(request):
    contact_form = ContactForm()
    
    # Showcase images dataset representing all 6 user photos
    gallery_photos = [
        {
            "id": "photo-1",
            "title": "Academic & Professional Profile",
            "caption": "Bachelor of Science in Computer Science Student Identity",
            "category": "Academic",
            "image": "images/formal_profile.jpg",
            "tag": "Official Portrait",
            "aspect": "portrait",
            "description": "Formal academic portrait representing dedication to higher learning in Computer Science and professionalism.",
        },
        {
            "id": "photo-2",
            "title": "Computer Systems & Tech Lab",
            "caption": "Hands-on Programming & Lab Environment",
            "category": "Tech & Lab",
            "image": "images/computer_lab.jpg",
            "tag": "In The Lab",
            "aspect": "portrait",
            "description": "Engaged in hands-on computer laboratory sessions, coding exercises, and exploring software systems.",
        },
        {
            "id": "photo-3",
            "title": "Campus Life & Academic Pride",
            "caption": "Computer Science Student Journey",
            "category": "Campus",
            "image": "images/campus_life.jpg",
            "tag": "Campus Life",
            "aspect": "portrait",
            "description": "Active student life in Computer Science, fostering teamwork, campus engagement, and academic drive.",
        },
        {
            "id": "photo-4",
            "title": "Creative Self-Expression",
            "caption": "Aesthetic Styling & Glam Artistry",
            "category": "Creative",
            "image": "images/glam_portrait.jpg",
            "tag": "Artistic Flare",
            "aspect": "portrait",
            "description": "Expressing personality, warmth, and confidence through creative makeup and visual styling.",
        },
        {
            "id": "photo-5",
            "title": "Night Events & Community Energy",
            "caption": "Dancing, Celebrations & Radiant Spirit",
            "category": "Lifestyle",
            "image": "images/festival_event.jpg",
            "tag": "Stage & Socials",
            "aspect": "portrait",
            "description": "Unwinding through music and dance, sharing joyful energy and vibrant connections at campus gatherings.",
        },
        {
            "id": "photo-6",
            "title": "Culinary & Cafe Moments",
            "caption": "Exploring Flavors & Relaxed Sprints",
            "category": "Lifestyle",
            "image": "images/lifestyle_cafe.jpg",
            "tag": "Taste & Pause",
            "aspect": "portrait",
            "description": "Enjoying everyday culinary discoveries, sweet moments, and recharging for new tech challenges.",
        },
    ]

    # Technical & Office Skills
    technical_skills = [
        {
            "name": "Basic Computer Skills",
            "category": "Core Foundation",
            "icon": "computer",
            "description": "Confident navigating operating systems, managing files, and handling everyday digital workflows.",
            "level": "Proficient",
            "progress": 85,
            "badge": "Core",
        },
        {
            "name": "Basic Programming",
            "category": "Development",
            "icon": "code",
            "description": "Foundational understanding of programming logic, syntax, and structured problem-solving.",
            "level": "Active Learner",
            "progress": 78,
            "badge": "Logic",
        },
        {
            "name": "HTML & CSS",
            "category": "Web Dev",
            "icon": "layout",
            "description": "Building clean, structured web pages and styling layouts, colors, and typography.",
            "level": "Proficient",
            "progress": 88,
            "badge": "Frontend",
        },
        {
            "name": "Basic Web Designing",
            "category": "UI / Design",
            "icon": "palette",
            "description": "Designing simple, user-friendly layouts with attention to visual balance and readability.",
            "level": "Intermediate",
            "progress": 80,
            "badge": "UI/UX",
        },
        {
            "name": "Microsoft Word & WPS Office",
            "category": "Productivity",
            "icon": "file-text",
            "description": "Creating, formatting, and organizing academic documents, reports, and presentations.",
            "level": "Advanced",
            "progress": 92,
            "badge": "Office",
        },
    ]

    # Soft & Creative Skills
    soft_skills = [
        {
            "name": "Communication Skills",
            "icon": "message-circle",
            "tagline": "Clear & Collaborative",
            "description": "Able to share ideas clearly, collaborate with peers, and explain concepts effectively.",
        },
        {
            "name": "Creativity & Problem-Solving",
            "icon": "lightbulb",
            "tagline": "Innovative Solutions",
            "description": "Approaching tasks with fresh ideas and working through obstacles step by step.",
        },
        {
            "name": "Basic Cooking & Makeup Skills",
            "icon": "sparkles",
            "tagline": "Aesthetic & Culinary Art",
            "description": "Practical everyday creativity—experimenting with flavors in the kitchen and enjoying artistic self-expression through makeup.",
        },
    ]

    # Toolkit tools with recognizable official branding
    toolkit = [
        {
            "name": "Python",
            "category": "Language",
            "type": "Programming",
            "color": "#3776AB",
            "icon": "python",
        },
        {
            "name": "Django",
            "category": "Framework",
            "type": "Web Backend",
            "color": "#092E20",
            "icon": "django",
        },
        {
            "name": "HTML5",
            "category": "Markup",
            "type": "Web Structure",
            "color": "#E34F26",
            "icon": "html5",
        },
        {
            "name": "CSS3",
            "category": "Styling",
            "type": "Web Styling",
            "color": "#1572B6",
            "icon": "css3",
        },
        {
            "name": "JavaScript",
            "category": "Scripting",
            "type": "Web Dynamic",
            "color": "#F7DF1E",
            "icon": "javascript",
        },
        {
            "name": "SQLite",
            "category": "Database",
            "type": "Relational DB",
            "color": "#003B57",
            "icon": "sqlite",
        },
        {
            "name": "VS Code",
            "category": "IDE",
            "type": "Editor",
            "color": "#007ACC",
            "icon": "vscode",
        },
        {
            "name": "Git & GitHub",
            "category": "VCS",
            "type": "Version Control",
            "color": "#F05032",
            "icon": "github",
        },
        {
            "name": "Microsoft Word",
            "category": "Productivity",
            "type": "Documentation",
            "color": "#2B579A",
            "icon": "word",
        },
        {
            "name": "WPS Office",
            "category": "Productivity",
            "type": "Office Suite",
            "color": "#D32F2F",
            "icon": "wps",
        },
        {
            "name": "Windows OS",
            "category": "Platform",
            "type": "Operating System",
            "color": "#0078D7",
            "icon": "windows",
        },
        {
            "name": "Canva",
            "category": "Design",
            "type": "Visual Content",
            "color": "#00C4CC",
            "icon": "canva",
        },
        {
            "name": "Figma",
            "category": "UI/UX",
            "type": "Prototyping",
            "color": "#F24E1E",
            "icon": "figma",
        },
    ]

    # Interests & Hobbies
    hobbies = [
        {
            "title": "Exploring Technology",
            "tag": "Curiosity & Innovation",
            "icon": "cpu",
            "color": "cyan",
            "accent": "#00f5d4",
            "description": "I love discovering new tools, apps, and tech trends, and learning how computers and systems work behind the scenes.",
            "highlight": "Continuous Learner",
        },
        {
            "title": "Cooking",
            "tag": "Culinary Experiments",
            "icon": "utensils",
            "color": "pink",
            "accent": "#ff2a85",
            "description": "I enjoy preparing meals and trying different kinds of food, treating cooking as a fun space to experiment and create.",
            "highlight": "Flavor Alchemist",
        },
        {
            "title": "Dancing",
            "tag": "Rhythm & Confidence",
            "icon": "activity",
            "color": "purple",
            "accent": "#b5179e",
            "description": "Dancing brings me joy and serves as a natural outlet for energy, confidence, and self-expression.",
            "highlight": "High Energy",
        },
        {
            "title": "Singing",
            "tag": "Melody & Expression",
            "icon": "music",
            "color": "indigo",
            "accent": "#7209b7",
            "description": "I enjoy singing during my free time to unwind and express myself through music.",
            "highlight": "Soulful Vocals",
        },
    ]

    context = {
        "name": "Divelyn C. Remollo",
        "first_name": "Divelyn",
        "tagline": "Bachelor of Science in Computer Science (BSCS) Student | Aspiring Tech Professional & Creative Explorer",
        "school": "BSCS Student",
        "degree": "Bachelor of Science in Computer Science",
        "about_intro": (
            "I am a dedicated Bachelor of Science in Computer Science (BSCS) student with a strong passion "
            "for learning technology, exploring innovative ideas, and steadily building my technical foundation. "
            "I thrive on curiosity, creativity, and taking on challenges that push me to grow both academically "
            "and personally."
        ),
        "about_goal": (
            "My goal is to become a skilled, adaptable, and successful professional in the technology "
            "industry—combining analytical problem-solving with a creative mindset to build useful, "
            "engaging digital experiences."
        ),
        "gallery_photos": gallery_photos,
        "technical_skills": technical_skills,
        "soft_skills": soft_skills,
        "toolkit": toolkit,
        "hobbies": hobbies,
        "form": contact_form,
    }

    return render(request, "portfolio/home.html", context)


@require_http_methods(["POST"])
def contact_submit(request):
    is_ajax = (
        request.headers.get("x-requested-with") == "XMLHttpRequest"
        or "application/json" in request.headers.get("Accept", "")
    )

    form = ContactForm(request.POST)
    if form.is_valid():
        contact = form.save()
        success_msg = f"Thank you, {contact.name}! Your message has been sent successfully to Divelyn. She will reply shortly."
        if is_ajax:
            return JsonResponse({"status": "success", "message": success_msg})
        messages.success(request, success_msg)
        return redirect("/#contact")
    else:
        errors = {field: [str(e) for e in errs] for field, errs in form.errors.items()}
        if is_ajax:
            return JsonResponse({"status": "error", "errors": errors}, status=400)
        messages.error(request, "Please correct the highlighted errors in the form.")
        return redirect("/#contact")
