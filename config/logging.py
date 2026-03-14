# Fixed code here
import logging

# Create and configure logger
logging.basicConfig(
    filename='app.log',
    filemode='w',
    format='%(name)s - %(levelname)s - %(message)s',
    level=logging.DEBUG
)

# Create logger object
logger = logging.getLogger()

def log_error(message):
    """Log error messages."""
    logger.error(message)

def log_info(message):
    """Log info messages."""
    logger.info(message)

def log_debug(message):
    """Log debug messages."""
    logger.debug(message)

def log_warning(message):
    """Log warning messages."""
    logger.warning(message)