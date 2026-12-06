ROLE_TEMPLATES: dict[str, str] = {
    "Custom / Paste My Own Job Description": "",
    "Data Scientist / Machine Learning Engineer": """We are seeking a Data Scientist / ML Engineer with strong foundations in Python, SQL, and applied machine learning.
Responsibilities include building data pipelines, training and evaluating predictive models, designing A/B experiments, and communicating findings to stakeholders.
Preferred skills: Python, Pandas, Scikit-Learn, XGBoost/LightGBM, SQL, Statistics, Git, and model evaluation.""",
    "Data Analyst / Business Intelligence Analyst": """Looking for a Data Analyst to transform raw business data into actionable dashboards and insights.
Responsibilities include writing complex SQL queries, cleaning datasets, building interactive KPI dashboards, and analyzing customer and revenue trends.
Preferred skills: SQL, Excel, Python or R, Power BI or Tableau, data visualization, A/B testing, and stakeholder reporting.""",
    "Applied AI / LLM Engineer": """Seeking an Applied AI Engineer to build reliable document processing, retrieval, and structured evaluation workflows using Python and LLM APIs.
Responsibilities include designing schema-validated extraction pipelines, evaluating prompt reliability, handling edge cases, and shipping user-facing tools.
Preferred skills: Python, Pydantic, LLM APIs, prompt engineering, RAG/vector search, evaluation metrics, FastAPI or Streamlit, and Git.""",
    "Software Engineer (Backend / Full-Stack)": """We are hiring a Software Engineer to design, build, and maintain scalable web applications and backend APIs.
Responsibilities include writing clean, tested code, designing relational database schemas, optimizing API latency, and collaborating in code reviews.
Preferred skills: Python, Java, Node.js, or Go, REST APIs, SQL/PostgreSQL, Git, Docker, unit testing, and cloud fundamentals.""",
    "Frontend / UI Web Developer": """Seeking a Frontend Developer to build responsive, accessible, and fast user interfaces.
Responsibilities include translating design wireframes into modular components, managing application state, optimizing page performance, and cross-browser testing.
Preferred skills: HTML5, CSS3, JavaScript/TypeScript, React or Next.js, REST API integration, responsive design, and Git.""",
    "Product Manager": """Looking for a Product Manager to own product discovery, roadmap prioritization, and cross-functional execution.
Responsibilities include gathering user feedback, writing clear product requirement documents (PRDs), defining success metrics, and coordinating engineering and design launches.
Preferred skills: Product strategy, user research, agile/scrum, SQL or product analytics, A/B experimentation, roadmap planning, and stakeholder alignment.""",
    "Digital Marketing Specialist": """Seeking a Digital Marketing Specialist to plan, execute, and optimize multi-channel acquisition and brand campaigns.
Responsibilities include managing SEO/SEM campaigns, analyzing funnel conversion rates, creating content calendars, and reporting ROI metrics.
Preferred skills: SEO, Google Ads, Meta Ads, Google Analytics (GA4), content marketing, email automation, A/B testing, and copywriting.""",
    "Financial Analyst": """We are looking for a Financial Analyst to support budgeting, forecasting, variance analysis, and strategic decision-making.
Responsibilities include building financial models, analyzing monthly P&L performance, preparing executive decks, and evaluating business unit profitability.
Preferred skills: Financial modeling, Excel, FP&A, budgeting & forecasting, variance analysis, accounting fundamentals, and SQL or BI tools.""",
    "Human Resources / Talent Acquisition Specialist": """Seeking an HR & Talent Acquisition Specialist to manage full-cycle recruitment and employee engagement initiatives.
Responsibilities include sourcing candidates, screening resumes, coordinating interviews, supporting onboarding, and maintaining HRIS records.
Preferred skills: Full-cycle recruiting, ATS management, candidate sourcing, interviewing, employee relations, HR operations, and communication.""",
    "Operations / Supply Chain Analyst": """Looking for an Operations Analyst to streamline workflows, improve inventory efficiency, and reduce operational bottlenecks.
Responsibilities include tracking fulfillment KPIs, forecasting demand, analyzing vendor performance, and standardizing SOPs.
Preferred skills: Process improvement, Excel, SQL, demand forecasting, inventory management, root-cause analysis, and Lean/Six Sigma.""",
}