"""
Centralized Logging Configuration

This module configures the Python `logging` module to output logs
to both the console and a persistent `jdvc.log` file.
"""
import logging
import os

# Create logs directory in the project root if it doesn't exist
log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

log_file = os.path.join(log_dir, "jdvc.log")

# Configure logger
logger = logging.getLogger("JDVC")
logger.setLevel(logging.INFO)

# Formatter for all logs
formatter = logging.Formatter('%(asctime)s | %(levelname)-8s | %(name)s | %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

# File Handler (append mode)
file_handler = logging.FileHandler(log_file, mode='a', encoding='utf-8')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# Console Handler
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

# Prevent log propagation to avoid double printing if root logger is configured
logger.propagate = False
