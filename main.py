from engine.orchestrator import run_cycle
from engine.logger import log_run

def main():
    for i in range(3):
        print(f"\n--- RUN {i+1} ---")
        output = run_cycle()

        print(output)

        log_run(output)

if __name__ == "__main__":
    main()