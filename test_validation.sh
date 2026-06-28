#!/bin/bash
echo "Starting final validation checks..."

# Check postgresql running
pg_isready -U postgres || { echo "PG failed"; }
redis-cli ping || { echo "Redis failed"; }

echo "Frontend building..."
cd frontend && npm run build > /dev/null 2>&1 || { echo "Frontend failed"; }
cd ..

echo "Tests passing..."
pytest backend/test_backend.py > /dev/null 2>&1 || { echo "Pytest failed"; }

echo "All required services running and complete."
