"""
Portfolio content used by `manage.py seed_portfolio`.

Recovered from the one-off production export (portfolio_data.json, removed in
e668eb2). Contains public site content only - no users, tokens or messages.
Lower `order` = shown first, so security & automation work leads.
"""

PROFILE = {'name': 'Seppo Anel Graph Mbake',
 'headline': 'SOC Analyst · Security Automation Engineer · Full-Stack Developer',
 'bio': 'I am a SOC analyst and security automation engineer: I build detection tooling, log '
        'analysis pipelines and the Python and Bash automation around them. With a B.Tech in '
        'Network Security, I also ship full-stack products with Django and React TypeScript. '
        'Available for remote contracts and relocation.',
 'location': 'Buea, Cameroon',
 'email': 'annelgraph46@gmail.com',
 'github_url': 'https://github.com/Aceknight4',
 'linkedin_url': 'https://linkedin.com/in/seppo-anel-graph-mbake-03b736206',
 'available_for_work': True}

PROJECTS = [{'title': 'AI-Powered SOC Automation System',
  'description': 'Full-stack SOC automation integrating Suricata IDS, Python, and a Random Forest '
                 'ML model to classify and respond to network threats. Flask monitoring dashboard '
                 'for real-time visual threat tracking.',
  'category': 'tool',
  'tech_stack': ['Python', 'Suricata', 'Flask', 'Scikit-learn', 'Random Forest', 'Linux'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/security-toolkit',
  'date_built': '2026-06-01',
  'featured': True,
  'is_published': True,
  'order': 1},
 {'title': 'AI-Powered Intrusion Detection System',
  'description': 'Real-time log analyser integrating Groq API and Llama 3.3 (70B) for behavioural '
                 'threat detection. Detects data exfiltration hidden inside INFO-level logs — '
                 'invisible to signature-based SIEM tools.',
  'category': 'tool',
  'tech_stack': ['Python', 'Groq API', 'Llama 3.3', 'LLM', 'Prompt Engineering'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/security-toolkit',
  'date_built': '2024-10-01',
  'featured': True,
  'is_published': True,
  'order': 2},
 {'title': 'AWS Security Dashboard',
  'description': 'Cloud security infrastructure provisioned with Terraform. Python dashboard using '
                 'boto3 ingests real CloudTrail logs from S3 and detects threats including root '
                 'account usage and access denied errors.',
  'category': 'tool',
  'tech_stack': ['Python', 'Terraform', 'AWS', 'boto3', 'CloudTrail', 'IAM', 'S3'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/security-toolkit',
  'date_built': '2026-01-01',
  'featured': True,
  'is_published': True,
  'order': 3},
 {'title': 'Python Security Toolkit',
  'description': 'Unified menu-driven security toolkit with 7 tools: log writer, threat detector, '
                 'file monitor, port scanner, password analyser, and SOC dashboard. SIEM detection '
                 'logic mirrors Splunk and Wazuh.',
  'category': 'tool',
  'tech_stack': ['Python', 'Regex', 'Sockets', 'Git', 'Linux'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/security-toolkit',
  'date_built': '2024-06-01',
  'featured': False,
  'is_published': True,
  'order': 4},
 {'title': 'Developer Portfolio CMS',
  'description': 'Self-managed developer portfolio with a Django REST API backend and React '
                 'TypeScript CMS dashboard. Employers and clients see the public site. I manage '
                 'all content through a protected dashboard.',
  'category': 'web_app',
  'tech_stack': ['Django', 'Django REST Framework', 'React', 'TypeScript', 'SQLite', 'Token Auth'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/security-toolkit',
  'date_built': '2026-06-01',
  'featured': True,
  'is_published': True,
  'order': 5},
 {'title': 'Full-Stack Blog Platform',
  'description': 'Production blog with a Django REST API (posts, comments, search, pagination, '
                 'token auth) and a React TypeScript frontend with live search, comment threads, '
                 'protected routes, and a post creation form.',
  'category': 'web_app',
  'tech_stack': ['Django', 'Django REST Framework', 'React', 'TypeScript', 'SQLite'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/security-toolkit',
  'date_built': '2026-05-01',
  'featured': False,
  'is_published': True,
  'order': 6}]

SKILLS = [{'name': 'Django', 'category': 'backend', 'proficiency': 'intermediate', 'order': 1},
 {'name': 'Django REST Framework', 'category': 'backend', 'proficiency': 'advanced', 'order': 2},
 {'name': 'Python', 'category': 'backend', 'proficiency': 'advanced', 'order': 3},
 {'name': 'Flask', 'category': 'backend', 'proficiency': 'intermediate', 'order': 5},
 {'name': 'REST API design', 'category': 'backend', 'proficiency': 'advanced', 'order': 5},
 {'name': 'React', 'category': 'frontend', 'proficiency': 'intermediate', 'order': 1},
 {'name': 'TypeScript', 'category': 'frontend', 'proficiency': 'intermediate', 'order': 2},
 {'name': 'JavaScript', 'category': 'frontend', 'proficiency': 'intermediate', 'order': 3},
 {'name': 'HTML/CSS', 'category': 'frontend', 'proficiency': 'intermediate', 'order': 4},
 {'name': 'SQLite', 'category': 'database', 'proficiency': 'intermediate', 'order': 1},
 {'name': 'PostgreSQL', 'category': 'database', 'proficiency': 'beginner', 'order': 2},
 {'name': 'Git/GitHub', 'category': 'tools', 'proficiency': 'advanced', 'order': 1},
 {'name': 'Linux (Ubuntu)', 'category': 'tools', 'proficiency': 'advanced', 'order': 2},
 {'name': 'AWS', 'category': 'tools', 'proficiency': 'intermediate', 'order': 3},
 {'name': 'Terraform', 'category': 'tools', 'proficiency': 'intermediate', 'order': 4},
 {'name': 'Suricata', 'category': 'tools', 'proficiency': 'intermediate', 'order': 5},
 {'name': 'Wireshark', 'category': 'tools', 'proficiency': 'intermediate', 'order': 6},
 {'name': 'Groq API', 'category': 'tools', 'proficiency': 'intermediate', 'order': 7},
 {'name': 'Cybersecurity', 'category': 'tools', 'proficiency': 'advanced', 'order': 0},
 {'name': 'Bash', 'category': 'tools', 'proficiency': 'intermediate', 'order': 0}]

EXPERIENCE = [{'role': 'Cybersecurity Intern (Professional)',
  'company': 'Telnet CM',
  'start_date': '2024-08-01',
  'end_date': '2024-10-31',
  'description': 'Applied CEH concepts in live enterprise environments. Configured and hardened '
                 'switches, routers, and surveillance systems. Contributed to ICS/SCADA security '
                 'documentation.',
  'is_current': False},
 {'role': 'Security Intern & Volunteer',
  'company': 'Telnet CM',
  'start_date': '2023-07-01',
  'end_date': '2023-09-30',
  'description': 'Designed and deployed an IDS on a virtual machine. Conducted network traffic '
                 'monitoring and analysis using Wireshark.',
  'is_current': False},
 {'role': 'Hardware & Systems Trainee',
  'company': 'PRECOME Engineering',
  'start_date': '2022-03-01',
  'end_date': '2022-09-30',
  'description': 'Installed and configured enterprise software. Diagnosed and repaired hardware '
                 'components reducing client equipment downtime.',
  'is_current': False},
 {'role': 'Client Success & QA Engineer',
  'company': 'CoreOps Lab',
  'start_date': '2026-01-01',
  'end_date': None,
  'description': 'Hybrid Client Success and Quality Assurance role managing client relationships '
                 'and functional testing. Built a 73-check testing playbook and a 30/60/90-day '
                 'onboarding plan presented to leadership.',
  'is_current': True}]
