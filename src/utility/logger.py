import json
import logging
import os
from logging.handlers import TimedRotatingFileHandler

from src.config.config import LOGGER_PATH

defaults = {
    "log_level": logging.DEBUG,
    "log_format": '%(asctime)s | %(levelname)-8s | %(message)s',
    "datefmt": '%Y-%m-%d %H:%M:%S',
    "console_output": False,
    "default_error_code": 0,
    "source": None
}


class CustomLogger:

    def __init__(self, log_file_path,
                 log_level=defaults["log_level"],
                 log_format=defaults["log_format"],
                 datefmt=defaults["datefmt"],
                 console_output=defaults["console_output"],
                 default_error_code=defaults["default_error_code"],
                 source=defaults["source"]):

        # setup the logger here define the format
        self.log_file_path = log_file_path
        self.log_level = log_level
        self.log_format = log_format
        self.datefmt = datefmt
        self.source = source
        self.stream_handler = console_output
        self.logger = None
        self.default_error_code = default_error_code
        self._setup_logger()
        self.level_map = {"DEBUG": "DEBUG",
                          10: "DEBUG",
                          "INFO": "INFO",
                          20: "INFO",
                          "WARNING": "WARNING",
                          30: "WARNING",
                          "ERROR": "ERROR",
                          40: "ERROR",
                          "CRITICAL": "CRITICAL",
                          50: "CRITICAL"}

    def _setup_level(self):
        self.logger.setLevel(self.log_level)

    def _setup_formatter(self):
        # Create a formatter if a custom log format is provided
        self.formatter = logging.Formatter(self.log_format, datefmt=self.datefmt)

    def _add_file_handler(self):
        # Create a time rotating file handler
        dirname = os.path.dirname(self.log_file_path)
        if dirname != "":
            if not os.path.exists(dirname):
                os.makedirs(dirname)

        file_handler = TimedRotatingFileHandler(self.log_file_path,
                                                when="midnight",
                                                interval=1)
        file_handler.setLevel(self.log_level)
        file_handler.setFormatter(self.formatter)
        file_handler.suffix = "%Y_%m_%d"


        return file_handler

    def _add_console_handler(self):
        console_handler = logging.StreamHandler()
        console_handler.setLevel(self.log_level)
        console_handler.setFormatter(self.formatter)
        return console_handler

    def _setup_logger(self):
        self.logger = logging.getLogger(__name__)
        self._setup_level()
        self._setup_formatter()
        file_handler = self._add_file_handler()
        self.logger.addHandler(file_handler)
        if self.stream_handler:
            console_handler = self._add_console_handler()
            self.logger.addHandler(console_handler)

    def get_logger(self):
        return self.logger

    def _prepare_alert_message(self, debugLevel, message, alert, errorCode):
        json_message = {}
        try:
            if errorCode is None:
                errorCode = self.default_error_code

            if alert:
                message = "".join(message.splitlines())
                message = f"$Alert${self.source}${errorCode}$ {message}"
                json_message = {"debugLevel": self.level_map[debugLevel],
                                "source": self.source,
                                "errorCode": errorCode,
                                "message": message}
        except Exception as ex:
            self.logger.info(str(ex))

        return message, json_message

    def info(self, message, alert=False, errorCode=None):
        message, json_message = self._prepare_alert_message(debugLevel="INFO", message=message,
                                                            alert=alert, errorCode=errorCode)
        self.logger.info(message)
        return json_message

    def warning(self, message, alert=False, errorCode=None):
        message, json_message = self._prepare_alert_message(debugLevel="WARNING", message=message,
                                                            alert=alert, errorCode=errorCode)
        self.logger.warning(message)
        return json_message

    def debug(self, message, alert=False, errorCode=None):
        message, json_message = self._prepare_alert_message(debugLevel="DEBUG", message=message,
                                                            alert=alert, errorCode=errorCode)
        self.logger.debug(message)
        return json_message

    def critical(self, message, alert=False, errorCode=None):
        message, json_message = self._prepare_alert_message(debugLevel="CRITICAL", message=message,
                                                            alert=alert, errorCode=errorCode)
        self.logger.critical(message)
        return json_message

    def error(self, message, alert=False, errorCode=None):
        message, json_message = self._prepare_alert_message(debugLevel="ERROR", message=message,
                                                            alert=alert, errorCode=errorCode)
        self.logger.error(message)
        return json_message

    def log(self, debugLevel, message, alert=False, errorCode=None):

        message, json_message = self._prepare_alert_message(debugLevel=self.level_map[debugLevel],
                                                            message=message,
                                                            alert=alert,
                                                            errorCode=errorCode)

        if debugLevel == 10 or debugLevel == "DEBUG":
            self.logger.debug(message)
        if debugLevel == 20 or debugLevel == "INFO":
            self.logger.info(message)
        if debugLevel == 30 or debugLevel == "WARNING":
            self.logger.warning(message)
        if debugLevel == 40 or debugLevel == "ERROR":
            self.logger.error(message)
        if debugLevel == 50 or debugLevel == "CRITICAL":
            self.logger.critical(message)

        return json_message
logger=CustomLogger(LOGGER_PATH)
