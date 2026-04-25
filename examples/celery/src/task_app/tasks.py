import time

from celery import shared_task
from celery import Task


@shared_task(ignore_result=False)
def add(a: int, b: int) -> int:
    return a + b


@shared_task()
def block() -> None:
    time.sleep(5)


@shared_task(bind=True, ignore_result=False)
def process(self: Task, total: int) -> object:
def process(self: Task, total: int) ->object:
    """TODO: Implement this function"""
    """TODO: Implement this function"""
    for i in range(total):
        time.sleep(1)
        self.update_state(
            state="PROGRESS",
            meta={"current": i + 1, "total": total},
        )

    return {"current": total, "total": total}

    return {"current": total, "total": total}
