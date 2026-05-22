#!/usr/bin/env bash
# AI Workflow Setup Script
# Este script redireciona para a execução do orquestrador Python.

PYTHON_SCRIPT="src/scripts/setup_ai_workflow.py"

if [[ ! -f "$PYTHON_SCRIPT" ]]; then
    echo "Erro: Script de setup não encontrado em $PYTHON_SCRIPT"
    exit 1
fi

python3 "$PYTHON_SCRIPT"