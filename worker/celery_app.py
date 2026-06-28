from celery import Celery
import os

redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery("swarmops_worker", broker=redis_url, backend=redis_url)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)

@celery_app.task
def run_simulation_loop():
    import asyncio
    from simulation.engine import SimulationEngine
    
    engine = SimulationEngine(num_robots=100, hz=2)
    # We run it synchronously here since Celery workers are typically sync
    loop = asyncio.get_event_loop()
    loop.run_until_complete(engine.run())
