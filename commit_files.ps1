# SwarmOps - Individual File Commit Script
# This script adds and commits each file one by one with a relevant commit message.

$ErrorActionPreference = "Continue"

# Define file-to-commit-message mapping (order matters - foundational files first)
$commits = @(
    @{ File = ".gitignore"; Message = "chore: add .gitignore for Python, Node.js, and IDE artifacts" },
    @{ File = "README.md"; Message = "docs: add project README with architecture overview and quick start guide" },
    @{ File = "docs/Architecture.md"; Message = "docs: add detailed architecture documentation for system design" },

    # Docker & Infrastructure
    @{ File = "docker-compose.yml"; Message = "infra: add Docker Compose orchestration for full-stack deployment" },
    @{ File = "docker/backend.Dockerfile"; Message = "infra: add Dockerfile for FastAPI backend service" },
    @{ File = "docker/frontend.Dockerfile"; Message = "infra: add Dockerfile for Next.js frontend service" },
    @{ File = "docker/worker.Dockerfile"; Message = "infra: add Dockerfile for Celery background worker service" },

    # Shared assets
    @{ File = "shared/warehouse_layout.json"; Message = "feat(shared): add procedurally generated warehouse layout configuration" },

    # Backend - Core
    @{ File = "backend/requirements.txt"; Message = "feat(backend): add Python dependencies for FastAPI, SQLAlchemy, and ML stack" },
    @{ File = "backend/main.py"; Message = "feat(backend): add FastAPI application entrypoint with CORS and router mounting" },
    @{ File = "backend/core/security.py"; Message = "feat(backend): add JWT authentication and password hashing security module" },

    # Backend - Models
    @{ File = "backend/models/database.py"; Message = "feat(backend): add async SQLAlchemy database engine and session management" },
    @{ File = "backend/models/users.py"; Message = "feat(backend): add User ORM model with role-based access fields" },
    @{ File = "backend/models/warehouse.py"; Message = "feat(backend): add warehouse, robot, and task ORM models with relationships" },

    # Backend - Routers
    @{ File = "backend/routers/auth.py"; Message = "feat(backend): add authentication router with login and registration endpoints" },
    @{ File = "backend/routers/fleet.py"; Message = "feat(backend): add fleet management router for robot CRUD operations" },
    @{ File = "backend/routers/analytics.py"; Message = "feat(backend): add analytics router for fleet performance metrics and insights" },
    @{ File = "backend/routers/websocket.py"; Message = "feat(backend): add WebSocket router for real-time telemetry streaming via Redis pub/sub" },

    # Backend - Tests
    @{ File = "backend/test_auth.py"; Message = "test(backend): add unit tests for authentication endpoints" },
    @{ File = "backend/test_backend.py"; Message = "test(backend): add integration tests for backend API endpoints" },

    # Planning Algorithms
    @{ File = "planning/astar.py"; Message = "feat(planning): implement A* pathfinding algorithm for grid-based navigation" },
    @{ File = "planning/dstar_lite.py"; Message = "feat(planning): implement D* Lite algorithm for dynamic replanning" },
    @{ File = "planning/rrt_star.py"; Message = "feat(planning): implement RRT* algorithm for sampling-based motion planning" },
    @{ File = "planning/cbs.py"; Message = "feat(planning): implement Conflict-Based Search for multi-agent pathfinding" },
    @{ File = "planning/conflict_resolution.py"; Message = "feat(planning): add conflict detection and resolution strategies for fleet coordination" },
    @{ File = "planning/task_allocation.py"; Message = "feat(planning): implement Hungarian algorithm for optimal task-to-robot assignment" },
    @{ File = "planning/cbba.py"; Message = "feat(planning): implement Consensus-Based Bundle Algorithm for distributed task allocation" },

    # Simulation
    @{ File = "simulation/robot.py"; Message = "feat(simulation): add robot kinematic model with state management and movement physics" },
    @{ File = "simulation/engine.py"; Message = "feat(simulation): add simulation engine running authoritative 2Hz update loop" },

    # ML Models
    @{ File = "ml/anomaly_detection.py"; Message = "feat(ml): add Isolation Forest-based anomaly detection for fleet telemetry" },
    @{ File = "ml/battery_lstm.py"; Message = "feat(ml): add LSTM neural network for predictive battery health forecasting" },
    @{ File = "ml/congestion_gnn.py"; Message = "feat(ml): add Graph Neural Network for warehouse congestion prediction" },
    @{ File = "ml/scheduler_dqn.py"; Message = "feat(ml): add Deep Q-Network for reinforcement learning task scheduling" },
    @{ File = "ml/llm_summary.py"; Message = "feat(ml): add LLM-powered natural language fleet status summarization" },
    @{ File = "ml/weights/battery_lstm.pth"; Message = "feat(ml): add pre-trained LSTM model weights for battery prediction" },
    @{ File = "ml/weights/congestion_gnn.pth"; Message = "feat(ml): add pre-trained GNN model weights for congestion prediction" },
    @{ File = "ml/weights/scheduler_dqn.pth"; Message = "feat(ml): add pre-trained DQN model weights for task scheduling" },

    # Worker
    @{ File = "worker/celery_app.py"; Message = "feat(worker): add Celery task worker configuration with Redis broker" },

    # Frontend - Config
    @{ File = "frontend/.gitignore"; Message = "chore(frontend): add Next.js-specific .gitignore rules" },
    @{ File = "frontend/package.json"; Message = "feat(frontend): add Next.js 15 project configuration with React 19 and Three.js dependencies" },
    @{ File = "frontend/package-lock.json"; Message = "chore(frontend): add lockfile for deterministic dependency resolution" },
    @{ File = "frontend/tsconfig.json"; Message = "feat(frontend): add TypeScript configuration with path aliases" },
    @{ File = "frontend/next.config.ts"; Message = "feat(frontend): add Next.js configuration with custom settings" },
    @{ File = "frontend/postcss.config.mjs"; Message = "feat(frontend): add PostCSS configuration for Tailwind CSS processing" },
    @{ File = "frontend/eslint.config.mjs"; Message = "feat(frontend): add ESLint configuration for code quality enforcement" },
    @{ File = "frontend/components.json"; Message = "feat(frontend): add shadcn/ui component configuration" },
    @{ File = "frontend/README.md"; Message = "docs(frontend): add Next.js frontend development documentation" },

    # Frontend - Public Assets
    @{ File = "frontend/public/file.svg"; Message = "feat(frontend): add file icon SVG asset" },
    @{ File = "frontend/public/globe.svg"; Message = "feat(frontend): add globe icon SVG asset" },
    @{ File = "frontend/public/next.svg"; Message = "feat(frontend): add Next.js logo SVG asset" },
    @{ File = "frontend/public/vercel.svg"; Message = "feat(frontend): add Vercel logo SVG asset" },
    @{ File = "frontend/public/window.svg"; Message = "feat(frontend): add window icon SVG asset" },

    # Frontend - Source
    @{ File = "frontend/src/lib/utils.ts"; Message = "feat(frontend): add utility functions with cn() class name merger" },
    @{ File = "frontend/src/app/globals.css"; Message = "feat(frontend): add global CSS with Tailwind directives and theme variables" },
    @{ File = "frontend/src/app/layout.tsx"; Message = "feat(frontend): add root layout component with metadata and font configuration" },
    @{ File = "frontend/src/app/page.tsx"; Message = "feat(frontend): add main dashboard page with fleet overview and controls" },
    @{ File = "frontend/src/app/favicon.ico"; Message = "feat(frontend): add application favicon" },

    # Frontend - UI Components
    @{ File = "frontend/src/components/ui/button.tsx"; Message = "feat(frontend): add reusable Button component with variant system" },
    @{ File = "frontend/src/components/ui/card.tsx"; Message = "feat(frontend): add reusable Card component with header and content slots" },
    @{ File = "frontend/src/components/ui/table.tsx"; Message = "feat(frontend): add reusable Table component with responsive styling" },
    @{ File = "frontend/src/components/DigitalTwin.tsx"; Message = "feat(frontend): add 3D Digital Twin visualization component with React Three Fiber" },

    # Root-level Tests
    @{ File = "test_analytics_endpoints.py"; Message = "test: add analytics API endpoint validation tests" },
    @{ File = "test_fleet_endpoints.py"; Message = "test: add fleet management endpoint validation tests" },
    @{ File = "test_simulation.py"; Message = "test: add simulation engine unit tests" },
    @{ File = "test_validation.sh"; Message = "test: add shell script for end-to-end validation workflow" }
)

$total = $commits.Count
$current = 0

foreach ($entry in $commits) {
    $current++
    $file = $entry.File
    $message = $entry.Message

    Write-Host "[$current/$total] Committing: $file" -ForegroundColor Cyan
    Write-Host "  Message: $message" -ForegroundColor DarkGray

    git add $file 2>&1 | Out-Null
    $addResult = $LASTEXITCODE

    if ($addResult -ne 0) {
        Write-Host "  SKIPPED (file may not exist or is ignored)" -ForegroundColor Yellow
        continue
    }

    # Check if there's anything staged
    $diff = git diff --cached --name-only 2>&1
    if ([string]::IsNullOrWhiteSpace($diff)) {
        Write-Host "  SKIPPED (nothing to commit)" -ForegroundColor Yellow
        continue
    }

    git commit -m $message 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  COMMITTED" -ForegroundColor Green
    } else {
        Write-Host "  FAILED to commit" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "=== All commits complete! ===" -ForegroundColor Green
Write-Host ""
git log --oneline
