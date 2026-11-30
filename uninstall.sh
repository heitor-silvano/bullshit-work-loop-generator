#!/usr/bin/env bash
set -e

INSTALL_DIR="${HOME}/.local/bin"

echo "Removendo 'bs' de ${INSTALL_DIR}..."

rm -f "${INSTALL_DIR}/bs"
# Remove legacy bullshit wrapper if present
rm -f "${INSTALL_DIR}/bullshit"

echo "✅ 'bs' foi desinstalado com sucesso!"
