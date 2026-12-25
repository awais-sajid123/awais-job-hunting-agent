# Job Hunting Agent – Beginner's Complete Guide

A beginner-friendly guide to setting up, understanding, running, and submitting the Week 1 Agentic AI assignment.

---

# 1. What Are We Building?

In this assignment, we will build a **Job Hunting Agent** using Python and an AI model.

Imagine that you are looking for a job. Normally, you have to:

1. Search different websites for job openings.
2. Read job descriptions.
3. Check whether you have the required skills.
4. Decide which job is suitable for you.
5. Write an application or cover letter.
6. Keep track of the jobs you have applied for.

Doing all these things manually takes time.

Our Job Hunting Agent helps automate some of these tasks.

You provide your professional information, such as your skills, experience, projects, and the type of job you want. The agent then:

- Reads your profile.
- Searches for relevant jobs.
- Checks whether a job matches your skills and experience.
- Selects a suitable job.
- Writes an application draft.
- Saves the draft and records the job in a tracker.

**Important:** The agent prepares an application draft. It does not automatically send emails or submit applications on your behalf.

# 2. What Is an AI Agent?

Before starting, let's understand what an AI agent actually is.

An ordinary AI chatbot usually responds to your questions with text.

An AI agent can do more than that. It can:

- Understand a task.
- Decide what steps are needed.
- Use tools to perform actions.
- Read the results of those actions.
- Decide what to do next.

For example, if you ask:

"Find a suitable Python developer job for me and prepare an application."

The agent may follow this process:

1. Read your profile.
2. Search for Python developer jobs.
3. Review the available job information.
4. Compare jobs with your profile.
5. Choose a suitable job.
6. Generate an application draft.
7. Save the draft.

The important difference is that the agent can use tools to perform tasks instead of only giving you an answer.

# 3. How Does Our Project Work?

Our project has three main parts:

### A. AI Model

The AI model understands your instructions, reads information, evaluates job opportunities, and prepares application drafts.

We connect to an AI model through an API.

An API allows our Python program to communicate with an AI service.

### B. Tools

Tools are Python functions that allow the agent to perform actual tasks.

Our project uses three main tools:

| Tool | Purpose |
|---|---|
| `read_profile` | Reads your personal and professional profile. |
| `search_jobs` | Searches for available job openings. |
| `save_application` | Saves the application draft and updates the tracker. |

### C. Agent Loop

The agent loop connects the AI model with the available tools.

For example:

- The AI decides that it needs your profile.
- It calls `read_profile`.
- It decides that it needs job openings.
- It calls `search_jobs`.
- It reviews the results and prepares an application.
- It calls `save_application`.

This process continues until the agent completes the task or reaches its maximum number of steps.

### Project Workflow

```text
          User's Request
                 |
                 v
          AI Agent (agent.py)
                 |
                 v
           Read Profile
                 |
                 v
           Search Jobs
                 |
                 v
       Check Skills and Experience
                 |
                 v
        Select Suitable Job
                 |
                 v
       Generate Application Draft
                 |
                 v
          Save Application
                 |
                 v
       Update Application Tracker
```

# 4. Technologies Used

You do not need to understand everything deeply before starting. Here is what each technology does.

| Technology | Why We Use It |
|---|---|
| Python | Main programming language of the project. |
| OpenAI-compatible API | Connects our program to an AI model. |
| OpenRouter | Provides access to AI models through an API. |
| `uv` | Installs and manages Python project dependencies. |
| Git | Tracks changes in our project. |
| GitHub | Stores our project online and allows us to submit it. |
| Himalayas API | Provides job listing information. |
| CSV | Stores application tracking information. |
| Markdown | Stores our profile, documentation, and application drafts. |

# 5. What Do We Need Before Starting?

Install or create the following:

### 1. Python

Python is the programming language used to build the agent.

Download it from:

https://www.python.org/downloads/

Use a compatible Python version supported by the project dependencies.

After installation, open PowerShell and check:

```powershell
python --version
```

You should see your installed Python version.

### 2. Git

Git helps us track changes and upload our project to GitHub.

Download:

https://git-scm.com/downloads

Check the installation:

```powershell
git --version
```

### 3. uv

`uv` is a Python package and project manager. It helps install all the libraries required by the project.

Install it by following the official instructions:

https://docs.astral.sh/uv/getting-started/installation/

For Windows PowerShell, the installation command is:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen PowerShell after installation if necessary.

Check:

```powershell
uv --version
```

### 4. VS Code

VS Code is where we can open and edit our project files.

Download:

