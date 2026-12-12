"""
Portfolio content used by `manage.py seed_portfolio`.

Recovered from the one-off production export (portfolio_data.json, removed in
e668eb2). Contains public site content only - no users, tokens or messages.
Lower `order` = shown first, so security & automation work leads.
"""

PROFILE = {'name': 'Seppo Anel Graph Mbake',
 'headline': 'Junior SOC Analyst · Security Automation · Network & Security',
 'bio': 'B.Tech graduate in Network & Security and ISO/IEC 27001 Lead Auditor. I build detection '
        'labs and the Python automation around them: Suricata and Wazuh pipelines, honeypots and '
        'log analysis. I also ship full-stack products with Django and React. Open to '
        'internships, entry-level and remote roles, and to relocation.',
 'location': 'Buea, Cameroon',
 'email': 'annelgraph46@gmail.com',
 'github_url': 'https://github.com/Aceknight4',
 'linkedin_url': 'https://linkedin.com/in/seppo-anel-graph-mbake-03b736206',
 'available_for_work': True}

# Descriptions follow: what it is, what was built, what it showed. Dates are month-level.
PROJECTS = [
 {'title': 'Honeypot Lab & SIEM Detection Pipeline',
  'description': 'A Cowrie SSH/Telnet honeypot on an isolated, segmented network, hardened to look '
                 'like a production server, with its logs sent to Wazuh and classified by custom '
                 'detection rules. Captured a live Hydra brute-force attack (password guessed '
                 'in under 8 seconds) and an 11-command post-exploitation session, mapped to 8 '
                 'MITRE ATT&CK techniques. Documented with a kill-chain diagram and lessons learned.',
  'category': 'tool',
  'tech_stack': ['Cowrie', 'Wazuh', 'MITRE ATT&CK', 'Hydra', 'Ubuntu', 'VirtualBox', 'Python'],
  'tracks': ['security'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/honeypot-siem-lab',
  'date_built': '2026-09-01',
  'featured': True,
  'is_published': True,
  'order': 1},
 {'title': 'AI-Powered SOC Automation System',
  'description': 'Final-year project. Suricata network alerts are classified by a Random Forest '
                 'model, and the system responds automatically with IP blocking, push '
                 'notifications and persistent threat logging. A Flask dashboard shows threats '
                 'as they arrive.',
  'category': 'tool',
  'tech_stack': ['Python', 'Suricata', 'Flask', 'Scikit-learn', 'Random Forest', 'Linux'],
  'tracks': ['security', 'automation'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/SentinelLite',
  'date_built': '2025-07-01',
  'featured': True,
  'is_published': True,
  'order': 2},
 {'title': 'Local AI Log Analyzer & Threat Intel Dashboard',
  'description': 'A Python command-line tool that analyses security logs with a locally hosted '
                 'Qwen model through Ollama, so no log data leaves the machine and no cloud AI '
                 'service is needed. A companion Flask and Chart.js dashboard presents the '
                 'results.',
  'category': 'tool',
  'tech_stack': ['Python', 'Ollama', 'Qwen', 'Flask', 'Chart.js'],
  'tracks': ['security', 'automation'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/local-ai-log-analyzer',
  'date_built': '2026-06-01',
  'featured': True,
  'is_published': True,
  'order': 3},
 {'title': 'SOC Alert Triage Tool',
  'description': 'A Python command-line tool that reads Suricata and Wazuh alerts, groups them '
                 'into incidents per source address, scores each one with rules that list every '
                 'point added or removed, and writes a report with a checklist for the analyst. '
                 'Works offline, with optional AbuseIPDB lookups. 24 unit tests; tested on '
                 'synthetic alerts only.',
  'category': 'tool',
  'tech_stack': ['Python', 'Suricata', 'Wazuh', 'MITRE ATT&CK', 'AbuseIPDB'],
  'tracks': ['security', 'automation'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/soc-alert-triage',
  'date_built': '2026-12-01',
  'featured': False,
  'is_published': True,
  'order': 4},
 {'title': 'AWS Security Dashboard',
  'description': 'An S3 bucket, CloudTrail trail and IAM policies provisioned with Terraform, '
                 'plus a Python dashboard that reads real CloudTrail logs with boto3 and flags '
                 'root-account use and access-denied errors. Part of the security-toolkit repo.',
  'category': 'tool',
  'tech_stack': ['Python', 'Terraform', 'AWS', 'boto3', 'CloudTrail', 'IAM', 'S3'],
  'tracks': ['security'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/security-toolkit',
  'date_built': '2026-01-01',
  'featured': True,
  'is_published': True,
  'order': 4},
 {'title': 'AI-Powered Intrusion Detection System',
  'description': 'An experiment in LLM-assisted detection: a log analyser that sends log lines to '
                 'Llama 3.3 (70B) through the Groq API and reports threat type, severity and '
                 'reasoning in a live terminal dashboard. It flagged data exfiltration hidden in '
                 'INFO-level logs in demos; accuracy has not been benchmarked. Part of the '
                 'security-toolkit repo.',
  'category': 'tool',
  'tech_stack': ['Python', 'Groq API', 'Llama 3.3', 'LLM', 'Prompt Engineering'],
  'tracks': ['security'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/security-toolkit',
  'date_built': '2024-10-01',
  'featured': False,
  'is_published': True,
  'order': 5},
 {'title': 'Python Security Toolkit',
  'description': 'Seven command-line security tools behind one menu: log writer, threat detector, '
                 'real-time file monitor, port scanner, password-strength checker and a live '
                 'dashboard. Detection uses regular expressions for brute force, port scans and '
                 'critical events, the same idea SIEM rules are built on.',
  'category': 'tool',
  'tech_stack': ['Python', 'Regex', 'Sockets', 'Git', 'Linux'],
  'tracks': ['security', 'automation'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/security-toolkit',
  'date_built': '2024-06-01',
  'featured': False,
  'is_published': True,
  'order': 6},
 {'title': 'Developer Portfolio CMS',
  'description': 'This site. A Django REST API and a React TypeScript frontend, with a protected '
                 'dashboard for managing projects, skills and experience without touching code. '
                 'Handles free-hosting cold starts with retries and a health check, and emails '
                 'contact-form messages to me.',
  'category': 'web_app',
  'tech_stack': ['Django', 'Django REST Framework', 'React', 'TypeScript', 'PostgreSQL'],
  'tracks': ['fullstack'],
  'live_url': 'https://anel-graph.netlify.app',
  'github_url': 'https://github.com/Aceknight4/portfolio-frontend',
  'date_built': '2026-06-01',
  'featured': False,
  'is_published': True,
  'order': 7},
 {'title': 'Full-Stack Blog Platform',
  'description': 'A blog with a Django REST API (posts, comments, search, pagination, token '
                 'authentication) and a React TypeScript frontend with live search, comment '
                 'threads, protected routes and a post-creation form.',
  'category': 'web_app',
  'tech_stack': ['Django', 'Django REST Framework', 'React', 'TypeScript'],
  'tracks': ['fullstack'],
  'live_url': '',
  'github_url': 'https://github.com/Aceknight4/blog-platform-v2-frontend',
  'date_built': '2026-05-01',
  'featured': False,
  'is_published': True,
  'order': 8}]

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
 {'name': 'Wazuh SIEM', 'category': 'tools', 'proficiency': 'intermediate', 'order': 8},
 {'name': 'MITRE ATT&CK', 'category': 'tools', 'proficiency': 'intermediate', 'order': 9},
 {'name': 'Cowrie honeypot', 'category': 'tools', 'proficiency': 'intermediate', 'order': 10},
 {'name': 'Ollama (local LLMs)', 'category': 'tools', 'proficiency': 'intermediate', 'order': 11},
 {'name': 'Cybersecurity', 'category': 'tools', 'proficiency': 'advanced', 'order': 0},
 {'name': 'Bash', 'category': 'tools', 'proficiency': 'intermediate', 'order': 0}]

EXPERIENCE = [{'role': 'Cybersecurity Intern (Professional)',
  'company': 'Telnet CM',
  'start_date': '2024-08-01',
  'end_date': '2024-10-31',
  'description': 'Vulnerability identification and controlled exploitation testing in live '
                 'enterprise environments, following CEH methodology (training only, not CEH '
                 'certified). Configured and hardened switches, routers and surveillance systems. '
                 'Contributed to ICS/SCADA security documentation.',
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
