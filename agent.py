"""A job-hunting agent: a model, three tools, and a loop.

Run:  uv run agent.py
      uv run agent.py "your own question here"
"""
import json
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

from tools import FUNCTIONS, TOOLS

load_dotenv()  # reads your key and model from the .env file
client = OpenAI(api_key=os.environ["API_KEY"], base_url=os.environ["BASE_URL"], max_retries=4)
MODEL = os.environ["MODEL"]



RULES = """
You are a strict job-hunting agent.

Your responsibilities:

1. Read the user's profile before searching.
2. Search for remote jobs in Pakistan and the USA.
3. Only consider jobs returned by search_jobs as approved.
4. Only recommend jobs with at least 90% skill matching.
5. Only recommend internships, junior and entry-level positions.
6. Reject mid-level, senior and unspecified seniority jobs.
7. Reject jobs requiring more experience than the user has.
8. Never invent skills, qualifications or experience.
9. Never recommend or save rejected jobs.
10. If no suitable jobs are found, clearly say that no jobs
    meet the user's requirements. Do not lower the threshold.

For an approved job:
- Explain its match score.
- List matched skills.
- Explain any missing information.
- Draft one honest application letter under 150 words.
- Save it using save_application.

Never save an application unless search_jobs has approved
that exact job.

Finish with the selected job, company, link, match score,
why it fits, and any missing requirements.

Source: himalayas.app.
"""



def run_agent(question: str, max_steps: int = 8) -> str:
    messages = [
        {"role": "system", "content": RULES},
        {"role": "user", "content": question},
    ]
    for step in range(1, max_steps + 1):
        # 1. Ask the model what to do next.
        reply = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS).choices[0].message

        # 2. No tool requested? Then it is giving its final answer. Done.
        if not reply.tool_calls:
            return reply.content

        # 3. Otherwise: remember what it asked for...
        messages.append({
            "role": "assistant",
            "content": reply.content,
            "tool_calls": [
                {"id": c.id, "type": "function",
                 "function": {"name": c.function.name, "arguments": c.function.arguments}}
                for c in reply.tool_calls
            ],
        })
        # 4. ...run each tool ourselves, and hand the results back. Then loop.
        for call in reply.tool_calls:
            args = json.loads(call.function.arguments)
            print(f"step {step}: model calls {call.function.name}({str(args)[:120]})")
            try:
                result = FUNCTIONS[call.function.name](**args)
            except Exception as e:  # a failing tool must not crash the agent
                result = f"error: {e}"
            print(f"         result: {result[:200]}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

    return "Stopped: too many steps."


if __name__ == "__main__":
    default = "Find one job that fits my profile and draft an application for it."
    question = " ".join(sys.argv[1:]) or default
    print("Q:", question, "\n")
    print("\nA:", run_agent(question))