https://code.visualstudio.com/

### 5. GitHub Account

Create a free GitHub account if you do not already have one:

https://github.com/

We will use GitHub to create our own copy of the instructor's repository and submit our work.

### 6. OpenRouter Account

We need an API key to connect our Python program to an AI model.

Create an account:

https://openrouter.ai/

You can generate an API key from your OpenRouter account.

**Important:** An API key is private. Never share it or upload it to GitHub.

# 6. Get the Instructor's Project

Our instructor has already provided a starter project.

Original repository:

https://github.com/usama66019988-afk/job-agent

We do not need to create everything from scratch. We will use this project as our starting point and customize it.

### Step 1: Open the GitHub Repository

Open the instructor's repository:

https://github.com/usama66019988-afk/job-agent

### Step 2: Create Your Own Repository

On GitHub:

1. Click the **Use this template** button.
2. Select **Create a new repository**.
3. Enter your repository name, for example:

   `my-job-hunting-agent`

4. Choose Public or Private according to your assignment requirements.
5. Click **Create repository**.

Now you have your own copy of the project.

### Step 3: Copy Your Repository URL

Open your newly created repository.

Click the green **Code** button and copy the HTTPS URL.

It will look similar to:

```text
https://github.com/YOUR-USERNAME/my-job-hunting-agent.git
```

Replace `YOUR-USERNAME` with your actual GitHub username.

# 7. Download the Project to Your Computer

Now we need to download our repository.

### Step 1: Open PowerShell

You can open PowerShell from the Windows Start menu.

### Step 2: Go to the Folder Where You Want to Save Your Project

For example:

```powershell
cd D:\
```

You can choose another location if you prefer.

### Step 3: Clone Your Repository

Run the following command using your own repository URL:

```powershell
git clone https://github.com/YOUR-USERNAME/my-job-hunting-agent.git
```

Git will download the project to your computer.

### Step 4: Enter the Project Folder

```powershell
cd my-job-hunting-agent
```

### Step 5: Open the Project in VS Code

```powershell
code .
```

If the `code` command is unavailable, open VS Code manually and select **File → Open Folder**. Choose your project folder.

You should now see the project files in VS Code.

# 8. Understand the Project Files

Before running the project, let's understand the important files.

```text
my-job-hunting-agent/
│
├── agent.py
├── tools.py
├── profile.md
├── pyproject.toml
├── uv.lock
├── .env.example
├── .gitignore
│
└── applications/
```

Here is what each file does:

### `agent.py`

This is the main file of our project.

It:

- Connects to the AI model.
- Defines instructions for the agent.
- Sends user requests to the AI.
- Receives tool calls.
- Executes the requested Python functions.
- Continues until the task is completed.

Think of this file as the brain that manages the agent's workflow.

### `tools.py`

This file contains the Python functions that the AI agent can use.

It includes:

- Reading your profile.
- Searching for jobs.
- Saving application drafts.

Think of this file as the agent's hands. It performs the actual tasks.

### `profile.md`

This file contains your professional information.

For example:

- Name
- Location
- Job interests
- Skills
- Experience
- Projects
- Education

The agent reads this information to understand what type of job is suitable for you.

### `pyproject.toml`

This file contains project configuration and dependency information.

Dependencies are external Python libraries that our project needs.

### `uv.lock`

This file records the resolved dependency versions so that the environment can be reproduced more consistently.

### `.env.example`

This is an example configuration file.

It shows which environment variables are required to connect to the AI service.

### `.env`

This is our private configuration file.

We create it ourselves and add our API key and model settings.

### `.gitignore`

This file tells Git which files should not be uploaded to GitHub.

For example, it should exclude:

- `.env`
- `.venv/`
- Python cache files.

### `applications/`

This folder stores generated application drafts and the application tracker.

# 9. Set Up the Python Environment

Now we are ready to install the required Python libraries.

### What Is a Virtual Environment?

A virtual environment is an isolated Python environment for one project.

It keeps this project's installed libraries separate from other Python projects on your computer.

Our project uses `uv` to manage this environment.

### Step 1: Make Sure You Are Inside the Project Folder

In PowerShell, your path should point to your project folder.

For example:

```text
D:\my-job-hunting-agent
```

### Step 2: Install Dependencies

Run:

```powershell
uv sync
```

What does this command do?

- Reads the project configuration.
- Creates a virtual environment if needed.
- Installs the required Python libraries.
- Uses the lock file to resolve the dependency versions.

Wait until the installation finishes.

If it completes successfully, your Python environment is ready.

# 10. Configure Your API Key

