DEFAULT_RETRIES = 3


def retries(config):
    return config.get("retries", DEFAULT_RETRIES)
