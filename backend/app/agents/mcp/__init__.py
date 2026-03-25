try:
    from .client import MCPClient
    MCP_CLIENT_AVAILABLE = True
except ImportError:
    MCP_CLIENT_AVAILABLE = False
    class MCPClient:
        def __init__(self, *args, **kwargs):
            raise ImportError(
                "MCP client requires the 'fastmcp' library. "
                "Install it with: pip install fastmcp"
            )

__all__ = [
    "MCPClient",
]