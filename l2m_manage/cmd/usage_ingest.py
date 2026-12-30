import argparse
import asyncio
import logging

from l2m_manage.cmd.start import parse_args, start_cmd_options
from l2m_manage.logging import setup_application_logging
from l2m_manage.usage_ingest import serve_usage_ingest
from l2m_manage.utils.task import run_asyncio

logger = logging.getLogger(__name__)


def setup_usage_ingest_cmd(subparsers: argparse._SubParsersAction):
    parser: argparse.ArgumentParser = subparsers.add_parser(
        "serve-usage",
        help="Run the gateway usage-report ingest service.",
        description=(
            "Run the gateway usage-report ingest service. Started by the "
            "container's usage-ingest s6 service, or as its own deployment "
            "alongside the server."
        ),
    )
    # The same options as ``l2m-manage start``: the service must derive the
    # same gateway token and database URL from the same arguments.
    start_cmd_options(parser)

    parser.set_defaults(func=run)


def run(args: argparse.Namespace):
    cfg = parse_args(args, for_ingest=True)
    setup_application_logging(cfg, "usage-ingest")
    logger.info(f"Serving L2M Manage usage ingest on port {cfg.usage_ingest_port}.")
    try:
        run_asyncio(serve_usage_ingest(cfg))
    except (KeyboardInterrupt, asyncio.CancelledError):
        pass

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
