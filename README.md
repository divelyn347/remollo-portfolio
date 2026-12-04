# Divelyn C. Remollo - BSCS Portfolio Website

A professional, minimal, and aesthetically pleasing portfolio website designed for **Divelyn C. Remollo** — Bachelor of Science in Computer Science (BSCS) Student, aspiring tech professional, and creative explorer.

Inspired by a cyber-neon aesthetic featuring rich violet backgrounds, neon cyan and magenta glow accents, custom typography, authentic application logos, an interactive 6-photo showcase, and a fully functional Django + SQLite powered contact form.

- **Live URL**: [https://divelyn.pythonanywhere.com](https://divelyn.pythonanywhere.com)
- **Deployment Platform**: PythonAnywhere
- **Technology Stack**:
  - **Backend**: Python 3.12, Django 5.0.4, SQLite3, WhiteNoise 6.12.0
  - **Frontend**: HTML5, Semantic CSS3 (Cyber Glassmorphism), Vanilla JavaScript
  - **Typography**: Google Fonts (*Syne*, *Outfit*, *JetBrains Mono*)
  - **Icons & Graphics**: Accurate vector SVG logos & Feather Icons

---

## 🌟 Key Features

1. **Hero Section**:
   - Prominent greeting and personal branding: `HELLO! I'M DIVELYN`.
   - Dedicated headline and role tagline: *Bachelor of Science in Computer Science (BSCS) Student | Aspiring Tech Professional & Creative Explorer*.
   - Formal executive identification portrait framed in an arched cyber frame with glowing neon aura and animated floating badges.
   - Quick navigation action buttons: *Get In Touch*, *Explore Skills*, and *View Gallery*.

2. **About Me**:
   - Exact student narrative: dedication to learning technology, exploring innovative ideas, and building a solid technical foundation.
   - Goal statement: combining analytical problem-solving with a creative mindset to build useful, engaging digital experiences.
   - Academic & personal highlights grid (Program, Institution, Focus, Core Values).

3. **Core Skills & Competencies**:
   - **Technical & Office Skills**:
     - Basic Computer Skills (Hardware, file management, digital workflows)
     - Basic Programming (Programming logic, syntax, structured problem-solving)
     - HTML & CSS (Clean semantic structures, modern layout and styling)
     - Basic Web Designing (User-friendly interfaces, visual hierarchy)
     - Microsoft Word & WPS Office (Academic documentation, formatting, presentations)
   - **Soft & Creative Skills**:
     - Communication Skills (Clear articulation, peer collaboration)
     - Creativity & Problem-Solving (Step-by-step analytical resolution)
     - Basic Cooking & Makeup Skills (Culinary arts, aesthetic styling, self-expression)

4. **Tech Toolkit with Authentic Logos**:
   - Every application and tool has an accurate, recognizable SVG vector logo:
     - **Languages & Frameworks**: Python, Django 5.0.4, HTML5, CSS3, JavaScript, SQLite
     - **Developer Tools**: Visual Studio Code, Git & GitHub
     - **Productivity & Office**: Microsoft Word, WPS Office, Windows OS
     - **Design & Prototyping**: Canva, Figma

5. **6-Photo Showcase & Gallery**:
   - Incorporates all 6 user-uploaded photographs with metadata, descriptions, category pills, and full-screen lightbox zoom:
     - `formal_profile.jpg`: Official Academic Identification & Executive Portrait
     - `computer_lab.jpg`: Hands-on Tech & Computer Systems Lab Sessions
     - `campus_life.jpg`: Campus Life & Academic Pride
     - `glam_portrait.jpg`: Creative Styling & Makeup Artistry
     - `festival_event.jpg`: Night Socials, Dance, and High Energy
     - `lifestyle_cafe.jpg`: Culinary Exploration & Relaxed Moments
   - Category filtering (*All, Academic, Tech & Lab, Campus, Creative, Lifestyle*).

6. **Interests & Hobbies**:
   - **Exploring Technology**: Hardware, systems, and modern tech trends.
   - **Cooking**: Flavor experimentation and culinary creation.
   - **Dancing**: Natural outlet for energy, rhythm, and confidence.
   - **Singing**: Free-time vocal expression and musical unwinding with animated sound visualizer bars.

7. **Functional Django Contact Form**:
   - Fields: Name, Email, Subject, Message.
   - Stores submissions securely in the SQLite database (`ContactMessage` model).
   - Real-time client-side AJAX submission with instant response, loading spinner, error feedback, and form reset.
   - Fallback to traditional POST with Django flash messages.
   - Django Admin integration (`/admin/`) for reviewing incoming inquiries.

---

## 🚀 Local Development Setup

To run the project locally on your machine:

```bash
# 1. Navigate to the project directory
cd remollo-portfolio

# 2. Activate the virtual environment
source venv/bin/activate

# 3. Verify dependencies are installed
pip install -r requirements.txt

# 4. Run database migrations
python manage.py migrate

# 5. Collect static assets
python manage.py collectstatic --noinput

# 6. Run automated test suite
python manage.py test

# 7. Start the local development server
python manage.py runserver
```

Open your browser at `http://127.0.0.1:8000/`.

---

## 🌐 Production Deployment

The project is deployed on **PythonAnywhere**:
- Production URL: [https://divelyn.pythonanywhere.com](https://divelyn.pythonanywhere.com)
