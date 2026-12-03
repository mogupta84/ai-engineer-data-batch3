"""Lab 8, step 1: build the support agent. The Lab 7 support job, now an agent you write in code.

    python step1_agent.py                  ask the 9 cases once and score them
    python step1_agent.py --runs 3         three times each
    python step1_agent.py --ask "..."      ask your own question
"""
import asyncio                                   # run the agent

from agent_framework import Agent                # an agent: a model, instructions and tools

from freshcart_tools import TOOLS                # plain Python functions over the warehouse
from lab8_common import make_client, ask, run_cases, options

# KEY PART 1. The instructions: who the agent is and the rules it must follow. These are Lab 7's rules, word for
# word. The model reads all of them on every turn. They name the three tools; the tools themselves are plain Python
# functions in freshcart_tools.py, and the model reads only each one's name, docstring and parameter notes.
INSTRUCTIONS = """You are FreshCart's support agent. You help support staff decide refund requests.
Use read_refund_policy for every rule and quote its section number. Use get_customer_claims for every fact about a
customer or an order, on the day in the request; if there is no date, ask for it and decide nothing. Trust its numbers,
never the customer's own words.
Use get_official_number for business numbers. If the customer is a test account, say so and do not decide.
If the order belongs to a different customer, say so and share nothing about it.
End every decision with one line: DECISION: eligible, not eligible, or escalate to a supervisor, and why in a few words.
For more than one order, one DECISION line per order."""


async def main():
    runs, only, question = options()
    # KEY PART 2. The agent itself: a model client, the instructions, a name and the tools it may call. That is all.
    # make_client() connects to gpt-4.1-mini in the class Foundry project, signed in as you. When the agent runs
    # (agent.run, called inside lab8_common.py), it does Day 7's loop: read the request, call a tool if it needs
    # one, read the tool's answer, and repeat until it can answer.
    agent = Agent(make_client(), INSTRUCTIONS, name="SupportAgent", tools=TOOLS)
    # Plumbing: ask one question, or ask and score the 9 cases (both in lab8_common.py). No need to read it in class.
    if question:
        answer, calls, seconds = await ask(agent, question)
        print(answer, f"\n\ntools called: {calls}, {seconds}s")
    else:
        await run_cases(agent, runs, only)

if __name__ == "__main__":                       # run only when started, not when another step imports it
    asyncio.run(main())
