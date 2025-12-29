"""
Compatibility layer for alien_agent.agent (formerly alien_agent.agent).

This module re-exports all functionality from alien_agent for backward compatibility.
"""

# Re-export main objects from alien_agent
from .. import (
    # Core functionality
    BaseAgent,
    create_agent,
    run_agent_interactive,
    run_agent_chat,
    PermissionOptions,

    # Agent implementations
    ClaudeAgent,
    OpenAIAgent,
    OllamaAgent,
    GapteaAgent,
)

# Re-export from specific modules if needed
from ..permissions import (
    PermissionManager,
    PermissionRequest,
    PermissionStatus,
)

# Make tools available through the agent module if needed
from .. import tools
