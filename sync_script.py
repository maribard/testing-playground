#!/usr/bin/env python3
"""
Folder synchronizer.

Usage example:
    python sync_script.py -s /path/to/source -r /path/to/replica -i 60 -n 10 -l /path/to/logfile.log
    python sync_script.py --source ./src --replica ./rep --interval 10 --amount 1 --log-file sync.log
"""
import argparse
import hashlib
import logging
import os
import shutil
import sys
import time

LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"


class FolderSync:
    """
    Responsible for synchronizing contents of source_folder into replica_folder.
    """

    def __init__(self, source_folder: str, replica_folder: str, logger: logging.Logger):
        self.source = os.path.abspath(source_folder)
        self.replica = os.path.abspath(replica_folder)
        self.logger = logger
        self._validate_paths()

    def _validate_paths(self) -> None:
        """
        Validate that source exists and replica is not inside source and not equal to source.
        """
        if not os.path.exists(self.source):
            raise FileNotFoundError(f"Source folder does not exist: {self.source}")

        if self.source == self.replica:
            raise ValueError("Source and replica folders must be different.")

        if os.path.commonpath([self.source]) == os.path.commonpath([self.source, self.replica]):
            raise ValueError(f"Replica folder '{self.replica}' cannot be inside the source folder '{self.source}'.")

    def ensure_dir(self, path: str) -> None:
        """
        Create directory if missing.
        """
        try:
            os.makedirs(path, exist_ok=True)
        except OSError as e:
            self.logger.error(f"Failed to create directory '{path}': {e}.")
            raise

    @staticmethod
    def _file_hash(path: str) -> str:
        """
        Calculates and returns MD5 hash
        """
        h = hashlib.md5()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
        return h.hexdigest()

    @classmethod
    def _should_copy(cls, src: str, dst: str) -> bool:
        """
        Decide whether to copy from src to dst.
        """
        if not os.path.exists(dst):
            return True
        if os.path.getsize(src) != os.path.getsize(dst):
            return True
        if os.path.getmtime(src) > os.path.getmtime(dst):
            return True
        return cls._file_hash(src) != cls._file_hash(dst)

    def copy_and_update(self) -> None:
        """
        Copy new and updated files from source to replica.
        """
        for root, _dirs, files in os.walk(self.source):
            rel = os.path.relpath(root, self.source)
            replica_root = os.path.join(self.replica, rel) if rel != "." else self.replica
            self.ensure_dir(replica_root)

            for filename in files:
                src_file = os.path.join(root, filename)
                dst_file = os.path.join(replica_root, filename)
                try:
                    if self._should_copy(src_file, dst_file):
                        shutil.copy2(src_file, dst_file)
                        self.logger.info(f"Copied: {src_file} -> {dst_file}")
                except Exception as e:
                    self.logger.error(f"Failed to copy '{src_file}' to '{dst_file}': {e}")
                    raise

    def delete_extras(self) -> None:
        """
        Delete files and directories from replica that are not present in source.
        """
        for root, _dirs, files in os.walk(self.replica, topdown=False):
            rel = os.path.relpath(root, self.replica)
            source_root = os.path.join(self.source, rel) if rel != "." else self.source

            for filename in files:
                dst_file = os.path.join(root, filename)
                src_file = os.path.join(source_root, filename)
                if not os.path.exists(src_file):
                    try:
                        os.remove(dst_file)
                        self.logger.info(f"Deleted file: {dst_file}")
                    except Exception as e:
                        self.logger.error(f"Failed to delete file '{dst_file}': {e}")
                        raise

            if not os.path.exists(source_root):
                if os.path.abspath(root) != os.path.abspath(self.replica):
                    try:
                        os.rmdir(root)
                        self.logger.info(f"Deleted directory: {root}")
                    except OSError as e:
                        self.logger.error(f"Could not remove directory '{root}': {e}")
                        raise

    def synchronize_folders(self) -> None:
        """
        Perform a single synchronization: copy/update/delete.
        """
        self.ensure_dir(self.replica)
        self.copy_and_update()
        self.delete_extras()


def run_synchronization(sync: FolderSync, cycles: int, interval: int, logger: logging.Logger) -> None:
    """
    Run synchronization for a given number of cycles.
    """
    for cycle in range(cycles):
        logger.info(f"Starting cycle {cycle + 1}/{cycles}")
        sync.synchronize_folders()
        logger.info(f"[CYCLE {cycle + 1}/{cycles}] Synchronization completed successfully")

        if cycle < cycles - 1:
            logger.info(f"Waiting {interval} seconds before next cycle...")
            time.sleep(interval)


def configure_logging(log_file_path: str) -> logging.Logger:
    """
    Configure root logger to log to console and to file.
    """
    logger = logging.getLogger("folder_sync")
    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(LOG_FORMAT)

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.INFO)
    logger.addHandler(console_handler)
    logger.debug(f"Console logging activated.")

    # File handler
    if log_file_path:
        try:
            file_handler = logging.FileHandler(log_file_path, mode="a", encoding="utf-8")
            file_handler.setFormatter(formatter)
            file_handler.setLevel(logging.INFO)
            logger.addHandler(file_handler)
            logger.debug(f"File logging activated. Logs will be saved to: {log_file_path}")
        except Exception as e:
            logger.error(f"Failed to create file handler. Continuing with console logging. Error: {e}")

    return logger


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Synchronize source folder to replica folder.")
    parser.add_argument("-s", "--source", required=True, help="Path to source folder")
    parser.add_argument("-r", "--replica", required=True, help="Path to replica folder")
    parser.add_argument("-i", "--interval", type=int, required=True, help="Interval between synchronizations (seconds)")
    parser.add_argument("-n", "--amount", type=int, required=True, help="Number of synchronization cycles")
    parser.add_argument("-l", "--log-file", required=True, help="Path to the log file")

    return parser.parse_args()


def main():
    args = parse_args()
    logger = configure_logging(args.log_file)

    if args.amount <= 0 or args.interval < 1:
        logger.error("Invalid arguments: amount > 0 and interval >= 1 are required.")
        return

    logger.info("Program started. Ctrl+C to stop.")
    logger.info(f"Synchronization: {args.source} -> {args.replica}, cycles={args.amount}, interval={args.interval} sec")

    try:
        sync = FolderSync(source_folder=args.source, replica_folder=args.replica, logger=logger)
        run_synchronization(sync, args.amount, args.interval, logger)
        logger.info("Program finished successfully.")
    except KeyboardInterrupt:
        logger.info("Program stopped by user (Ctrl+C).")
    except Exception as e:
        logger.critical(f"Critical error occurred: {e}")


if __name__ == "__main__":
    main()
