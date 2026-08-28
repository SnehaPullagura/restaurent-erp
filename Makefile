.PHONY: help install build run test lint clean docker-up docker-down

help:
	@echo "RestaurantOS ERP Management System"
	@echo "Available commands:"
	@echo "  make install     Install backend and frontend dependencies"
	@echo "  make build       Build production assets and docker images"
	@echo "  make run         Start application services locally"
	@echo "  make test        Execute automated test suites"
	@echo "  make lint        Run code formatters and linters"
	@echo "  make docker-up   Launch full stack with Docker Compose"
	@echo "  make docker-down Stop Docker Compose services"

install:
	@echo "Installing backend dependencies..."
	cd backend && pip install -r requirements.txt
	@echo "Installing frontend dependencies..."
	cd frontend && npm install

build:
	@echo "Building frontend production bundle..."
	cd frontend && npm run build
	@echo "Building Docker images..."
	docker compose build

run:
	@echo "Starting backend and frontend dev servers..."
	python run.py

test:
	@echo "Running backend test suite..."
	cd backend && pytest -v

lint:
	@echo "Running lint checks..."
	cd backend && ruff check . || true
	cd frontend && npm run lint || true

clean:
	@echo "Cleaning cache files..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	rm -rf frontend/.next frontend/out backend/.pytest_cache

docker-up:
	docker compose up --build -d

docker-down:
	docker compose down
