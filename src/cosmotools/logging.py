"""Tools for logging and exception handling."""

import datetime as dt
import logging
import sys
from pathlib import Path
from traceback import format_exception
from typing import TYPE_CHECKING, Self, TextIO

if TYPE_CHECKING:
    from types import TracebackType

logger = logging.getLogger(__name__)


class Formatter(logging.Formatter):
    """Wrapper around logging.Formatter to handle multi-line messages with the same prefix."""

    def format(self, record: logging.LogRecord) -> str:
        """
        Format the specified record as text.

        If the message contains newlines, each line will be prefixed with the same prefix as the first line.
        """
        text = super().format(record)
        if "\n" in text:
            msg = record.message  # Save the message
            record.message = ""  # Clear the message to get the prefix only
            prefix = self.formatMessage(record)
            text = text.replace("\n", "\n" + prefix)
            record.message = msg  # Restore the message
        return text


class LoggerContext:
    """
    Context helper to set up the global logging configuration.

    Wraps around the :mod:`logging` API with additional features:
    - Can be used as a context manager to reset the logging configuration after exiting the context.
    - Can be used as a single-use function to set the logging configuration globally.
    - Can log uncaught exceptions using a custom exception handler.
    - Can log to a file or to a stream (stdout by default).
    - Provides a fixed logging format with several informations.
    - Default to overwrite mode for file logging.2

    Notes
    -----
    The context manager can be used to temporarily silence logs by using `logging_context(level=logging.CRITICAL)`.

    Example
    -----
    For a single-use configuration:
    >>> logging_context(level="DEBUG")
    >>> logging.debug("Hello World!")

    For a context manager configuration:
    >>> with logging_context(level="DEBUG"):
    >>>     logging.debug("Hello World!")
    """

    def __init__(
        self,
        level: int | str = logging.INFO,
        stream: TextIO = sys.stdout,
        filename: Path | str | None = None,
        filemode: str = "w",
        script: bool = False,
        **kwargs,
    ) -> None:
        """
        Set up the global logging configuration.

        Parameters
        ----------
        level: int | str, optional
            Logging level. Can be an integer or a string (e.g., "INFO", "DEBUG"). Default is logging.INFO.
        stream: TextIO, optional
            Stream to log to. Default is `sys.stdout`. Ignored if filename is provided.
        filename: Path | str, optional
            File path to log to. If provided, logs will be written to this file instead of the stream. Default is None.
        filemode: str, optional
            File mode to open the log file. Default is "w" (overwrite). Ignored if filename is not provided.
        script: bool, optional
            If True, the main logger will be named after the script's filename. Default is False.
        **kwargs: Additional keyword arguments
            Additional keyword arguments to pass to :class:`logging.FileHandler`. Ignored if filename is not provided.
        """
        root = logging.getLogger()
        if isinstance(level, str):
            level = level.upper()

        # Store default logger config values
        self._level = root.getEffectiveLevel()
        self._handlers = root.handlers.copy()
        self._excepthook = sys.excepthook
        self._script = script

        # TODO: Add process ID / MPI rank / JAX process ?
        fmt = "[%(asctime)s] [%(relativeCreated)7dms] %(levelname)-8s %(name)s:%(lineno)d: %(message)s"
        datefmt = "%Y-%m-%d %H:%M:%S"

        if filename is not None:
            Path(filename).parent.mkdir(parents=True, exist_ok=True)
            handler = logging.FileHandler(filename, mode=filemode, **kwargs)
        else:
            handler = logging.StreamHandler(stream)
        handler.setFormatter(Formatter(fmt, datefmt))
        root.setLevel(level)
        for h in self._handlers:
            root.removeHandler(h)  # Remove existing handlers to avoid duplicate logs
        root.addHandler(handler)
        sys.excepthook = exception_handler

        # Rename the main logger to the script name if requested
        main = logging.getLogger("__main__")
        main_fn = getattr(sys.modules["__main__"], "__file__", None)
        if script and main_fn:
            main_fn = Path(main_fn)
            main.name = main_fn.name  # Rename main logger

        self._active = True  # Flag to indicate if the context is active

        _now = dt.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S")
        logger.debug("Starting logging context at %s", _now)

    def __enter__(self) -> Self:
        """Enter context."""
        return self

    def __exit__(
        self,
        exc: type[BaseException] | None,
        value: BaseException | None,
        tb: TracebackType | None,
    ) -> bool:
        """Reset initailization and exit context."""
        if exc is not None:
            exception_handler(exc, value, tb)
        self.reset()
        return False

    def reset(self) -> None:
        """
        Reset the logging configuration to its original state before the context was entered.

        This method restores the logging level, handlers, and exception hook to their original values.
        """
        if not self._active:
            logger.warning("Logging context has already been reset.")
            return
        _now = dt.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S")
        logger.debug("Exiting logging context at %s", _now)

        logging.basicConfig(level=self._level, handlers=self._handlers, force=True)
        sys.excepthook = self._excepthook
        if self._script:  # Only reset the main logger name if it was changed
            logging.getLogger("__main__").name = "__main__"

        self._active = False  # Mark the context as inactive to prevent multiple resets


logging_context = LoggerContext  # Function-like alias


def exception_handler(
    exc: type[BaseException],
    value: BaseException | None,
    tb: TracebackType | None,
) -> None:
    """
    Exception handler to replace `sys.excepthook`.

    Logs the formatted exception at the CRITICAL level.
    Function parameters are passed to :func:`traceback.format_exception`.

    Parameters
    ----------
    exc: type[BaseException]
        The exception instance trigerring the hook.
    value: BaseException
        The exception triggering the hook if provided with a traceback.
    tb: TracebackType (optional)
        The traceback of the error to format if provided with `value`.
    """
    logger = logging.getLogger("Exception")
    line = "=" * 100
    traceback = format_exception(exc, value, tb)
    logger.critical("\n" + line + "\n" + "".join(traceback) + line)
    if exc is KeyboardInterrupt:
        logger.critical("Interrupted by the user.")
    else:
        logger.critical("An error occurred.")
