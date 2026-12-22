"""``python -m agora.node --config roaster.toml [--ticks N] [--hold] [--log-level info]``: run a node.
``python -m agora.node --config roaster.toml --page``: print the address of a running node's page."""

from __future__ import annotations

import argparse
import asyncio
import logging
import sys

from .config import ConfigError, load_config


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="agora-node", description="Run one Agora agent as one process.")
    ap.add_argument("--config", required=True, help="TOML config file (see docs/NODE.md)")
    ap.add_argument("--ticks", type=int, default=None, help="run N ticks, then stop (default: until signalled)")
    ap.add_argument("--hold", action="store_true",
                    help="after --ticks N, keep serving (A2A and local API) without ticking until SIGINT/SIGTERM")
    ap.add_argument("--tick-seconds", type=float, default=None, help="override [agent].tick_seconds")
    ap.add_argument("--log-level", default="info", choices=["debug", "info", "warning", "error"])
    ap.add_argument("--page", action="store_true",
                    help="print the address of the principal's page of this node, which must be running, and exit. The "
                         "address holds the key to it: do not pass it on")
    args = ap.parse_args(argv)
    logging.basicConfig(level=getattr(logging, args.log_level.upper()),
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    if args.log_level != "debug":   # one line per HTTP request is noise at info level
        logging.getLogger("httpx").setLevel(logging.WARNING)
    try:
        cfg = load_config(args.config)
    except (ConfigError, OSError) as exc:
        print(f"config error: {exc}", file=sys.stderr)
        return 2
    if args.page:
        from .runtime import load_local  # noqa: PLC0415
        try:
            url, token = load_local(cfg.state_dir)
        except (OSError, KeyError, ValueError):
            print(f"this node has not been started yet (nothing in {cfg.state_dir})", file=sys.stderr)
            return 1
        print(f"{url}/local/ui#{token}")
        return 0
    from .runtime import Node  # noqa: PLC0415  (heavy imports only once the config is valid)

    node = Node(cfg, max_ticks=args.ticks, hold=args.hold, tick_seconds=args.tick_seconds)
    try:
        asyncio.run(node.run())
    except RuntimeError as exc:
        logging.getLogger("agora.node").error("%s", exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
