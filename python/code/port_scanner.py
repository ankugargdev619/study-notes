import time
import asyncio


timeout = 10.0


async def check_port(host: str, port: int, results: list):
    try:
        r, w = await asyncio.wait_for(
            asyncio.open_connection(host=host, port=port), timeout=timeout
        )
        results.append(port)
        w.close()
        await w.wait_closed()
    except (OSError, asyncio.TimeoutError):
        pass


async def scan(start, end, host):
    tasks = []
    results = []
    for port in range(start, end):
        tasks.append(check_port(host, port, results))
    await asyncio.gather(*tasks)
    print(results)
    return results


if __name__ == "__main__":
    start = time.time()
    host = "localhost"
    results = asyncio.run(scan(0, 10000, host))
    for result in results:
        print(f"Port {result} is open")
    print(f"Completed scan in {time.time() - start} seconds")
