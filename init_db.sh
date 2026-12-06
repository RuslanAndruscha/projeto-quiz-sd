#!/usr/bin/bash

docker compose up -d --scale pgadmin=0 --scale web=0 --scale uniquiz_db=1

docker exec -it postgres psql -U postgres -c "DROP DATABASE uniquiz"
docker exec -it postgres psql -U postgres -c "DROP USER uniquiz"
docker exec -it postgres psql -U postgres -c "CREATE DATABASE uniquiz"
docker exec -it postgres psql -U postgres -c "CREATE USER uniquiz WITH PASSWORD 'qJfxv(PV7uy]'" # verificar password em /infra/secrets/dev/pgapp_pass
docker exec -it postgres psql -U postgres -c "GRANT ALL PRIVILEGES ON DATABASE uniquiz to uniquiz"