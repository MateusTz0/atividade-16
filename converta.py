# Converta a tupla (5, 8, 12) em uma lista, adicione o número 20 e converta de volta em tupla.

lt = (5, 8, 12,)
print(type(lt))
lt = list(lt)
print(type(lt))
lt = [5, 8, 12, 20]
lt = tuple(lt)
print(f"""{type(lt)}, 
{lt}""")
