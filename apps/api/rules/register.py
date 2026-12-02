from rules.engine import engine
from rules.demo.rule import DemoRule


def register_rules():

    engine.register(
        DemoRule()
    )
