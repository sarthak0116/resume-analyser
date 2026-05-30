"""
Skill taxonomy mapping canonical skill names to known variants.
Used for fuzzy matching against resume and job description text.
"""

SKILL_TAXONOMY: dict[str, list[str]] = {
    # Programming Languages
    "python": ["python", "py", "python3", "python2"],
    "javascript": ["javascript", "js", "es6", "es2015", "ecmascript"],
    "typescript": ["typescript", "ts"],
    "java": ["java", "java8", "java11", "java17"],
    "c++": ["c++", "cpp", "c plus plus"],
    "c#": ["c#", "csharp", "c sharp", ".net c#"],
    "c": ["c language", "c programming"],
    "go": ["go", "golang"],
    "rust": ["rust", "rust lang"],
    "ruby": ["ruby", "ruby on rails", "ror"],
    "php": ["php", "php7", "php8"],
    "swift": ["swift", "swiftui"],
    "kotlin": ["kotlin"],
    "scala": ["scala"],
    "r": ["r language", "r programming", "rlang"],
    "matlab": ["matlab"],
    "perl": ["perl"],
    "shell": ["shell", "bash", "zsh", "sh", "shell scripting", "bash scripting"],
    "powershell": ["powershell", "ps1"],

    # Web Frameworks & Libraries
    "react": ["react", "reactjs", "react.js", "react js"],
    "angular": ["angular", "angularjs", "angular.js", "angular2+"],
    "vue": ["vue", "vuejs", "vue.js", "vue js"],
    "node.js": ["node", "nodejs", "node.js", "node js"],
    "express": ["express", "expressjs", "express.js"],
    "django": ["django", "django rest framework", "drf"],
    "flask": ["flask"],
    "fastapi": ["fastapi", "fast api"],
    "spring": ["spring", "spring boot", "spring framework", "spring mvc"],
    "rails": ["rails", "ruby on rails", "ror"],
    "laravel": ["laravel"],
    "next.js": ["next", "nextjs", "next.js"],
    "nuxt": ["nuxt", "nuxtjs", "nuxt.js"],
    "svelte": ["svelte", "sveltekit"],

    # Databases
    "sql": ["sql", "mysql", "postgresql", "postgres", "sqlite", "structured query language", "pl/sql", "t-sql"],
    "mongodb": ["mongodb", "mongo", "mongoose"],
    "redis": ["redis"],
    "elasticsearch": ["elasticsearch", "elastic search", "elk"],
    "cassandra": ["cassandra", "apache cassandra"],
    "dynamodb": ["dynamodb", "dynamo db", "amazon dynamodb"],
    "oracle": ["oracle", "oracle db", "oracle database"],
    "mssql": ["mssql", "sql server", "microsoft sql server"],

    # Cloud & DevOps
    "aws": ["aws", "amazon web services", "amazon aws", "ec2", "s3", "lambda"],
    "azure": ["azure", "microsoft azure", "azure cloud"],
    "gcp": ["gcp", "google cloud", "google cloud platform"],
    "docker": ["docker", "dockerfile", "docker compose", "docker-compose"],
    "kubernetes": ["kubernetes", "k8s", "kubectl", "helm"],
    "terraform": ["terraform", "tf"],
    "ansible": ["ansible"],
    "jenkins": ["jenkins", "jenkins ci"],
    "github actions": ["github actions", "gh actions"],
    "ci/cd": ["ci/cd", "cicd", "continuous integration", "continuous deployment", "continuous delivery"],
    "linux": ["linux", "ubuntu", "centos", "debian", "rhel", "unix"],

    # Data & ML
    "machine learning": ["machine learning", "ml", "supervised learning", "unsupervised learning"],
    "deep learning": ["deep learning", "dl", "neural network", "neural networks"],
    "tensorflow": ["tensorflow", "tf", "keras"],
    "pytorch": ["pytorch", "torch"],
    "pandas": ["pandas"],
    "numpy": ["numpy", "np"],
    "scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
    "spark": ["spark", "apache spark", "pyspark"],
    "hadoop": ["hadoop", "hdfs", "mapreduce"],
    "tableau": ["tableau"],
    "power bi": ["power bi", "powerbi", "microsoft power bi"],

    # Tools & Practices
    "git": ["git", "github", "gitlab", "bitbucket", "version control"],
    "agile": ["agile", "scrum", "kanban", "sprint", "jira"],
    "rest api": ["rest", "restful", "rest api", "restful api", "http api"],
    "graphql": ["graphql", "graph ql"],
    "microservices": ["microservices", "micro services", "microservice architecture"],
    "system design": ["system design", "distributed systems", "scalability"],
    "testing": ["testing", "unit testing", "integration testing", "tdd", "bdd", "pytest", "jest", "junit"],
    "security": ["security", "cybersecurity", "owasp", "penetration testing", "appsec"],

    # Soft Skills & Non-Tech
    "communication": ["communication", "verbal communication", "written communication", "presentation"],
    "leadership": ["leadership", "team lead", "tech lead", "leading teams"],
    "project management": ["project management", "pmp", "program management"],
    "problem solving": ["problem solving", "analytical thinking", "critical thinking"],
    "collaboration": ["collaboration", "teamwork", "cross-functional"],
    "mentoring": ["mentoring", "mentorship", "coaching"],
    "data analysis": ["data analysis", "data analytics", "business intelligence", "bi"],
    "excel": ["excel", "microsoft excel", "spreadsheet", "vlookup", "pivot table"],
}
