# CICD-_Lab7_Rabbit

### What is the difference between a producer, a queue, and a consumer?
A producer sends messages to RabbitMQ, a queue stores those messages until they are processed, and the consumer receives messages from the queue

### When the worker was stopped, why did the ready count increase?
Messages were stuck waiting in the queue because there was no worker available to process them

### What changed in the RabbitMQ Management while the worker was processing a message?
The ready count decreased and the Unacknowledged count increased during processing

### What does HTTP 202 Accepted tell the client, and what does it not guarantee?
It means the request was accepted for processing but doesn't guarentee completion

### Why is await useful when a FastAPI endpoint communicates with RabbitMQ
It lets the application wait for RabbitMQ while also letting other requests be handled

### What changed when you set prefetch_count=2? Did the worker actually process two orders at the same time?
Setting prefetch count to 2 lets the worker receive up to 2 messages at once but it can't process them at the same time

### With two consumers using prefetch_count=1, what did the Consumers and Unacknowledged counts show?
Consumers showed two connected workers and Unacknowledged showed 2 messages being processed

### What happened when one worker stopped before acknowledging an order? Why can the same message be delivered twice?
RabbitMQ returned the unacknowledged message to the queue so the other worker an acknowledge, leading both to cause duplicate delivery issues

### In your own words, what does an event loop do while an async function is awaiting a network operation?
It lets other tasks run while waiting for a response rather than block the whole app

# Lab 8
### What is the difference between two consumers sharing one queue and two subscriber queues bound to a fanout exchange?
Two consumers sharing one queue split the messages between them. Two subscriber queues each receive a copy of every message.

### When Analytics was stopped, what happened to its Ready count and to Notification processing?
Analytics' Ready count increased because messages were waiting in the queue. Notification kept processing indeptendently

### What is the difference between order.* and order.#? Give an example that matches one but not the other.
order.* matches exactly one word after order. order.# matches 0 or more words. order.created.email matches order.# but not order.*

### Why did the event_listener.py program work for different queues without new Python code?
Because the queue name and connection settings can be configured outside the code, letting the same code to listen to different queues.

### What is a poison message, and why does dead lettering require a configured route?
A poison message is a message that repeatedly fails processing. Dead lettering needs an exchange and routing key so RabbitMQ knows where to send the failed message.