from queue import Queue
from threading import Thread, current_thread, Lock
import socket
import time

timeout = 1.0
print_lock = Lock()
start_time = time.perf_counter()


def log(message):
    elapsed = time.perf_counter() - start_time
    with print_lock:
        print(f"[{elapsed:6.2f}s] {message}", flush=True)


def check_port(host: str, port: int, results: Queue):
    thread_name = current_thread().name

    log(f"{thread_name} STARTED checking port {port}")

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)

    log(f"{thread_name} WAITING for socket connection on port {port}")

    try:
        result = sock.connect_ex((host, port))

        if result == 0:
            results.put(port)
            log(f"{thread_name} Port {port} is OPEN")
        else:
            log(f"{thread_name} Port {port} is CLOSED")

    finally:
        sock.close()

    # Artificial I/O wait to make concurrency visible.
    # Remove this when experimenting with real network connections.
    log(f"{thread_name} SIMULATING I/O WAIT")
    time.sleep(2)

    log(f"{thread_name} FINISHED port {port}")


def main():
    global start_time

    start_time = time.perf_counter()

    host = "localhost"
    threads = []
    results = Queue()

    log("MAIN THREAD STARTED")

    for port in range(80, 100):
        t = Thread(target=check_port, args=(host, port, results), name=f"Worker-{port}")

        t.start()
        threads.append(t)

    log("MAIN THREAD: All workers started")

    for t in threads:
        log(f"MAIN THREAD: Waiting for {t.name}")
        t.join()

    log("MAIN THREAD: All workers completed")

    while not results.empty():
        print(f"Port {results.get()} is open")

    log("MAIN THREAD FINISHED")


if __name__ == "__main__":
    main()
