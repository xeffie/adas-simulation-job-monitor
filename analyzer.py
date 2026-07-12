def classify_error(error_message):
    error_message = error_message.lower()

    if "missing" in error_message:
        return "Missing input data"

    elif "timeout" in error_message:
        return "Infrastructure issue"

    elif "out of memory" in error_message:
        return "Resource issue"

    elif "assertion failed" in error_message:
        return "Simulation validation failure"

    elif "invalid configuration" in error_message:
        return "Configuration issue"

    return "Unknown issue"