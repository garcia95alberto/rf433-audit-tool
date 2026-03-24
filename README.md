# RF433 Security Audit Tool

Herramienta para auditoría de seguridad en señales RF433 (OOK/ASK).

## Features
- Análisis de señal RF433 desde CSV
- Extracción de pulsos y tramas
- Clasificación (fixed vs rolling)
- Decodificación EV1527 / PT2262
- GUI interactiva
- Generación de informe HTML

## Instalación
```bash
pip install -r requirements.txt
```

## Uso (CLI)
```bash
python main.py captura.csv --sample-rate 1000000 --outdir resultados
```

## Uso (GUI)
```bash
python gui.py
```

## Estructura
- rf433_audit/: módulos principales
- main.py: CLI
- gui.py: interfaz gráfica
- ejemplos/: datos de prueba
- resultados/: salida

## Licencia
MIT
