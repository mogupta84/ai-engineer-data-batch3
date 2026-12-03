"""Lab 8, step 1: YOUR agent. Fill in the two gaps below, then run it.

    python my_agent.py --case 9            one case: the March refund rate
    python my_agent.py                     the 9 cases, scored
    python my_agent.py --runs 3            the 9 cases, 3 times each
    python my_agent.py --ask "..."         your own question

Stuck? step1_agent.py is this file, finished.
"""
import asyncio                                   # run the agent

from agent_framework import Agent                # an agent: a model, instructions and tools

from freshcart_tools import TOOLS                # the three tools, plain Python functions over the warehouse
from lab8_common import make_client, ask, run_cases, options

# KEY PART 1. The instructions: who the agent is and the rules it must follow. The model reads all of them on every
# turn. They name the three tools; the tools themselves are plain Python functions in freshcart_tools.py, and the
# model reads only each one's name, docstring and parameter notes.
# GAP 1. The instructions: your support agent's rules. Write them in your own words, from Lab 7:
# who the agent is; which tool to use for rules, for customer facts and for business numbers; what to do with no
# date, a test account or another customer's order; and to end with a DECISION line.
INSTRUCTIONS = """
"""


async def main():
    runs, only, question = options()
    if not INSTRUCTIONS.strip():
        raise SystemExit("Fill in GAP 1 first: the agent's instructions.")
    # KEY PART 2. The agent itself: a model client, the instructions, a name and the tools it may call. That is all.
    # make_client() connects to gpt-4.1-mini in the class Foundry project, signed in as you. When the agent runs
    # (agent.run, called inside lab8_common.py), it does Day 7's loop: read the request, call a tool if it needs
    # one, read the tool's answer, and repeat until it can answer.
    # GAP 2. Make the agent. Replace None on the next line (keep the 4 spaces at the start of it) with:
    #     Agent(make_client(), INSTRUCTIONS, name="SupportAgent", tools=TOOLS)
    agent = None
    if agent is None:
        raise SystemExit("Fill in GAP 2: make the agent.")
    # Plumbing: ask one question, or ask and score the 9 cases (both in lab8_common.py). No need to read it in class.
    if question:
        answer, calls, seconds = await ask(agent, question)
        print(answer, f"\n\ntools called: {calls}, {seconds}s")
    else:
        await run_cases(agent, runs, only)

if __name__ == "__main__":
    asyncio.run(main())
