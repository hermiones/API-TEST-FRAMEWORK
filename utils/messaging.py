import pika
import os
from typing import Callable, Optional

class MessagingClient:
    def __init__(self, host: Optional[str] = None, queue: Optional[str] = None):
        self.host = host or os.getenv('RABBITMQ_HOST', 'localhost')
        self.queue = queue or os.getenv('RABBITMQ_QUEUE', 'test-queue')
        self.connection = None
        self.channel = None

    def __enter__(self):
        self.connection = pika.BlockingConnection(pika.ConnectionParameters(host=self.host))
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=self.queue)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            self.connection.close()

    def publish(self, message: str):
        self.channel.basic_publish(exchange='', routing_key=self.queue, body=message.encode())

    def consume_one(self, callback: Callable[[str], None], auto_ack: bool = True, timeout: int = 5):
        for method_frame, properties, body in self.channel.consume(self.queue, inactivity_timeout=timeout, auto_ack=auto_ack):
            if body:
                callback(body.decode())
                break
        self.channel.cancel()
