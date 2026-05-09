# asyncio-fleet-telemetry
Async telemetry pipeline simulating a warehouse robot fleet. Built with asyncio TaskGroup for structured concurrency, bounded queues for backpressure, semaphore rate limiting, anomaly detection, and gRPC server-streaming behind a swappable transport abstraction.
