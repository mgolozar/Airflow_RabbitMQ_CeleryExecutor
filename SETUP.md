# Setup Guide

This guide will walk you through setting up the Clean Architecture Airflow + RabbitMQ + Celery system.

## Prerequisites

- Docker and Docker Compose installed
- At least 4GB RAM available
- At least 10GB disk space
- Make (optional, for convenience commands)

## Step 1: Generate Required Keys

### Fernet Key (for Airflow encryption)
```bash
# On Windows PowerShell
openssl rand -base64 32

# On Linux/macOS
openssl rand -base64 32
```

### Secret Key (for Airflow webserver)
```bash
# On Windows PowerShell
openssl rand -base64 32

# On Linux/macOS
openssl rand -base64 32
```

## Step 2: Configure Environment

1. Copy the example environment file:
   ```bash
   copy env.example .env
   ```

2. Edit `.env` and replace the placeholder values:
   - `AIRFLOW__CORE__FERNET_KEY`: Use the Fernet key from Step 1
   - `AIRFLOW__WEBSERVER__SECRET_KEY`: Use the secret key from Step 1

## Step 3: Initialize the System

### Option A: Using Make (recommended)
```bash
make init
```

### Option B: Direct Docker command
```bash
docker-compose run --rm airflow-init
```

This will:
- Initialize the PostgreSQL database
- Create the admin user (admin/admin)
- Set up Airflow tables and connections

## Step 4: Start All Services

### Option A: Using Make
```bash
make up
```

### Option B: Direct Docker command
```bash
docker-compose up -d
```

## Step 5: Verify Services

Check that all services are running:
```bash
docker-compose ps
```

You should see:
- ✅ postgres (healthy)
- ✅ rabbitmq (healthy)
- ✅ airflow-webserver (healthy)
- ✅ airflow-scheduler (healthy)
- ✅ airflow-worker (healthy)
- ✅ flower (running)

## Step 6: Access Services

### Airflow UI
- URL: http://localhost:8080
- Username: `admin`
- Password: `admin`

### RabbitMQ Management
- URL: http://localhost:15672
- Username: `guest`
- Password: `guest`

### Flower (Celery Monitoring)
- URL: http://localhost:5555

## Step 7: Test the System

### 1. Unpause the DAG
In Airflow UI:
- Go to DAGs
- Find `example_clean_dag`
- Click the pause/unpause button to enable it

### 2. Trigger the DAG
- Click on `example_clean_dag`
- Click "Trigger DAG"
- Click "Trigger" to start execution

### 3. Monitor Execution
- Watch the task execution in the Airflow UI
- Check logs for detailed execution information
- Monitor Celery workers in Flower

## Step 8: Test Business Logic Independently

Test the business logic without Airflow:
```bash
python test_business_logic.py
```

This should run successfully and show:
- ✅ Domain entity test successful
- ✅ Single entity processing successful
- ✅ Batch processing successful

## Troubleshooting

### Common Issues

#### 1. Port Conflicts
If ports are already in use:
```bash
# Check what's using the ports
netstat -ano | findstr :8080
netstat -ano | findstr :15672
netstat -ano | findstr :5555

# Kill the processes or change ports in .env
```

#### 2. Memory Issues
If you see memory warnings:
- Ensure at least 4GB RAM is available
- Close other applications
- Restart Docker

#### 3. Permission Issues
On Linux/macOS:
```bash
# Set correct user ID
export AIRFLOW_UID=$(id -u)
```

#### 4. Service Health Checks Failing
```bash
# Check service logs
docker-compose logs postgres
docker-compose logs rabbitmq
docker-compose logs airflow-webserver

# Restart specific service
docker-compose restart postgres
```

### Reset Everything
If you need to start fresh:
```bash
make clean
# Then follow setup from Step 1
```

## Development

### Adding New DAGs
1. Create new DAG file in `airflow/dags/`
2. Import business logic from `src/` package
3. Keep DAGs focused on orchestration only

### Adding Business Logic
1. Add entities in `src/domain/entities.py`
2. Add services in `src/domain/services.py`
3. Add use cases in `src/application/use_cases.py`
4. Import and use in DAGs

### Testing
```bash
# Test business logic
python test_business_logic.py

# Test DAG
make dag-test

# Run tests with pytest (if installed)
pytest src/
```

## Production Considerations

- Change default passwords in `.env`
- Use proper secrets management
- Set up monitoring and alerting
- Configure proper logging
- Use production-grade PostgreSQL
- Set up backup strategies
- Configure SSL/TLS for external access

## Support

If you encounter issues:
1. Check the logs: `make logs`
2. Verify service health: `make status`
3. Check this setup guide
4. Review Airflow and Docker documentation
