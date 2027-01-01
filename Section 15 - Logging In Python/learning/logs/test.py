from logger import logging
def add(a, b):
    logging.debug("The addition operation took place successfully")
    return a + b
logging.debug("The function is called.")
add(10, 15)