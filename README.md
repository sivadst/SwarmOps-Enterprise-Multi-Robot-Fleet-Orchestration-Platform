# SwarmOps

**Enterprise Multi-Robot Fleet Orchestration & Mission Planning Simulator**

SwarmOps is a production-quality, multi-robot fleet management platform designed to orchestrate and simulate fleets of Autonomous Mobile Robots (AMRs), forklifts, and drones. Built with an enterprise-grade architecture, it natively supports mission planning, real-time telemetry, conflict resolution, AI analytics, and a 3D Digital Twin visualization.

## Architecture

This monorepo utilizes a highly decoupled, ROS2-inspired architecture optimized for scalability and modularity.

*   **Frontend**: Next.js 15, React 19, TypeScript, Tailwind CSS, shadcn/ui, React Three Fiber.
*   **Backend**: FastAPI, AsyncIO, WebSockets, SQLAlchemy (AsyncPG), JWT Auth.
*   **Database**: PostgreSQL 16 (persistent storage), Redis (transient state & pub/sub).
*   **Simulation & Worker**: Celery, Redis Brokers. Runs continuously at 2Hz.
*   **Planning Algorithms**: A*, D* Lite, RRT*, Conflict-Based Search (CBS).
*   **Task Allocation**: Hungarian Algorithm, CBBA.
*   **AI Analytics**: Demonstration mode for PyTorch LSTMs, Scikit-Learn Isolation Forests, and GNNs.

## Quick Start (Docker Compose)

The entire environment is configured for a single-command startup.

```bash
docker compose up -d
```

*   **Frontend Dashboard**: http://localhost:3000
*   **Backend API**: http://localhost:8000
*   **OpenAPI Docs**: http://localhost:8000/docs

### Default Credentials
*   **Username**: admin
*   **Password**: admin123
*(Note: These credentials are for development only.)*

## Key Features

1.  **3D Digital Twin**: Live visualization of the warehouse and active robots running at 60 FPS using interpolation.
2.  **Authoritative Backend Simulator**: Core kinematics and task simulation loop runs at an authoritative 2 Hz.
3.  **Real-Time Telemetry**: 10 Hz WebSocket streaming backed by Redis Pub/Sub.
4.  **Deterministic Generation**: Procedurally generated warehouses that remain consistent across restarts.
5.  **Smart Allocation**: Uses Hungarian and Consensus-Based Bundle Algorithms to distribute tasks.
