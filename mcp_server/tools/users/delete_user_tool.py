from typing import Any

from mcp_server.tools.users.base import BaseUserServiceTool


class DeleteUserTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        #Provide tool name as `delete_user`
        return "delete_user"

    @property
    def description(self) -> str:
        #Provide description of this tool
        return "Delete a user by their unique ID"

    @property
    def input_schema(self) -> dict[str, Any]:
        # Provide tool params Schema. This tool applies user `id` (number) as a parameter and it is required
        return {
            "type": "object",
            "properties": {
                "id": {
                    "type": "integer",
                    "description": "The unique identifier of the user to delete"
                }
            },
            "required": ["id"]
        }

    async def execute(self, arguments: dict[str, Any]) -> str:
        # 1. Get int `id` from arguments
        user_id = int(arguments["id"])
        # 2. Call user_client delete_user and return its results (it is async, don't forget to await)
        return await self._user_client.delete_user(user_id)