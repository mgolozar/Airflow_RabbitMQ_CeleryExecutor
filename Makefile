.PHONY: help init up down web logs clean restart

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

init: ## Initialize Airflow database and create admin user
	docker-compose run --rm airflow-init

up: ## Start all services
	docker-compose up -d

down: ## Stop all services
	docker-compose down

restart: ## Restart all services
	docker-compose restart

web: ## Open Airflow UI in browser
	start http://localhost:8080

logs: ## View service logs
	docker-compose logs -f

clean: ## Remove all containers, volumes, and images
	docker-compose down -v --rmi all
	docker system prune -f

status: ## Show status of all services
	docker-compose ps

shell: ## Open shell in Airflow container
	docker-compose exec airflow-webserver bash

worker-shell: ## Open shell in Airflow worker container
	docker-compose exec airflow-worker bash

dag-test: ## Test the example DAG
	docker-compose exec airflow-webserver airflow dags test example_clean_dag $(shell date +%Y-%m-%d)

dag-list: ## List all DAGs
	docker-compose exec airflow-webserver airflow dags list

dag-unpause: ## Unpause the example DAG
	docker-compose exec airflow-webserver airflow dags unpause example_clean_dag

dag-pause: ## Pause the example DAG
	docker-compose exec airflow-webserver airflow dags pause example_clean_dag
