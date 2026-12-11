# Botifler - Automated CodeLearn Bot

Botifler is an automated bot for completing daily tasks on CodeLearn. It is robust, dockerized, and supports both **headless** (invisible) and **GUI** (visible browser) modes on Linux (X11/Wayland).

## Features
*   **Automated Games**: Completes "Austins Powers" and "Typing Race".
*   **AI Exercise Solver (`solve_daily.py` + `agy` CLI)**: Automatically solves pending CodeLearn exercises (code editors, multiple-choice `test_card`, and text/numeric `input_card`) until the daily `no-more` limit or configured cap.
*   **Knowledge Base & Theory Extraction**: Reads embedded chapter theory sheets (`#card_help_*`) and applies CodeLearn-specific rules from `knowledge/rules.md` and `knowledge/courses.json`.
*   **Anti-Paste & Anti-Copy Handling**: Filters hidden decoy `<span>` elements from statements and simulates human character-by-character typing in CodeMirror and input fields.
*   **Failure Documentation**: Retries failed exercises with test/compiler feedback and logs unresolvable ones with probable cause in `logs/failed_exercises.md` and `state/failed_exercises.json` so they are skipped on future runs.
*   **Smart Environment Detection**: Adapts to running natively or inside Docker.
*   **Cross-Platform GUI**: Can show the browser window even from inside Docker (Linux).
*   **Scheduled**: Systemd timers for set-and-forget daily execution.
*   **Configurable**: Easy `.env` configuration.

## Prerequisites

*   **Docker** & **Docker Compose**
*   **Git**
*   **Python 3** (host, for `solve_daily.py`)
*   **Antigravity CLI (`agy`)**: Required for the AI exercise solver (`solve_daily.py`).
*   **(Optional) `xorg-xhost`**: Required only if you want to see the browser window (GUI mode) on Linux.
    *   Arch Linux: `sudo pacman -S xorg-xhost`
    *   Ubuntu/Debian: `sudo apt install x11-xserver-utils`

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/4n0M4l14/botifler.git
    cd botifler
    ```

## Development

To run locally without Docker (requires Firefox and Geckodriver installed):
```bash
pip install -r requirements.txt
python main.py
```

2.  **Configure Environment**:
    Copy the example file and edit it:
    ```bash
    cp .env.example .env
    nano .env
    ```
    Set your credentials:
    ```env
    BOT_USER=your_email@example.com
    BOT_PASSWORD=your_password
    BOT_CYCLES=4
    BOT_HEADLESS=false  # Set to 'true' for invisible mode, 'false' to see the browser
    ```

3.  **Configure Antigravity CLI (`agy`) for the AI Solver**:
    Make sure `agy` is installed (typically at `~/.local/bin/agy`) and authenticated on the host user that runs the bot:
    ```bash
    agy login
    agy models   # Optional: check available models (default: gemini-4-hydrogen-low)
    ```
    If running via systemd, ensure the service runs as that same user (e.g. `User=anomalia`) so `agy` can access your credentials. You can override the model with `AGY_MODEL=<model_name>` or `--model`.

## Usage

### The Easy Way (Recommended)
Use the provided script. It handles permissions, detects your screen server (Wayland/X11), builds the container, runs the daily games (`main.py`), and then launches the AI exercise solver (`solve_daily.py --skip-daily-games`).

```bash
./run.sh
```

### AI Exercise Solver Only
To run only the AI exercise solver (skipping Austins Powers and Typing Race):

```bash
python3 solve_daily.py --skip-daily-games --max-exercises 10
```

You can override the default `agy` model (`gemini-4-hydrogen-low`) with `--model <model_name>` or the `AGY_MODEL` environment variable, and customize prioritized courses in `knowledge/courses.json`.

### Manual Docker Command
If you prefer running docker directly (headless mode recommended for this):

```bash
sudo docker compose up --build
```

## Troubleshooting

### 1. "Process unexpectedly closed with status 1" (Firefox crash)
*   **Cause**: Docker container cannot access your screen or is running as a restricted user without permissions.
*   **Solution**: Use `./run.sh` instead of `docker compose up`. The script automatically sets the correct User ID and permissions.

### 2. Browser window doesn't appear
*   **Check `.env`**: Ensure `BOT_HEADLESS=false`.
*   **Check `xhost`**: Run `xhost +local:docker` in your terminal. If command not found, install `xorg-xhost`.
*   **Wayland**: If using Wayland, ensure you are running the script as your user (not root, though the script handles sudo internally).

### 3. "Authorization required, but no authorization protocol specified"
*   **Solution**: Run `xhost +si:localuser:$(whoami)` and try again. The `./run.sh` script attempts to do this automatically.


## Daily Schedule (Systemd)

To run the bot automatically every day (Headless mode recommended):

1.  **Configure for Headless**:
    Edit `.env` and set `BOT_HEADLESS=true` (unless you have a display server always running and accessible).

2.  **Install Service**:
    Run the provided script to schedule the bot:
    ```bash
    sudo ./install_service.sh
    ```

3.  **Uninstall/Disable**:
    If you want to stop the daily execution:
    ```bash
    sudo ./uninstall_service.sh
    ```
