# Recomendação: Use o pacote "pyarrow", que é o backend mais moderno e mantido ativamente.
# O "pandas" utiliza automaticamente o "pyarrow" se este estiver presente.

# Para descobrir se pyarrow está instalado:
import importlib.util

if importlib.util.find_spec("pyarrow"):
    print("Usando pyarrow")
elif importlib.util.find_spec("fastparquet"):
    print("Usando fastparquet")
else:
    print("Nenhum backend instalado! Pandas não conseguirá trabalhar com arquivos Parquet.")