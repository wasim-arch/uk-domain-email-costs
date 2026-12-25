"""Local stdio MCP server. Only public price lookups are exposed."""
from typing import Annotated, Any
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from pydantic import Field
from compare import compare

server = FastMCP("UK domain and email costs")


@server.tool(
    annotations=ToolAnnotations(
        readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=True
    ),
    structured_output=True,
)
def compare_uk_domain_email(
    inboxes: Annotated[int, Field(strict=True, ge=1, le=5, description="Independent logins, excluding aliases")],
) -> dict[str, Any]:
    """Compare UK .com and 15 GB email mailbox costs for one to five people.

    Return two supplier snapshots and the publisher's separate pre-launch estimate.
    Prices are in GBP pence for year one, renewal and two years. No customer details
    are needed. Cannot check availability, register a domain, order or take payment.
    """
    return compare(inboxes)


if __name__ == "__main__":
    server.run(transport="stdio")
