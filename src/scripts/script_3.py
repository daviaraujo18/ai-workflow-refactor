
# Encontrar o trecho exato no script
idx = script.find("Próximos passos")
print(repr(script[idx-20:idx+300]))
