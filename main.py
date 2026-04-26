import os
import subprocess
from dotenv import load_dotenv
from groq import Groq
import re
import time

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL=os.getenv("MODEL_NAME", "llama-3.1-8b-instant")

## LLM Call

def ask_agent(role,prompt,max_tokens=700):
    roles={
        "planner":(
            "You are a MVP software planner."
            "Keep responses short, practical, beginner friendly, and focused on the core functionality only"
            
        ),
        "coder":(
            "You are a Python developer."
            "Return only executable code. No explanations."
            
        ),
        "tester":(
            "You are a QA engineer"
            "Write only short essential tests."
            ),
        "reviewer":(
            "You are a code reviewer."
            "Return APPROVED or only top critical fixes."
            
        ),
    }
   #### INVOKE LLM
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": roles[role]},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1,
        max_tokens=max_tokens
    )

    return response.choices[0].message.content.strip()

### CLEAN CODE####
def clean_code(code):
    code = re.sub(r"```python|```", "", code, flags=re.IGNORECASE)

    banned_phrases = [
        "this code",
        "here is",
        "explanation",
        "this program",
        "this script",
        "the code",
    ]

    cleaned_lines = []

    for line in code.splitlines():
        lower = line.strip().lower()

        if any(lower.startswith(phrase) for phrase in banned_phrases):
            continue

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines).strip()

def divider(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


def preview(text, limit=1200):
    if not text:
        return "[No Output]"
    return text[:limit] + ("\n...[truncated]" if len(text) > limit else "")

##### PLANNER AGENT###
def planner(task):
    prompt=f"""
BUILD A SIMPLE MVP.

STRICT:
-Core Functionality Only
-Beginner Friendly
-No authentication
-No deployment
-No cloud
-No advanced architecture
-No unneccessary features
-Keep practical and interactive

Task:
{task}

Return ONLY 5 concise numbered steps.
"""
    return ask_agent("planner",prompt,max_tokens=300)


##### CODER AGENT####
def coder(task,plan,feedback=""):
    prompt=f"""
You are an expert Python developer.

STRICT OUTPUT RULES:
-Return ONLY executable Python code.
-No explanations.
-No markdown
-No ```
-No extra text
-Start directly with the code
-End directly with the code

APP RULES:
-Build ONLY a simple MVP.
-Beginner Friendly
-Interactive app
-Keep under 300 lines
-Include basic validation
-Avoid unneccessary complexity

Task:
{task}

Plan:
{plan}

Feedback:
{feedback}
"""
    return ask_agent("coder",prompt,max_tokens=2200)

#### TESTER AGENT####
def tester(task,code):
    prompt=f"""
    Write minimal python tests.
    
STRICT:
-Essential tests only
-Use assert
-No markdown
-Keep short
-Focus on logic

Task:
{task}

Code:
{code}
    """
    return ask_agent("tester",prompt,max_tokens=700)

#### REVIEWER AGENT####
def reviewer(code,test_results):
    prompt=f"""
    Review quickly.
    
    STRICT:
    -Return APPROVED if good
    -Otherwise return only top critical fixes
    -Keep under 80 words
    

Code:
{code}

Tests:
{test_results}
    """
    return ask_agent("reviewer",prompt,max_tokens=300)


### RUN FILE###
def run_python_file(filename,code):
    code=clean_code(code)
    with open(filename,"w",encoding="utf-8") as f:
        f.write(code)
    syntax_check=subprocess.run(["python","-m","py_compile",filename],capture_output=True,text=True)
    if syntax_check.returncode!=0:
        return "", syntax_check.stderr
    
    return "SYNTAX OK", ""


# ---------------------------
# MAIN MULTI-AGENT LOOP
# ---------------------------
def run_multi_agent(task, max_iters=4):
    # -------------------
    # PLANNER
    # -------------------
    divider("🧠 PLANNER AGENT")
    plan = planner(task)
    print(preview(plan, 1000))

    feedback = ""

    for i in range(max_iters):
        divider(f"⚙️ ITERATION {i+1}")

        # -------------------
        # CODER
        # -------------------
        time.sleep(1)
        divider("✍️ CODER AGENT")
        print("Building app based on planner steps...\n")

        code = coder(task, plan, feedback)

        print(preview(code, 1500))

        run_out, run_err = run_python_file("generated_app.py", code)

        if run_err:
            divider("❌ CODER RUNTIME ERROR")
            print(preview(run_err, 1000))

            feedback = f"""
Fix these critical issues:
{run_err}
Return corrected code only.
"""
            continue

        # -------------------
        # TESTER
        # -------------------
        time.sleep(1)
        divider("🧪 TESTER AGENT")
        test_code = tester(task, code)

        print(preview(test_code, 1000))

        test_out, test_err = run_python_file("test_app.py", test_code)

        test_results = test_err if test_err else (test_out or "Tests passed")

        divider("🧪 TEST RESULTS")
        print(preview(test_results, 1000))

        # -------------------
        # REVIEWER
        # -------------------
        time.sleep(1)
        divider("🔍 REVIEWER AGENT")
        review = reviewer(code, test_results)

        print(preview(review, 1000))

        # -------------------
        # MANAGER STYLE DECISION
        # -------------------
        divider("🧭 MANAGER DECISION")

        if "APPROVED" in review.upper():
            print("All agents aligned. App approved for final delivery. ✅")

            divider("🎉 FINAL APPROVED APP READY")
            print(code)
            return

        print("Reviewer requested improvements. Sending feedback to coder... 🔁")

        feedback = review

    divider("⚠️ MAX ITERATIONS REACHED")
    print("Returning last generated code:\n")
    print(code)
    
### MAIN LOOP###
if __name__ == "__main__":
    divider("🚀 AI TEAM APP BUILDER")
    user_task = input("Enter task: ")
    run_multi_agent(user_task)
    
    









    



    