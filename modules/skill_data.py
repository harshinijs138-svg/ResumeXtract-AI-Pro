"""
skill_data.py
-------------
Static knowledge base used across ResumeXtract AI Pro:
 - Categorized master skill list (used for extraction + categorization)
 - Job role -> required skill mapping (used for job match / missing skill detection)

Keeping this data isolated makes it trivial to extend the platform with
new skills or new job roles without touching parsing / scoring logic.
"""

SKILL_CATEGORIES = {
    "Programming Languages": [
        "python", "java", "c++", "c", "c#", "javascript", "typescript", "go", "golang",
        "rust", "kotlin", "swift", "php", "ruby", "r", "scala", "matlab", "perl", "dart"
    ],
    "Web Technologies": [
        "html", "css", "react", "reactjs", "angular", "vue", "vuejs", "next.js", "nextjs",
        "node.js", "nodejs", "express", "django", "flask", "fastapi", "bootstrap",
        "tailwind", "jquery", "redux", "graphql", "rest api", "webpack"
    ],
    "Data Science & ML": [
        "machine learning", "deep learning", "nlp", "natural language processing",
        "computer vision", "tensorflow", "pytorch", "keras", "scikit-learn", "sklearn",
        "pandas", "numpy", "opencv", "data analysis", "data visualization", "statistics",
        "regression", "classification", "clustering", "neural network", "transformers",
        "hugging face", "llm", "generative ai", "ai", "artificial intelligence"
    ],
    "Databases": [
        "sql", "mysql", "postgresql", "postgres", "mongodb", "sqlite", "oracle",
        "redis", "firebase", "cassandra", "dynamodb", "nosql", "mariadb"
    ],
    "Cloud & DevOps": [
        "aws", "azure", "gcp", "google cloud", "docker", "kubernetes", "jenkins",
        "ci/cd", "terraform", "ansible", "linux", "git", "github", "gitlab",
        "devops", "microservices", "nginx", "heroku", "vercel", "netlify"
    ],
    "Tools & Platforms": [
        "jupyter", "vs code", "vscode", "postman", "jira", "figma", "tableau",
        "power bi", "excel", "streamlit", "plotly", "matplotlib", "seaborn",
        "android studio", "unity", "photoshop"
    ],
    "Soft Skills": [
        "communication", "leadership", "teamwork", "problem solving",
        "critical thinking", "time management", "adaptability", "creativity",
        "collaboration", "presentation", "mentoring", "public speaking"
    ],
}

# Flat lookup: skill -> category
SKILL_TO_CATEGORY = {
    skill: category
    for category, skills in SKILL_CATEGORIES.items()
    for skill in skills
}

ALL_SKILLS = sorted(SKILL_TO_CATEGORY.keys(), key=len, reverse=True)

JOB_ROLES = {
    "Data Scientist": [
        "python", "sql", "machine learning", "pandas", "numpy", "scikit-learn",
        "data analysis", "statistics", "data visualization", "deep learning",
        "tensorflow", "power bi", "tableau"
    ],
    "Machine Learning Engineer": [
        "python", "machine learning", "deep learning", "tensorflow", "pytorch",
        "docker", "aws", "sql", "git", "nlp", "computer vision", "keras"
    ],
    "Full Stack Web Developer": [
        "html", "css", "javascript", "react", "node.js", "express", "mongodb",
        "sql", "git", "rest api", "docker", "typescript"
    ],
    "Backend Developer": [
        "python", "java", "sql", "django", "flask", "rest api", "docker",
        "kubernetes", "aws", "git", "microservices", "postgresql"
    ],
    "Frontend Developer": [
        "html", "css", "javascript", "react", "typescript", "redux", "figma",
        "bootstrap", "tailwind", "git", "next.js"
    ],
    "Data Analyst": [
        "sql", "excel", "python", "power bi", "tableau", "data analysis",
        "data visualization", "statistics", "pandas"
    ],
    "Cloud / DevOps Engineer": [
        "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "terraform",
        "ansible", "linux", "ci/cd", "git", "devops"
    ],
    "Software Engineer": [
        "python", "java", "c++", "git", "sql", "rest api", "docker",
        "problem solving", "linux", "github"
    ],
}

# Common professional action verbs — used by the ATS/suggestion engine to
# detect achievement-oriented, ATS-friendly phrasing.
ACTION_VERBS = [
    "developed", "designed", "implemented", "led", "built", "created",
    "managed", "improved", "increased", "reduced", "optimized", "automated",
    "launched", "engineered", "architected", "deployed", "analyzed",
    "collaborated", "delivered", "spearheaded", "streamlined", "achieved"
]

STOPWORDS = set("""
a about above after again against all am an and any are aren't as at be because been
before being below between both but by can't cannot could couldn't did didn't do does
doesn't doing don't down during each few for from further had hadn't has hasn't have
haven't having he he'd he'll he's her here here's hers herself him himself his how
how's i i'd i'll i'm i've if in into is isn't it it's its itself let's me more most
mustn't my myself no nor not of off on once only or other ought our ours ourselves out
over own same shan't she she'd she'll she's should shouldn't so some such than that
that's the their theirs them themselves then there there's these they they'd they'll
they're they've this those through to too under until up very was wasn't we we'd
we'll we're we've were weren't what what's when when's where where's which while who
who's whom why why's with won't would wouldn't you you'd you'll you're you've your
yours yourself yourselves and/or using use used via etc within across per per-
""".split())
