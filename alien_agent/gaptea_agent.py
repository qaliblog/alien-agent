# mypy: ignore-errors
import json
from typing import Any, Dict, List, Optional, Callable, cast, Union

import httpx

from .base import BaseAgent, AgentResponse, AgentToolCall
from .logger import get_logger
from .permissions import PermissionOptions, PermissionRequest, PermissionStatus
from .tools.register_tools import register_default_tools

# Initialize logger
logger = get_logger(__name__)


class GapteaAgent(BaseAgent):
    """
    Gaptea Agent that implements the BaseAgent interface using ChatGPT via Gaptea API.
    Gaptea provides an OpenAI-compatible API for ChatGPT using Selenium automation.
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = "http://localhost:1201",
        model: str = "gpt-3.5-turbo",
        temperature: float = 0.0,
        timeout: int = 180,
        permission_callback: Optional[Callable[[PermissionRequest], PermissionStatus]] = None,
        permission_options: Optional[PermissionOptions] = None,
        default_tool_timeout: int = 300,
        **kwargs
    ):
        """
        Initialize a Gaptea agent.

        Args:
            api_key: Gaptea API key (obtained from the Gaptea server)
            base_url: Base URL for the Gaptea API server (default: http://localhost:1201)
            model: Model to use (default: gpt-3.5-turbo, but Gaptea uses ChatGPT)
            temperature: Temperature parameter for model (0.0 to 1.0)
            timeout: Timeout in seconds for API requests
            permission_callback: Optional callback for permission requests
            permission_options: Permission configuration options
            default_tool_timeout: Default timeout in seconds for tool calls (default: 300s)
            **kwargs: Additional parameters to pass to the model
        """
        logger.info(f"Initializing Gaptea agent with model {model} at {base_url}")

        super().__init__(
            api_key=api_key,
            model=model,
            permission_options=permission_options,
            permission_callback=permission_callback,
            default_tool_timeout=default_tool_timeout,
        )

        self.base_url = base_url.rstrip('/')
        self.temperature = temperature
        self.timeout = timeout

        # Initialize HTTP client
        self.client = httpx.AsyncClient(
            timeout=httpx.Timeout(timeout),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
        )

        # Register default tools
        register_default_tools(self)

        logger.info(f"Gaptea agent initialized successfully")

    def _generate_system_prompt(self) -> str:
        """Generate the system prompt for the Gaptea agent."""
        return """You are an intelligent AI coding assistant powered by ChatGPT through Gaptea.

You have access to various tools that allow you to:
- Read, create, edit, and delete files
- Search through codebases using semantic search or grep
- Run terminal commands safely
- Search the web for information
- Analyze images
- And much more

When using tools:
1. Always provide clear, specific instructions
2. Use the appropriate tool for each task
3. Be mindful of file permissions and safety
4. Explain what you're doing and why

Always be helpful, accurate, and provide well-structured responses."""

    async def chat(self, message: str, user_info: Optional[Dict[str, Any]] = None) -> Union[str, AgentResponse]:
        """
        Send a message to ChatGPT via Gaptea API and get a response.

        Args:
            message: The user's message
            user_info: Optional dict containing info about the user's current state

        Returns:
            Either a string response or a structured AgentResponse with tool calls
        """
        try:
            # Add user message to conversation history
            self.conversation_history.append({"role": "user", "content": message})

            # Prepare the request payload for Gaptea (OpenAI-compatible format)
            payload = {
                "model": self.model,
                "messages": self.conversation_history.copy(),
                "temperature": self.temperature,
                "stream": False
            }

            # Add user info if provided
            if user_info:
                payload["user"] = json.dumps(user_info)

            logger.info(f"Sending request to Gaptea API: {self.base_url}/v1/chat/completions")

            # Make the API request
            response = await self.client.post(
                f"{self.base_url}/v1/chat/completions",
                json=payload
            )

            response.raise_for_status()
            result = response.json()

            # Extract the assistant's message
            if "choices" in result and len(result["choices"]) > 0:
                assistant_message = result["choices"][0]["message"]
                assistant_content = assistant_message.get("content", "")

                # Add assistant response to conversation history
                self.conversation_history.append(assistant_message)

                logger.info(f"Received response from Gaptea API ({len(assistant_content)} chars)")

                # Check if the response contains tool calls (function calling)
                if assistant_message.get("tool_calls"):
                    # Parse tool calls and execute them
                    tool_calls = assistant_message["tool_calls"]
                    executed_tool_calls = []

                    for tool_call in tool_calls:
                        try:
                            tool_name = tool_call["function"]["name"]
                            tool_args = json.loads(tool_call["function"]["arguments"])

                            logger.info(f"Executing tool: {tool_name}")

                            # Check permissions for the tool call
                            permission_request = PermissionRequest(
                                tool_name=tool_name,
                                parameters=tool_args,
                                reasoning=f"Tool call from Gaptea agent: {tool_name}"
                            )

                            permission_status = await self.permission_manager.check_permission_async(permission_request)

                            if permission_status.status != "approved":
                                error_msg = f"Tool call denied: {permission_status.reasoning}"
                                logger.warning(error_msg)
                                executed_tool_calls.append({
                                    "name": tool_name,
                                    "parameters": tool_args,
                                    "output": "",
                                    "error": error_msg,
                                    "thinking": permission_status.reasoning
                                })
                                continue

                            # Execute the tool
                            tool_result = await self._execute_tool(tool_name, tool_args)

                            executed_tool_calls.append({
                                "name": tool_name,
                                "parameters": tool_args,
                                "output": tool_result.get("output", ""),
                                "error": tool_result.get("error"),
                                "thinking": tool_result.get("thinking")
                            })

                        except Exception as e:
                            logger.error(f"Error executing tool {tool_call.get('function', {}).get('name')}: {e}")
                            executed_tool_calls.append({
                                "name": tool_call.get("function", {}).get("name", "unknown"),
                                "parameters": tool_call.get("function", {}).get("arguments", "{}"),
                                "output": "",
                                "error": str(e),
                                "thinking": "Tool execution failed"
                            })

                    # Return structured response with tool calls
                    return AgentResponse(
                        message=assistant_content,
                        tool_calls=executed_tool_calls,
                        thinking="Tool calls executed via Gaptea API"
                    )

                else:
                    # Return simple text response
                    return assistant_content

            else:
                error_msg = "No response received from Gaptea API"
                logger.error(error_msg)
                return error_msg

        except httpx.TimeoutException:
            error_msg = f"Request to Gaptea API timed out after {self.timeout} seconds"
            logger.error(error_msg)
            return error_msg
        except httpx.HTTPStatusError as e:
            error_msg = f"Gaptea API error: {e.response.status_code} - {e.response.text}"
            logger.error(error_msg)
            return error_msg
        except Exception as e:
            error_msg = f"Error communicating with Gaptea API: {str(e)}"
            logger.error(error_msg)
            return error_msg

    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()
        logger.info("Gaptea agent closed")
