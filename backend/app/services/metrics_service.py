from sqlalchemy.orm import Session

from ..models import RuleMetric


def get_or_create_rule_metric(
    db: Session,
    rule_name: str,
):
    metric = (
        db.query(RuleMetric)
        .filter(
            RuleMetric.rule_name == rule_name
        )
        .first()
    )

    if metric:
        return metric

    metric = RuleMetric(
        rule_name=rule_name,
        signals_created=0,
        alerts_created=0,
        alerts_resolved=0,
        accuracy=0,
    )

    db.add(metric)
    db.commit()
    db.refresh(metric)

    return metric


def increment_signal(
    db: Session,
    rule_name: str,
):
    metric = get_or_create_rule_metric(
        db,
        rule_name,
    )

    metric.signals_created += 1

    db.commit()
    db.refresh(metric)

    return metric


def increment_alert(
    db: Session,
    rule_name: str,
):
    metric = get_or_create_rule_metric(
        db,
        rule_name,
    )

    metric.alerts_created += 1

    db.commit()
    db.refresh(metric)

    return metric


def increment_resolved(
    db: Session,
    rule_name: str,
):
    metric = get_or_create_rule_metric(
        db,
        rule_name,
    )

    metric.alerts_resolved += 1

    if metric.alerts_created > 0:
        metric.accuracy = int(
            (
                metric.alerts_resolved
                /
                metric.alerts_created
            )
            * 100
        )

    db.commit()
    db.refresh(metric)

    return metric