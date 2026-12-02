from jobs.runner import runner


class Scheduler:

    def __init__(self):
        self.running = False

    def start(self):

        self.running = True

        return runner.run_all()

    def stop(self):

        self.running = False


scheduler = Scheduler()
