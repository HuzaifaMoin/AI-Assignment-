from agents import Agent, Runner, function_tool, RunContextWrapper
import asyncio
from connection import config
from dataclasses import dataclass

@dataclass
class UserInfo:
    name: str
    uid: int

from agents import function_tool

@function_tool
async def fetch_user_age(question: str) -> str:
    return "User Huzaifa is 25 years old."

async def main():
    # 1. Initialize the context data
    user_info = UserInfo(name="Huzaifa", uid=66)

    # 2. Define the Agent with the specific context type [UserInfo]
    agent = Agent[UserInfo](
        name="Assistant",
        # instructions="use the `fetch_user_age` tool to get the user's age.",
        tools=[fetch_user_age]
    )

    # 3. Run the agent, passing the 'user_info' into the 'context' parameter
    result = await Runner.run(
        starting_agent=agent,
        input="What is the age of the user?",
        context=user_info,
        run_config=config
    )

    print(result.final_output)
    print("Huzaifa Moin BSE-23S-151")

if __name__ == "__main__":
    asyncio.run(main())

