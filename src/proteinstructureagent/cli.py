"""Command-line entry point for ProteinStructureAgent."""

import logging
import os

from proteinstructureagent.server import main as server_main

logger = logging.getLogger("ProteinStructureAgent")


def main() -> None:
    log_level = os.getenv("PROTEIN_STRUCTURE_LOG_LEVEL", "INFO")
    logging.basicConfig(level=getattr(logging, log_level.upper(), logging.INFO))
    logger.info("Starting ProteinStructureAgent")
    server_main(log_level=log_level)


if __name__ == "__main__":
    main()
