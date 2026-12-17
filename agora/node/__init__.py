"""Run one Agora agent as one OS process: config, persistence, local control API, tick loop.

    python -m agora.node --config roaster.toml [--ticks N] [--hold]
    python -m agora.node.localnet --dir /tmp/agora-localnet --ticks 12

See docs/NODE.md.
"""

from .config import ConfigError, NodeConfig, load_config, parse_config
from .principal import AutoPrincipal

__all__ = ["ConfigError", "NodeConfig", "load_config", "parse_config", "AutoPrincipal"]
