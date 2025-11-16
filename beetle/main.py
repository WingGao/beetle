import logging
import asyncio

from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise

from beetle.api import router
from beetle.schedule import TaskScheduler
from beetle.settings import APP_NAME, TORTOISE_ORM, DEV


log = logging.getLogger(__name__)


async def lifespan(app: FastAPI):
    register_tortoise(
        app,
        config=TORTOISE_ORM,
        add_exception_handlers=False,
        generate_schemas=True,
    )
    log.info("Started scheduler")
    scheduler = TaskScheduler()
    scheduler_task = asyncio.create_task(scheduler._run())

    yield

    scheduler.stop()
    try:
        await asyncio.wait_for(scheduler_task, timeout=5)
    except asyncio.TimeoutError:
        pass


app = FastAPI(lifespan=lifespan)
app.include_router(router)


if __name__ == "__main__":
    if DEV:
        import uvicorn

        uvicorn.run(
            "beetle.main:app",
            host="0.0.0.0",
            port=8000,
            # reload=False,
        )
    else:
        from granian import Granian
        from granian.constants import Interfaces

        server = Granian(
            target="beetle.main:app",
            address="0.0.0.0",
            port=8000,
            interface=Interfaces.ASGI,
        )
        server.serve()