Our agent needs an AI model to understand instructions and make decisions.

To connect our project to the AI model, we need an API key.

### Step 1: Create the `.env` File

In the VS Code terminal, make sure you are inside the project folder.

Run:

```powershell
Copy-Item .env.example .env
```

This creates a new file named `.env` by copying the example configuration.

### Step 2: Open `.env`

You should see configuration variables similar to:

```env
API_KEY=
BASE_URL=
MODEL=
```

The exact values and variable names should match your `.env.example` file.

### Step 3: Add Your OpenRouter Information

1. Open your OpenRouter account.
2. Generate an API key.
3. Copy the key.
4. Paste it into `API_KEY`.
5. Keep the `BASE_URL` and `MODEL` values consistent with the instructor's example unless you have selected a compatible model and endpoint.

For example:

```env
API_KEY=your_actual_api_key
BASE_URL=https://openrouter.ai/api/v1
MODEL=your_selected_model
```

Replace the example values with your actual configuration.

**Very important:**

- Never put your real API key in `agent.py` or `tools.py`.
- Never upload your `.env` file to GitHub.
- Keep `.env.example` in the repository, but do not put your real secret in it.
- Check that `.env` is listed in `.gitignore`.

# 11. Customize Your Profile

Now comes one of the most important steps.

Open:

```text
profile.md
```

This file tells the agent who you are and what kind of job you want.

You should replace the sample information with your own information.

For example:

```markdown
# Professional Profile

Name: Your Name

Location: Your City, Country

## Target Roles

- Junior Python Developer
- Backend Developer
- AI Engineer

## Skills

- Python
- JavaScript
- Node.js
- React
- SQL
- FastAPI

## Education

Bachelor's Degree in Software Engineering

## Experience

Mention your actual professional experience here.

If you do not have professional experience, clearly state that you are a student or fresher.

## Projects

- Project One: Brief description.
- Project Two: Brief description.

## Job Preferences

- Interested in entry-level opportunities.
- Prefer remote jobs.
- Interested in Python and backend development.
```

This is only an example. Use your actual skills, education, experience, and projects.

**Important:** Never add fake experience, skills, or qualifications. The agent uses this information when preparing job applications.

Save the file after editing.

# 12. Understand the Job Matching System

Our customized version of the project includes additional filtering rules.

The goal is to avoid showing jobs that do not match our experience and skills.

### Minimum Job Match Score

The project uses a minimum match score of 90%.

For example:

| Job | Match Score | Result |
|---|---:|---|
| Python Developer | 95% | Accepted |
| Backend Developer | 90% | Accepted |
| AI Developer | 75% | Rejected |
| Senior Python Developer | 85% | Rejected |

The agent only keeps jobs that meet the configured minimum score and other filtering conditions.

### Experience Filtering

The customized version is designed to prefer:

- Junior positions
- Entry-level positions
- Internships

It rejects jobs that clearly require more than the configured experience limit.

It also rejects jobs whose seniority or experience requirements cannot be established from the available listing information.

### How Is the Match Score Calculated?

The current implementation uses a simple keyword-based approach.

For example:

Suppose a job description mentions:

- Python
- SQL
- FastAPI
- Git

And your profile contains:

- Python
- SQL
- FastAPI
- JavaScript

Three out of the four recognized job skills match.

The score is:

```text
Match Score = (Matched Skills / Required Recognized Skills) × 100

Match Score = (3 / 4) × 100

Match Score = 75%
```

Since 75% is below our 90% threshold, this job is rejected.

**Important limitation:** This is a basic keyword-based matching system, not a true semantic understanding of your entire profile. It may miss skills or interpret job descriptions incorrectly. Always read the original job posting before applying.

# 13. Run the Agent

We have now completed the basic setup.

Let's run our project.

### Step 1: Open the Terminal

In VS Code, select:

**Terminal → New Terminal**

Make sure the terminal is inside your project folder.

### Step 2: Run the Agent

Execute:

```powershell
uv run agent.py
```

What does this command do?

- `uv run` runs the Python program using the project's managed environment.
- `agent.py` is the main Python file.

The agent will start working using the default request defined in the code.

### Step 3: Give a Custom Request

You can also provide a different request when prompted or modify the default question in `agent.py`, depending on how the starter code is configured.

For example:

```text
Find one suitable junior Python Developer job for my profile and draft an application for it.
```

Another example:

```text
Find an entry-level Backend Developer job that matches my skills and prepare an application draft.
```

The agent will use its tools to complete the task.

# 14. Understand the Output

After the agent finishes, check the `applications` folder