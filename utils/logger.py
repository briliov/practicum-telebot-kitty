"""This module provides a Logger class to manage logging configuration for
the application. It loads settings from a YAML file and sets up logging
accordingly, creating necessary directories for log files if they do not
exist. If the configuration file is missing or cannot be loaded, it falls
back to basic logging settings and logs an appropriate warning or error
message."""

import logging.config
import yaml
import os
from pathlib import Path


class Logger:
    """Class to manage logging configuration."""

    def __init__(self,
                 config_path='.etc/logging.yaml',
                 logging_dit='./logs'):
        self.config_path = config_path

    def _prepare_environment(self, config):
        """Automatically creates directories for all log files specified
        in YAML."""
        handlers = config.get('handlers', {})
        for handler in handlers.values():
            if 'filename' in handler:
                log_file = Path(handler['filename'])
                log_file.parent.mkdir(parents=True, exist_ok=True)

    def setup(self):
        """Loads settings and initializes logging."""
        if not os.path.exists(self.config_path):
            logging.basicConfig(level=logging.INFO)
            logging.warning(f'Config {self.config_path} not found! Using ',
                            'basic settings.')
            return
        try:
            with open(self.config_path, 'rt', encoding='utf-8') as f:
                config = yaml.safe_load(f)
            self._prepare_environment(config)
            logging.config.dictConfig(config)
            logging.info("Logging successfully configured via YAML.")
        except Exception as e:
            logging.basicConfig(level=logging.ERROR)
            logging.error(f"Failed to load config: {e}")
