#!/usr/bin/env python3

"""
Test script to verify imports work correctly.
Tests both direct imports from alien_agent and backward-compatible imports from cursor_agent_tools.agent.
"""

print("=== Testing direct alien_agent imports ===")

try:
    import alien_agent
    print("Import of alien_agent: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent: FAILED - {e}")

try:
    from alien_agent import create_agent
    print("Import of alien_agent.create_agent: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.create_agent: FAILED - {e}")

try:
    from alien_agent.base import BaseAgent
    print("Import of alien_agent.base.BaseAgent: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.base.BaseAgent: FAILED - {e}")

try:
    from alien_agent.claude_agent import ClaudeAgent
    print("Import of alien_agent.claude_agent.ClaudeAgent: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.claude_agent.ClaudeAgent: FAILED - {e}")

try:
    from alien_agent.openai_agent import OpenAIAgent
    print("Import of alien_agent.openai_agent.OpenAIAgent: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.openai_agent.OpenAIAgent: FAILED - {e}")

try:
    from alien_agent.ollama_agent import OllamaAgent
    print("Import of alien_agent.ollama_agent.OllamaAgent: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.ollama_agent.OllamaAgent: FAILED - {e}")

try:
    from alien_agent.gaptea_agent import GapteaAgent
    print("Import of alien_agent.gaptea_agent.GapteaAgent: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.gaptea_agent.GapteaAgent: FAILED - {e}")

try:
    from alien_agent.permissions import PermissionOptions
    print("Import of alien_agent.permissions.PermissionOptions: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.permissions.PermissionOptions: FAILED - {e}")

try:
    from alien_agent.interact import run_agent_interactive, run_agent_chat
    print("Import of alien_agent.interact functions: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.interact functions: FAILED - {e}")

try:
    from alien_agent.factory import create_agent
    print("Import of alien_agent.factory.create_agent: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.factory.create_agent: FAILED - {e}")

try:
    import alien_agent.tools.file_tools
    print("Import of alien_agent.tools.file_tools: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.tools.file_tools: FAILED - {e}")

try:
    from alien_agent.tools.file_tools import read_file
    print("Import of alien_agent.tools.file_tools.read_file: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.tools.file_tools.read_file: FAILED - {e}")

try:
    from alien_agent.tools.file_tools import edit_file, list_directory, delete_file
    print("Import of alien_agent.tools.file_tools advanced functions: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.tools.file_tools advanced functions: FAILED - {e}")

try:
    from alien_agent.tools.search_tools import codebase_search, grep_search, file_search
    print("Import of alien_agent.tools.search_tools functions: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.tools.search_tools functions: FAILED - {e}")

try:
    from alien_agent.tools.system_tools import run_terminal_command
    print("Import of alien_agent.tools.system_tools.run_terminal_command: SUCCESS")
except ImportError as e:
    print(f"Import of alien_agent.tools.system_tools.run_terminal_command: FAILED - {e}")

print("\n=== Testing backward-compatible cursor_agent_tools.agent imports ===")

try:
    import cursor_agent_tools.agent
    print("Import of cursor_agent_tools.agent: SUCCESS")
except ImportError as e:
    print(f"Import of cursor_agent_tools.agent: FAILED - {e}")

try:
    from cursor_agent_tools.agent import create_agent
    print("Import of cursor_agent_tools.agent.create_agent: SUCCESS")
except ImportError as e:
    print(f"Import of cursor_agent_tools.agent.create_agent: FAILED - {e}")

try:
    from cursor_agent_tools.agent import BaseAgent
    print("Import of cursor_agent_tools.agent.BaseAgent: SUCCESS")
except ImportError as e:
    print(f"Import of cursor_agent_tools.agent.BaseAgent: FAILED - {e}")

try:
    from cursor_agent_tools.agent import ClaudeAgent
    print("Import of cursor_agent_tools.agent.ClaudeAgent: SUCCESS")
except ImportError as e:
    print(f"Import of cursor_agent_tools.agent.ClaudeAgent: FAILED - {e}")

try:
    from cursor_agent_tools.agent import GapteaAgent
    print("Import of cursor_agent_tools.agent.GapteaAgent: SUCCESS")
except ImportError as e:
    print(f"Import of cursor_agent_tools.agent.GapteaAgent: FAILED - {e}")

try:
    from cursor_agent_tools.agent.tools.file_tools import read_file
    print("Import of cursor_agent_tools.agent.tools.file_tools.read_file: SUCCESS")
except ImportError as e:
    print(f"Import of cursor_agent_tools.agent.tools.file_tools.read_file: FAILED - {e}")

print("\n=== Import testing completed ===")