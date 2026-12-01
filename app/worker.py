import asyncio
import json
import os
import aio_pika
from dotenv import load_dotenv
load_dotenv()
RABBIT_URL = os.getenv("RABBIT_URL")

async def main():
    connection = await aio_pika.connect_robust(RABBIT_URL)
    async with connection:
        channel = await connection.channel()
        await channel.set_qos(prefetch_count=2)
        queue = await channel.declare_queue("orders_queue", durable=True)
        print("Waiting for orders...")
        async with queue.iterator() as messages: #Listen
            async for message in messages: #wait async 
                async with message.process(): #prcoess, send ACK
                    order = json.loads(message.body.decode()) #decode json body
                    print(f"Received order {order['order_id']}")
                    await asyncio.sleep(12) #sim 12 sec processing
                    print(f"Processed: {order['quantity']} x {order['product']}")

if __name__ == "__main__":
    asyncio.run(main())
    #starts event loop in worker process
    #run this code only when file is executed directly

    
