"""
Compatibility layer for alien_agent.agent.tools.

This module re-exports tools modules from alien_agent.tools for backward compatibility.
"""

# Import tool modules
import alien_agent.tools.file_tools as file_tools
import alien_agent.tools.search_tools as search_tools
import alien_agent.tools.system_tools as system_tools
import alien_agent.tools.register_tools as register_tools

# Re-export all from the tool modules
__all__ = (
    file_tools.__all__
    + search_tools.__all__
    + system_tools.__all__
    + register_tools.__all__
)

# Try to import optional tools that might be available
try:
    import alien_agent.tools.image_tools as image_tools
    __all__ += image_tools.__all__
except ImportError:
    pass

try:
    import alien_agent.tools.web_tools as web_tools  # type: ignore
    __all__ += web_tools.__all__
except ImportError:
    pass
