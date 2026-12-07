import time
from datetime import datetime

from sqlalchemy.orm import Session

from ..database import SessionLocal
from ..collectors.collector_manager import get_collector
from ..services.provider_service import get_active_providers
from ..services.quota_service import (
    can_make_request,
    register_request,
)
from ..services.normalizer_service import normalize_event
from ..services.market_capture_service import (
    save_event,
    capture_market,
)


CHECK_INTERVAL_SECONDS = 5


def run_scheduler():
    while True:
        db: Session = SessionLocal()

        try:
            providers = get_active_providers(db)

            for provider in providers:

                if not can_make_request(
                    db,
                    provider,
                ):
                    print(
                        f"[QUOTA] {provider.name} limit reached"
                    )
                    continue

                try:
                    collector = get_collector(provider)

                    print(
                        f"[SCHEDULER] "
                        f"{datetime.now()} "
                        f"running {provider.name}"
                    )

                    raw_events = collector.fetch_events()

                    register_request(
                        db,
                        provider,
                    )

                    saved_events = 0
                    captured_markets = 0

                    for raw_event in raw_events:

                        normalized = normalize_event(
                            provider,
                            raw_event,
                        )

                        save_event(
                            db,
                            normalized,
                        )

                        capture_market(
                            db,
                            normalized,
                        )

                        saved_events += 1
                        captured_markets += 1


                    print(
                        f"[COLLECTOR] "
                        f"{provider.name} "
                        f"events: {saved_events} "
                        f"markets: {captured_markets}"
                    )


                except Exception as error:

                    db.rollback()

                    print(
                        f"[ERROR] "
                        f"{provider.name}: {error}"
                    )

        finally:
            db.close()


        time.sleep(
            CHECK_INTERVAL_SECONDS,
        )