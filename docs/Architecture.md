# SwarmOps Architecture

## Overview
SwarmOps uses an enterprise-grade modular architecture simulating a robotic fleet, task allocation, path planning, AI inference, and telemetry streaming.

## Components
- **Frontend**: Next.js 15 + React Three Fiber for 3D visualizations.
- **Backend**: FastAPI providing REST endpoints and 10Hz WebSockets.
- **Worker**: Celery worker executing the 2Hz simulation engine loop.
- **Database**: PostgreSQL for persistent state and Redis for fast transient telemetry.
- **Planning**: Custom implementations of Hungarian, CBBA, A*, RRT*, and CBS conflict resolution.
- **ML Analytics**: Local demonstration PyTorch and Scikit-learn models.
