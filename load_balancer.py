import asyncio
import random
import logging

logging.basicConfig(level=logging.INFO, format='%(message)s')

class Server:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.current_connections = 0

    async def process_request(self, request_id, processing_time):
        self.current_connections += 1
        load_percentage = (self.current_connections / self.capacity) * 100

        logging.info(f"Request {request_id} routed to {self.name}. Current connections: {self.current_connections}/{self.capacity} ({load_percentage:.1f}% load)")

        if load_percentage >= 90:
            logging.warning(f"ALERT: {self.name} is approaching 100% CPU load! ({load_percentage:.1f}% load)")

        await asyncio.sleep(processing_time)

        self.current_connections -= 1
        logging.info(f"Request {request_id} completed by {self.name}. Connections remaining: {self.current_connections}/{self.capacity}")

class LoadBalancer:
    def __init__(self, servers):
        self.servers = servers

    def get_least_connections_server(self):
        return min(self.servers, key=lambda s: s.current_connections)

    async def route_request(self, request_id):
        processing_time = random.uniform(0.1, 1.0)
        server = self.get_least_connections_server()
        # Increment here to ensure atomicity if event loop yields,
        # though process_request's first lines are synchronous before await.
        # It's better to let process_request handle it since we call it directly.
        await server.process_request(request_id, processing_time)

async def main():
    servers = [
        Server("Server-1", capacity=15),
        Server("Server-2", capacity=15),
        Server("Server-3", capacity=15)
    ]

    lb = LoadBalancer(servers)

    tasks = []
    for i in range(1, 51):
        tasks.append(asyncio.create_task(lb.route_request(i)))
        # A tiny sleep to simulate incoming traffic.
        # 50 requests over ~0.5 seconds, while processing takes 0.1-1.0s.
        # This will cause overlap and concurrent connections.
        await asyncio.sleep(random.uniform(0.001, 0.02))

    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())
