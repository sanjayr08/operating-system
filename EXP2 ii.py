import os
import sys

print("PARENT : started, PID =", os.getpid(), flush=True)

# ---- First child: shows getpid/getppid and exit() with a status code ----
pid = os.fork()  # fork() creates a new process
if pid == 0:  # fork() returns 0 inside the child
    print(
        "CHILD-1: PID =", os.getpid(),
        ", Parent PID =", os.getppid(),
        flush=True,
    )
    print("CHILD-1: calling exit(5)", flush=True)
    os._exit(5)  # exit() terminates the child with status 5
else:
    child, status = os.wait()  # wait() blocks until a child terminates
    print(
        "PARENT : child", child,
        "terminated, exit status =", os.WEXITSTATUS(status),
        flush=True,
    )

# ---- Second child: replaces itself with another program using exec() ----
pid = os.fork()
if pid == 0:
    print("CHILD-2: PID =", os.getpid(), "-> exec('date') ...", flush=True)
    os.execvp("date", ["date"])  # exec() loads a new program image
    os._exit(1)  # reached only if exec fails
else:
    child, status = os.wait()
    print(
        "PARENT : child", child,
        "(exec'd 'date') finished, status =", os.WEXITSTATUS(status),
        flush=True,
    )

print("PARENT : exiting", flush=True)
sys.exit(0)
