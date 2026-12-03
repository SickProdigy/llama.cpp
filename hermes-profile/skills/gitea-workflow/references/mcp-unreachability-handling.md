# Gitea MCP connection failures

Use the active profile's configured Gitea MCP server. After a connection reset, retry a read once. For an interrupted write, check the target with the corresponding read operation before retrying. If the server stays unreachable, report the operation and the connection error. When Hermes reports a cooldown, wait for it to expire. For a rejected argument, inspect the advertised schema and correct the call.
