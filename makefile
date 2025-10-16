build:
	docker build -t fastapi .
run:
	docker run -d --name fapicontainer -p 80:80 fastapi

start:
	docker build -t fastapi .
	docker run -d --name fapicontainer -p 80:80 fastapi

clean:
	docker stop api-container
	docker rm -f api-container
	docker rmi -f api-img