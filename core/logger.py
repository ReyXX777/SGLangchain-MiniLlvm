import datetime

def log(message: str):
    timestamp = datetime.datetime.now().strftime("[%H:%M:%S]")
    return f"{timestamp} {message}"
