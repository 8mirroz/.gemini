#!/bin/bash
# Antigravity Codez CLI Launcher with Proxy & Venv Support

ANTIGRAVITY_DIR="/Users/user/.gemini"
VENV_DIR="$ANTIGRAVITY_DIR/.venv"
ENV_PATH="$ANTIGRAVITY_DIR/.env"
TOOLKIT_DIR="$ANTIGRAVITY_DIR"
REQ_FILE="$ANTIGRAVITY_DIR/requirements.txt"

# 1. Locate System Python for Venv creation
if command -v python3.14 &>/dev/null; then
    SYS_PYTHON=python3.14
elif command -v python3.12 &>/dev/null; then
    SYS_PYTHON=python3.12
elif command -v python3.11 &>/dev/null; then
    SYS_PYTHON=python3.11
else
    SYS_PYTHON=python3
fi


# 2. Setup Venv Logic
if [ "$1" == "setup" ]; then
    echo "🛠️ Creating Virtual Environment in $VENV_DIR..."
    $SYS_PYTHON -m venv "$VENV_DIR"
    
    # Load env for proxy
    if [ -f "$ENV_PATH" ]; then
        set -a
        source "$ENV_PATH"
        set +a
    fi
    
    # Fix for pip: if proxy is SOCKS, pip needs pysocks.
    # But we can use the same proxy as HTTP for the install phase.
    if [[ "$GLOBAL_PROXY" == socks5* ]]; then
        HTTP_VERSION=$(echo "$GLOBAL_PROXY" | sed 's/socks5h:\/\//http:\/\//' | sed 's/socks5:\/\//http:\/\//')
        echo "🌐 Use HTTP proxy for installation: $HTTP_VERSION"
        PIP_PROXY_ARGS="--proxy $HTTP_VERSION"
    fi

    echo "📦 Installing dependencies via Venv Pip..."
    "$VENV_DIR/bin/pip" install --upgrade pip $PIP_PROXY_ARGS
    "$VENV_DIR/bin/pip" install $PIP_PROXY_ARGS -r "$REQ_FILE"
    
    echo "✅ Setup complete. Virtual environment ready."
    exit 0
fi

# 3. Execution Logic
if [ -d "$VENV_DIR" ]; then
    PYTHON_RUNNER="$VENV_DIR/bin/python"
else
    # Fallback to system if venv not yet created
    PYTHON_RUNNER=$SYS_PYTHON
fi

# 4. Load Environment & Proxies
if [ -f "$ENV_PATH" ]; then
  set -a
  source "$ENV_PATH"
  set +a
fi

export ALL_PROXY=$GLOBAL_PROXY
export http_proxy=$HTTP_PROXY
export https_proxy=$HTTPS_PROXY

# 5. Run Antigravity
export PYTHONPATH="$TOOLKIT_DIR"
$PYTHON_RUNNER "$TOOLKIT_DIR/cli/main.py" "$@"
