import argparse
import asyncio

from l2m_manage.cmd.start import parse_args, start_cmd_options
from l2m_manage.logging import setup_application_logging
from l2m_manage.utils.task import run_asyncio


def setup_trace_ingest_cmd(subparsers: argparse._SubParsersAction) -> None:
    parser = subparsers.add_parser(
        "serve-traces", help="Receive authenticated Worker traces for Tempo."
    )
    start_cmd_options(parser)
    parser.set_defaults(func=run)


def run(args: argparse.Namespace) -> None:
    from l2m_manage.trace_ingest import serve_trace_ingest

    cfg = parse_args(args, for_ingest=True)
    setup_application_logging(cfg, "trace-ingest")
    try:
        run_asyncio(serve_trace_ingest(cfg))
    except (KeyboardInterrupt, asyncio.CancelledError):
        pass

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
