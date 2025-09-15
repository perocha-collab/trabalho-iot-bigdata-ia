"""Ingestor de dados de IoT (simulado).
- Lê/simula mensagens de sensores (substitua por MQTT real se desejar).
- Persiste dados em CSV para consumo pelo restante do fluxo.
Execute:
    python ingestor.py
"""
import csv, time, random, pathlib, datetime as dt

OUT = pathlib.Path(__file__).resolve().parent / "mock_data.csv"

def gerar_amostra():
    now = dt.datetime.utcnow().isoformat()
    vib = round(random.uniform(0.2, 2.5), 3)    # g
    temp = round(random.uniform(26.0, 85.0), 1) # °C
    corrente = round(random.uniform(3.0, 18.0), 2) # A
    return [now, vib, temp, corrente]

def main():
    if not OUT.exists():
        with open(OUT, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["timestamp_utc","vibracao_g","temperatura_c","corrente_a"])

    print(f"Gravando em {OUT} (Ctrl+C para parar)")
    try:
        while True:
            row = gerar_amostra()
            with open(OUT, "a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(row)
            time.sleep(1.0)
    except KeyboardInterrupt:
        print("Encerrado.")

if __name__ == "__main__":
    main()
