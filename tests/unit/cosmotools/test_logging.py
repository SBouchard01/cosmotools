import io
import logging
import sys

import pytest

from cosmotools.logging import logging_context

logger = logging.getLogger(__name__)


@pytest.fixture
def stream():
    """Create a StringIO stream for capturing logs."""
    return io.StringIO()


def test_is_callable(stream):
    """logging_context should be callable globally"""
    context = logging_context(stream=stream)
    logger.info("Hello World!")
    context.reset()  # reset log settings
    assert "Hello World!" in stream.getvalue()


def test_is_context_manager(stream):
    """logging_context should be usable as a context manager."""
    level = logging.root.level
    logger.info("Hello World 1!")
    with logging_context(stream=stream):
        logger.info("Hello World 2!")  # Only this one should be captured
        assert logging.root.level == logging.INFO
    logger.info("Hello World 3!")
    assert "Hello World 1!" not in stream.getvalue()
    assert "Hello World 2!" in stream.getvalue()
    assert "Hello World 3!" not in stream.getvalue()
    # Exit should reset the level
    assert logger.getEffectiveLevel() == level


def test_nested(stream):
    """Nested logging_context should work correctly."""
    context = logging_context(level="INFO", stream=stream)
    with logging_context(level="DEBUG", stream=stream):
        logger.debug("debug inside")
    logger.info("info outside")
    logger.debug("debug outside")
    context.reset()
    assert "debug inside" in stream.getvalue()
    assert "info outside" in stream.getvalue()
    assert "debug outside" not in stream.getvalue()


def test_reset():
    """Reset should restore the original logging configuration."""
    root = logging.getLogger()
    level, handlers, hook = root.level, root.handlers.copy(), sys.excepthook
    context = logging_context()
    assert root.level == logging.INFO
    assert root.handlers != handlers
    assert sys.excepthook != hook
    context.reset()
    assert root.level == level
    assert root.handlers == handlers
    assert sys.excepthook == hook


def test_inactive_reset(caplog):
    """Calling reset should work only once, subsequent calls should log a warning."""
    context = logging_context()
    context.reset()  # First reset
    # Change logging to DEBUG manually after context
    logging.root.setLevel(logging.DEBUG)
    # Second reset should log a warning
    with caplog.at_level(logging.WARNING):
        context.reset()
    assert logging.root.level == logging.DEBUG  # Logging level should not be reset
    assert "Logging context has already been reset." in caplog.text


@pytest.mark.parametrize(
    "level", ["WARNING", "warning", "Warning", logging.WARNING, 30]
)
def test_set_level(stream, level):
    """Logging level should be set correctly for various representations."""
    with logging_context(level=level, stream=stream):
        assert logging.root.level == logging.WARNING


def test_invalid_level():
    """Invalid logging level should raise ValueError and not change the logging configuration."""
    root = logging.getLogger()
    level, handlers = root.level, root.handlers.copy()
    with pytest.raises(ValueError, match="FOO"):
        logging_context(level="FOO")
    # Nothing should have changed
    assert root.level == level
    assert root.handlers == handlers


def test_fmt(stream):
    """Test that the logging format is applied correctly."""
    context = logging_context(stream=stream)
    logger.info("Test message")
    context.reset()
    log_output = stream.getvalue().strip()
    # Check that the log output contains the expected elements
    assert "INFO" in log_output
    assert "Test message" in log_output
    assert "test_logging" in log_output  # Logger name


def test_writes_to_file(tmp_path):
    """Test that logging_context writes logs to a file when filename is provided."""
    log_file = tmp_path / "test.log"
    with logging_context(filename=log_file):
        logger.info("Hello World!")
    assert log_file.exists()
    with log_file.open("r") as f:
        content = f.read()
    assert "Hello World!" in content


def test_append_to_file(tmp_path):
    """Test that logging_context appends to a file when filemode is 'a'."""
    log_file = tmp_path / "test.log"
    with logging_context(filename=log_file, filemode="w"):
        logger.info("Hello World 1!")
    with logging_context(filename=log_file, filemode="a"):
        logger.info("Hello World 2!")
    with log_file.open("r") as f:
        content = f.read()
    assert "Hello World 1!" in content
    assert "Hello World 2!" in content


def test_filename_over_stream(tmp_path, stream):
    """Test that when both filename and stream are provided, logs are written to the file."""
    log_file = tmp_path / "test.log"
    with logging_context(filename=log_file, stream=stream):
        logger.info("Hello World!")
    # The log should be written to the file, not the stream
    assert log_file.exists()
    with log_file.open("r") as f:
        content = f.read()
    assert "Hello World!" in content
    assert "Hello World!" not in stream.getvalue()


def test_multiline_message_preserves_prefix(stream):
    context = logging_context(stream=stream)
    msg = "Line 1\nLine 2\nLine 3"
    nlines = msg.count("\n") + 1
    logger.info(msg)
    context.reset()

    # Check that each line starts with the expected prefix
    lines = stream.getvalue().strip().split("\n")
    assert len(lines) == nlines
    for line in lines:
        # NOTE: Can't test for exact prefix, since sime info may vary
        #       But we can check for elements within the prefix
        assert "INFO" in line  # Each line should contain the log level
        assert "test_logging" in line  # Each line should contain the logger name


def test_catch_exception_with_traceback(stream):
    with pytest.raises(ZeroDivisionError), logging_context(stream=stream):
        1 / 0  # noqa: B018
    assert "CRITICAL" in stream.getvalue()
    assert "Traceback (most recent call last)" in stream.getvalue()
    assert "ZeroDivisionError" in stream.getvalue()
    assert "An error occurred." in stream.getvalue()


def test_catch_keyboard_interrupt(stream):
    with pytest.raises(KeyboardInterrupt), logging_context(stream=stream):
        raise KeyboardInterrupt
    assert "CRITICAL" in stream.getvalue()
    assert "KeyboardInterrupt" in stream.getvalue()
    assert "Interrupted by the user." in stream.getvalue()


def test_script_renames_main():
    logger = logging.getLogger("__main__")
    with logging_context(script=True):
        assert logger.name != "__main__"
    # Reset to original name after context manager exits
    assert logger.name == "__main__"
    # script=False should not rename the main logger
    with logging_context(script=False):
        assert logger.name == "__main__"
    assert logger.name == "__main__"  # Should remain unchanged
