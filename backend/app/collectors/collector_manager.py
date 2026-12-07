from .sharpapi import SharpAPICollector


COLLECTORS = {
    "sharpapi": SharpAPICollector,
    "odds_api": SharpAPICollector,
}


def get_collector(
    provider,
):
    provider_type = provider.provider_type.lower()

    collector_class = COLLECTORS.get(
        provider_type,
    )

    if not collector_class:
        raise ValueError(
            f"No collector registered for provider type: {provider_type}"
        )

    return collector_class(
        provider,
    )