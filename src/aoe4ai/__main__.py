"""Entry point for the harness."""
import argparse

from harness.driver import Driver
from harness.gameshim.channel import ModWatcher


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoe4-harness", description="Run the AoE4 Agent harness.")
    parser.parse_args()

    driver = Driver()

    watcher = ModWatcher()
    watcher.start(driver)


if __name__ == "__main__":
    main()
