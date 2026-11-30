#!/usr/bin/env bash
set -e

INSTALL_DIR="${HOME}/.local/bin"
mkdir -p "${INSTALL_DIR}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MAIN_SCRIPT="${SCRIPT_DIR}/main.py"

chmod +x "${MAIN_SCRIPT}"

# Create 'bs' command wrapper
cat <<EOF > "${INSTALL_DIR}/bs"
#!/usr/bin/env bash
exec /usr/bin/env python3 "${MAIN_SCRIPT}" "\$@"
EOF
chmod +x "${INSTALL_DIR}/bs"

echo "✅ Installed 'bs' to ${INSTALL_DIR}"
echo "Run 'bs start' from anywhere!"
