import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from server import CASES, get_ai_value_index


async def run():
    assert len(CASES) == 90
    for key in CASES:
        assert not {"firstStep", "validation"}.intersection(CASES[key])
        result = get_ai_value_index(key)
        assert result["scenario"] == result["published"]
    args = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("server.py"))])
    async with stdio_client(args) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            assert len((await session.list_tools()).tools) == 5
            for name, params, expected in [
                ("search_ai_use_cases", {"query":"scrap"}, "manufacturing/quality"),
                ("get_industry_kpis", {"industry":"Manufacturing","role":"cfo"}, "Gross margin"),
                ("get_ai_implementation_plan", {"workflow_id":"manufacturing/quality"}, "source_url"),
                ("get_ai_value_index", {"workflow_id":"manufacturing/energy","data_readiness":2}, "72.5"),
                ("compare_ai_opportunities", {"workflow_ids":["manufacturing/quality","manufacturing/energy"]}, "scenario"),
            ]:
                response = await session.call_tool(name, params)
                assert not response.isError and expected in str(response.content), name
            assert (await session.call_tool("get_ai_value_index", {"workflow_id":"unknown"})).isError
            assert (await session.call_tool("get_ai_value_index", {"workflow_id":"manufacturing/energy","data_readiness":4})).isError


if __name__ == "__main__":
    asyncio.run(run())
