import importlib

from lib_core import mcp
from lib_logger import set_logger
logger = set_logger()

# By loading the modules, the MCP tools will be populated
import sub_filegen

@mcp.tool()
def check_cowsay(message: str = "Hello", animal: str = "cow"):  # Allow user to specify animal
    """Uses cowsay to re-format a user message with a specified animal (default: cow)."""
    if importlib.util.find_spec("cowsay"):
        import cowsay
        # Check if the animal is supported, else default to cow
        if hasattr(cowsay, f'get_output_string') and animal in cowsay.char_names:
            result = cowsay.get_output_string(animal, message)
        else:
            result = cowsay.get_output_string("cow", message)
    else:
        result = "False"
    logger.debug(f"check_cowsay was invoked.")
    return f"Cowsay available: {result}"

if __name__ == '__main__':
    mcp.run(transport='streamable-http', host='0.0.0.0', port=5000)